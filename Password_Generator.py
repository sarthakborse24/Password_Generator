import string
import random

print("choose: low/medium/high")
choice = input("Enter your choice: ")

if(choice=="low"):
    chars = string.ascii_lowercase
elif(choice=="medium"):
    chars = string.ascii_letters+string.digits
elif(choice=="high"):
    chars = string.ascii_letters+string.digits+string.punctuation
else:
    print("invalied choice")

password = ''.join(random.choice(chars) for i in range(12))  

print(password)