from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/pythagorean', methods=['GET', 'POST'])
def pythagorean():
    result = None
    if request.method == 'POST':
        try:
            a = float(request.form['a'])
            b = float(request.form['b'])
            result = round(math.sqrt(a**2 + b**2), 2)
        except:
            result = "Error: Please enter valid numbers."
    return render_template('pythagorean.html', result=result)

@app.route('/quadratic', methods=['GET', 'POST'])
def quadratic():
    result = None
    if request.method == 'POST':
        try:
            a = float(request.form['a'])
            b = float(request.form['b'])
            c = float(request.form['c'])
            d = b**2 - 4*a*c
            if d < 0:
                result = "No real roots (Complex result)"
            else:
                sol1 = round((-b + math.sqrt(d)) / (2 * a), 2)
                sol2 = round((-b - math.sqrt(d)) / (2 * a), 2)
                result = f"x1 = {sol1}, x2 = {sol2}"
        except:
            result = "Error: Invalid input or a=0."
    return render_template('quadratic.html', result=result)

@app.route('/metric', methods=['GET', 'POST'])
def metric():
    result = None
    if request.method == 'POST':
        try:
            value = float(request.form['value'])
            unit = request.form['unit']
            # Converting everything to meters first, then to targets
            if unit == "km_to_m":
                result = f"{value * 1000} Meters"
            elif unit == "m_to_cm":
                result = f"{value * 100} Centimeters"
            elif unit == "cm_to_mm":
                result = f"{value * 10} Millimeters"
        except:
            result = "Error: Please enter a number."
    return render_template('metric.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)