import random
item_list=["rock","paper","scoier"]

user_choice=input("Enter you move = Rock, Paper, scioer")
comp_choic= random.choice(item_list)

print(f"User choic = {user_choice}, computer choice = {comp_choic}")

if user_choice== comp_choic:
    print("Both choose same: = Match Tie")
    
elif user_choice == "Rock":
    if comp_choic == "Paper":
        print("Paper cover Rock = computer")
    else:
        print("Rock smashes Scsseior = you win")
        
elif user_choice == "Paper":
    if comp_choic == "scioer":
        print("Scioser cut paper, comuter win")
    else:
        print("paper cover rock, you win ")

elif user_choice == "scioer":
    if comp_choic == "Paper":
        print("scsioer cut paper, you win")
    else:
        print("Rock smaches scioser, computer win ")
    
             
