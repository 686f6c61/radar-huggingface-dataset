# dronefreak/uavdt-yolo11m

## Resumen

`dronefreak/uavdt-yolo11m` es un detector de objetos YOLO11m afinado (fine-tuning) sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Benchmark), una colección de imágenes aéreas capturadas desde drones para detección de vehículos en escenarios de tráfico y vigilancia. Lo desarrolla el usuario `dronefreak` y se publica en Hugging Face con la librería Ultralytics, partiendo del modelo base `Ultralytics/YOLO11`.

El modelo resuelve la detección de objetos pequeños (vehículos: coche, camión y autobús) en imágenes aéreas de alta resolución (evaluado a 1024 px), un régimen especialmente difícil por el reducido tamaño de los objetos (la caja mediana cubre solo el 0,14 % del área de la imagen). Se entrenó con el framework DetectionBench, que unifica receta y evaluación para comparar familias de detectores.

Es relevante ahora porque forma parte de un zoo comparativo de modelos YOLO y RF-DETR evaluados bajo una misma receta sobre UAVDT, lo que permite comparar arquitecturas de forma homogénea, aunque los resultados absolutos son bajos y el modelo está pensado para investigación, no para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (red de detección de una etapa, familia Ultralytics) |
| Parametros totales | 20.101.273 (≈ 20,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`); repositorio de 0,1 GB |
| Cómputo (FLOPs) | 175,4 B a 1024 px |
| Pipeline | object-detection |
| Librería | ultralytics |
| Modelo base | Ultralytics/YOLO11 |

## Arquitectura y entrenamiento

YOLO11 es una arquitectura de detección de objetos de una sola etapa (single-stage) de la familia Ultralytics, con backbone, neck y cabeza de detección. El modelo aquí publicado es el tamaño "m" (medium) afinado sobre UAVDT. Los detalles internos de capas no se especifican en la información disponible.

El entrenamiento se realizó con el framework DetectionBench: 30 épocas (detenido en la época 14), paciencia 8, batch automático, resolución de 1024 px, optimizador AdamW con learning rate 0,0005 y semilla 0. La evaluación se hizo con la función `val` de Ultralytics (confianza 0,001, IoU 0,7) sobre el split de test a 1024 px; precisión y recall se reportan en la confianza de mejor F1.

El conjunto UAVDT presenta un fuerte desequilibrio de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras. Las imágenes provienen de 50 secuencias de vídeo (≈ 40,7 k imágenes etiquetadas), por lo que los fotogramas consecutivos son casi duplicados; el split de validación se separa por secuencia para evitar fugas. La densidad de instancias por imagen varía entre splits (15,7 en train, 28,0 en valid, 22,7 en test).

## Capacidades

- Detección de objetos en imágenes aéreas (UAV/drone) de alta resolución.
- Detección de tres clases de vehículos: `car`, `truck` y `bus`.
- Detección de objetos muy pequeños (cajas de área mediana 0,14 % de la imagen).
- Inferencia mediante la librería Ultralytics (`YOLO(...).predict(...)`).
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión multimodal ni audio.

## Casos de uso

- Vigilancia de tráfico aéreo con drones: el modelo puede detectar vehículos en fotogramas de vídeo capturados desde UAV, aprovechando su entrenamiento específico en el dominio UAVDT para localizar coches, camiones y autobuses en imágenes de 1024 px.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible (receta DetectionBench) para comparar arquitecturas YOLO y RF-DETR en el régimen de objetos diminutos.
- Análisis de densidad de tráfico en secuencias aéreas: al procesar fotogramas consecutivos de una misma secuencia, permite estimar la ocupación de vehículos en carreteras o aparcamientos vistos desde el aire.
- Benchmarking de modelos de detección: su inclusión en el zoo UAVDT permite evaluar de forma homogénea el rendimiento de YOLO11m frente a otras variantes (YOLOv8, YOLOv9, YOLOv10, YOLO26, RF-DETR) bajo la misma receta.
- Prototipado de pipelines de visión para vehículos aéreos no tripulados: integrable con Ultralytics para validar rápidamente un detector en un flujo de captura e inferencia en tiempo casi real.
- Estudio de desequilibrio de clases en detección: útil para investigar técnicas de reequilibrado o aumento de datos, dado el fuerte sesgo hacia la clase `car` (94,6 %).
- Docencia y experimentación con fine-tuning: ejemplo práctico de ajuste de un detector YOLO11m sobre un dataset aéreo con condiciones difíciles (objetos pequeños, frames correlacionados).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de UAVDT a 1024 px, `val` de Ultralytics (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 30,47 % |
| mAP@50-95 | 17,71 % |
| Precision (best-F1) | 37,7 % |
| Recall (best-F1) | 37,01 % |
| Parametros | 20,1 M |
| FLOPs | 175,4 B @ 1024 px |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| car | 72,5 | 40,21 |
| truck | 9,33 | 6,0 |
| bus | 9,58 | 6,91 |

Comparativa dentro del zoo UAVDT (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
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
| **YOLO11m** | **30,47** | **17,71** | **37,7** | **37,01** |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 20,1 M de parámetros y 175,4 B de FLOPs a 1024 px, el modelo es ligero y cabe holgadamente en GPU de consumo, aunque no se publican cifras exactas de memoria.
- GPU recomendadas: no disponible. Por tamaño (20,1 M de parámetros), es compatible con GPU de consumo tipo RTX 4090 o inferiores; no se especifican requisitos concretos.
- Cabe en GPU de consumo: sí, previsiblemente, dado el reducido número de parámetros, aunque no se aportan mediciones.
- Opciones de despliegue: librería Ultralytics (PyTorch) mediante `YOLO(...).predict(...)`; no se documentan exportaciones a otros formatos (ONNX, TensorRT, OpenVINO) en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---:|---:|---:|---:|---|
| YOLO11m (este) | 30,47 | 17,71 | 37,7 | 37,01 | AGPL-3.0 |
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | no disponible |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | no disponible |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | no disponible |

Dentro del mismo zoo UAVDT, YOLO11m queda por debajo de YOLO26m, RF-DETR Medium y YOLOv8m en mAP@50, y muy por debajo de RF-DETR en precisión y recall. No se dispone de datos comparativos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- mAP absoluto bajo (30,47 % mAP@50, 17,71 % mAP@50-95): el propio autor indica que los números deben leerse como comparación relativa entre modelos, no como detector de calidad de producción.
- Fuerte desequilibrio de clases: `car` domina con el 94,6 % de las cajas; el rendimiento en `truck` (mAP@50 9,33) y `bus` (9,58) es muy inferior y se mide sobre pocos ejemplos.
- Objetos muy pequeños: la caja mediana cubre solo el 0,14 % del área de la imagen, un régimen difícil que degrada el rendimiento de todas las arquitecturas evaluadas.
- Frames de vídeo altamente correlacionados: las ≈ 40,7 k imágenes provienen de 50 secuencias, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor de lo que sugiere el número de imágenes.
- Densidad distinta por split (15,7 en train, 28,0 en valid, 22,7 en test): las métricas de validación no predicen directamente las de test.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" y sin permiso de redistribución; el dataset no se replica y debe obtenerse de la fuente oficial, revisando sus términos antes de cualquier uso más allá de investigación.
- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de derivados; revisar compatibilidad antes de integrarlo en productos.
- Riesgo de alucinación/falsos positivos: no se reportan tasas específicas de falsos positivos; la precisión de 37,7 % implica un número considerable de detecciones incorrectas en el umbral de mejor F1.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`.
- No se documentan cuantizaciones ni formatos de exportación alternativos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11m
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de UAVDT (ECCV 2018): Du et al., "The Unmanned Aerial Vehicle Benchmark: Object Detection and Tracking" (referencia arXiv en tags: arxiv:2410.17725)
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
