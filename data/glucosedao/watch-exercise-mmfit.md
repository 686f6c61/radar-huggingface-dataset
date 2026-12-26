# GlucoseDao/watch-exercise-mmfit

## Resumen
watch-exercise-mmfit es un clasificador de reconocimiento de ejercicios de gimnasio para relojes Wear OS, desarrollado por GlucoseDAO dentro de su suite glucosuite-ml. A partir de una ventana de 5 segundos de sensores de movimiento (acelerometro y giroscopio a 50 Hz), el modelo identifica si el usuario esta realizando uno de diez ejercicios de gimnasio (sentadillas, flexiones, abdominales, zancadas, jumping jacks, curl de biceps, extension de triceps, remo con mancuernas, press de hombros y elevaciones laterales) o si se encuentra en reposo. Se trata de una red neuronal convolucional 1D muy ligera, de aproximadamente 75 000 pesos y unos 300 KB en formato ONNX, pensada para inferencia en el dispositivo (on-device) en un smartwatch.

El modelo se entrena desde cero con datos del dataset publico MM-Fit (Strömbäck, Huang y Radu, 2020) y alcanza un 94,8 % de acierto y un macro F1 de 0,87 sobre personas no vistas durante el entrenamiento. Es relevante para desarrolladores de aplicaciones de fitness y salud que quieran ligeras capacidades de reconocimiento de actividad en Wear OS sin depender de la nube, aunque el autor advierte de que todavia no es ejecutable en la app GlucoSuite por falta de una entrada de ventana de sensores en la aplicacion.

Cabe senalar que el modelo solo nombra el ejercicio, no cuenta repeticiones, y que se trata de codigo de investigacion, no de un dispositivo medico.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D (cuatro bloques de convolucion con kernel 5) |
| Parametros totales | ~75 000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 5 s (250 muestras a 50 Hz) |
| Tipos de cuantizacion | No disponible (el repo solo distribuye ONNX en float32) |
| Idiomas soportados | No disponible (el modelo procesa sensores, no texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (exercise.onnx) |

## Arquitectura y entrenamiento
El modelo es una red convolucional 1D que recibe un tensor `window` de forma `[N, 250, 6]`: 250 muestras correspondientes a 5 segundos a 50 Hz, con tres ejes de acelerometro (m/s², incluyendo gravedad, equivalente a Android `TYPE_ACCELEROMETER`) y tres ejes de giroscopio (rad/s, equivalente a `TYPE_GYROSCOPE`). Los seis canales se escalan internamente con la media y desviacion del conjunto de entrenamiento, guardadas en el grafo. A continuacion aplica cuatro bloques de convolucion (kernel 5; 32, 64, 64 y 128 filtros), normalizacion por lotes, ReLU y reduccion a la mitad de la resolucion temporal, seguidos de un promedio global en el tiempo, dropout de 0,3 y una capa lineal a 11 clases con softmax. La salida `probs` tiene forma `[N, 11]`, con el orden de clases definido en `classes.json`.

El entrenamiento usa 37 267 ventanas de 5 segundos muestreadas cada 1 segundo de los workouts de entrenamiento de MM-Fit (16 workouts de 5 personas, con un Mobvoi TicWatch Pro en cada muneca). Se optimiza con AdamW (learning rate 0,002, weight decay 0,001), 30 epocas, batch 128 y ponderacion de clases por rareza (la clase `rest` domina el tiempo). Ademas, cada ventana se escala aleatoriamente entre 0,9 y 1,1 para tolerar relojes con calibraciones distintas. Los sensores se alinean a una rejilla temporal de 50 Hz mediante sus propias marcas de tiempo, aunque el reloj grababa a 100 Hz. El modelo se entrena para la muneca izquierda.

## Capacidades
- Clasificacion de actividad: distingue entre diez ejercicios de gimnasio y reposo a partir de una ventana de 5 s de acelerometro y giroscopio.
- Inferencia on-device: pesos ONNX de ~300 KB aptos para ejecucion en relojes Wear OS.
- Deteccion de reposo: clase `rest` como undecima categoria.
- Entrada multicanal de sensores: procesa seis canales (tres de acelerometro y tres de giroscopio) escalados internamente.
- Tolerancia a variacion de calibracion: el aumento de escala aleatorio durante el entrenamiento reduce el efecto de relojes con otra calibracion.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso
- Seguimiento de entrenamientos en Wear OS: el modelo se ejecutaria en el smartwatch para etiquetar automaticamente bloque de ejercicio en curso a partir de ventanas de 5 s, evitando el registro manual en la app de fitness.
- Diarios de actividad con reconocimiento de ejercicios: integrar la salida de 11 clases en el historial del usuario para construir resumenes de sesion (por ejemplo, duracion total de sentadillas frente a reposo) sin subir datos a la nube.
- Deteccion de tiempo efectivo frente a reposo: al distinguir los ejercicios de la clase `rest`, la app puede calcular periodos de trabajo y descanso por sesion para orientar rutinas de intervalos.
- Investigacion en reconocimiento de actividad humana: el modelo es un baseline reproducible (codigo en glucosuite-ml, datos MM-Fit publicos) para experimentos de HAR con sensores portatiles.
- Clasificacion de ejercicios en aplicaciones de rehabilitacion o ejercicio en casa: como orientatividad de investigacion (no dispositivo medico), puede etiquetar series en rutinas de fuerza con pesos ligeros en el reloj.
- Integracion en pipelines ONNX Runtime: el ejemplo de Python con `onnxruntime` y `huggingface_hub` permite prototipar la clasificacion en escritorio o servidor antes de portar el modulo al reloj.
- Filtro de eventos de movimiento: como clasificador ligero, puede actuar como puerta (gating) que descarte ventanas de reposo antes de ejecutar modelos mas costosos en el dispositivo.

## Benchmarks y rendimiento
Evaluacion sobre 5 personas no vistas (workouts 00, 05, 12, 13 y 20, el conjunto cross-subject del paper de MM-Fit), con ventanas de 5 s cada 2,5 s:

| | Acierto | Macro F1 (1,0 perfecto) |
|---|---|---|
| Este modelo | 94,8 % | 0,87 |
| Responder siempre "rest" | 78,7 % | 0,08 |

Desglose por persona no vista:

| Workout | Acierto | Macro F1 |
|---|---|---|
| 00 | 96,2 % | 0,93 |
| 05 | 96,1 % | 0,93 |
| 12 | 98,8 % | 0,97 |
| 13 | 95,3 % | 0,89 |
| 20 | 89,8 % | 0,65 |

Ejercicios mas faciles: flexiones, jumping jacks y press de hombros. Mas dificiles: sentadillas (confundidas ocasionalmente con elevaciones laterales) y extension de triceps (confundida a veces con abdominales). La metrica se asigna por etiqueta del set en el que cae el centro de cada ventana, o `rest` entre sets.

## Requisitos de hardware
- VRAM: inapreciable; el modelo pesa ~300 KB en ONNX y ~75 000 pesos, por lo que el consumo de memoria es minimo y no requiere GPU.
- GPU recomendadas: ninguna; diseñado para CPU o NPU del reloj Wear OS.
- Cabe en GPU de consumo y en cualquier smartwatch moderno con Wear OS, dado su tamano.
- Opciones de despliegue: ONNX Runtime (ejemplo Python en la model card); no se mencionan vLLM, llama.cpp u Ollama (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares
No se han proporcionado comparativas con otros modelos de reconocimiento de ejercicios en la informacion disponible. Como referencia interna del propio autor, el baseline trivial de responder siempre `rest` obtiene 78,7 % de acierto y macro F1 0,08, frente a 94,8 % y 0,87 del modelo.

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| watch-exercise-mmfit | ~75 000 | Ventana 5 s (250x6) | 94,8 % acierto, 0,87 macro F1 | CC BY 4.0 | ONNX en Hugging Face |
| Baseline "siempre rest" | 0 | - | 78,7 % acierto, 0,08 macro F1 | - | - |
| Otros modelos HAR comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- El modelo aun no es ejecutable en la app GlucoSuite: falta la entrada de ventana de sensores de movimiento en la aplicacion; el autor indicara en la model card cuando pase esa comprobacion.
- No cuenta repeticiones; solo nombra el ejercicio o el reposo.
- Entrenado exclusivamente con la muneca izquierda y con un unico reloj (Mobvoi TicWatch Pro); el rendimiento en otros dispositivos o en la muneca derecha no se ha verificado.
- Evaluado solo en el conjunto cross-subject de MM-Fit (5 personas); no se ha probado con otras grabaciones, como advierte el propio autor.
- Confusiones documentadas: sentadillas tomadas a veces por elevaciones laterales y extension de triceps por abdominales.
- La clase `rest` domina el tiempo de grabacion (el baseline trivial ya obtiene 78,7 % de acierto), por lo que conviene mirar el macro F1 y no solo el acierto.
- Requiere remuestrear a 50 Hz segun las marcas de tiempo si el reloj muestrea a mayor frecuencia.
- Codigo de investigacion, no dispositivo medico; el uso en contextos de salud deberia tratarse con cautela.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero no la marca del autor como endorsement.

## Enlaces
- Hugging Face: https://huggingface.co/GlucoseDao/watch-exercise-mmfit
- Coleccion GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Repositorio glucosuite-ml: https://github.com/GlucoseDAO/glucosuite-ml
- Repositorio GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Ultima release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guia de instalacion de la app de telefono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Dataset MM-Fit: https://mmfit.github.io/
