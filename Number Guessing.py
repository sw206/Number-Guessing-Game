import random

max_range=input("Type a number: ")

if max_range.isdigit():
    max_range=int(max_range)

    if max_range<= 0:
        print("Please type a number larger than 0 next time.")
        quit()
else:
    print("Please print a number next time.")
    quit()

random_number=random.randint(0,max_range)
guesses=0

while True:
    guesses +=1
    user_guess=input("Make a guess: ")
    
    if user_guess.isdigit():
     user_guess =int(user_guess)
    else:
        print("Please print a number next time.")
        continue

    if user_guess == random_number:
        print("Yayy you got it right!")
        break

    elif user_guess > random_number:
         print("You're kinda a wayy off the mark!")
    else:
          print("Buddy now you're wayy under!")

print("Well seems like you got it right after",guesses,"guesses")



 
    
