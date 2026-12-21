# dronefreak/uavdt-rfdetr-small

## Resumen

`dronefreak/uavdt-rfdetr-small` es un detector de objetos basado en la arquitectura RF-DETR (Real-time Detection Transformer) de Roboflow, afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark). El modelo esta disenado para detectar vehiculos (coche, camion y autobus) en imagenes aereas capturadas desde drones, un escenario caracterizado por objetos extremadamente pequenos y alta correlacion entre fotogramas.

El modelo parte de los pesos preentrenados de `Roboflow/rf-detr-small` y se ha afinado con el framework DetectionBench, un pipeline de entrenamiento y evaluacion que el autor publica en GitHub. Cuenta con 32,1 millones de parametros y se evalua a una resolucion de 640 px, lo que lo situa en la categoria de detectores ligeros aptos para despliegue en tiempo real.

Su relevancia radica en que ofrece una alternativa basada en transformer (DETR) frente a la familia YOLO, con precision y recall notablemente superiores en el regimen de objetos pequenos de UAVDT, aunque con un mAP@50 absoluto bajo (32,62 %) que refleja la dificultad intrinseca del conjunto de datos. La licencia Apache 2.0 facilita su uso, si bien el dataset de origen tiene restricciones de uso exclusivamente investigador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-time Detection Transformer, basada en DETR) |
| Parametros totales | 32,1 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint `.pth` (PyTorch) |
| Libreria | rfdetr |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Roboflow/rf-detr-small |
| Resolucion de evaluacion | 640 px |
| Dataset de entrenamiento | dronefreak/UAVDT |
| FLOPs | no disponible |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR, una variante de DETR (Detection Transformer) optimizada para deteccion en tiempo real. A diferencia de los detectores YOLO basados en CNN, RF-DETR utiliza un transformer con mecanismo de atencion sobre tokens de imagen, lo que permite modelar relaciones globales entre objetos y reducir la dependencia de anclas o NMS. La variante "small" cuenta con 32,1 millones de parametros.

El afinado se realizo sobre el conjunto UAVDT con el pipeline DetectionBench del autor. El entrenamiento consistio en 20 epocas configuradas, aunque se detuvo en la epoca 7 por paciencia temprana (patience 5), con batch de 12, resolucion de 640 px, optimizador AdamW, tasa de aprendizaje 5e-05 y semilla 42. El conjunto de datos contiene aproximadamente 40,7 mil imagenes etiquetadas procedentes de 50 secuencias de video, con una fuerte correlacion entre fotogramas consecutivos. La division de validacion se realizo por secuencia (no por fotograma) para evitar fuga de informacion.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde drones (UAV).
- Clasificacion de tres clases de vehiculos: `car`, `truck` y `bus`.
- Deteccion de objetos muy pequenos (la caja mediana cubre solo el 0,14 % del area de la imagen).
- Inferencia sobre imagenes individuales mediante `model.predict("image.jpg", threshold=0.25)`.
- Integracion con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, generacion de texto ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- **Vigilancia de trafico aereo con drones**: el modelo puede procesar fotogramas de video capturado por un dron para contar y localizar vehiculos en carreteras y zonas urbanas. Su ventana de deteccion de objetos pequenos y su precision del 73,83 % lo hacen adecuado para conteo aproximado, aunque el bajo rendimiento en camiones y autobuses exige validacion humana en esas clases.
- **Analisis de imagenes aereas para investigacion academica**: sirve como linea base reproducible para comparar arquitecturas DETR frente a YOLO en el benchmark UAVDT, gracias a que el autor publica el recipe completo en DetectionBench.
- **Deteccion de vehiculos en aparcamientos y zonas industriales**: con imagenes de dron a baja altitud, el modelo localiza coches con un mAP@50 de 75,28 %, suficiente para estimacion de ocupacion en escenarios controlados.
- **Prototipado de sistemas de monitorizacion de carreteras**: integrado en un pipeline que captura imagenes periodicamente desde un dron estacionario y ejecuta inferencia con umbral de confianza ajustable, el modelo permite construir un sistema de alerta temprana de congestion.
- **Generacion de datasets etiquetados de forma semi-automatica**: las detecciones del modelo pueden servir como pre-etiquetado para acelerar la anotacion manual de nuevas imagenes aereas, revisando especialmente las clases minoritarias.
- **Evaluacion comparativa de detectores en regimen de objetos pequenos**: el modelo y su tabla comparativa con 27 variantes de YOLO permiten a investigadores seleccionar la arquitectura mas adecuada para su caso de uso concreto en imagenes aereas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (640 px, metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 32,62 % |
| mAP@50-95 | 20,21 % |
| Precision | 73,83 % |
| Recall | 71,63 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 75,28 | 44,10 |
| truck | 5,78 | 3,86 |
| bus | 16,80 | 12,66 |

Comparativa con otros modelos del zoo UAVDT del autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| **RF-DETR Small** | **32,62** | **20,21** | **73,83** | **71,63** |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita en la informacion proporcionada. Con 32,1 millones de parametros y pesos en `checkpoint_best_total.pth` dentro de un repositorio de 0,4 GB, la inferencia en FP32 requiere aproximadamente 128 MB solo para pesos, mas activaciones y buffers de atencion que dependen de la resolucion de entrada (640 px). En la practica, una GPU con 4-8 GB de VRAM es suficiente para inferencia en FP16.
- **GPU recomendadas**: no especificadas por el autor. Por tamano del modelo, cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 para procesamiento por lotes.
- **Cabe en consumer GPU**: si, dado el tamano reducido del modelo (32,1 M de parametros). No se dispone de cifras especificas de latencia ni throughput.
- **Opciones de despliegue**: la model card documenta el uso via libreria `rfdetr` con `huggingface_hub` para descarga de pesos. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision). La exportacion a ONNX, TensorRT u otros formatos no esta documentada en la informacion disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR Small (este) | 32,1 M | 32,62 | Apache 2.0 | Hugging Face |
| RF-DETR Nano | no disponible | 32,78 | Apache 2.0 (modelo base) | Hugging Face |
| RF-DETR Medium | no disponible | 33,28 | Apache 2.0 (modelo base) | Hugging Face |
| YOLO26m | no disponible | 33,43 | no disponible | zoo del autor |
| YOLO26s | no disponible | 32,98 | no disponible | zoo del autor |
| YOLOv8m | no disponible | 31,42 | no disponible | zoo del autor |

Dentro de la familia RF-DETR, el modelo Small se situa entre Nano y Medium en mAP@50, pero destaca con el mejor recall (71,63 %) de toda la comparativa, lo que indica que recupera mas objetos que sus competidores a costa de una tasa de falsos positivos ligeramente mayor. Frente a YOLO26m (el mejor mAP@50 global), RF-DETR Small obtiene precision y recall mucho mas altos (73,83 / 71,63 frente a 38,14 / 39,84), lo que sugiere una calibracion de confianza distinta entre frameworks; el autor advierte que las metricas de precision y recall siguen convenciones distintas por framework.

## Limitaciones y advertencias

- **Desbalanceo severo de clases**: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son muy raras. El rendimiento en las clases minoritarias es muy bajo (mAP@50 de 5,78 % en truck y 16,80 % en bus) y se mide sobre muy pocos ejemplos.
- **Objetos extremadamente pequenos**: la caja mediana cubre solo el 0,14 % del area de la imagen (media 0,26 %), un regimen dificil que explica los bajos mAP absolutos. El autor advierte que las cifras deben leerse como comparativa relativa entre modelos, no como un detector de calidad de produccion.
- **Fotogramas altamente correlacionados**: las ~40,7 mil imagenes etiquetadas provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados. La diversidad efectiva es mucho menor de lo que sugiere el numero de imagenes.
- **Densidad distinta por split**: las instancias por imagen son 15,7 (train), 28,0 (valid) y 22,7 (test), por lo que las metricas de validacion no predicen directamente las de test.
- **Datos de uso exclusivamente investigador**: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion. El dataset no se replica en el repositorio; debe obtenerse de la fuente oficial y verificarse sus terminos antes de cualquier uso mas alla de la investigacion.
- **Riesgo de alucinacion**: como detector de objetos, el riesgo se manifiesta como falsos positivos, especialmente en clases poco representadas y en escenarios con objetos de tamano similar.
- **Licencia del modelo**: Apache 2.0 para los pesos, pero el uso comercial del modelo entrenado sobre UAVDT puede estar condicionado por los terminos del dataset de origen.
- **Entrenamiento corto**: se detuvo en la epoca 7 de 20 por paciencia temprana, lo que puede indicar margen de mejora con un ajuste mas fino de hiperparametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-small
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper UAVDT (ECCV 2018): https://arxiv.org/abs/2304.07193 (referencia `arxiv:2304.07193` en tags; el paper original de UAVDT es Du et al., ECCV 2018)
- Referencia adicional en tags: https://arxiv.org/abs/2511.09554
