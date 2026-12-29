# dronefreak/uavdt-yolov9m

## Resumen

`dronefreak/uavdt-yolov9m` es un detector de objetos YOLOv9m (Ultralytics) ajustado por el usuario `dronefreak` sobre el conjunto de datos UAVDT, un benchmark de imágenes aéreas captadas desde drones para la detección de vehículos (coche, camión y autobús). El modelo parte de los pesos preentrenados de Ultralytics/YOLOv9 y se ha reentrenado con la receta y el pipeline de evaluación de DetectionBench, un repositorio del mismo autor que agrupa una comparativa homogénea de arquitecturas YOLO y RF-DETR sobre este dataset.

Cuenta con 20.203.201 parámetros (≈20,2 M) y unas 199,4 GFLOPs a 1024 px, lo que sitúa la carga computacional en la gama media-alta de la familia YOLOv9. Su relevancia actual es doble: por un lado, ofrece un punto de partida ya entrenado para detección de vehículos en escenarios de vigilancia con drones; por otro, forma parte de una tabla comparativa pública (model zoo de UAVDT) que permite situar el rendimiento de YOLOv9m frente a YOLO26, YOLO11, YOLOv10, YOLOv8 y RF-DETR bajo una evaluación común.

Las métricas absolutas son bajas (mAP@50 de 29,43 % en el split de test), pero el autor advierte explícitamente de que UAVDT en este régimen es un problema difícil de objetos muy pequeños (la caja mediana ocupa solo el 0,14 % del área de la imagen) y de que los números deben leerse como comparación relativa entre arquitecturas más que como evidencia de calidad de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de detección de objetos (YOLOv9, familia Ultralytics) |
| Parametros totales | 20.203.201 (≈20,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); resolución de entrada de evaluación: 1024 px |
| Tipos de cuantizacion | no disponible (solo se documenta una medición con TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (etiquetado en el Hub); el ejemplo de uso descarga `best.pt` (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un YOLOv9 de tamaño medio (`m`) en su variante de la librería Ultralytics, con 20,2 M de parámetros y 199,4 GFLOPs a 1024 px. Se parte del checkpoint oficial `Ultralytics/YOLOv9` y se hace un ajuste fino supervisado sobre las anotaciones de UAVDT (tres clases: `car`, `truck` y `bus`) mediante el flujo de DetectionBench.

La receta de entrenamiento documentada por el autor es: 30 épocas configuradas con parada temprana en la época 11 (paciencia 8), batch automático, entrada de 1024 px, optimizador AdamW con `lr = 0.0005` y semilla 0. La evaluación se realizó con `val` de Ultralytics a 1024 px, confianza 0.001 e IoU 0.7, y precisión/recall reportados en el punto de mejor F1. La latencia declarada (4,98 ms, 201 FPS) se midió sobre un motor TensorRT bf16 con batch 1 en una RTX 4070 SUPER, contabilizando solo la red y excluyendo NMS; la precisión se midió en PyTorch, no sobre el motor bf16.

Conviene destacar las características del dataset que condicionan el entrenamiento: fuerte desbalance de clases (`car` 94,6 %, `truck` 3,1 %, `bus` 2,3 %), objetos muy pequeños yalto número de fotogramas casi duplicados provenientes de 50 secuencias de vídeo (≈40,7 k imágenes etiquetadas). El split de validación se separa por secuencia, no por fotograma, para evitar fuga de datos.

## Capacidades

- Detección de objetos por caja delimitadora a partir de imágenes RGB de dron o cámara aérea.
- Tres clases de vehículo definidas en UAVDT: `car`, `truck` y `bus`.
- Detección de objetos pequeños en imágenes de alta resolución (entrada de 1024 px).
- Inferencia de un solo paso coronada por NMS; apta para conjuntos de imágenes estáticas y flujos de vídeo.
- Integración directa con la librería Ultralytics: `YOLO(...).predict(...)`.
- Exportable teóricamente a formatos de despliegue de Ultralytics (ONNX, TensorRT), aunque el autor solo documenta la medición en TensorRT bf16.
- No dispone de capacidades de lenguaje, tool calling, agentes, visión generativa ni razonamiento multimodal.

## Casos de uso

- Seguimiento de tráfico en escenarios aéreos: el modelo detecta coches, camiones y autobuses en fotogramas de dron a 1024 px, y puede encadenarse con el resto del pipeline de seguimiento de UAVDT para alimentar conteo y analítica de tráfico.
- Prototipado rápido de vigilancia aérea: gracias a la integración nativa con Ultralytics, es posible cargar `best.pt` en pocas líneas y sobreponer detecciones en un vídeo de prueba, útil para validar la idea antes de invertir en entrenamiento propio.
- Punto de partida para ajuste fino con datos propios: al venir de `Ultralytics/YOLOv9` y estar ya adaptado a imágenes aéreas, sirve como inicialización para un entrenamiento posterior sobre un conjunto propio con más clases de vehículos.
- Comparativa de arquitecturas en investigación: el modelo está publicado dentro de un model zoo con métricas homogenizadas, por lo que sirve como referencia cuantitativa al evaluar un detector propio frente a YOLO8/10/11/26 y RF-DETR en el mismo benchmark.
- Análisis de imágenes almacenadas en un archivo (post-procesado offline): lotes de imágenes de dron ya capturadas pueden procesarse sin requisitos de tiempo real, aprovechando la ventana de 1024 px para objetos pequeños.
- Extracción de estadísticas más que de localización: la detección de clases frecuentes (`car`) permite construir líneas base de conteo por imagen para estudios de ocupación o congestión en secuencias aéreas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (métricas no verificadas por el Hub):

| Metrica | Valor |
|---|---:|
| mAP@50 | 29,43 % |
| mAP@50-95 | 16,97 % |
| Precision | 35,92 % |
| Recall | 35,70 % |
| Params | 20,2 M |
| FLOPs | 199,4 G @ 1024 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red solo, sin NMS) | 4,98 ms (201 FPS) |

Resultados por clase (test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,28 % | 37,65 % |
| truck | 7,97 % | 5,16 % |
| bus | 11,03 % | 8,1 % |

Comparativa dentro del model zoo de UAVDT (misma receta y evaluación, datos declarados por el autor):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m (este modelo) | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | – |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | – |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | – |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | – |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Notas del autor sobre la tabla: el NMS de YOLOv8/9/11/26 no está incluido en la latencia; los YOLO se midieron a 1024 px y RF-DETR a 640 px; un guion indica que no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente en la información; con 20,2 M de parámetros y entradas de 1024 px, la huella está dominada por las activaciones de la red y cabe con holgura en GPUs de gama media (estimación orientativa, no oficial).
- GPU de referencia del autor: RTX 4070 SUPER (TensorRT bf16, batch 1) → 4,98 ms por imagen, 201 FPS, red sola sin NMS.
- Compatible con GPU de consumo (RTX 4070 SUPER y similares); no precisa A100/H100.
- Despliegue: el ejemplo oficial usa `huggingface_hub` + Ultralytics (`YOLO(...).predict`). El autor ha validado la exportación a TensorRT bf16; el resto de backends de Ultralytics (ONNX, llama.cpp/Ollama no aplican por ser un detector) no se documentan en la información proporcionada.
- Throughput: 201 FPS en la RTX 4070 SUPER en las condiciones señaladas; la latencia real en producción será mayor al añadir NMS y el pre/post-procesado.

## Comparativa con modelos similares

| Modelo | Params | mAP@50 UAVDT (%) | mAP@50-95 UAVDT (%) | Latencia (ms) | Licencia | Notas |
|---|---:|---:|---:|---:|---|---|
| YOLOv9m (`dronefreak/uavdt-yolov9m`) | 20,2 M | 29,43 | 16,97 | 4,98 (sin NMS) | AGPL-3.0 | Foco del artículo |
| YOLOv8m | no disponible | 31,42 | 18,80 | 4,16 | AGPL-3.0 (Ultralytics) | Mejor mAP que v9m en este benchmark |
| YOLO11m | no disponible | 30,47 | 17,71 | 3,95 | AGPL-3.0 (Ultralytics) | Más rápido que v9m |
| YOLO26m | no disponible | 33,43 | 19,56 | 4,03 | AGPL-3.0 (Ultralytics, según el zoo) | Líder en mAP dentro del zoo |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 2,43 (a 640 px) | no disponible | Mejor precisión/recall en el zoo |

Las cifras de YOLOv8m, YOLO11m, YOLO26m y RF-DETR Medium provienen del mismo model zoo de UAVDT del autor y están evaluadas con la misma receta, por lo que son comparables entre sí.

## Limitaciones y advertencias

- Clases severamente desbalanceadas: `car` concentra el 94,6 % de las cajas; `truck` (3,1 %) y `bus` (2,3 %) obtienen mAP muy bajos (7,97 % y 11,03 % en mAP@50) y están medidos sobre pocos ejemplos.
- Objetos muy pequeños: la caja mediana ocupa el 0,14 % del área de imagen; los mAP absolutos son bajos para todas las arquitecturas y los números deben interpretarse como comparación relativa, no como un detector listo para producción.
- Casi duplicación de fotogramas: las ~40,7 k imágenes etiquetadas provienen de 50 secuencias de vídeo, por lo que la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes.
- Densidad distinta por split (15,7, 28,0 y 22,7 instancias por imagen): las métricas de validación no son directamente predictivas de las de test.
- Licencia del modelo: AGPL-3.0, con las implicaciones de copyleft que esto conlleva para uso comercial en productos derivados. El dataset UAVDT se distribuye solo para investigación y no se redistribuye en el Hub.
- Estado de los benchmarks: las métricas del model-index están marcadas como `verified: false` en el Hub; la precisión se midió en PyTorch, no en el motor TensorRT bf16.
- Latencia reportada sin NMS y solo para red; la latencia efectiva en producción será superior.
- Riesgo de alucinación en el sentido clásico: no aplica (detector), pero sí existe riesgo de falsos positivos en `truck` y `bus` dado su bajo recall/mAP.
- No se documentan sesgos específicos distintos del desbalance de clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9m
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper citado en las tags (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Vídeo demo del modelo: https://huggingface.co/dronefreak/uavdt-yolov9m/resolve/main/assets/demo_banner.mp4
- Matriz de confusión: https://huggingface.co/dronefreak/uavdt-yolov9m/resolve/main/confusion_matrix_normalized.png
