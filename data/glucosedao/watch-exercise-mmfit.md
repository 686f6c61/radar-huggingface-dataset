# GlucoseDao/watch-exercise-mmfit

## Resumen

`watch-exercise-mmfit` es un clasificador de actividad física sobre sensores inerciales de reloj inteligente, desarrollado por GlucoseDAO dentro de su suite `glucosuite-ml` y publicado en Hugging Face bajo licencia CC-BY-4.0. El modelo recibe una ventana de 5 segundos (250 muestras a 50 Hz) con seis canales —acelerómetro de tres ejes en m/s² y giroscopio de tres ejes en rad/s— y devuelve una distribución de probabilidad sobre 11 clases: diez ejercicios de gimnasio (`squats`, `pushups`, `situps`, `lunges`, `jumping_jacks`, `bicep_curls`, `tricep_extensions`, `dumbbell_rows`, `dumbbell_shoulder_press`, `lateral_shoulder_raises`) más la clase `rest`.

Se trata de un modelo muy pequeño (en torno a 75.000 pesos, ~300 KB en ONNX) pensado para inferencia en el propio dispositivo, concretamente en relojes Wear OS y teléfonos Android a través de la aplicación GlucoWatch. Su relevancia radica en que demuestra que la clasificación de ejercicios con datos de wearables puede resolverse con una red convolucional 1D de baja latencia y sin salida a la nube, lo que resulta atractivo para privacidad y consumo energético.

La evaluación publicada por el autor reporta un 94,8 % de acierto y un macro F1 de 0,87 sobre cinco sujetos no vistos durante el entrenamiento, usando el conjunto de datos MM-Fit. No obstante, el propio autor advierte de que la aplicación todavía no puede ejecutar el modelo porque carece de una entrada para ventanas de sensores de movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D (CNN) con normalización, pooling temporal y capa lineal final |
| Parametros totales | ~75.000 pesos (~300 KB en ONNX) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana fija de 250 muestras (5 s a 50 Hz) por inferencia |
| Tipos de cuantizacion | No disponible (el artefacto publicado es ONNX en float32) |
| Idiomas soportados | No aplica (entrada numérica de sensores, sin texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`exercise.onnx`) |
| Entrada | `window`: float32, forma `[N, 250, 6]` (ax, ay, az, gx, gy, gz) |
| Salida | `probs`: float32, forma `[N, 11]` (probabilidades por clase) |
| Clases | 11 (`rest` + 10 ejercicios), orden en `classes.json` |
| Frecuencia de muestreo | 50 Hz (remuestrear si el reloj muestrea más rápido) |
| Lado del cuerpo | Entrenado con reloj en muñeca izquierda |
| Libreria | ONNX Runtime |

## Arquitectura y entrenamiento

El modelo es una CNN 1D compacta. Los seis canales de entrada se escalan con la media y la desviación del conjunto de entrenamiento (almacenadas dentro del grafo ONNX). A continuación se aplican cuatro bloques de convolución con kernel 5 y 32, 64, 64 y 128 filtros respectivamente, cada uno con batch normalization, activación ReLU y reducción temporal a la mitad. Tras los bloques se promedia sobre el eje temporal, se aplica dropout de 0,3 y una capa lineal final de 11 clases con softmax. El total ronda los 75.000 pesos.

El entrenamiento se realizó desde cero en `glucosuite-ml` con el conjunto de datos MM-Fit (Strömbäck, Huang y Radu, 2020), que contiene entrenamientos en casa de 10 personas con un Mobvoi TicWatch Pro en cada muñeca. Se usaron 37.267 ventanas de 5 segundos (desplazamiento de 1 s) procedentes de los entrenamientos de 5 sujetos, optimizando con AdamW (learning rate 0,002, weight decay 0,001), 30 épocas y batch de 128. Las clases se ponderaron según su rareza, dado que `rest` domina la distribución temporal. Además, se aplicó aumento de datos escalando aleatoriamente cada ventana entre 0,9 y 1,1 para tolerar diferencias de calibración entre relojes. Los sensores se alinearon en una rejilla temporal de 50 Hz mediante sus propias marcas de tiempo, aunque el reloj grababa a 100 Hz.

## Capacidades

- Clasificación de actividad física en 11 clases a partir de acelerómetro y giroscopio de reloj inteligente.
- Reconocimiento de diez ejercicios de gimnasio concretos: sentadillas, flexiones, abdominales, zancadas, jumping jacks, curl de bíceps, extensión de tríceps, remo con mancuerna, press de hombro con mancuerna y elevaciones laterales.
- Detección de la clase `rest` (descanso entre series).
- Inferencia en el dispositivo (on-device) con un modelo de ~300 KB, apto para Wear OS y Android.
- Entrada por lotes (`N` ventanas simultáneas) y salida de probabilidades por clase, lo que permite umbrales de confianza y agregación temporal.
- No realiza conteo de repeticiones.
- No soporta tool calling, agentes, razonamiento multietapa ni capacidades multilingües (no procesa texto).
- No dispone de modo de visión, audio ni etiquetas think.

## Casos de uso

- Registro automático de entrenamiento en el reloj: el modelo clasifica cada ventana de 5 s y la app puede agregar las predicciones para construir un diario de sesión sin intervención del usuario, aprovechando su tamaño reducido para ejecutarse en Wear OS.
- Detección de descanso entre series: al identificar la clase `rest`, la aplicación puede pausar cronómetros o iniciar temporizadores de recuperación, algo útil en rutinas de fuerza.
- Corrección de rutinas guiadas: si el usuario sigue un plan (por ejemplo, press de hombro) y el modelo predice de forma sostenida otra clase, la app puede emitir un aviso de posible error de ejecución.
- Análisis retrospectivo de sesiones: exportando las ventanas y sus probabilidades, un investigador puede estudiar la distribución de ejercicios, la duración efectiva de cada serie y los tiempos de descanso reales.
- Investigación en salud y comportamiento: el modelo sirve como componente base para estudios de actividad física con datos de wearables, con la ventaja de que la inferencia puede hacerse localmente y evitar el envío de datos fisiológicos a servidores.
- Prototipado de aplicaciones de fitness: desarrolladores que necesiten un clasificador de ejercicios listo para usar en Android/Wear OS pueden integrar el ONNX con ONNX Runtime y ahorrar el coste de recolectar y etiquetar datos propios.
- Control adaptativo de la interfaz del reloj: al detectar ejercicio activo o descanso, la app puede cambiar el modo de pantalla, notificaciones o frecuencia de muestreo para ahorrar batería.
- Validación de calidad de datos en pipelines de sensores: el modelo puede usarse como filtro para descartar ventanas con actividad no reconocida antes de alimentar otros modelos (por ejemplo, estimadores de gasto energético).

## Benchmarks y rendimiento

Evaluación sobre el conjunto cross-subject de MM-Fit (5 sujetos no vistos: workouts 00, 05, 12, 13 y 20), ventanas de 5 s cada 2,5 s.

| Modelo | Acierto | Macro F1 |
|---|---|---|
| `watch-exercise-mmfit` | 94,8 % | 0,87 |
| Línea base "siempre rest" | 78,7 % | 0,08 |

Desglose por sujeto no visto:

| Workout | Acierto | Macro F1 |
|---|---|---|
| 00 | 96,2 % | 0,93 |
| 05 | 96,1 % | 0,93 |
| 12 | 98,8 % | 0,97 |
| 13 | 95,3 % | 0,89 |
| 20 | 89,8 % | 0,65 |

Clases más fáciles según el autor: flexiones, jumping jacks y press de hombro. Clases más difíciles: sentadillas (confundidas ocasionalmente con elevaciones laterales) y extensión de tríceps (confundida ocasionalmente con abdominales).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 10 MB en float32 (~300 KB de pesos más buffers intermedios); cabe en cualquier dispositivo con ONNX Runtime.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de reloj inteligente y teléfono Android. Funciona igualmente en GPU de escritorio para pruebas.
- Cabe en GPU de consumo (RTX 4090, RTX 3060, etc.) con un uso de memoria despreciable; también en Raspberry Pi y microcontroladores con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (Python, Android, iOS, C++), integración en Wear OS mediante la app GlucoWatch, y conversión a otros formatos si se requiere (no documentada en la información disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera una latencia de milisegundos en CPU móvil, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de clasificación de ejercicios en la información disponible. Como referencia interna del mismo autor, el propio modelo se compara únicamente con una línea base trivial ("siempre rest") en la tabla de benchmarks. Alternativas como clasificadores sobre MM-Fit de la literatura (por ejemplo, redes LSTM o Transformer sobre sensores) no aparecen evaluadas en la model card.

| Modelo | Parametros | Contexto/ventana | Acierto (cross-subject) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `watch-exercise-mmfit` | ~75.000 | 5 s (250 muestras, 50 Hz) | 94,8 % | CC-BY-4.0 | Hugging Face (ONNX) |
| Línea base "siempre rest" | 0 | 5 s | 78,7 % | — | — |
| Otros modelos sobre MM-Fit | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo no está todavía ejecutable en la app GlucoWatch: falta la entrada de ventanas de sensores de movimiento en la aplicación.
- Entrenado únicamente con reloj en la muñeca izquierda; el rendimiento con reloj en la muñeca derecha no está caracterizado.
- Entrenado con un único dispositivo (Mobvoi TicWatch Pro); otros relojes con distinta calibración o colocación pueden degradar la precisión, aunque se aplicó aumento de datos de escala 0,9–1,1.
- No cuenta repeticiones; solo etiqueta la actividad dominante en la ventana.
- El conjunto de evaluación es pequeño (5 sujetos no vistos) y muestra variabilidad notable: el workout 20 baja a 89,8 % de acierto y 0,65 de macro F1.
- Confusiones documentadas entre sentadillas y elevaciones laterales, y entre extensión de tríceps y abdominales.
- Requiere remuestreo a 50 Hz si el reloj muestrea a mayor frecuencia; un remuestreo incorrecto altera las predicciones.
- Es código de investigación, no un dispositivo médico; no debe usarse para diagnóstico ni para decisiones clínicas.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero exige citar al autor y la licencia.
- No se han publicado datos de sesgo por edad, sexo, complexión o condición física de los sujetos, más allá de los 10 participantes de MM-Fit.
- Riesgo de alucinación no aplica en el sentido habitual (no genera texto), pero sí existe riesgo de clasificación errónea con confianza alta en ejercicios poco representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/watch-exercise-mmfit
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
- Repositorio de entrenamiento: https://github.com/GlucoseDAO/glucosuite-ml
- Aplicación GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guía de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Conjunto de datos MM-Fit: https://mmfit.github.io/
