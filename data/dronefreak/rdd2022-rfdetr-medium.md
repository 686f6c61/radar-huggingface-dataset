# dronefreak/rdd2022-rfdetr-medium

## Resumen

RF-DETR Medium finetuneado sobre RDD2022 es un detector de objetos especializado en daños en la calzada, desarrollado por el usuario dronefreak dentro del proyecto DetectionBench. Parte del modelo base Roboflow/rf-detr-medium, un transformer de deteccion DETR con 33,4 millones de parametros, y se ha reentrenado sobre el benchmark RDD2022 para localizar cuatro tipos de deterioro del asfalto: fisuras longitudinales, fisuras transversales, fisuras en piel de cocodrilo y baches.

El modelo resuelve un problema concreto de vision por computador aplicada a infraestructuras: la inspeccion automatizada de carreteras a partir de imagenes capturadas por vehiculos, drones o camaras fijas. Frente a los detectores YOLO clasicos, la familia RF-DETR ofrece un equilibrio interesante entre precision y coste computacional, y este finetune concreto alcanza un mAP@50 de 65,08 en el split de test, ligeramente por encima de las variantes YOLOv8 y YOLO26 evaluadas con la misma receta.

Su relevancia actual radica en la reproducibilidad: DetectionBench entrena y evalua todos los modelos con recetas identicas, lo que permite comparaciones justas entre arquitecturas. El modelo es pequeno (0,3 GB de repositorio), se distribuye con licencia Apache 2.0 y esta pensado para despliegues en produccion sobre imagenes, no para generacion de texto ni tareas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion tipo DETR, familia Roboflow RF-DETR) |
| Parametros totales | 33.378.030 (33,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pth); libreria rfdetr |

## Arquitectura y entrenamiento

El modelo es un finetune de Roboflow/rf-detr-medium, un detector de la familia DETR (Detection Transformer) que combina un backbone convolucional con un decoder transformer para predecir conjuntos de bounding boxes sin necesidad de anchors ni supresion no maxima (NMS) postprocesado en el pipeline clasico de DETR. La arquitectura DETR aporta un enfoque de prediccion end-to-end, lo que simplifica el despliegue frente a detectores de una etapa como YOLO.

El entrenamiento se realizo con el toolkit DetectionBench sobre el dataset RDD2022 Road Damage, que contiene imagenes de carreteras con anotaciones de cuatro clases de deterioro. El autor no detalla en la informacion disponible el numero de epochs, la composicion exacta del dataset ni si hubo aumentos de datos especificos; la tabla de configuracion de la model card aparece truncada. La evaluacion se realizo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`), basado en las metricas de deteccion de la libreria Supervision de Roboflow, que reporta mAP, precision y recall directamente.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica cuatro tipos de dano en la calzada (fisura longitudinal, fisura transversal, fisura en piel de cocodrilo y bache).
- Prediccion end-to-end de bounding boxes con umbral de confianza configurable (`threshold=0.25` en el ejemplo de la model card).
- Inferencia sobre imagenes individuales mediante la API de la libreria `rfdetr` (`model.predict("image.jpg", threshold=0.25)`).
- Integracion con Hugging Face Hub para descarga de pesos (`hf_hub_download`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision.
- Capacidades multilingues: no aplica.
- No dispone de modo thinking, vision-language, audio ni otras capacidades generativas.

## Casos de uso

- Inspeccion automatizada de carreteras: procesar lotes de imagenes capturadas por vehiculos de inspeccion para generar inventarios de danos y priorizar reparaciones segun la clase y densidad de defectos detectados.
- Mantenimiento predictivo de infraestructuras: integrar las detecciones en un sistema de gestion de activos viarios que asigne ordenes de trabajo cuando la confianza supera un umbral, usando las clases de fisura y bache para categorizar la severidad.
- Analisis de imagenes de drones: aplicar el modelo a ortomosaicos o capturas aereas de tramos de carretera para detectar deterioro en zonas de dificil acceso, aprovechando que el detector funciona sobre imagenes RGB convencionales.
- Monitorizacion con camaras fijas o vehiculos conectados: desplegar inferencia periodica sobre flujos de camaras de trafico o dashcams para detectar la aparicion de baches nuevos y alertar a los servicios de conservacion.
- Benchmarking de detectores: usar este checkpoint como referencia reproducible en experimentos que comparen arquitecturas (RF-DETR, YOLOv8, YOLO26) con la misma receta de DetectionBench, ya que el autor publica el zoo completo de modelos con metricas homogeneas.
- Investigacion en vision aplicada a infraestructuras: servir de punto de partida para finetunes sobre otros datasets de pavimento o para estudiar el comportamiento de DETR en dominios con clases desbalanceadas y objetos alargados (fisuras).
- Prototipado rapido en aplicaciones de conduccion autonoma: como modulo auxiliar de percepcion que marque zonas con baches o grietas para que el sistema de navegacion reduzca velocidad o evite carriles deteriorados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 Road Damage (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 65,08 |
| mAP@50-95 | 36,02 |
| Precision | 71,18 |
| Recall | 55,98 |
| F1 | 62,67 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 59,57 | 31,99 |
| transverse_crack | 59,86 | 30,22 |
| alligator_crack | 66,22 | 35,37 |
| pothole | 74,68 | 46,48 |

Comparativa del zoo RDD2022 publicado por el autor (mAP@50 / mAP@50-95 / Precision / Recall):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Medium (este modelo) | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |
| YOLO11x | 51,05 | 26,54 | 56,64 | 49,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,7 M de parametros, el peso en FP32 ronda los 134 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en FP32; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para entrenamiento o finetune, se recomienda una RTX 4090, A100 o H100 segun el tamano de lote y la resolucion de entrada.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en CPU para inferencia por lotes pequenos (con mayor latencia).
- Opciones de despliegue: la libreria oficial `rfdetr` (con `pip install rfdetr`), descarga de pesos via `huggingface_hub`, y exportacion a formatos compatibles con el ecosistema Roboflow/Supervision. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (RDD2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este) | 33,7 M | no aplica | 65,08 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | no aplica | 64,71 | Apache 2.0 (base Roboflow) | Hugging Face |
| YOLOv8m | no disponible | no aplica | 62,03 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLO26m | no disponible | no aplica | 61,24 | no disponible | Ultralytics |
| YOLO11x | no disponible | no aplica | 51,05 | AGPL-3.0 (Ultralytics) | Ultralytics |

La comparativa se limita al zoo RDD2022 publicado por el autor; no se dispone de datos de parametros ni de contexto para los modelos YOLO en esa fuente. La ventaja principal de este checkpoint frente a las alternativas YOLO es la licencia Apache 2.0, mas permisiva para uso comercial que la AGPL de Ultralytics.

## Limitaciones y advertencias

- Dominio muy especifico: el modelo solo detecta cuatro clases de dano en calzada; no es un detector generalista y fallara en categorias fuera de su entrenamiento.
- Metricas no verificadas: los resultados del model-index estan marcados como `verified: false`; no han sido reproducidos de forma independiente.
- Recall moderado (55,98 %): puede dejar sin detectar una proporcion relevante de danos, especialmente en las clases de fisuras (mAP@50 en torno a 59-60), lo que exige revisar umbrales en produccion.
- Riesgo de falsos positivos y alucinaciones de deteccion: como todo detector, puede generar cajas espurias en texturas de asfalto, sombras o marcas viales; se recomienda validacion humana o filtros de confianza.
- Sesgos del dataset: el rendimiento depende de la distribucion de RDD2022 (paises, condiciones de iluminacion, camaras y tipos de firme); puede degradarse en geografias o condiciones no representadas.
- Limitaciones de idioma: no aplica, pero el modelo no procesa texto ni metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Roboflow/rf-detr-medium y el dataset RDD2022 pueden tener condiciones propias que conviene revisar antes de un despliegue comercial.
- Caveat de produccion: no se documentan FLOPs, latencia ni throughput, por lo que el dimensionamiento de infraestructura debe medirse empiricamente.
- Modelo con muy poca traccion en la comunidad (55 descargas, 0 likes en el momento de la consulta): menor soporte y validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-medium
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Libreria RF-DETR: https://github.com/roboflow/rf-detr
- Supervision (metricas de deteccion): https://github.com/roboflow/supervision
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper citado en tags (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
