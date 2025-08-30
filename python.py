#Inheritance

class Player:
    def __init__(self, name, age, gameName):
        self.name = name
        self.age = age
        self.gameName = gameName

    def display_info(self):
        print(f"Player: {self.name}")
        print(f"Age: {self.age}")
        print(f"Game: {self.gameName}")

class CricketPlayer(Player):
    def __init__(self, name, age, batting_avg, bowling_avg):
        super().__init__(name, age, "Cricket") #use super() to call parent's __init__
        self.batting_avg = batting_avg
        self.bowling_avg = bowling_avg

    def display_info(self):
        super().display_info()
        print(f"Batting Average: {self.batting_avg}")
        print(f"Bowling Average: {self.bowling_avg}")

class FootballPlayer(Player):
    def __init__(self, name, age, position, goals):
        super().__init__(name, age, "Football")
        self.position = position
        self.goals = goals

    def display_info(self):
        super().display_info()
        print(f"Position: {self.position}")
        print(f"Career Goals: {self.goals}")

#players

shakib = CricketPlayer("Shakib Al Hasan", 36, 38.42, 31.72)

jamal = FootballPlayer("Jamal Bhuyan", 33, "Midfielder", 15)
print("Bangladeshi Cricket Player")
shakib.display_info()

print("Bangladeshi Football Player")
jamal.display_info()


print("\nInheritance Check")
print(f"CricketPlayer subclass of Player? {issubclass(CricketPlayer, Player)}")
print(f"FootballPlayer subclass of Player? {issubclass(FootballPlayer, Player)}")
print(f"CricketPlayer subclass of FootballPlayer? {issubclass(CricketPlayer, FootballPlayer)}")

#first one should be true
#second one should be true
#third one should be false