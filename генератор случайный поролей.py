import random

digits = '0123456789'
lowercase_letters = 'abcdefghijklmnopqrstuvwxyz'
uppercase_letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
punctuation = "!#$%&*+-=?@^_"
chars = ''

print('Чтоб создать пороль, давайте настроим парамерты настройки пороля.')
# спрашивает про цифры
print('Добавим ли в пороль цифры?')
n_o = input('Напишите да или нет: ')
while n_o != 'да' and n_o != 'нет':
        n_o = input('Напишите "да" или "нет": ')
if n_o == 'да':
    chars += digits

# cпрашиваем про заглывные буквы
print('Добавим ли в пороль прописные буквы? Пример: ABC')
bb_o = input('Напишите да или нет : ')
while bb_o != 'да' and bb_o != 'нет':
        bb_o = input('Напишите "да" или "нет": ')
if bb_o == 'да':
    chars += uppercase_letters
# cпрашиваем про cтрочные буквы 
print('Добавим ли в пороль строчные буквы? Пример: abc')
mb_o = input('Напишите да или нет : ')
while mb_o != 'да' and mb_o != 'нет':
        mb_o = input('Напишите "да" или "нет": ')
if mb_o == 'да':
    chars += lowercase_letters
# cпрашиваем про cимволы
print('Добавим ли в пороль символы? Пример: $%&')
s_o = input('Напишите да или нет : ')
while s_o != 'да' and s_o != 'нет':
        s_o = input('Напишите "да" или "нет": ')
if s_o == 'да':
    chars += punctuation

schet = 0
def def_for_fool(num):
    global schet
    for i in range(1,101):

        if num == str(i):
            schet += 1
    return schet

while schet != 1:
    len_pass = input('Введите длинну вашего пороля от (1 до 100): ')
    def_for_fool(len_pass)
schet = 0
len_pass = int(len_pass)

while schet != 1:
    all_pass = input('Введите сколько хотите создать поролей (от 1 до 100): ')
    def_for_fool(all_pass)
all_pass = int(all_pass)

print('Вот пороли по заданным  критериям : ')
povtor = len_pass * all_pass
new_pass = ''
for i in range(1, povtor + 1):
    new_pass += (random.choice(chars))
    if len(new_pass) == len_pass:
        print(new_pass)
        new_pass = ''
        continue

