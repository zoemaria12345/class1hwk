class Robot:
    def __init__ (self, serialnumber, name, function):
        self.serialnumber = serialnumber
        self.name = name
        self.function = function 

    def info(self):
        print("Hello user am I am robot number", self.serialnumber)
        print("I respond to the name", self.name)
        print("I can recite", self.function)

robot1 = Robot(101, "Patric", "the first 15 digits of pi")
robot1.info()
robot2 = Robot(102, "Julia", "sonnet 18 by William Shakespeare")
robot2.info()

robobuddy = input("which robot would you like to use? (please insert robot number):")
if robobuddy == "101":
    print("The first 15 digits of pi are", 3.141592653589793)
elif robobuddy == "102":
    print("Sonnet 18 by William Shakespeare, read by Julia the robot: Shall I compare thee to a summers day?", 
    "Thou art more lovely and more temperate:",
    "Rough winds do shake the darling buds of May,",
    "And summers lease hath all too short a date:",
    "Sometime too hot the eye of heaven shines,",
    "And often is his gold complexion dimmd;",
    "And every fair from fair sometime declines,",
    "By chance, or natures changing course, untrimmd;",
    "But thy eternal summer shall not fade,",
    "Nor lose possession of that fair thou owest;",
    "Nor shall Death brag thou wanderst in his shade,",
    "When in eternal lines to time thou growest;",
    "So long as men can breathe, or eyes can see,",
    "So long lives this, and this gives life to thee.")
else:
    print("Robot not found")