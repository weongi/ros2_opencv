import rclpy as rp
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2

class ImgPubblisher(Node):
    def __init__(self):
        super().__init__('img_publisher')
        self.publisher = self.create_publisher(Image, '/image_raw', 10)
        time_period = 0.01
        self.timer = self.create_timer(time_period, self.time_callback)
        self.cap = cv2.VideoCapture(0)
        self.cv_bridge = CvBridge()

        self.declare_parameter('width', 640)
        self.width = self.get_parameter('width').value
        self.declare_parameter('height', 480)
        self.height = self.get_parameter('height').value
        ouput_msg = "Video Width : " + str(self.width) + "\t" + "Video height :" + str(self.height)
        self.get_logger().info(ouput_msg)
        

    def time_callback(self):
        ret, frame = self.cap.read()
        img = self.cv_bridge.cv2_to_imgmsg(frame, "bgr8")
        self.publisher.publish(img)
        cv2.waitKey(1)

def main(args=None):
    rp.init(args=args)
    node = ImgPubblisher()   
    rp.spin(node)
    node.destroy_node()
    rp.shutdown()

if __name__ == '__main__':
    main()