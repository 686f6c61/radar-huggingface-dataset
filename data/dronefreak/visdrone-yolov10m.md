# dronefreak/visdrone-yolov10m

## Resumen

visdrone-yolov10m es un detector de objetos YOLOv10m afinado sobre el conjunto de datos VisDrone-DET, publicado por el usuario dronefreak bajo el marco de trabajo DetectionBench. Se trata de un modelo de visión por computador especializado en detección de objetos pequeños desde perspectiva aérea (imágenes capturadas por drones), una tarea con desafíos específicos como alta densidad de objetos y tamaños reducidos.

El modelo parte de los pesos preentrenados Ultralytics/YOLOv10 y se ha ajustado con 100 épocas (detenido en la 77) sobre VisDrone-DET, un dataset con 10 clases de objetos urbanos (peatones, vehículos, bicicletas, etc.). Con 16,56 millones de parámetros y un coste computacional de 258 GFLOPs a 1280 píxeles, ofrece un equilibrio entre precisión y eficiencia para despliegue en entornos con recursos moderados.

Su relevancia radica en que proporciona una receta reproducible y una comparativa sistemática dentro de un zoo de modelos VisDrone (YOLO26, YOLO11, YOLOv9, YOLOv8, RF-DETR) evaluados bajo el mismo protocolo, lo que facilita la selección de arquitectura para aplicaciones de vigilancia aérea, análisis de tráfico o monitorización con drones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv10 (Ultralytics), detector de objetos en una sola etapa |
| Parámetros totales | 16.564.354 (16,6 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos en safetensors/PyTorch; cuantizaciones INT8/FP16 no documentadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (modelo); dataset VisDrone bajo CC BY-NC-SA 3.0 |
| Formato de pesos | safetensors (repo), best.pt para Ultralytics |
| Coste computacional | 258,0 GFLOPs a 1280 px |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLOv10 |

## Arquitectura y entrenamiento

YOLOv10 es un detector de objetos en una sola etapa que introduce la eliminación de la supresión no máxima (NMS) mediante un entrenamiento consciente de la asignación dual (dual label assignment), lo que reduce la latencia de inferencia de extremo a extremo. El modelo base YOLOv10m se ha afinado sobre VisDrone-DET con el protocolo DetectionBench: 100 épocas (detenido en la 77 con paciencia 25), tamaño de lote 12, resolución de 1280 píxeles, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0.

El conjunto VisDrone-DET presenta un desequilibrio de clases severo: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son muy raras; la clase `others` no tiene instancias anotadas en el conjunto de entrenamiento. Además, la densidad de objetos es extrema, con unas 53 cajas por imagen y aproximadamente el 69 % de ellas cubriendo menos del 0,1 % del área de la imagen, lo que refleja el reto de detección de objetos pequeños desde altitud.

## Capacidades

- Detección de objetos en imágenes aéreas de drones con 10 clases: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia en una sola etapa sin NMS (característica de YOLOv10), lo que reduce la latencia de extremo a extremo.
- Detección de objetos pequeños en escenas de alta densidad (hasta ~53 cajas por imagen).
- Integración con el ecosistema Ultralytics (`YOLO(...).predict(...)`) y descarga directa desde Hugging Face mediante `hf_hub_download`.
- Capacidades de entrenamiento y validación con el conjunto de herramientas Ultralytics (`val`, `train`).
- No dispone de capacidades de lenguaje, tool calling, agentes, visión-lenguaje ni multilingüismo.

## Casos de uso

- Vigilancia aérea con drones: el modelo detecta peatones, vehículos y ciclistas en imágenes capturadas desde altitud, aprovechando su entrenamiento específico en VisDrone-DET para escenas con objetos pequeños y alta densidad.
- Análisis de tráfico urbano: permite contar y clasificar vehículos (coche, furgoneta, camión, autobús, moto) en imágenes aéreas para estudios de flujo o congestión, con un mAP@50 de 83,33 en la clase `car`.
- Monitorización de aglomeraciones: la detección de las clases `pedestrian` y `people` (mAP@50 de 48,38 y 30,18 respectivamente) sirve para estimar densidad de personas en eventos o espacios públicos.
- Sistemas de seguridad perimetral con drones: integración en pipelines de vigilancia que procesan fotogramas de vídeo aéreo y activan alertas cuando se detectan intrusiones en zonas restringidas.
- Investigación en detección de objetos pequeños: el modelo y su receta reproducible (DetectionBench) sirven como línea base para comparar arquitecturas (YOLO26, YOLO11, YOLOv9, YOLOv8, RF-DETR) bajo el mismo protocolo de evaluación.
- Prototipado rápido en entornos con recursos limitados: con 16,6 M de parámetros y un repositorio de 0,1 GB, puede desplegarse en GPU de consumo o en dispositivos edge para validar casos de uso antes de escalar a modelos mayores.
- Análisis de infraestructura viaria: la detección de clases como `bus`, `truck` y `van` (mAP@50 de 64,78, 56,55 y 49,95) permite inventariar vehículos pesados en imágenes aéreas de carreteras.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET a 1280 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precisión y recall se reportan en la confianza de mejor F1. Los valores no están verificados (`verified: false`).

| Métrica | Valor |
|---|---:|
| mAP@50 | 46,73 |
| mAP@50-95 | 27,72 |
| Precision | 59,23 |
| Recall | 47,35 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 48,38 | 20,91 |
| people | 30,18 | 11,48 |
| bicycle | 24,70 | 11,47 |
| car | 83,33 | 55,16 |
| van | 49,95 | 35,04 |
| truck | 56,55 | 37,50 |
| tricycle | 32,98 | 18,50 |
| awning-tricycle | 27,20 | 17,21 |
| bus | 64,78 | 47,79 |
| motor | 49,21 | 22,18 |
| others | 0,00 | 0,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 16,6 M de parámetros y 258 GFLOPs a 1280 px, el modelo es ligero y cabe holgadamente en GPU de consumo (estimación orientativa: menos de 2 GB en FP16, aunque el autor no publica cifras).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia a 1280 px; para entrenamiento, se recomienda una GPU con 8-16 GB o superior (el autor no especifica el hardware usado).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares, dado el tamaño reducido del modelo.
- Opciones de despliegue: Ultralytics (Python), exportación a formatos soportados por Ultralytics (ONNX, TensorRT, OpenVINO, etc., aunque no documentados en la model card); descarga vía `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa dentro del zoo VisDrone-DET del mismo autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 |
| **YOLOv10m (este modelo)** | **46,73** | **27,72** | **59,23** | **47,35** |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 |

YOLOv10m se sitúa en la zona media-alta entre los modelos de tamaño medio: por debajo de YOLO26m, YOLO11m y YOLOv9m, pero por encima de YOLOv8m y de RF-DETR Medium. Su ventaja frente a RF-DETR es el mAP@50 (46,73 frente a 39,62), aunque RF-DETR Medium obtiene mayor precisión (70,62). Todos los modelos comparten la misma licencia de modelo (AGPL-3.0) y la misma restricción del dataset (CC BY-NC-SA 3.0).

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` y `pedestrian` dominan el dataset, mientras que `awning-tricycle` y `tricycle` son raras; el rendimiento en clases minoritarias es notablemente inferior.
- La clase `others` no tiene instancias anotadas en el conjunto de entrenamiento y su AP es siempre 0; es efectivamente inutilizable.
- Objetos extremadamente pequeños: ~69 % de las cajas cubren menos del 0,1 % del área de la imagen, lo que limita la detección fiable de objetos muy pequeños.
- Restricción de licencia del dataset: VisDrone está bajo CC BY-NC-SA 3.0 (uso no comercial, solo investigación), y esta restricción se aplica a cualquier modelo entrenado con él, incluido este.
- Licencia del modelo AGPL-3.0: impone obligaciones de copyleft para uso comercial y distribución; revisar compatibilidad antes de integrar en productos propietarios.
- Métricas no verificadas: los resultados de benchmarks están marcados como `verified: false` en el model-index; proceden del autor y no han sido validados de forma independiente.
- Sin información sobre cuantizaciones, latencia ni throughput; el autor no documenta el hardware de entrenamiento ni de inferencia.
- El modelo está especializado en imágenes aéreas de drones; su rendimiento en imágenes terrestres o de otras perspectivas no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov10m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base Ultralytics/YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
