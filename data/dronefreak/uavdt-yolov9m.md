# dronefreak/uavdt-yolov9m

## Resumen

uavdt-yolov9m es un detector de objetos YOLOv9m afinado por el autor dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de visión aérea centrado en la detección de vehículos desde drones en entornos de tráfico urbano. El modelo parte de los pesos preentrenados de Ultralytics YOLOv9 y se entrena y evalúa dentro de DetectionBench, un marco de trabajo para reproducir benchmarks de detectores modernos con recetas de entrenamiento y métricas idénticas.

El modelo resuelve la tarea de detección de objetos pequeños en imágenes aéreas capturadas por UAV, un escenario especialmente difícil por la escala reducida de los vehículos, la variación de altitud y ángulo de cámara, el movimiento y las condiciones de iluminación variables. Con 20,2 millones de parámetros y 77,9 GFLOPs a 640 px, se sitúa en la gama media de la familia YOLOv9, lo que lo hace adecuado para inferencia en tiempo real en hardware moderado.

Su relevancia actual radica en que forma parte de un zoo de modelos UAVDT comparados bajo una metodología común, lo que permite evaluar de forma justa alternativas como YOLO26, RF-DETR o YOLO11 sobre el mismo conjunto de datos. La licencia AGPL-3.0 y el formato de pesos .pt (Ultralytics) condicionan su uso en producción, especialmente en despliegues comerciales cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9m (CNN, familia YOLOv9 de Ultralytics) |
| Parametros totales | 20.203.201 (20,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos .pt de PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch, Ultralytics); safetensors presente en el repo |

## Arquitectura y entrenamiento

YOLOv9m es un detector de objetos de una sola etapa basado en una red convolucional con las innovaciones propias de YOLOv9: Programmable Gradient Information (PGI) y Generalized Efficient Layer Aggregation Network (GELAN), que buscan mitigar la pérdida de información en el paso hacia adelante y mejorar la eficiencia de agregación de características. La variante "m" (medium) ofrece un equilibrio entre precisión y coste computacional, con 77,9 GFLOPs a resolución de 640 px.

El entrenamiento se realizó mediante fine-tuning sobre el conjunto UAVDT, un benchmark de detección y seguimiento de vehículos desde drones con anotaciones de vehículos en escenas de tráfico. La model card no detalla el número de épocas, la composición exacta del dataset, el tamaño de imagen de entrenamiento ni si se aplicaron técnicas de aumento de datos específicas. El modelo se integra en DetectionBench, que estandariza la receta de entrenamiento y el pipeline de evaluación (`detectionbench-evaluate`) para permitir comparaciones reproducibles entre detectores. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones (UAV), con foco en vehículos y tráfico urbano.
- Detección de objetos pequeños, escenario para el que el dataset UAVDT está diseñado.
- Inferencia sobre imágenes individuales y vídeo mediante el pipeline de Ultralytics (`model.predict`).
- Integración directa con la librería Ultralytics YOLO y con `huggingface_hub` para descarga de pesos.
- Soporte de umbral de confianza configurable (`conf`) y del resto de parámetros estándar de predicción de Ultralytics.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Vigilancia de tráfico aéreo con drones: el modelo detecta vehículos en imágenes capturadas por UAV, adecuado para monitorización de flujo de tráfico en entornos urbanos donde la cámara aérea ofrece una perspectiva amplia.
- Análisis de vídeo de drones para conteo de vehículos: al integrarse en el pipeline de Ultralytics, permite procesar fotogramas de vídeo y contar detecciones por frame en tareas de aforo o estimación de densidad de tráfico.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible dentro de DetectionBench para comparar detectores modernos sobre UAVDT con recetas idénticas.
- Sistemas de aparcamiento y ocupación en exteriores: la detección de vehículos desde perspectiva aérea permite estimar plazas ocupadas en grandes superficies.
- Seguridad y monitorización de infraestructuras: detección de vehículos en carreteras, cruces o zonas restringidas vistas desde dron para alertas automatizadas.
- Prototipado rápido en visión artificial: con 20,2 M de parámetros y pesos .pt descargables desde Hugging Face, es adecuado para experimentos y demos en entornos de investigación con requisitos de hardware moderados.
- Evaluación comparativa de detectores: útil para investigadores que necesiten reproducir resultados del zoo UAVDT de DetectionBench y contrastar YOLOv9m frente a YOLO26, RF-DETR o YOLO11.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, evaluados con el pipeline estándar de DetectionBench. No verificados de forma independiente.

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 29,43 |
| mAP@50-95 | 16,97 |
| Precision | 35,92 |
| Recall | 35,70 |
| F1 Score | 35,81 |
| Parametros | 20,2 M |
| FLOPs | 77,9 B (a 640 px) |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| **YOLOv9m (este modelo)** | **29,43** | **16,97** | **35,92** | **35,70** |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo de 20,2 M de parámetros en FP32 se estiman del orden de 1-2 GB incluyendo activaciones a 640 px, aunque el dato no está documentado por el autor.
- GPU recomendadas: no hay recomendaciones oficiales. Por tamaño, el modelo es apto para GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también para GPUs de datacenter (A100, H100) si se requiere alto throughput por lotes.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros (20,2 M) y los 77,9 GFLOPs a 640 px.
- Opciones de despliegue: Ultralytics YOLO (PyTorch) es la vía documentada; no se documentan exportaciones a ONNX, TensorRT, OpenVINO ni formatos GGUF para llama.cpp u Ollama (no aplica a un detector).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv9m (este modelo) | 20,2 M | imagen 640 px | 29,43 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | no disponible | 33,43 | no disponible | DetectionBench |
| RF-DETR Medium | no disponible | no disponible | 33,28 | no disponible | DetectionBench |
| YOLO11m | no disponible | no disponible | 30,47 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLOv8m | no disponible | no disponible | 31,42 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |

En el zoo UAVDT de DetectionBench, YOLOv9m queda por debajo de YOLO26m, RF-DETR Medium, YOLO26s, RF-DETR Nano, YOLOv9s, YOLOv8m y YOLO11m en mAP@50, y en la zona media-baja de la tabla. Destaca la precisión y recall notablemente superiores de RF-DETR (en torno al 70-73 %), aunque con mAP@50 similar o ligeramente superior.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el código fuente bajo la misma licencia; revisar implicaciones antes de un despliegue comercial cerrado.
- Rendimiento modesto en UAVDT: mAP@50 de 29,43 % y mAP@50-95 de 16,97 %, por debajo de varias alternativas del mismo benchmark (YOLO26m, RF-DETR, YOLOv8m, YOLO11m).
- Precisión y recall bajos (35,92 % y 35,70 %), lo que implica un número considerable de falsos positivos y falsos negativos en producción.
- Riesgo de alucinación en sentido figurado: detecciones espurias en escenas con oclusiones, objetos pequeños o condiciones de iluminación adversas, propias del dominio aéreo.
- Sesgos del dataset: UAVDT está centrado en tráfico urbano y vehículos desde dron; el modelo puede generalizar mal a otras categorías, altitudes, sensores o entornos no representados.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling ni agentes; cualquier uso conversacional requeriría un componente adicional.
- No se documentan cuantizaciones ni exportaciones a formatos de despliegue ligero (ONNX, TensorRT), lo que limita optimizaciones de latencia.
- Métricas no verificadas de forma independiente (`verified: false` en el model-index).
- Fecha de creación indicada como 2026-09-21 y actualización 2026-11-21; verificar la vigencia del checkpoint antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper YOLOv9 (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Paper UAVDT / benchmark de detección y seguimiento con drones (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
