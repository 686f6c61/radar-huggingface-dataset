# dronefreak/uavdt-yolo26m

## Resumen

uavdt-yolo26m es un detector de objetos YOLO26m afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imagenes aereas capturadas por drones en escenarios de trafico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo orientado a evaluar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de modo que las comparaciones entre arquitecturas sean reproducibles. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se especializa en la deteccion de vehiculos en imagenes aereas.

Se trata de un detector de una sola etapa con 21,8 millones de parametros y 75,4 GFLOPs a 640 px, lo que lo situa en la gama media de la familia YOLO26. Su relevancia radica en que ofrece un punto de referencia reproducible dentro de un zoo de modelos UAVDT que incluye desde variantes nano hasta extra-large, asi como alternativas como RF-DETR, con resultados declarados por el autor en el split de test.

El checkpoint se publica en formato PyTorch (.pt) para la libreria Ultralytics y con licencia AGPL-3.0, lo que condiciona su uso en productos propietarios. No se declaran idiomas soportados ni capacidades multimodales: es exclusivamente un modelo de vision por computador para deteccion de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de una etapa, familia Ultralytics) |
| Parametros totales | 21.833.706 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), safetensors en el repo |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa perteneciente a la familia YOLO26 de Ultralytics. Se desconoce el detalle exacto de los bloques internos de la arquitectura YOLO26 en la informacion proporcionada; el autor unicamente indica que parte de los pesos de Ultralytics/YOLO26 y que el checkpoint final tiene 21,9 millones de parametros y 75,4 GFLOPs a una resolucion de entrada de 640 px. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal.

El afinamiento se realiza sobre el conjunto UAVDT, un benchmark de imagenes aereas de vehiculos en entornos de trafico. El autor no detalla el numero de tokens ni la composicion exacta del dataset, ni si se emplearon tecnicas de refuerzo o preferencias (RLHF/DPO), algo que no aplica a un detector de objetos. La evaluacion se llevo a cabo con el pipeline estandar de DetectionBench (`detectionbench-evaluate`) sobre el split de test.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas por drones, con enfasis en vehiculos y escenarios de trafico urbano.
- Deteccion de objetos pequenos, gracias a la resolucion de entrada de 640 px y a la arquitectura YOLO26m.
- Inferencia sobre imagenes individuales y sobre flujos de video (la model card incluye una demo con clips de test de UAVDT).
- Integracion con la libreria Ultralytics para prediccion, visualizacion y exportacion.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente visual.
- No dispone de capacidades multilingues ni de generacion de texto.
- No se documentan modos especiales como thinking mode, vision-lenguaje o audio.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede detectar vehiculos en imagenes capturadas por UAV en tiempo real, aprovechando sus 75,4 GFLOPs para un equilibrio razonable entre precision y coste computacional en plataformas de borde.
- Monitorizacion de aparcamientos y vias urbanas: al estar afinado sobre UAVDT, resulta adecuado para contar y localizar vehiculos en imagenes cenitales u oblicuas de ciudades.
- Analisis de aforo y densidad de trafico: la deteccion de vehiculos permite estimar ocupacion de carriles y flujos vehiculares a partir de secuencias de video aereo.
- Investigacion en deteccion de objetos pequenos: sirve como linea base reproducible dentro de DetectionBench para comparar arquitecturas bajo una receta de entrenamiento identica.
- Sistemas de alerta temprana en infraestructuras: deteccion de vehiculos en zonas restringidas o de acceso controlado mediante vuelos de dron programados.
- Prototipado rapido con Ultralytics: la carga del checkpoint mediante `hf_hub_download` y `YOLO(weights)` permite integrar el modelo en pipelines de vision existentes con pocas lineas de codigo.
- Evaluacion comparativa de detectores: util para equipos que necesiten contrastar YOLO26m frente a RF-DETR u otras variantes YOLO sobre el mismo benchmark.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 33,43 |
| mAP@50-95 | 19,56 |
| Precision | 38,14 |
| Recall | 39,84 |
| F1 Score | 38,97 |

Comparativa dentro del zoo UAVDT del propio autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m (este) | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,8 millones de parametros en precision FP32 el peso de los pesos ronda los 87 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican en la informacion proporcionada; por tamano, una RTX 3060 o superior es suficiente para inferencia en tiempo real a 640 px.
- Cabe en GPU consumer: si, practicamente cualquier GPU consumer moderna (GTX 1660, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: la libreria Ultralytics (PyTorch) es la via documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo. La exportacion a otros formatos (ONNX, TensorRT) no se documenta en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO26m (este) | 21,8 M | no aplica | 33,43 | 19,56 | AGPL-3.0 | Hugging Face |
| YOLO26s | no disponible | no aplica | 32,98 | 19,61 | AGPL-3.0 (Ultralytics) | Hugging Face |
| RF-DETR Medium | no disponible | no aplica | 33,28 | 20,54 | no disponible | Hugging Face |
| YOLOv8m | no disponible | no aplica | 31,42 | 18,80 | AGPL-3.0 (Ultralytics) | Hugging Face |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo esta especializado en imagenes aereas de UAVDT; su rendimiento fuera de ese dominio (imagenes terrestres, otros tipos de vehiculos, condiciones de iluminacion distintas) no esta documentado y probablemente degrade.
- Precision y recall relativamente bajos (38,14 % y 39,84 %) en comparacion con alternativas como RF-DETR, lo que implica un numero notable de falsos positivos y falsos negativos en produccion.
- Riesgo de sesgo asociado al dataset UAVDT: condiciones de captura, geografia y tipos de vehiculos limitados a lo presente en el benchmark.
- Licencia AGPL-3.0: el uso en productos propietarios o servicios en red puede exigir la liberacion del codigo fuente; es una restriccion relevante para uso comercial cerrado.
- No se documentan tecnicas de cuantizacion ni formatos de exportacion alternativos, lo que limita el despliegue en entornos sin PyTorch.
- No dispone de capacidades de lenguaje, tool calling ni agentes; no debe confundirse con un modelo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper referenciado arXiv:2606.03748: https://arxiv.org/abs/2606.03748
