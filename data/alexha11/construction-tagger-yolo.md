# alexha11/construction-tagger-yolo

## Resumen

Construction-site tagger: YOLO26n detector es un modelo de deteccion de objetos de tipo YOLO26n, con 2,5 millones de parametros, desarrollado por el usuario alexha11 en el contexto de una tesis de master. Su proposito no es localizar objetos en la imagen, sino etiquetar fotografias de obras de construccion de fibra y servicios publicos con una taxonomia corporativa de 29 etiquetas. Para ello, cada etiqueta de una fotografia se convirtio en una caja que cubre la imagen completa, de modo que el detector aprende que etiquetas estan presentes, no donde estan los objetos.

El modelo forma parte de un trabajo comparativo frente a vision-language models: la tesis tiene como modelo principal un VLM afinado (alexha11/construction-tagger-thesis) y este YOLO26n sirve como referencia de vision por computador convencional. Los resultados publicados muestran un micro-F1 medio de 0,852 (desviacion estandar 0,005) y una precision de fase de obra de 0,965 sobre 283 fotografias de test con etiquetas corregidas manualmente.

Es relevante ahora porque demuestra un enfoque pragmatico y de bajo coste computacional para el etiquetado automatico de imagenes de obra, con un modelo de 2,5 M de parametros que puede ejecutarse en hardware modesto. Se distribuye bajo licencia AGPL-3.0, heredada de los pesos base de Ultralytics YOLO26n.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de la familia Ultralytics YOLO) |
| Parametros totales | 2,5 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

Se trata de un detector YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, con 2,5 millones de parametros. El modelo parte de los pesos preentrenados `yolo26n.pt` y se afina sobre un conjunto de 1.370 fotografias de obra con etiquetas corregidas, reservando una decima parte para seleccionar la mejor epoca. El entrenamiento se realizo durante un maximo de 50 epocas con parada temprana tras 15 epocas sin mejora, resolucion de 640 px, tamano de lote 8 y tasa de aprendizaje 0,001.

La innovacion metodologica no esta en la arquitectura, sino en la formulacion de la tarea: las etiquetas originales no tienen cajas delimitadoras, por lo que cada etiqueta de una fotografia se convirtio en una caja que cubre la imagen entera. Asi, el detector aprende a predecir la presencia de etiquetas (clasificacion multilabel disfrazada de deteccion) en lugar de la localizacion de objetos. Se publican tres ejecuciones de la misma receta que solo difieren en la semilla aleatoria (42, 1337 y 7), cada una con sus pesos, configuracion de entrenamiento y registro de resultados.

## Capacidades

- Etiquetado de fotografias de obras de construccion de fibra y servicios publicos con una taxonomia corporativa de 29 etiquetas.
- Prediccion de presencia de etiquetas por imagen (multilabel), no de localizacion de objetos.
- Prediccion de fase de obra (work-phase accuracy de 0,965 en test).
- Inferencia rapida y ligera gracias a sus 2,5 M de parametros y su resolucion de 640 px.
- Integracion con la libreria Ultralytics para carga y prediccion.
- Soporte de umbral de confianza configurable (el umbral de referencia es 0,20).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Etiquetado automatico de archivos fotograficos de obra: el modelo clasifica cada fotografia con las etiquetas presentes de la taxonomia, lo que permite organizar y buscar imagenes por tipo de trabajo sin anotacion manual.
- Triaje previo a revision humana: con un micro-F1 de 0,852, se puede usar como primer filtro para etiquetar grandes volumenes de fotos y reservar la revision manual para los casos de baja confianza.
- Seguimiento de fase de obra: la precision de fase de 0,965 permite clasificar fotografias por fase del proyecto y construir lineas temporales de avance.
- Control de presencia de elementos de seguridad y servicios: las etiquetas de la taxonomia permiten detectar de forma agregada la presencia de determinados elementos en las fotografias.
- Referencia de linea base en investigacion: sirve como comparacion de vision por computador convencional frente a VLM en tareas de etiquetado de imagenes de construccion, tal como se usa en la tesis de origen.
- Despliegue en dispositivos de borde: su tamano reducido (2,5 M de parametros) permite ejecutar la inferencia en hardware modesto o en el propio dispositivo de captura.
- Generacion de metadatos para bases de datos de imagenes: las etiquetas predichas pueden almacenarse como metadatos para busqueda y analitica posterior.

## Benchmarks y rendimiento

Resultados sobre 283 fotografias de test con etiquetas corregidas manualmente, con umbral de confianza de 0,20:

| Ejecucion | Semilla | Micro-F1 | Macro-F1 | Precision de fase de obra |
|---|---|---|---|---|
| `seed42/` | 42 | 0,858 | 0,563 | 0,971 |
| `seed1337/` | 1337 | 0,848 | 0,575 | 0,953 |
| `seed7/` | 7 | 0,851 | 0,557 | 0,971 |
| Media | - | 0,852 (sd 0,005) | 0,565 | 0,965 |

Comparacion con el modelo principal de la tesis (VLM afinado): 0,901 de micro-F1 sobre las mismas fotografias.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,5 M de parametros, el modelo cabe holgadamente en cualquier GPU consumer, incluso en CPU.
- GPU recomendadas: cualquier GPU moderna; no requiere A100 ni H100. Una RTX 4090 o una GPU integrada son suficientes.
- Cabe en GPU consumer: si, en practicamente todas, y tambien en CPU.
- Opciones de despliegue: libreria Ultralytics (carga via `huggingface_hub` y `ultralytics.YOLO`), exportacion a formatos soportados por Ultralytics (ONNX, TensorRT, etc.).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| construction-tagger-yolo (este) | 2,5 M | Etiquetado multilabel de fotos de obra | no aplica | Micro-F1 0,852 | AGPL-3.0 | Hugging Face |
| construction-tagger-thesis (VLM afinado) | no disponible | Etiquetado multilabel de fotos de obra | no disponible | Micro-F1 0,901 | no disponible | Hugging Face |
| YOLO26n base (Ultralytics) | 2,5 M | Deteccion de objetos generica | no aplica | no disponible | AGPL-3.0 | Ultralytics |

## Limitaciones y advertencias

- Entrenado con fotografias de las obras de una unica empresa en Finlandia; puede rendir peor en otras obras, camaras o tipos de trabajo.
- No proporciona localizacion de objetos: sus cajas cubren la imagen completa, por lo que no debe interpretarse como un detector de posicion.
- Las etiquetas raras no funcionan: siete etiquetas con entre 5 y 38 fotografias de entrenamiento obtienen puntuacion 0 en test (`branching_point`, `cable_drum`, `electricity_duct`, `maintained_grass`, `manhole`, `safety_barrier` y `telecom_duct`). Cada una tiene solo entre 1 y 7 fotografias de test, por lo que estas puntuaciones son inciertas.
- El macro-F1 es bajo (0,565), lo que indica un rendimiento desigual entre etiquetas: las clases frecuentes dominan el micro-F1.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que use el modelo en red, lo que puede condicionar su uso comercial en produccion.
- Riesgo de falsos positivos y negativos en etiquetas poco representadas; se recomienda umbral de confianza ajustado y revision humana.
- No dispone de capacidades de lenguaje, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alexha11/construction-tagger-yolo
- Modelo principal de la tesis (VLM afinado): https://huggingface.co/alexha11/construction-tagger-thesis
