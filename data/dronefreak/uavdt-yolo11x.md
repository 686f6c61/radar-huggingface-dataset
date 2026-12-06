# dronefreak/uavdt-yolo11x

## Resumen

uavdt-yolo11x es un detector de objetos YOLO11x afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de deteccion de vehiculos en imagenes aereas capturadas por drones. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo orientado a evaluar detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, de forma reproducible, sobre multiples conjuntos de datos del mundo real.

El modelo parte de los pesos preentrenados de Ultralytics YOLO11x y se especializa en la deteccion de objetos pequenos en escenas aereas, un regimen especialmente dificil por la escala reducida de los vehiculos, la variabilidad de altitud y angulo de camara y las condiciones de iluminacion. Con 56.970.745 parametros y 196.0B FLOPs a 640 px, es el checkpoint mas grande de la familia YOLO11 evaluado en el zoo de UAVDT de DetectionBench.

Su relevancia es doble: por un lado ofrece un punto de partida listo para usar en tareas de vigilancia de trafico aereo y analisis de imagenes de dron; por otro, su valor principal es comparativo, ya que permite situar a YOLO11x frente a YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR bajo una misma metodologia de evaluacion. La licencia AGPL-3.0 condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11x (detector de una etapa, CNN con backbone CSP y cuello PAN, familia Ultralytics YOLO) |
| Parametros totales | 56.970.745 (57.0M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor no documenta variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt); repo tambien con safetensors segun tags |
| Resolucion de entrada | 640 px (FLOPs reportados a 640 px) |
| FLOPs | 196.0B a 640 px |
| Tarea | object-detection (deteccion de objetos) |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Tamano del repo | 0.4 GB |
| Descargas | 83 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo es un YOLO11x, la variante extragrande de la familia YOLO11 de Ultralytics. Se trata de un detector de una etapa con backbone convolucional, conexiones de cuello tipo PAN para fusion multiescala y cabecera de deteccion anclada libre de anchors, optimizado para equilibrio entre precision y coste computacional. La eleccion de la variante x implica el mayor ancho y profundidad de la familia, lo que se traduce en 57.0M de parametros y 196.0B FLOPs a 640 px, muy por encima de las variantes n, s, m y l.

El entrenamiento consiste en un afinado (fine-tuning) supervisado sobre el conjunto UAVDT, partiendo de los pesos preentrenados de Ultralytics/YOLO11. No se documenta en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de aumento de datos especificas, destilacion o ajuste con refuerzo. La evaluacion se realiza con el pipeline estandar de DetectionBench (detectionbench-evaluate) sobre el split de test de UAVDT, lo que garantiza que las metricas son comparables con el resto de modelos del zoo del proyecto.

## Capacidades

- Deteccion de objetos en imagenes aereas: localiza y clasifica vehiculos en escenas capturadas por drones.
- Deteccion de objetos pequenos: disenado y afinado especificamente para el regimen de escala reducida tipico de UAVDT.
- Deteccion multi-clase de vehiculos: el conjunto UAVDT anota categorias de vehiculos (coche, camion, autobus), aunque la informacion disponible no detalla el desglose exacto por clase.
- Inferencia sobre imagen individual y sobre flujo de video, segun la API de Ultralytics (model.predict con source de imagen o video).
- Integracion con el ecosistema Ultralytics: exportacion a formatos de despliegue habituales (ONNX, TensorRT, etc.) mediante la libreria, aunque el autor no documenta exportaciones verificadas.
- Capacidades de lenguaje, tool calling, agentes, razonamiento multi-paso, vision-lenguaje, audio o thinking mode: no disponibles (es un detector puro, no un modelo generativo).

## Casos de uso

- Vigilancia de trafico aereo: el modelo detecta vehiculos en imagenes de dron para monitorizar flujos de trafico en carreteras y cruces, aprovechando su afinado sobre UAVDT y su capacidad para objetos pequenos en escenas aereas.
- Analisis de imagenes de vigilancia urbana: procesamiento por lotes de capturas de camaras elevadas para contar y localizar vehiculos, con la API de Ultralytics para iterar sobre directorios de imagenes.
- Monitorizacion de aparcamiento: deteccion de vehiculos estacionados en imagenes aereas para estimar ocupacion, apoyandose en la deteccion multi-clase de vehiculos del dataset UAVDT.
- Benchmarking de detectores: uso como referencia en el zoo de UAVDT de DetectionBench para comparar YOLO11x con YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR bajo una receta identica.
- Prototipado de sistemas de vision para drones: punto de partida afinado para desarrolladores que construyen pipelines de deteccion embarcada, exportable a ONNX o TensorRT con Ultralytics.
- Investigacion en deteccion de objetos pequenos: base para experimentos de aumento de resolucion, tiles o tecnicas de small-object detection, dado que el checkpoint ya esta adaptado al dominio aereo.
- Analisis de video post-vuelo: procesamiento de grabaciones de dron para extraer trayectorias y conteos de vehiculos, usando la inferencia sobre video de Ultralytics.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT con el pipeline de DetectionBench (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 31.05 |
| mAP@50-95 | 18.31 |
| Precision | 37.4 |
| Recall | 36.38 |
| F1 Score | 36.88 |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33.43 | 19.56 | 38.14 | 39.84 |
| RF-DETR Medium | 33.28 | 20.54 | 73.03 | 70.03 |
| YOLO26s | 32.98 | 19.61 | 43.86 | 40.38 |
| RF-DETR Nano | 32.78 | 20.31 | 73.6 | 66.98 |
| YOLO26x | 32.65 | 19.22 | 41.85 | 38.19 |
| RF-DETR Small | 32.62 | 20.21 | 73.83 | 71.63 |
| YOLOv9s | 31.82 | 18.71 | 39.83 | 38.12 |
| YOLOv8m | 31.42 | 18.8 | 40.27 | 37.79 |
| **YOLO11x (este modelo)** | **31.05** | **18.31** | **37.4** | **36.38** |
| YOLO11m | 30.47 | 17.71 | 37.7 | 37.01 |
| YOLOv8x | 30.47 | 17.66 | 39.61 | 36.16 |
| YOLOv10m | 30.12 | 17.33 | 40.13 | 35.68 |
| YOLO11s | 29.1 | 17.16 | 34.32 | 37.31 |
| YOLO11n | 28.56 | 16.3 | 38.04 | 32.26 |

## Requisitos de hardware

- VRAM estimada para inferencia: un detector de 57.0M de parametros en FP32 ocupa aproximadamente 228 MB de pesos; con activaciones y buffers a 640 px, la inferencia en FP32 requiere del orden de 1-2 GB de VRAM, y en FP16 alrededor de 0.5-1 GB. Son estimaciones a partir del tamano del modelo, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia; para entrenamiento o fine-tuning conviene una RTX 3090/4090 (24 GB) o superior, y para lotes grandes en servidor, A100 o H100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1650 en adelante); las variantes x son las mas exigentes de la familia YOLO11 pero siguen siendo manejables.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante la libreria; llama.cpp y Ollama no aplican (no es un modelo de lenguaje). vLLM y TGI tampoco son adecuados para este tipo de modelo.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni FPS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11x (este modelo) | 57.0M | 31.05 | 18.31 | AGPL-3.0 | Hugging Face |
| YOLO26x | no disponible | 32.65 | 19.22 | no disponible | DetectionBench |
| RF-DETR Medium | no disponible | 33.28 | 20.54 | no disponible | DetectionBench |
| YOLOv8x | no disponible | 30.47 | 17.66 | AGPL-3.0 (Ultralytics) | Ultralytics / DetectionBench |
| YOLOv10x | no disponible | 29.38 | 17.15 | AGPL-3.0 (Ultralytics) | Ultralytics / DetectionBench |

En mAP@50, YOLO11x queda por debajo de YOLO26x, RF-DETR Medium y RF-DETR Nano, y por encima de YOLOv8x y YOLOv10x. En mAP@50-95, RF-DETR mantiene ventaja clara, mientras que YOLO11x supera a YOLOv8x y YOLOv10x. Destaca la precision y recall de RF-DETR, muy superiores a las de toda la familia YOLO en este benchmark.

## Limitaciones y advertencias

- Rendimiento modesto en terminos absolutos: 31.05 de mAP@50 y 18.31 de mAP@50-95 indican que la deteccion en UAVDT sigue siendo dificil; no es un modelo listo para produccion critica sin validacion adicional.
- Precision y recall bajos (37.4 y 36.38): elevado riesgo de falsos negativos y falsos positivos en escenas reales fuera del dominio de UAVDT.
- Dominio restringido: afinado exclusivamente sobre UAVDT; puede degradarse en otras condiciones de altitud, sensores, climas o tipos de vehiculo no representados.
- Sesgos del dataset: UAVDT tiene una distribucion geografica y de escenarios concreta; los sesgos del conjunto se heredan en el modelo.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el codigo fuente bajo la misma licencia; revisar implicaciones legales antes de desplegar.
- Sin datos de cuantizacion ni de latencia: no hay garantias publicadas sobre rendimiento en despliegue embarcado.
- Metricas no verificadas de forma independiente: los resultados provienen del propio autor y del pipeline de DetectionBench.
- Sin soporte de lenguaje, agentes ni tool calling: no apto para tareas conversacionales o multimodales generativas.
- Fecha de creacion y actualizacion en el futuro (2026): conviene verificar la vigencia del repositorio y de los pesos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11x
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper de referencia YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Documentacion de Ultralytics: https://docs.ultralytics.com
