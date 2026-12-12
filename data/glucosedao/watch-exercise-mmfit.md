# GlucoseDao/watch-exercise-mmfit

## Resumen

watch-exercise-mmfit es un modelo ONNX de 300 KB desarrollado por GlucoseDAO (a traves de su repositorio glucosuite-ml) que clasifica el ejercicio de gimnasio que realiza una persona a partir de 5 segundos de datos de los sensores de movimiento de un reloj Wear OS. El modelo distingue entre once clases: diez ejercicios concretos (sentadillas, flexiones, abdominales, zancadas, jumping jacks, curl de biceps, extension de triceps, remo con mancuerna, press de hombros con mancuerna y elevaciones laterales) y el estado de reposo. Es un modelo de investigacion, no un dispositivo medico.

Tecnicamente se trata de una red convolucional 1D de aproximadamente 75.000 pesos que procesa ventanas de 250 muestras a 50 Hz con seis canales (acelerometro de tres ejes en m/s² y giroscopio de tres ejes en rad/s). El modelo se entreno sobre el dataset publico MM-Fit y se evalua en sujetos no vistos, alcanzando un 94,8 % de acierto y un macro F1 de 0,87 en el conjunto de validacion cruzada entre sujetos.

Su relevancia radica en que demuestra que la clasificacion de ejercicio en el dispositivo es viable con modelos de tamano minimo (300 KB), lo que permite inferencia local en relojes sin conexion ni envio de datos biometricos a la nube. No obstante, el propio autor advierte de que la app GlucoSuite aun no puede ejecutar el modelo porque carece de la entrada de ventana fija de sensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (4 bloques convolucionales, kernel 5, 32/64/64/128 filtros, batch norm, ReLU, average pooling temporal, dropout 0.3, capa lineal a 11 clases) |
| Parametros totales | Aproximadamente 75.000 pesos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 250 muestras (5 s a 50 Hz) |
| Tipos de cuantizacion | No disponible (el modelo se distribuye en ONNX float32) |
| Idiomas soportados | No disponible (modelo de sensores, no linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (exercise.onnx), con classes.json y reference.csv/json |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional 1D que escala los seis canales de entrada con la media y desviacion del conjunto de entrenamiento (almacenadas en el grafo), aplica cuatro bloques de convolucion (kernel 5; 32, 64, 64 y 128 filtros) con normalizacion por lotes, ReLU y reduccion a la mitad, seguidos de un promedio temporal, dropout 0.3 y una capa lineal a 11 clases con softmax. El modelo tiene aproximadamente 75.000 pesos y se exporta a ONNX para inferencia en el dispositivo.

El entrenamiento uso 37.267 ventanas de 5 segundos (muestreadas cada 1 s) de los entrenamientos de MM-Fit, con AdamW (learning rate 0,002, weight decay 0,001), 30 epocas, batch de 128 y pesos de clase ajustados por rareza (el reposo domina la mayor parte del tiempo). Se aplico aumento de escala aleatorio entre 0,9 y 1,1 a cada ventana para tolerar relojes con otra calibracion. Los sensores se alinearon en una rejilla temporal de 50 Hz mediante sus propias marcas de tiempo (el reloj grababa a 100 Hz). Solo se uso el reloj de la muneca izquierda del dataset MM-Fit.

## Capacidades

- Clasificacion de ejercicio de gimnasio en 11 clases: rest, squats, pushups, situps, lunges, jumping_jacks, bicep_curls, tricep_extensions, dumbbell_rows, dumbbell_shoulder_press y lateral_shoulder_raises.
- Procesamiento de ventanas fijas de 5 segundos de acelerometro (m/s², gravedad incluida) y giroscopio (rad/s) a 50 Hz.
- Salida de probabilidades por clase (softmax) para las 11 categorias.
- Inferencia local en el dispositivo mediante ONNX Runtime.
- Escalado interno de las senales (no requiere normalizacion manual por parte del usuario).
- Tolerancia parcial a calibraciones distintas del reloj gracias al aumento de escala en entrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No cuenta repeticiones (limitacion explicita del autor).

## Casos de uso

- Seguimiento automatico de rutinas de gimnasio en el reloj: el modelo clasifica cada ventana de 5 s y permite registrar que ejercicio se esta realizando sin intervencion manual, gracias a su tamano minimo y a la inferencia local en Wear OS.
- Apps de fitness que adaptan el plan en tiempo real: al detectar el ejercicio en curso, la aplicacion puede ajustar descansos, sugerir el siguiente ejercicio o corregir la rutina sin enviar datos a la nube.
- Deteccion de reposo entre series: la clase rest permite medir descansos de forma automatica y calcular volumen de entrenamiento por sesion.
- Investigacion en reconocimiento de actividad con wearables: el modelo sirve como linea base reproducible sobre MM-Fit para comparar nuevas arquitecturas o estrategias de aumento de datos.
- Prototipado rapido de funciones de clasificacion de movimiento en relojes: al ser ONNX de 300 KB, se puede integrar en pipelines de Wear OS o en apps moviles para validar la viabilidad antes de invertir en modelos mayores.
- Educacion y demos de IA en el dispositivo: util para mostrar como un modelo convolucional 1D minimo puede ejecutarse en hardware con recursos muy limitados.
- Filtrado previo en sistemas de monitorizacion de salud: combinado con otras senales (por ejemplo, glucosa en el ecosistema GlucoSuite), puede aportar contexto de actividad fisica sin coste de privacidad.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion cruzada entre sujetos de MM-Fit (5 personas no vistas: workouts 00, 05, 12, 13 y 20), ventanas de 5 s cada 2,5 s:

| Modelo | Acierto | Macro F1 |
|---|---|---|
| watch-exercise-mmfit | 94,8 % | 0,87 |
| Baseline "siempre rest" | 78,7 % | 0,08 |

Rendimiento por persona no vista:

| Workout | Acierto | Macro F1 |
|---|---|---|
| 00 | 96,2 % | 0,93 |
| 05 | 96,1 % | 0,93 |
| 12 | 98,8 % | 0,97 |
| 13 | 95,3 % | 0,89 |
| 20 | 89,8 % | 0,65 |

Ejercicios mas faciles: flexiones, jumping jacks y press de hombros. Mas dificiles: sentadillas (a veces confundidas con elevaciones laterales) y extension de triceps (a veces confundida con abdominales). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente despreciable (modelo de 300 KB en float32; menos de 1 MB en memoria).
- GPU recomendadas: no requiere GPU; disenado para CPU de relojes Wear OS y moviles.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en microcontroladores con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, Android, iOS), integracion en apps Wear OS mediante el runtime de ONNX, o conversion a otros formatos ligeros si se requiere.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU movil, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watch-exercise-mmfit | ~75.000 | Ventana fija de 250x6 (5 s a 50 Hz) | 94,8 % acierto, macro F1 0,87 en MM-Fit | CC BY 4.0 | Hugging Face (ONNX) |
| Alternativas de reconocimiento de ejercicio en wearables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables directos en la documentacion proporcionada. La comparacion con otros clasificadores de actividad de wearables requeriria datos externos no incluidos en la ficha.

## Limitaciones y advertencias

- No cuenta repeticiones: un contador simple sobre los mismos datos se desviaba 1,1 repeticiones por serie, mientras que suponer 10 fijas se desviaba solo 0,15, por lo que el conteo no se incluye.
- Los ejercicios fuera de las diez clases se fuerzan a una de ellas o a rest, generando falsos positivos.
- La validacion se hizo con cinco personas no vistas en un entorno domestico y con un unico modelo de reloj (Mobvoi TicWatch Pro); en gimnasio, con otros relojes u otras tecnicas de ejecucion el rendimiento puede ser inferior.
- La app GlucoSuite aun no puede ejecutar el modelo: no dispone de la entrada de ventana fija de sensores; el autor indica que la comprobacion en la app esta pendiente.
- Es codigo de investigacion, no un dispositivo medico; no debe usarse para diagnostico ni decisiones clinicas.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero el dataset MM-Fit no declara licencia explicita (el autor la interpreta como abierta), lo que introduce incertidumbre legal sobre los datos de entrenamiento.
- Riesgo de confusion entre clases similares (sentadillas vs. elevaciones laterales, extension de triceps vs. abdominales), especialmente en el sujeto con peor rendimiento (workout 20, macro F1 0,65).
- No soporta otros idiomas ni tareas de lenguaje; su ambito es exclusivamente la clasificacion de movimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/watch-exercise-mmfit
- Dataset MM-Fit: https://mmfit.github.io/
- Paper MM-Fit: https://doi.org/10.1145/3432701
- Codigo MM-Fit: https://github.com/KDMStromback/mm-fit
- Codigo glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
