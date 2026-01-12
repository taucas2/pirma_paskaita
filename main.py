import random
from datetime import date
from itertools import count

print('--------------------------------------uzduotis  1-----------------------------------')

first_name = 'Dovydas'
last_name = 'Taucas'
bdate = date(2002, 3, 14)
today_date = date(2026, 1, 5)
age = today_date.year - bdate.year


print('As esu' + ' ' + first_name + ' ' + last_name + '.' + ' ' + 'Man yra' + ' ' + str(age) + ' ' + 'metu')

print('-----------------------------------uzduotis  2---------------------------------------------')

random.randint(0,4)

num = random.randint(0,4)
num2 = random.randint(0,4)

if num == 0 or num2 == 0:
    print('0.00')
elif num2 > num:
    print(round(num / num2, 2))
elif num2 < num:
    print (round(num2 / num, 2))
else:
    print (round(num / num2, 2))

print('----------------------------uzduotis 3-----------------------------------------------')

num1 = random.randint(0,25)
num2 = random.randint(0,25)
num3 = random.randint(0,25)

print(num1, "num1")
print(num2, "num2")
print(num3, "num3")

if num1 > num2 and num1 < num3:
    print("per viduri num1")
elif num1 < num2 and num1 > num3:
    print("per viduri num1")
elif num2 > num1 and num2 < num3:
    print("per viduri num2")
elif num2 < num1 and num2 > num3:
    print("per viduri num2")
elif num3 > num2 and num3 < num1:
    print("per viduri num3")
elif num3 < num2 and num3 > num1:
    print("per viduri num3")

print("--------------------------------- uzduotis 4--------------------------------------------------")

a = random.randint(1,10)
b = random.randint(1,10)
c = random.randint(1,10)

if a == b > c or a == c > b or c == b > a:
    print('tikampis gausis')
# elif a == c:
#     print("trikampis gausis")
# elif c == b:
#     print("trikampis gausis")
else:
    print("nesigaus trikampis")

print("-----------------------------------------uzduotis 5-------------------------------")

a = random.randint(0,2)
b = random.randint(0,2)
c = random.randint(0,2)
d = random.randint(0,2)
nulis = 0
vienas = 1
du = 2
numbers = [a, b, c, d]
print("nuliai", numbers.count(0))
print("vienetai", numbers.count(1))
print("dvejetai", numbers.count(2))

# if a == 0 or b == 0 or c == 0or d == 0:
#     print("nuliai" + ' ' + str(count(nulis)))
# elif a == 1 or b == 1 or c == 1 or d == 1:
#     print("vienetai" + ' ' + str(count(vienas)))
# elif a == 2 or b == 2 or c == 2 or d == 2:
#     print("dvejetai" + ' ' + str(count(du)))


print("-------------------------------uzduotis 6----------------------------------------")

a = random.randint(-10,10)
b = random.randint(-10,10)
c = random.randint(-10,10)
numbers = (a, b, c)
minusinis = 0
pliusinis = 0
nulis = 0

for n in numbers:
    if n > 0:
        pliusinis += 1
    elif n == 0:
        nulis += 1
    else:
        minusinis += 1

print("numeriai", numbers)
print("pliusiniai", pliusinis)
print("nulis", nulis)
print("minusiniai", minusinis)



# print("--------------------------------------------------------------------------------")
# a = random.randint(-10, 10)
# b = random.randint(-10, 10)
# c = random.randint(-10, 10)
#
# numbers = [a, b, c]
#
# minusinis = 0
# pliusinis = 0
# nulis = 0
#
# if numbers < 0:
#         minusinis += 1
# elif numbers == 0:
#         nulis += 1
# else:
#         pliusinis += 1
#
# print("numeriai", numbers)
# print("pliusiniai", pliusinis)
# print("nulis", nulis)
# print("minusiniai", minusinis)


print("----------------------------------- uzduotis 7---------------------------------------")

zvakes = random.randint(5, 3000)
zvakeskaina1000 = zvakes * 0.97
zvakeskaina2000 = zvakes * 0.96
print("zvakiu kiekis ", zvakes)
if zvakes < 1000:
    print(zvakes)
elif zvakes > 1000 and zvakes < 2000:
    print(f"kaina", round(zvakeskaina1000, 2))
elif zvakes > 2000:
    print(f"kaina", round(zvakeskaina2000, 2))

print("--------------------------------uzduotis 8----------------------------------------------")

a = random.randint(0, 100)
b = random.randint(0, 100)
c = random.randint(0, 100)

print(a, b, c)

print(round((a + b + c) / 3))

if a <= 10 or a >= 90:
    print(round((b + c) / 2))
elif b <= 10 or b >= 90:
    print(round((a + c) / 2))
elif c <= 10 or c >= 90:
    print(round((a + b) / 2))
else:
    print(round((a + b + c) / 3))

print("------------------------------------- uzduotis 9-----------------------------------------")

s = random.randint(0, 60)
m = random.randint(0, 60)
h = random.randint(0, 23)
extime = random.randint(0, 300)
extime1 = (extime + s)
extime2 = extime1 / 60
print(extime2)
print(extime1)
# s = 60
# print(h, ':', m, ':', s)
# if s >= 60:
#     s = 00
#     m += 1
# elif m >= 60:
#     m = 00
#     h += 1
#
# print(h, ':', m, ':', s)


