#1-masala
class Car:
    def __init__(self, brand, speed):
        self.brand = brand
        self.__speed = 0
        self.set_speed(speed)

    def get_speed(self):
        return self.__speed

    def set_speed(self, new_speed):
        if new_speed < 0:
            print("Tezlik noto'g'ri")
        else:
            self.__speed = new_speed


c1 = Car("BMW", 220)

print(c1.brand)
print(c1.get_speed())
