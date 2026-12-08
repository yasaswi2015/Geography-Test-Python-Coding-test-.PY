print("=== Geography Quiz ===") 
print("Q1.What is the capital of INDIA?")
print("Options:")
print("1.Kerla")
print("2.Delhi")
print("3.MadhyaPradesh")

score = 0
question_1 = int(input("Enter the answer(only the option not the word):"))
answer1 = 2

if question_1 == answer1:
    print("Correct Answer!! Great Job!!")
else:
    print("Incorrect Answer!!")


print("Q2.What is the capital of Kerla?")
print("Options:")
print("1.Thiruvanthapuram")
print("2.Telangana")
print("3.Andhrapradesh")

question_2 = int(input("Enter the answer(only the option not the word):"))
answer2 = 1

if question_2 == answer2:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q3.What is the capital of Andhrapradesh?")
print("Options:")
print("1.Kerla")
print("2.Delhi")
print("3.Amravathi")

question_3 = int(input("Enter the answer(only the option not the word):"))
answer3 = 3

if question_3 == answer3:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q4.Which hill range serves as the geographical junction where the Eastern Ghats and the Western Ghats meet?")
print("Options:")
print("1.Vindhya Range")
print("2.Nilgiri hills")
print("3.Aravalli Range")

question_4 = int(input("Enter the answer(only the option not the word):"))
answer4 = 2

if question_4 == answer4:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q5.Which of the following major Peninsular rivers flows through a structural rift valley between the Vindhya and Satpura ranges?")
print("Options:")
print("1.Godavari")
print("2.Mahanadi")
print("3.Narmada")

question_5 = int(input("Enter the answer(only the option not the word):"))
answer5 = 3

if question_5 == answer5:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q6.Which Indian state boasts the longest coastline along the Arabian Sea/Bay of Bengal?")
print("Options:")
print("1.Gujarat")
print("2.Maharastra")
print("3.Andhrapradesh")

question_6 = int(input("Enter the answer(only the option not the word):"))
answer6= 1

if question_6 == answer6:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q7.Keibul Lamjao National Park, the only floating national park in the world famous for the endangered Sangai deer, is located in which Indian state?")
print("Options:")
print("1.Assam")
print("2.Manipur")
print("3.Tripura")

question_7 = int(input("Enter the answer(only the option not the word):"))
answer7= 2

if question_7 == answer7:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q8.Keibul Lamjao National Park, the only floating national park in the world famous for the endangered Sangai deer, is located in which Indian state?")
print("Options:")
print("1.Assam")
print("2.Manipur")
print("3.Tripura")

question_8 = int(input("Enter the answer(only the option not the word):"))
answer8= 2

if question_8 == answer8:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")


print("Q9.Which of the following is a major right-bank tributary of the Ganga River?")
print("Options:")
print("1.Gomti")
print("2.Kosi")
print("3.Son")

question_9 = int(input("Enter the answer(only the option not the word):"))
answer9= 3

if question_9 == answer9:
    print("Correct Answer!! Great Job!!")
    score += 1
else:
    print("Incorrect Answer!!")

print("Score:",score)