import random 

'''
1 for snake 
-1 for water
0 for gun

'''
i = 1

n = int(input("Enter how many rounds you want to play: "))

your_score = 0
comp_score = 0

while(i <= n):
     i += 1
     computer = random.choice([1, -1, 0])
     youstr = input("Enter your choice: ")
     youDict = {"s" : 1, "w" : -1, "g": 0}
     reverseDict = {1: "Snake", -1: "Water", 0: "Gun"}


     if (youstr not in youDict):
       print("Something went wrong ! ")
     else:
        you = youDict[youstr]
        print(f"You chose {reverseDict[you]}\nComputer Chose {reverseDict[computer]}")


        if(computer == you):
           print("Game Tie")

        else:
            if(computer == -1 and you == 1): 
              print("You win !")
              your_score += 1
            elif(computer == -1 and you == 0): 
               print("You loss !")
               comp_score += 1
            elif(computer == 1 and you == -1): 
                print("You loss !")
                comp_score += 1
            elif(computer == 1 and you == 0): 
                print("You win !")
                your_score += 1
            elif(computer == 0 and you == -1): 
                print("You win !")
                your_score += 1
            elif(computer == 0 and you == 1 ): 
                print("You loss !")
                comp_score += 1

print("")
print(f"Your final score is: {your_score}")
print(f"Computer final score is: {comp_score}")
print("")    

if(your_score > comp_score):
    print("You win the game . Congratulations !!")
elif(your_score < comp_score):
    print("Computer win the game. Better luck next time ! ")
elif(your_score == comp_score):
    print("Game Tie !")

print("")
    





