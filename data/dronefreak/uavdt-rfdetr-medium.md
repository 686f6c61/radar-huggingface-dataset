# dronefreak/uavdt-rfdetr-medium

## Resumen

dronefreak/uavdt-rfdetr-medium es un detector de objetos basado en RF-DETR Medium, afinado por el autor dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de deteccion de vehiculos en imagenes aereas capturadas por drones. El modelo parte de los pesos de Roboflow/rf-detr-medium y se ha entrenado y evaluado dentro del framework DetectionBench, cuyo objetivo es comparar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas.

Se trata de un modelo especializado en deteccion de objetos pequenos en imagenes aereas, una tarea especialmente dificil por la escala reducida de los vehiculos, la variacion de altitud y los cambios de iluminacion. Con 33,49 millones de parametros (33,7M segun la model card), es un modelo compacto que puede desplegarse en hardware modesto y en entornos de borde.

Su relevancia actual radica en que ofrece una alternativa con licencia Apache 2.0 a los detectores YOLO para vigilancia de trafico aereo, y en que sus resultados se publican de forma transparente junto a los de una veintena de modelos comparables sobre el mismo split de test, lo que facilita la seleccion objetiva del detector.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer detector basado en DETR, variante Medium) |
| Parametros totales | 33.491.168 (33,49M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en .pth; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint_best_total.pth (PyTorch); repo con safetensors como tag |
| Tamano del repositorio | 0,4 GB |
| Tarea | object-detection |
| Libreria | rfdetr |
| Modelo base | Roboflow/rf-detr-medium |
| Dataset de entrenamiento | dronefreak/UAVDT |
| FLOPs | no publicado |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer), que combina un backbone convolucional con un decoder transformer para la prediccion de cajas y clases sin necesidad de anchors ni de supresion no maxima (NMS) posterior. La variante Medium es el punto intermedio de la familia RF-DETR, con 33,49M de parametros, y se ha preentrenado originalmente por Roboflow; este checkpoint es un fine-tuning sobre UAVDT.

El entrenamiento se ha realizado dentro de DetectionBench, un marco que fija una receta comun (resolucion de entrada, aumentos de datos, hiperparametros de optimizacion y pipeline de evaluacion `detectionbench-evaluate`) para todos los modelos comparados, de modo que las diferencias de rendimiento reflejen la arquitectura y no el proceso de entrenamiento. No se detalla en la informacion disponible el numero de tokens, el numero de pasos de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en deteccion). La innovacion principal del checkpoint es la reproducibilidad: pesos, script de inferencia y metricas publicadas de forma abierta.

## Capacidades

- Deteccion de objetos en imagenes aereas y de dron, orientada a vehiculos (coches, autobuses, camiones) del dataset UAVDT.
- Deteccion de objetos pequenos: el modelo esta afinado para vehiculos de pocos pixeles en fotogramas de alta altitud.
- Salida de cajas delimitadoras con puntuacion de confianza por clase; umbral de confianza configurable en inferencia (`threshold=0.25` por defecto en el ejemplo de uso).
- Inferencia sobre imagen individual mediante `model.predict("image.jpg", threshold=...)`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en fotogramas aereos y permite contar y seguir el flujo de trafico en carreteras y aparcamientos; su entrenamiento especifico en UAVDT lo hace adecuado para altitudes y angulos de camara tipicos de dron.
- Monitorizacion de aparcamientos: al detectar vehiculos individuales en imagenes aereas, puede alimentar un sistema de ocupacion de plazas en tiempo casi real con hardware de borde.
- Analisis de congestion: integrado en un pipeline de procesamiento de video, las detecciones por fotograma permiten estimar densidad y velocidad media de vehiculos en una via.
- Seguridad y respuesta ante emergencias: deteccion rapida de vehiculos en zonas de accidente o inundacion a partir de imagenes de dron, con la ventaja de una licencia Apache 2.0 que permite uso comercial sin restricciones.
- Investigacion en deteccion de objetos pequenos: sirve como baseline reproducible frente a los detectores YOLO de la misma tabla comparativa, gracias a la receta comun de DetectionBench.
- Prototipado en hardware de consumo: con 33,49M de parametros y pesos de 0,4 GB, puede ejecutarse en una GPU de gama media o incluso en CPU para pruebas, lo que abarata la experimentacion.
- Integracion en sistemas de conteo de flota: las detecciones por fotograma pueden agregarse para estimar el numero de vehiculos que cruzan una region de interes.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, con el pipeline `detectionbench-evaluate` (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 33,28 |
| mAP@50-95 | 20,54 |
| Precision | 73,03 |
| Recall | 70,03 |
| F1 | 71,5 |
| Parametros | 33,7M |
| FLOPs | no publicado |

Comparativa con los modelos del zoo de UAVDT de DetectionBench (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium (este) | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 33,49M de parametros; en la practica, el pico de memoria depende de la resolucion de entrada y del batch, pero un modelo de este tamano cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para produccion de alto throughput, A100/H100 o L4.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050 y superiores; tambien es viable en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: la libreria oficial `rfdetr` (PyTorch) es la via documentada; no se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp u Ollama (no aplicables a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este) | 33,49M | 33,28 | 20,54 | Apache 2.0 | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | no disponible en la informacion | DetectionBench |
| RF-DETR Small | no disponible | 32,62 | 20,21 | no disponible en la informacion | DetectionBench |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | no disponible en la informacion | DetectionBench |

Frente a YOLO26m, el modelo pierde 0,15 puntos de mAP@50 pero gana casi un punto de mAP@50-95 y presenta una precision y un recall muy superiores (73,03/70,03 frente a 38,14/39,84), lo que sugiere un comportamiento mas conservador en las detecciones. Frente a RF-DETR Small y Nano, el Medium obtiene el mejor mAP@50 del conjunto RF-DETR y el mejor mAP@50-95 de toda la tabla.

## Limitaciones y advertencias

- Los resultados no estan verificados de forma independiente (`verified: false` en el model-index); proceden del propio autor.
- El modelo esta especializado en el dominio UAVDT: vehiculos vistos desde dron. Su rendimiento fuera de ese dominio (imagenes terrestres, otras clases, otras altitudes) no esta documentado y previsiblemente sera inferior.
- Riesgo de falsos positivos y negativos en objetos muy pequenos u ocluidos; el recall del 70,03% implica que aproximadamente tres de cada diez vehiculos no se detectan.
- No se documentan sesgos especificos, pero al entrenarse solo con UAVDT hereda los sesgos del dataset (condiciones de iluminacion, tipos de via y regiones geograficas cubiertas).
- No se han publicado datos sobre calibracion de confianza ni sobre el comportamiento en condiciones meteorologicas adversas.
- La licencia Apache 2.0 permite uso comercial y modificacion sin restricciones, pero no se ofrece garantia alguna sobre el rendimiento en produccion.
- No se documentan cuantizaciones ni formatos alternativos de pesos, lo que puede limitar el despliegue en aceleradores no soportados por PyTorch/rfdetr.
- El numero de descargas (61) y de likes (1) es muy bajo, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-rfdetr-medium
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
