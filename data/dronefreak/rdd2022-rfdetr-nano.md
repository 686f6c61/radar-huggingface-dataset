# dronefreak/rdd2022-rfdetr-nano

## Resumen

RF-DETR Nano finetuneado sobre RDD2022 es un detector de objetos especializado en daños en la calzada, desarrollado por el usuario dronefreak como parte del proyecto DetectionBench. Se trata de un ajuste fino del modelo base Roboflow/rf-detr-nano, un transformer de deteccion (DETR) de tercera generacion, sobre el conjunto de datos RDD2022 Road Damage, que contiene imagenes de carreteras con cuatro clases de deterioro: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.

El modelo resuelve la tarea de deteccion de daños estructurales en pavimento, un problema relevante para el mantenimiento de infraestructuras, la inspeccion automatizada de carreteras y los sistemas de conduccion autonoma que necesitan anticipar irregularidades del firme. Con 30,16 millones de parametros, es un modelo compacto orientado a inferencia en tiempo real o casi real, con un tamano de repositorio de 0,2 GB.

Su relevancia actual reside en que forma parte de un esfuerzo de evaluacion reproducible (DetectionBench) que compara recetas de entrenamiento identicas entre detectores modernos, y en que se distribuye con licencia Apache 2.0, lo que facilita su adopcion comercial sin las restricciones de licencia de otras familias de detectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (transformer de deteccion tipo DETR) |
| Parametros totales | 30.157.870 (30,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint .pth (checkpoint_best_total.pth) |

## Arquitectura y entrenamiento

RF-DETR es una familia de detectores basada en la arquitectura DETR (Detection Transformer), que sustituye los componentes de anclas y supresion no maxima de los detectores convolucionales clasicos por un mecanismo de consultas aprendidas y asignacion bipartita de predicciones. La variante Nano es la de menor tamano de la familia y esta pensada para despliegues con recursos limitados. El modelo parte de los pesos preentrenados de Roboflow/rf-detr-nano y se ajusta sobre el conjunto RDD2022 Road Damage con la receta estandar de DetectionBench, con un maximo configurado de 5 epocas de entrenamiento.

La evaluacion se realizo sobre el split de test de RDD2022 con el pipeline `detectionbench-evaluate` y las metricas de deteccion de la libreria Supervision de Roboflow, que reportan mAP, precision y recall directamente. No se dispone de informacion sobre el numero total de tokens o imagenes de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos mas alla de las de la receta base. La model card no documenta uso de RLHF ni de tecnicas de refinamiento posteriores, algo esperable en un modelo de vision supervisado.

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por deteccion, con umbral configurable en inferencia (`threshold=0.25` en el ejemplo de la model card).
- Inferencia sobre imagenes individuales mediante la API `model.predict()` de la libreria rfdetr.
- Integracion con el ecosistema Hugging Face mediante `hf_hub_download` para la descarga de pesos.
- Evaluacion estandarizada con Supervision para el calculo de mAP, precision y recall.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues, al ser un detector de objetos puro.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo puede procesar imagenes capturadas por vehiculos de inspeccion o drones y localizar grietas y baches, sustituyendo la revision manual y permitiendo priorizar reparaciones por severidad y densidad de daños.
- Mantenimiento predictivo de infraestructuras: integrado en un pipeline periodico de captura y analisis, permite generar mapas de deterioro del firme y detectar la evolucion de una grieta entre campañas de inspeccion.
- Sistemas de asistencia a la conduccion: la deteccion de baches y grietas en tiempo real puede alimentar avisos al conductor o ajustes de suspension en vehiculos equipados con camaras frontales, aprovechando el bajo coste computacional de los 30 M de parametros.
- Inventario y gestion de activos viales: clasificacion y conteo automatico de daños por tipo para alimentar bases de datos de mantenimiento municipal o concesionarias de autopistas.
- Analisis de imagenes aereas y de dron: el modelo es adecuado para fotogrametria de tramos de carretera, donde el contexto de la imagen permite detectar patrones de grieta de cocodrilo y tramos con baches concentrados.
- Prototipado e investigacion en deteccion: al ser un finetune reproducible con receta documentada, sirve como linea base para comparar arquitecturas DETR frente a YOLO en tareas de deteccion de daños, o para experimentar con cuantizacion y despliegue en dispositivos de borde.
- Despliegue en dispositivos de borde: por su tamano reducido (0,2 GB de repositorio y 30,5 M de parametros) puede ejecutarse en GPUs de consumo o en plataformas embebidas con aceleracion, algo inviable para detectores de mayor tamano.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 Road Damage (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 60,85 |
| mAP@50-95 | 33,22 |
| Precision | 65,49 |
| Recall | 54,30 |
| F1 | 59,37 |

Rendimiento por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| longitudinal_crack | 51,24 | 26,12 |
| transverse_crack | 55,01 | 26,95 |
| alligator_crack | 64,45 | 34,20 |
| pothole | 72,71 | 45,60 |

Comparativa del model zoo de RDD2022 de DetectionBench:

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) |
|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |
| YOLO11x | 51,05 | 26,54 | 56,64 | 49,54 |

FLOPs: no publicado por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del modelo (30,5 M de parametros, aproximadamente 120 MB en FP32 y 60 MB en FP16), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM, incluyendo el propio modelo y los buffers de inferencia.
- GPU recomendadas: cualquier GPU moderna de consumo o profesional es suficiente; para lotes grandes o video en tiempo real se recomiendan RTX 3060/4060 o superiores, y para despliegues de servidor A100, H100 o L4.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU de consumo de los ultimos anos, incluidas las de gama de entrada.
- Opciones de despliegue: la libreria oficial `rfdetr` con PyTorch; exportacion a ONNX o TensorRT no documentada en la model card; integracion con Supervision para el postprocesado. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (%) | mAP@50-95 (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | 60,85 | 33,22 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | 64,71 | 35,73 | no disponible | Hugging Face (Roboflow) |
| YOLOv8n | no disponible | 58,80 | 32,05 | AGPL-3.0 (Ultralytics) | GitHub / Hugging Face |
| YOLOv8s | no disponible | 61,45 | 33,53 | AGPL-3.0 (Ultralytics) | GitHub / Hugging Face |

Frente a YOLOv8n, el modelo ofrece una mejora de 2,05 puntos de mAP@50 y 1,17 puntos de mAP@50-95 con una licencia permisiva Apache 2.0, lo que evita las obligaciones de copyleft de AGPL-3.0 de Ultralytics. Frente a RF-DETR Small pierde entre 3 y 4 puntos de mAP@50, un intercambio razonable si el objetivo es minimizar el coste computacional. Los parametros de los modelos YOLO comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo detecta cuatro clases de daño; no cubre otros tipos de deterioro del firme ni objetos propios de la escena vial como vehiculos, peatones o senalizacion.
- El recall es relativamente bajo (54,30 %), lo que implica que aproximadamente la mitad de los daños reales pueden no detectarse con el umbral evaluado; en aplicaciones de seguridad conviene ajustar el umbral y validar el coste de falsos negativos.
- El rendimiento por clase es desigual: los baches alcanzan 72,71 % de mAP@50 mientras que las grietas longitudinales se quedan en 51,24 %, por lo que el modelo es menos fiable para grietas finas y alargadas.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre su composicion geografica, lo que puede afectar a la generalizacion a paises con tipos de pavimento o condiciones de iluminacion distintas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Roboflow/rf-detr-nano y el dataset RDD2022 pueden tener condiciones propias que conviene revisar antes de un despliegue en produccion.
- Al ser un modelo de vision, no procesa texto ni mantiene conversaciones; cualquier sistema que lo integre debe gestionar por separado la logica de decision y el postprocesado de detecciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-nano
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Roboflow/rf-detr-nano: https://huggingface.co/Roboflow/rf-detr-nano
- Supervision (metricas de deteccion): https://github.com/roboflow/supervision
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
