# GlucoseDao/watch-activity-wisdm

## Resumen

Watch activity and eating es un modelo ONNX de 130 KB desarrollado por GlucoseDAO dentro del proyecto glucosuite-ml, pensado para clasificar la actividad del usuario a partir de las señales de movimiento de un smartwatch Wear OS. Toma como entrada una ventana de 10 segundos (200 muestras a 20 Hz) con seis canales brutos (acelerómetro ax, ay, az en m/s² y giroscopio gx, gy, gz en rad/s) y devuelve seis probabilidades correspondientes a las clases `eating`, `drinking`, `sitting`, `standing`, `walking` y `other`.

El modelo se entrenó desde cero sobre el dataset WISDM-2019 (51 personas, 17.032 ventanas) y forma parte de la colección GlucoSuite, orientada a inferencia en dispositivo en Android y Wear OS a través de onnxruntime-android. Su relevancia es doble: por un lado, es un ejemplo de clasificador de actividad humana (HAR) ultraligero desplegable en relojes; por otro, el propio autor advierte de que la generalización a vida real es muy limitada y de que aún no es ejecutable dentro de la app GlucoWatch.

La ficha describe el modelo tal como lo publica el autor, incluyendo sus métricas de validación cruzada por persona y las advertencias explícitas sobre su rendimiento fuera del dominio de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo pequeño en formato ONNX; backbone descrito como "tiny model") |
| Parámetros totales | No disponible (tamaño del artefacto: 130 KB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada fija de 200 muestras × 6 canales = 10 s a 20 Hz) |
| Tipos de cuantización | No disponible (artefacto único `activity.onnx`, float32 en entrada/salida) |
| Idiomas soportados | No aplica (modelo de sensores, sin texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (`activity.onnx`) acompañado de `classes.json` y `anymodel.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de series temporales muy pequeño que consume ventanas de 200 × 6 (acelerómetro y giroscopio a 20 Hz) y produce 6 probabilidades. El autor no detalla la arquitectura interna (capas, tipo de convolución o red recurrente), solo la describe como "a tiny model that reads your watch's motion sensors" y especifica que el escalado de las señales se realiza dentro del propio modelo, por lo que la entrada debe ser el valor bruto del sensor.

El entrenamiento se realizó desde cero en el repositorio glucosuite-ml sobre WISDM-2019 (51 sujetos, 17.032 ventanas). La evaluación se hizo con validación cruzada agrupada por persona en 5 particiones: cada partición se puntúa con un modelo entrenado sobre las otras cuatro, de modo que las métricas reflejan generalización a personas no vistas. No se indica en la información disponible si hubo aumento de datos, balanceo de clases, ni detalles sobre función de pérdida u optimizador.

## Capacidades

- Clasificación de actividad humana en seis clases: `eating`, `drinking`, `sitting`, `standing`, `walking`, `other`.
- Inferencia en dispositivo (Android y Wear OS) mediante `onnxruntime-android`; el autor proporciona ejemplos en Python y Kotlin.
- Entrada de ventana fija de 10 segundos a 20 Hz con seis canales brutos (acelerómetro con gravedad incluida y giroscopio).
- Salida de probabilidades por clase (softmax) en el orden definido en `classes.json`.
- Integración prevista con el cargador AnyModel de la app GlucoWatch mediante `anymodel.json`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un clasificador de sensores, no un modelo de lenguaje.

## Casos de uso

- Prototipado de detección de comidas en Wear OS: el modelo puede alimentar un recordatorio del tipo "¿registrar comida?" tras varios minutos clasificados como `eating`, siempre que se trate como una pista aproximada y no como un registro fiable de ingestas.
- Validación de pipelines de sensores en Android: sirve para probar la captura de `TYPE_ACCELEROMETER` y `TYPE_GYROSCOPE`, el remuestreo a 20 Hz y la construcción de ventanas de 200 muestras antes de invertir en modelos mayores.
- Referencia educativa de HAR con ONNX: útil para aprender a empaquetar un clasificador de series temporales en ONNX, cargarlo con `onnxruntime-android` y ejecutarlo en un reloj.
- Base para fine-tuning con datos propios: al ser un modelo de 130 KB y licencia CC-BY-4.0, se puede reentrenar o adaptar con grabaciones propias de un usuario o de un dispositivo concreto.
- Filtro de bajo coste en pipelines de salud: como primera etapa que descarta ventanas claramente sedentarias (`sitting`, `standing`) antes de invocar modelos más caros.
- Investigación sobre brechas de dominio: el par WISDM-2019 frente a ExtraSensory lo convierte en un caso de estudio útil para medir cuánto se degrada un HAR al pasar de bloques guionizados a vida real.

## Benchmarks y rendimiento

Evaluación en WISDM-2019 con validación cruzada agrupada por persona (5 particiones, 51 personas, 17.032 ventanas). Se reporta AUROC con intervalo del 95 % sobre personas:

| Clase | AUROC [IC 95 %] |
|---|---|
| eating | 0.948 [0.926, 0.965] |
| drinking | 0.956 [0.937, 0.971] |
| sitting | 0.912 [0.862, 0.953] |
| standing | 0.945 [0.909, 0.974] |
| walking | 0.962 [0.935, 0.982] |
| other | 0.948 [0.915, 0.973] |

Exactitud balanceada (clase más probable correcta, promediada sobre las seis clases): 75 %. El error más frecuente es confundir `eating` con `drinking`, `sitting` o `standing`.

Evaluación fuera de dominio en ExtraSensory (55 personas, reloj Pebble, etiquetas propias sobre 137.296 minutos de vida cotidiana, versión solo-acelerómetro del modelo):

| Clase | AUROC [IC 95 %] |
|---|---|
| eating | 0.52 [0.49, 0.55] |
| sitting | 0.56 (sin intervalo reportado) |
| standing | 0.51 (sin intervalo reportado) |
| walking | 0.71 (sin intervalo reportado) |

El propio autor concluye que en vida real el modelo "no funciona todavía": la detección de `eating` está al nivel del azar. Parte de la caída puede deberse a que ambos relojes nombran los ejes de forma distinta, extremo que el autor indica que está en estudio.

## Requisitos de hardware

- VRAM/RAM: no disponible de forma explícita; el artefacto pesa 130 KB, por lo que cabe holgadamente en cualquier dispositivo Android o Wear OS actual.
- GPU recomendadas: no aplica; el modelo está pensado para CPU en teléfono o reloj mediante `onnxruntime-android`.
- Cabe en cualquier consumer GPU y en cualquier smartphone o smartwatch Wear OS; no requiere aceleración dedicada.
- Opciones de despliegue: `onnxruntime` en Python y `onnxruntime-android` en Kotlin; integración prevista con el cargador AnyModel de GlucoWatch (aún no ejecutable en la app).
- Latencia y throughput: no disponibles en la información proporcionada. La ventana de entrada es de 10 s a 20 Hz, lo que fija la cadencia máxima de clasificación en una inferencia por ventana.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Como referencia cualitativa, los clasificadores HAR típicos sobre WISDM (CNN, LSTM o CNN-LSTM) suelen manejar ventanas de 2 a 10 s y seis canales, pero no se dispone de cifras de esos modelos en esta ficha para establecer una comparación numérica rigurosa.

| Modelo | Parámetros | Contexto/ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| watch-activity-wisdm | no disponible (130 KB) | 200 × 6 (10 s a 20 Hz) | CC-BY-4.0 | ONNX en Hugging Face |
| Alternativas HAR sobre WISDM | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo no funciona en vida real: en ExtraSensory la detección de `eating` queda en AUROC 0.52, indistinguible del azar.
- WISDM se grabó en bloques guionizados de 3 minutos; en un día real las personas permanecen sentadas durante horas, por lo que ventanas aisladas clasificadas como `eating` serán erróneas con frecuencia.
- El modelo se entrenó con la mano dominante; aunque se diseñó para aceptar cualquiera de las dos muñecas, esto no está probado.
- Las diferencias de nomenclatura de ejes entre relojes (Wear OS frente a Pebble) pueden explicar parte de la caída de rendimiento fuera de dominio.
- No es ejecutable todavía en la app GlucoWatch: falta la entrada de ventana de sensores de reloj o teléfono.
- Es código de investigación, no un dispositivo médico; no debe usarse para inferir ingestas ni para tomar decisiones de salud.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar los términos de WISDM-2019 y de cualquier dato propio que se use para reentrenar.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí de falsos positivos sistemáticos en clases poco representadas en el dominio de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GlucoseDao/watch-activity-wisdm
- Repositorio de entrenamiento: https://github.com/GlucoseDAO/glucosuite-ml
- App GlucoWatch: https://github.com/GlucoseDAO/glucowatch
- Última release de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/releases/latest
- Guía de instalación en teléfono: https://github.com/GlucoseDAO/glucowatch/blob/main/docs/install-phone.md
- Issues de GlucoWatch: https://github.com/GlucoseDAO/glucowatch/issues
- Colección GlucoSuite: https://huggingface.co/collections/GlucoseDao/glucosuite-models-that-run-on-the-phone-or-watch-6b1c64c5caea133f02c683b3
