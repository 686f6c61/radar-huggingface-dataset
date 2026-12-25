# dronefreak/uavdt-yolov8l

## Resumen

uavdt-yolov8l es un detector de objetos YOLOv8l (variante *large*) afinado por el usuario dronefreak sobre el conjunto de datos UAVDT, especializado en imágenes aéreas captadas por drones. Se trata de un fino-tuned de Ultralytics/YOLOv8 con 43,68 millones de parámetros, orientado a la detección de vehículos (coche, camión y autobús) en escenarios de tráfico y vigilancia aérea. El modelo se distribuye en formato PyTorch/safetensors y se integra con la librería `ultralytics`.

El interés de esta ficha reside en que documenta un caso de uso muy concreto (detección de objetos pequeños en vídeo aéreo) y aporta una evaluación comparativa dentro del *zoo* UAVDT del autor, lo que permite contextualizar el rendimiento de YOLOv8l frente a alternativas como YOLO26, YOLO11, YOLOv9, YOLOv10 y RF-DETR. Los resultados absolutos son bajos (mAP@50 de 28,86 %), consecuencia directa de la naturaleza del dataset: objetos diminutos (box mediana del 0,14 % del área de imagen) y un fuerte desequilibrio de clases (`car` concentra el 94,6 % de las cajas anotadas).

El modelo es útil como referencia metodológica y como punto de partida para experimentos de detección aérea, pero el propio autor advierte de que los números deben leerse como comparativa relativa entre arquitecturas y no como calidad de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (detector de objetos de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 43.678.617 (metadatos del Hub); 46,5 M segun la model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por objetos; ventana espacial de inferencia a 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), libreria `ultralytics` |
| Pipeline | object-detection |
| Tamano del repo | 0,2 GB |
| FLOPs | 397,1B @ 1024 px |
| Clases detectadas | car, truck, bus |

## Arquitectura y entrenamiento

YOLOv8l es un detector de una etapa con columna vertebral tipo CSPDarknet/C2f, cuello PAN-FPN y cabeza desacoplada (anchor-free) con asignación de etiquetas dinámica. El modelo parte de los pesos preentrenados Ultralytics/YOLOv8 y se afina sobre el dataset UAVDT mediante el recetario de DetectionBench.

El entrenamiento se realizó durante 30 épocas (con parada temprana en la época 10), lote de 16, resolución de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El dataset contiene aproximadamente 40,7 mil imágenes etiquetadas provenientes de 50 secuencias de vídeo, con 15,7 instancias/imagen en entrenamiento, 28,0 en validación y 22,7 en test; la validación se separó por secuencia para evitar fuga de información. No se indica uso de técnicas de alineación como RLHF o DPO, algo esperable en un modelo de detección y no de lenguaje. La evaluación de latencia se hizo con TensorRT bf16, batch 1, en una RTX 4070 SUPER, midiendo solo la red (sin NMS).

## Capacidades

- Detección de objetos en imágenes aéreas de dron con tres clases: `car`, `truck` y `bus`.
- Detección de objetos muy pequeños (box mediana del 0,14 % del área de imagen).
- Inferencia sobre fotogramas de vídeo aéreo y de vigilancia de tráfico.
- Integración directa con `ultralytics` para entrenamiento, validación y predicción.
- Exportación a formatos acelerados compatibles con Ultralytics (TensorRT, entre otros) para despliegue.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de visión.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo puede procesar fotogramas de vídeo grabado por dron a 1024 px y localizar coches, camiones y autobuses; su latencia medida de 7,47 ms (134 FPS en RTX 4070 SUPER con TensorRT bf16) lo hace viable para análisis casi en tiempo real de clips.
- Análisis post-hoc de vuelos: integrar la inferencia en un pipeline que recorra secuencias UAVDT o vídeos propios para contar y localizar vehículos por fotograma, aprovechando la API de `ultralytics`.
- Línea base de investigación en detección aérea: sirve como punto de partida reproducible para comparar contra YOLO26, YOLO11, YOLOv9 o RF-DETR en el mismo recetario de DetectionBench.
- Experimentación con clases minoritarias: `truck` (3,1 %) y `bus` (2,3 %) son clases raras; el modelo y su matriz de confusión son útiles para estudiar técnicas de rebalanceo o aumento de datos en regimenes de desequilibrio severo.
- Prototipado rápido de detección aérea: descargar `best.pt` desde el Hub y ejecutar `model.predict("image.jpg", conf=0.25)` permite obtener detecciones básicas en minutos sin reentrenamiento.
- Comparación de compresión y exportación: al ser un YOLOv8l estándar, permite medir el efecto de cuantización y de TensorRT bf16 sobre la precisión (la model card aclara que la precisión se midió en PyTorch, no en el motor bf16).
- Evaluación de infraestructura: por su FLOPs (397,1B a 1024 px) y su consumo de VRAM, es un candidato para pruebas de capacidad en GPUs consumer antes de escalar a modelos más grandes.

## Benchmarks y rendimiento

Resultados oficiales declarados por el autor en la model card (test split de UAVDT a 1024 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precisión/recall en el mejor F1; latencia TensorRT bf16 en RTX 4070 SUPER, batch 1, sin NMS):

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 28,86 |
| mAP@50-95 (%) | 17,27 |
| Precision (%) | 38,33 |
| Recall (%) | 32,86 |
| Parametros | 46,5 M |
| FLOPs | 397,1B @ 1024 px |
| Latencia | 7,47 ms (134 FPS) |

Comparativa dentro del zoo UAVDT del autor (mismo recetario DetectionBench, mismos ejes de evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| **YOLOv8l (este modelo)** | **28,86** | **17,27** | **38,33** | **32,86** | **7,47** |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Resultados por clase del propio modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 68,82 | 39,48 |
| truck | 11,53 | 7,5 |
| bus | 6,23 | 4,83 |

Notas de la model card: la latencia de YOLOv8, YOLOv9 y YOLO11 no incluye NMS; YOLO se evalua a 1024 px y RF-DETR a 640 px; la precisión se midio en PyTorch, no sobre el motor bf16; los resultados no están verificados (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 46,5 M de parametros y 397,1B FLOPs a 1024 px, el modelo cabe holgadamente en GPUs consumer, aunque no se publican cifras de memoria.
- GPU de referencia del autor: NVIDIA RTX 4070 SUPER (medicion de latencia con TensorRT bf16).
- Cabe en GPU consumer: si, con los datos disponibles la RTX 4070 SUPER lo ejecuta a 7,47 ms por imagen (134 FPS) en batch 1 sin NMS.
- Opciones de despliegue: `ultralytics` (PyTorch), exportacion a TensorRT bf16 (formato usado en la medicion); no se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un detector.
- Latencia y throughput estimados: 7,47 ms por inferencia y 134 FPS en RTX 4070 SUPER, TensorRT bf16, batch 1, solo red.
- Resolucion de inferencia recomendada: 1024 px (coherente con el entrenamiento).

## Comparativa con modelos similares

Modelos del mismo zoo UAVDT, todos afinados con el mismo recetario DetectionBench:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLOv8l (este) | 46,5 M | 28,86 | 17,27 | 7,47 | AGPL-3.0 | Hugging Face |
| YOLO26m | no disponible | 33,43 | 19,56 | 4,03 | no disponible | zoo del autor (enlace en la model card) |
| RF-DETR Medium | no disponible | 33,28 | 20,54 | 2,43 | no disponible | zoo del autor |
| YOLOv8m | no disponible | 31,42 | 18,8 | 4,16 | AGPL-3.0 (por derivar de YOLOv8) | zoo del autor |
| YOLO11m | no disponible | 30,47 | 17,71 | 3,95 | no disponible | zoo del autor |

Observaciones: YOLOv8l queda por debajo en mAP@50 frente a YOLO26m, RF-DETR Medium, YOLOv8m y YOLO11m, que además son mas rapidos en latencia. Frente a YOLOv8x (30,47 mAP@50, 11,71 ms) y YOLOv11l (28,64 mAP@50, 5,11 ms), el modelo solo supera ligeramente a YOLO11l. La precision/recall del zoo no son directamente comparables entre familias porque cada framework usa su propia convencion de mejor F1.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` supone el 94,6 % de las cajas anotadas, mientras `truck` (3,1 %) y `bus` (2,3 %) son raras; el rendimiento en esas clases es muy bajo (mAP@50 de 11,53 y 6,23, respectivamente) y se mide sobre pocos ejemplos.
- Objetos muy pequeños: la caja mediana cubre solo el 0,14 % del area de imagen (media 0,26 %), lo que implica un regimen dificil y hace que el mAP absoluto sea bajo (28,86 %); los numeros deben leerse como comparativa relativa, no como calidad de produccion.
- Fuga y correlacion de datos: las ~40,7 mil imagenes provienen de 50 secuencias de vídeo, por lo que fotogramas consecutivos son casi duplicados; la validacion se separo por secuencia, pero la diversidad efectiva es mucho menor que el conteo de imagenes.
- Densidad distinta por split: 15,7 instancias/imagen en entrenamiento, 28,0 en validacion y 22,7 en test, de modo que las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft en servicios en red; no es adecuada para uso comercial cerrado sin revisar obligaciones.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" y sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial; esto condiciona el uso en produccion.
- Clases limitadas: solo detecta `car`, `truck` y `bus`; no cubre peatones, bicicletas u otras categorias habituales en aéreas.
- Riesgo de alucinacion: en deteccion se traduce en falsos positivos y confianza mal calibrada, especialmente con `truck` y `bus`; la precision es del 38,33 %.
- La model card no indica un umbral de confianza recomendado de producción; la precision/recall se miden en el mejor F1 y los benchmarks no están verificados.
- Evaluacion con `conf 0.001` e `IoU 0.7`, muy permisiva; los numeros no equivalen a tiempos reales con configuracion de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8l
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Ultralytics/YOLOv8
- Demo visual: https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/uavdt-yolov8l/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: confusion_matrix_normalized.png (en el repositorio del modelo)
