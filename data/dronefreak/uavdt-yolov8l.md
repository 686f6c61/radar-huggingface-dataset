# dronefreak/uavdt-yolov8l

## Resumen

uavdt-yolov8l es un detector de objetos YOLOv8l afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas captadas por drones en escenarios de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo para comparar de forma reproducible detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas. El modelo resuelve la detección de vehículos en imágenes aéreas de alta densidad, donde los objetos son pequeños y aparecen en ángulos poco habituales.

El checkpoint parte de Ultralytics/YOLOv8 y se ha reentrenado sobre UAVDT. Cuenta con 43,7 millones de parámetros según los pesos en safetensors (la model card indica 46,5 M y 155,1 GFLOPs a 640 px) y se distribuye en formato PyTorch (.pt) para su uso con la librería ultralytics. Es relevante porque forma parte de un zoo de modelos comparables sobre el mismo dataset, lo que permite seleccionar el detector más adecuado para vigilancia aérea con criterios objetivos.

No es un modelo de lenguaje: es un detector de objetos de una sola etapa, sin capacidades generativas, de tool calling ni multilingües. Su interés es puramente de visión por computador aplicada a imágenes de dron.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (detector de objetos de una etapa, CNN, familia Ultralytics YOLO) |
| Parametros totales | 43.678.617 (safetensors); 46,5 M según model card |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 según .pt; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (PyTorch/Ultralytics); repo también con safetensors |
| Tarea | object-detection |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv8 |
| Librería | ultralytics |
| FLOPs | 155,1 B (a 640 px) |
| Tamaño del repo | 0,2 GB |

## Arquitectura y entrenamiento

YOLOv8l es un detector de objetos de una sola etapa con arquitectura de red neuronal convolucional, backbone CSPDarknet con bloques C2f, cuello PAN-FPN y cabecera de detección desacoplada (anchor-free). La variante "l" (large) es el segundo tamaño más grande de la familia, con 43,7 M de parámetros y 155,1 GFLOPs a resolución de 640 px.

El modelo se ha afinado desde los pesos preentrenados de Ultralytics/YOLOv8 sobre el dataset UAVDT, siguiendo la receta estandarizada de DetectionBench para garantizar comparabilidad con el resto de detectores del zoo. La model card no detalla el número de épocas, la composición exacta del dataset, ni si se aplicaron técnicas de aumento de datos específicas más allá del pipeline estándar de Ultralytics. No se documentan innovaciones técnicas adicionales más allá de las propias de YOLOv8 (detección anchor-free, cabecera desacoplada).

## Capacidades

- Detección de objetos en imágenes aéreas captadas por drones (UAV).
- Detección de vehículos en escenarios de tráfico urbano y vigilancia.
- Detección de objetos pequeños en imágenes de alta resolución.
- Inferencia sobre imágenes individuales y flujos de vídeo mediante la API de Ultralytics.
- Exportación a otros formatos (ONNX, TensorRT, etc.) a través de la librería ultralytics, aunque no se documenta explícitamente en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modo thinking: es un detector de objetos puro.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo detecta vehículos en imágenes de drones sobre escenarios urbanos, adecuado para monitorización de flujos de tráfico desde plataformas UAV.
- Análisis de imágenes de UAVDT en investigación: sirve como checkpoint de referencia dentro del benchmark DetectionBench para comparar detectores bajo la misma receta.
- Detección de objetos pequeños en imágenes aéreas: la arquitectura YOLOv8l maneja objetos de pequeño tamaño típicos de la perspectiva cenital de dron.
- Procesamiento por lotes de imágenes aéreas: mediante `model.predict(source=...)` de Ultralytics se puede ejecutar sobre directorios completos de imágenes para generar detecciones.
- Integración en pipelines de visión con Python: la carga vía `hf_hub_download` y `YOLO(weights)` permite incorporarlo a scripts de análisis existentes.
- Prototipado de sistemas de conteo de vehículos: las detecciones por fotograma pueden alimentar contadores o trazadores en vídeos de vigilancia aérea.
- Evaluación comparativa de detectores: útil para reproducir los resultados del zoo UAVDT y seleccionar el modelo más adecuado para una aplicación concreta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, con el pipeline `detectionbench-evaluate` (no verificados):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 28,86 |
| mAP@50-95 | 17,27 |
| Precision | 38,33 |
| Recall | 32,86 |
| F1 Score | 35,38 |

Comparativa dentro del zoo UAVDT del mismo autor (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| **YOLOv8l (este)** | **28,86** | **17,27** | **38,33** | **32,86** |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 43,7 M de parámetros en FP32 el peso ronda los 175 MB, por lo que la huella de memoria es modesta.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo; para mayor throughput se recomiendan GPUs de datacenter (A100, H100) o consumer de gama alta (RTX 4090, RTX 3090).
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante), dado el reducido tamaño del modelo.
- Opciones de despliegue: librería ultralytics (PyTorch), exportación a ONNX/TensorRT/OpenVINO mediante Ultralytics, y despliegue en CPU para prototipos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8l (este) | 43,7 M | 28,86 | 17,27 | AGPL-3.0 | Hugging Face |
| YOLOv8m | no disponible | 31,42 | 18,8 | AGPL-3.0 | Hugging Face |
| YOLOv8x | no disponible | 30,47 | 17,66 | AGPL-3.0 | Hugging Face |
| YOLO11l | no disponible | 28,64 | 17,16 | AGPL-3.0 | Hugging Face |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | no disponible | no disponible |

Dentro del zoo UAVDT, YOLOv8m y YOLOv8x superan a YOLOv8l en mAP@50 sobre este dataset, mientras que YOLO11l queda ligeramente por debajo. Los modelos RF-DETR obtienen las mejores métricas globales del zoo, aunque con precisiones y recalls muy superiores.

## Limitaciones y advertencias

- Los resultados de benchmarks no están verificados (`verified: false` en el model-index); proceden del propio autor.
- El mAP@50 de 28,86 % es bajo en términos absolutos; el modelo no es adecuado para producción crítica sin validación adicional.
- Entrenado exclusivamente sobre UAVDT: el dominio es imágenes aéreas de tráfico urbano; el rendimiento fuera de ese dominio no está documentado.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en servicios en red requiere liberar el código fuente derivado. Revisar antes de usar en producción.
- No se documentan sesgos, riesgos de alucinación (no aplica a detección) ni limitaciones idiomáticas.
- No se documentan tipos de cuantización ni latencias, lo que dificulta la planificación de despliegues de bajo consumo.
- El modelo es de detección de objetos; no debe confundirse con un modelo de lenguaje ni usarse para tareas generativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8l
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Ultralytics YOLOv8 (modelo base): https://github.com/ultralytics/ultralytics
