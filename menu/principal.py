from clases.alumnos import Alumno   
from clases.profesores import Profesor

def menu_principal():
    
    while True:
        print("**** Menu ****")
        print("1. Herencia simple")
        print("2. Herencia multiple")
        print("3. Salir")
        op = int(input("Ingresa la opción deseada: "))
        match(op):
            case 1:
                alumno = Alumno()
                alumno.leerDatosPersona()
                alumno.leerDatosAlumno()
                alumno.mostrarDatosPersona()
                alumno.mostrarDatosAlumno()
                
                prof = Profesor()
                prof.leerDatosProfesor()
                prof.mostrarDatosProfesor()
                
            case 2:
                pass
            
            case 3:
                print("Hasta luego")
                break
            case _:
                print("Dato invalido")
                