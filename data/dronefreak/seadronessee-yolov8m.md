# dronefreak/seadronessee-yolov8m

## Resumen

SeaDronesSee YOLOv8m es un detector de objetos basado en YOLOv8m (Ultralytics) afinado por el usuario dronefreak sobre el conjunto de datos SeaDronesSee, un benchmark marítimo de detección de personas y embarcaciones en mar abierto capturado desde drones (UAV). Resuelve la tarea de detección de objetos en escenarios de búsqueda y rescate marítimo, donde los objetivos son pequeños, de bajo contraste y observados desde altitud. El modelo tiene 25,9 millones de parámetros y se distribuye en formato PyTorch/safetensors a través de la librería Ultralytics.

El modelo forma parte de un zoo comparativo (DetectionBench) que incluye variantes de YOLOv8, YOLO11, YOLO26 y RF-DETR evaluadas con la misma receta. En el split de validación a 640 píxeles obtiene un mAP@50 del 62,08 % y un mAP@50-95 del 34,41 %, con una latencia de red de 1,93 ms (519 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin incluir NMS.

Su relevancia radica en su aplicación directa a detección aérea marítima de objetivos pequeños (nadadores, embarcaciones, motos de agua, boyas y material de salvamento), aunque su rendimiento queda por debajo de las variantes más recientes del zoo (YOLO26m, RF-DETR Medium) en las mismas métricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector CNN de una etapa, familia Ultralytics YOLOv8) |
| Parámetros totales | 25.892.335 (~25,9 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos en PyTorch/safetensors; el autor menciona TensorRT bf16 para latencia) |
| Idiomas soportados | No disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors en el repositorio |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa de la familia YOLOv8 de Ultralytics, con backbone CNN, cuello de agregación de características y cabeza de detección desacoplada (anchor-free). El modelo base es Ultralytics/YOLOv8 y ha sido afinado sobre el dataset SeaDronesSee con la receta proporcionada por DetectionBench.

El entrenamiento se realizó durante 500 épocas con parada temprana en la época 4, paciencia 100, batch 32, tamaño de imagen 640 píxeles (auto), learning rate 0,001 y semilla 0. El conjunto de datos presenta un fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran aproximadamente el 87 % de las cajas anotadas, mientras que `life_saving_appliances` (1,60 %) es una clase minoritaria. Además, alrededor del 79 % de las cajas cubren menos del 0,1 % del área de la imagen, lo que implica una alta proporción de objetos pequeños y de bajo contraste sobre agua.

## Capacidades

- Detección de objetos en imágenes aéreas marítimas en cinco clases: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`.
- Detección de objetivos pequeños y de bajo contraste observados desde altitud sobre mar abierto.
- Inferencia en tiempo real: 519 FPS en TensorRT bf16 (red, sin NMS) sobre RTX 4070 SUPER.
- Integración con la librería Ultralytics (`model.predict`, `results[0].show()`).
- Compatibilidad con el flujo estándar de Ultralytics para validación (`val`) y exportación (TensorRT, entre otros).
- No dispone de capacidades de lenguaje, tool calling, agentes ni multimodalidad texto-imagen.

## Casos de uso

- Búsqueda y rescate marítimo con drones: el modelo detecta nadadores y embarcaciones en imágenes aéreas sobre agua, permitiendo identificar personas en el agua desde un UAV en operaciones de salvamento.
- Vigilancia costera automatizada: detección de embarcaciones y motos de agua en imágenes capturadas por drones para monitorización de tráfico marítimo.
- Seguimiento de boyas y señalización marítima: la clase `buoy` permite localizar boyas en rutas de navegación o zonas de baño.
- Localización de material de salvamento: aunque con rendimiento limitado (mAP@50 de 18,36 % en `life_saving_appliances`), puede apoyar la detección de dispositivos de flotación en escenas de rescate.
- Análisis de imágenes aéreas en pipelines de visión por computador: integrable en flujos Ultralytics para procesamiento por lotes de conjuntos de imágenes de drones.
- Evaluación comparativa de detectores en benchmarks marítimos: el zoo DetectionBench permite comparar este YOLOv8m frente a YOLO26m, RF-DETR y otras variantes bajo la misma receta.
- Prototipado de sistemas de alerta temprana en embarcaciones no tripuladas: la baja latencia (1,93 ms de red) facilita la inferencia embebida o en tiempo real en hardware de a bordo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validación de SeaDronesSee a 640 píxeles (Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall al mejor F1). No verificados de forma independiente.

| Métrica | Valor |
|---|---:|
| mAP@50 (%) | 62,08 |
| mAP@50-95 (%) | 34,41 |
| Precision (%) | 77,3 |
| Recall (%) | 61,01 |
| Parámetros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |
| Latencia | 1,93 ms (519 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Resultados por clase (val split):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| swimmer | 64,49 | 24,16 |
| boat | 92,07 | 61,40 |
| jetski | 85,88 | 51,21 |
| life_saving_appliances | 18,36 | 4,65 |
| buoy | 49,60 | 30,64 |

Comparativa del zoo del autor (misma receta DetectionBench, val split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Con 25,9 M de parámetros, el modelo en precisión completa ocupa aproximadamente 0,1 GB de pesos (el repositorio completo ocupa 0,2 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendada: el autor reporta latencia sobre RTX 4070 SUPER (TensorRT bf16, 519 FPS de red). Cualquier GPU NVIDIA reciente (RTX 30xx/40xx o superior) es suficiente.
- Cabe en GPU consumer: sí, incluidas GPUs de gama de entrada con suficiente memoria para el tamaño de imagen (no se especifica el requisito mínimo).
- Opciones de despliegue: librería Ultralytics, exportación a TensorRT (mencionada por el autor); otras opciones como ONNX o llama.cpp no están indicadas (llama.cpp no aplica a un detector de visión).
- Latencia y throughput: 1,93 ms (519 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS. No se reportan latencias en otras GPUs ni con NMS incluido.

## Comparativa con modelos similares

Comparación con otros modelos del mismo zoo (misma receta y val split):

| Modelo | Parámetros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---|
| YOLOv8m (este modelo) | 25,9 M | 62,08 | 34,41 | 1,93 | AGPL-3.0 |
| YOLOv8s | No disponible | 72,94 | 43,05 | 0,79 | AGPL-3.0 (Ultralytics) |
| YOLO26m | No disponible | 82,38 | 49,57 | 1,73 | No disponible |
| RF-DETR Medium | No disponible | 83,47 | 47,49 | 2,20 | No disponible |

YOLOv8m queda por detrás de todas las variantes listadas del zoo en mAP@50 y mAP@50-95, incluidas YOLOv8s y YOLOv8n, pese a tener más parámetros que estas. La información proporcionada no detalla los parámetros de las alternativas.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) dominan el dataset; `life_saving_appliances` (1,60 %) es minoritaria y su rendimiento (mAP@50 de 18,36 %) se mide sobre pocos ejemplos.
- Objetos pequeños: aproximadamente el 79 % de las cajas cubren menos del 0,1 % del área de la imagen, lo que penaliza nadadores y boyas de bajo contraste.
- Evaluación en `valid`, no en `test`: el split oficial `images/test/` no tiene etiquetas públicas, por lo que las métricas no son directamente comparables con las del leaderboard oficial de SeaDronesSee.
- Generalización limitada: no se ha probado en escenas aéreas no marítimas, condiciones de agua/iluminación distintas o altitudes fuera del rango de captura del dataset.
- Licencia AGPL-3.0: impone obligaciones de copyleft en uso comercial y distribución; debe evaluarse antes de integrarlo en productos propietarios.
- Métricas declaradas por el autor y no verificadas de forma independiente (`verified: false` en el model-index).
- Riesgo de falsos positivos y negativos en escenas con objetos pequeños o clases poco representadas; precisión (77,3 %) y recall (61,01 %) al mejor F1 indican margen de mejora en recuperación.
- No dispone de capacidades de lenguaje; cualquier uso en sistemas de decisión debe combinarse con otros componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolov8m
- Dataset SeaDronesSee (Hub): https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
