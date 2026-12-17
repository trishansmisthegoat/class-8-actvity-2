import cv2
import numpy as np
import matplotlib.pyplot as plt
image = cv2.imread('stars.jpg')
image_rgb = cv2.cvtColor(image, cv2.COLOUR_BGR2RGB)
(h, w) = image.shape[:2]
center = (w//2, h//2)
M = cv2.getRotationMatrix2D(center, 45. 1.0) 