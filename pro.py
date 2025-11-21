import math
def circumference(radius):
    return 2 * math.pi * radius

radius=int(input("Enter the radius of the circle: "))
print("The circumference of the circle is:", circumference(radius))
