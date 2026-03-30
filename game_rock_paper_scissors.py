
import random
score = 0
c_score = 0
name = str(input("Enter name :"))
item = {
        1 : "Rock",
        2 : "Paper",
        3 : "Scissors"
    }
while True:   
    random_key = random.choice(list(item.keys()))
    guess = int(input("\n1.Rock\t2.Paper\t3.Scissors\nEnter Number :"))
    if guess == random_key:
        print("Correct answer")
        score +=1 
    else:
        print(f"try again! computer guess is :{random_key}")
        c_score +=1

    print(f"score {name} :{score}")
    print(f"score computer :{c_score}")    
    exit = str(input("\nYou want to exit (y/n):"))
    if exit == "y":
        if score>c_score:
            print(f"{name} win")
        elif score == c_score:
            print("game draw")    
        else:
            print("Computer win")
        break    