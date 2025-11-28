import pandas as pd
import matplotlib.pyplot as plt

# Загрузка данных
try:
        import seaborn as sns
        df = sns.load_dataset('titanic')
        print("Данные загружены из seaborn")
except:
        # Альтернативный способ загрузки данных
        import pandas as pd
        url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
        df = pd.read_csv(url)
        print("Данные загружены из интернета")

print("=== ПРОСТОЙ АНАЛИЗ ТИТАНИКА ===")

# 1. Основная информация
print(f"Всего пассажиров: {len(df)}")
print(f"Выжило: {df['survived'].sum()} ({df['survived'].mean():.1%})")

# 2. Простые графики
plt.figure(figsize=(15, 10))

# График 1: Общая выживаемость
plt.subplot(2, 3, 1)
df['survived'].value_counts().plot.pie(autopct='%1.1f%%', labels=['Погиб', 'Выжил'])
plt.title('Общая выживаемость')

# График 2: Выживаемость по классу
plt.subplot(2, 3, 2)
df.groupby('pclass')['survived'].mean().plot.bar()
plt.title('Выживаемость по классу')
plt.ylabel('Доля выживших')

# График 3: Выживаемость по полу
plt.subplot(2, 3, 3)
df.groupby('sex')['survived'].mean().plot.bar()
plt.title('Выживаемость по полу')
plt.ylabel('Доля выживших')

# График 4: Распределение возраста
plt.subplot(2, 3, 4)
plt.hist(df['age'].dropna(), bins=20)
plt.title('Распределение возраста')
plt.xlabel('Возраст')

# График 5: Стоимость билета по классу
plt.subplot(2, 3, 5)
df.boxplot(column='fare', by='pclass')
plt.title('Стоимость билета по классу')

plt.tight_layout()
plt.show()

# 3. Простые выводы
print("\n=== ОСНОВНЫЕ ВЫВОДЫ ===")
print(f"Выживаемость по классам:")
for pclass in [1, 2, 3]:
    rate = df[df['pclass'] == pclass]['survived'].mean()
    print(f"  Класс {pclass}: {rate:.1%}")

print(f"\nВыживаемость по полу:")
for sex in ['male', 'female']:
    rate = df[df['sex'] == sex]['survived'].mean()
    print(f"  {sex}: {rate:.1%}")

print("\n✓ 1 класс выживал лучше 3 класса")
print("✓ Женщины выживали чаще мужчин")
print("✓ Дорогие билеты = выше шансы")

print("\nАнализ завершен!")