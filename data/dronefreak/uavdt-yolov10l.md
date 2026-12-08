# dronefreak/uavdt-yolov10l

## Resumen

uavdt-yolov10l es un detector de objetos YOLOv10l afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas capturadas desde drones en escenarios de trafico urbano. El modelo parte de los pesos oficiales Ultralytics/YOLOv10 y se entrena y evalua dentro de DetectionBench, un marco de trabajo que aplica recetas de entrenamiento y metricas de evaluacion identicas a distintos detectores para permitir comparaciones reproducibles. Su tarea concreta es la deteccion de vehiculos en imagenes aereas de baja altitud, un dominio donde los objetos son pequenos, estan densamente agrupados y presentan oclusiones frecuentes.

La relevancia de esta ficha es doble. Por un lado, ofrece un punto de referencia (baseline) publico y reproducible para deteccion de vehiculos en imagenes de dron, con metricas declaradas sobre el split de test de UAVDT. Por otro, forma parte de un zoo de modelos (YOLO en varias versiones y RF-DETR) evaluados bajo el mismo protocolo, lo que permite situar su rendimiento relativo sin sesgos de configuracion. El checkpoint tiene 25,9 millones de parametros y 127,9 GFLOPs a 640 px, y se distribuye en formato PyTorch (best.pt) dentro de la libreria Ultralytics.

Arquitectura YOLOv10, licencia AGPL-3.0 y un rendimiento moderado en UAVDT (mAP@50 de 29,16 %) lo sitúan como un modelo de proposito especifico, util para prototipos de vigilancia aerea y como referencia academica, no como un detector de proposito general de altas prestaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de una sola etapa, CNN, sin NMS en inferencia) |
| Parametros totales | 25.867.874 (25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos PyTorch `best.pt`) |
| Idiomas soportados | no aplica (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, libreria Ultralytics); el repo incluye tambien safetensors como tag |
| Resolucion de entrada | 640 px (FLOPs declarados a esa resolucion) |
| FLOPs | 127,9 GFLOPs a 640 px |
| Dataset de entrenamiento | UAVDT (dronefreak/UAVDT) |
| Modelo base | Ultralytics/YOLOv10 |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLOv10 de escala "l" (large) afinado. YOLOv10 introduce dos cambios arquitectonicos principales respecto a versiones anteriores: un diseno de cabecera sin NMS (NMS-free) que elimina la supresion no maxima en inferencia mediante un mecanismo de asignacion dual consistente, y una serie de optimizaciones de eficiencia (bloques de atencion espacial y convoluciones mas ligeras) que reducen la latencia. La escala "l" se traduce en 25,9 M de parametros y 127,9 GFLOPs a 640 px, un coste computacional moderado para despliegue en GPU de gama media.

El entrenamiento se realizo sobre el conjunto UAVDT dentro del marco DetectionBench, que fija una receta comun (resolucion, aumentos de datos, hiperparametros y pipeline de evaluacion `detectionbench-evaluate`) para todos los modelos del zoo. No se detallan en la informacion disponible el numero de epocas, el tamano exacto del split de entrenamiento, la composicion de aumentos ni si se aplicaron tecnicas de destilacion o ajuste fino adicional. La evaluacion se realiza sobre el split de test de UAVDT con las metricas estandar de deteccion (mAP@50, mAP@50-95, precision, recall, F1).

## Capacidades

- Deteccion de objetos en imagenes aereas: identifica vehiculos (coches, autobuses, camiones) en capturas de dron de baja altitud.
- Deteccion de objetos pequenos: el dominio UAVDT se caracteriza por objetos de pocos pixeles, y el modelo esta afinado especificamente para ese regimen.
- Inferencia sin NMS: la cabecera de YOLOv10 elimina la supresion no maxima, lo que simplifica el pipeline de despliegue y reduce la latencia.
- Procesamiento por lotes y en tiempo real: compatible con el flujo de Ultralytics (`model.predict`), con soporte de imagenes, carpetas y streams.
- Integracion con el ecosistema Ultralytics: exportacion a ONNX, TensorRT, OpenVINO y otros formatos mediante la API estandar (segun capacidades de la libreria, no verificadas en este checkpoint concreto).
- Capacidades multilingues, tool calling, agentes y razonamiento: no aplica; es un modelo puramente visual.
- No soporta vision-lenguaje, audio ni generacion de texto.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo detecta vehiculos en imagenes cenitales u oblicuas de baja altitud, adecuado para conteo y monitorizacion de flujo en vias urbanas donde la camara va montada en un UAV.
- Analisis post-vuelo de grabaciones: procesar fotogramas extraidos de videos de dron para reconstruir trayectorias y ocupacion de carriles, aprovechando la inferencia sin NMS para agilizar el procesado por lotes.
- Prototipado rapido de sistemas de deteccion aerea: al estar integrado en Ultralytics, se puede cargar con `YOLO(weights)` y ejecutar en pocas lineas, lo que lo hace util para validar pipelines antes de invertir en modelos mayores.
- Benchmarking academico reproducible: sirve como referencia en estudios que comparan detectores sobre UAVDT, ya que sus metricas se obtuvieron con el pipeline estandar de DetectionBench.
- Aplicaciones de seguridad y emergencias: deteccion de vehiculos en escenarios de accidente o congestion para apoyo a la toma de decisiones, siempre que se valide el rendimiento en el dominio concreto de despliegue.
- Investigacion en deteccion de objetos pequenos: punto de partida para experimentos de aumentos de datos, cambios de backbone o destilacion orientados a mejorar el recall en objetos de baja resolucion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, con el pipeline `detectionbench-evaluate`. No verificados de forma independiente.

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 29,16 |
| mAP@50-95 | 16,54 |
| Precision | 36,9 |
| Recall | 35,6 |
| F1 | 36,24 |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y protocolo, segun el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| **YOLOv10l (este modelo)** | **29,16** | **16,54** | **36,9** | **35,6** |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,0 |

Observacion: el modelo queda en la zona media-baja del zoo en mAP@50; los RF-DETR destacan en precision y recall, y las variantes YOLO26 superan a YOLOv10l en mAP. No se dispone de latencia ni throughput medidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,9 M de parametros en FP32, los pesos ocupan aproximadamente 100 MB; la activacion a 640 px anade un consumo moderado, por lo que 2-4 GB de VRAM suelen ser suficientes para lotes pequenos (estimacion, no medida).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP32; RTX 3060/4060, RTX 4090, A100 o H100 para lotes grandes o entrenamiento.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660 en adelante) para inferencia a 640 px.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO o TFLite mediante la API de Ultralytics (segun capacidades de la libreria, no verificadas en este checkpoint); no se publican pesos GGUF ni versiones cuantizadas.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv10l (este modelo) | 25,9 M | 29,16 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv10m | no disponible | 30,12 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8m | no disponible | 31,42 | AGPL-3.0 | Ultralytics / Hugging Face |
| RF-DETR Small | no disponible | 32,62 | no disponible | DetectionBench |

Las cifras de mAP corresponden al zoo UAVDT de DetectionBench con el mismo protocolo. YOLOv10m y YOLOv8m superan a este checkpoint en mAP@50 con menor o similar coste, y RF-DETR Small lo supera ampliamente en precision y recall, aunque con una arquitectura distinta (transformer) y mayor coste de inferencia no documentado aqui.

## Limitaciones y advertencias

- Rendimiento moderado: mAP@50 de 29,16 % y recall de 35,6 % implican que se pierden aproximadamente dos tercios de los objetos en el split de test; no es adecuado para produccion critica sin validacion adicional.
- Dominio restringido: entrenado exclusivamente sobre UAVDT (trafico urbano visto desde dron); el rendimiento fuera de ese dominio (otras altitudes, sensores, condiciones meteorologicas o clases de objetos) no esta documentado.
- Metricas no verificadas: los resultados proceden del autor y no han sido replicados de forma independiente.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige liberar el codigo fuente derivado bajo la misma licencia; revisar implicaciones antes de integrar en productos propietarios.
- Sesgos: no documentados; el dataset UAVDT puede sobrerrepresentar ciertas condiciones de iluminacion, tipos de via y regiones geograficas.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de falsos positivos y falsos negativos en deteccion, especialmente con objetos pequenos y oclusiones.
- Sin soporte de cuantizacion publicada: no hay pesos GGUF, ONNX ni TensorRT verificados en el repo; el despliegue en edge requerira exportacion propia.
- Documentacion escasa: no se detallan hiperparametros de entrenamiento, composicion exacta del dataset ni proceso de validacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10l
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Repositorio Ultralytics YOLO: https://github.com/ultralytics/ultralytics
- Demo banner (video): https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/assets/demo_banner.mp4
