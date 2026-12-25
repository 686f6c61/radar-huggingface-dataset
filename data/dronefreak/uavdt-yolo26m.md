# dronefreak/uavdt-yolo26m

## Resumen

`dronefreak/uavdt-yolo26m` es un detector de objetos de la familia YOLO26, en su variante mediana (M), ajustado por el autor `dronefreak` sobre el conjunto de datos UAVDT (imágenes aéreas capturadas desde drones) mediante el pipeline y framework de evaluación DetectionBench. El modelo base es Ultralytics/YOLO26, de arquitectura YOLO de una sola etapa con detección libre de NMS, y resuelve la tarea de detección de vehículos (coche, camión y autobús) en escenas aéreas con objetos muy pequeños.

El resultado es un checkpoint de 21,8 millones de parámetros entrenado durante 30 épocas (parada temprana en la 11), a 1024 px y con AdamW a tasa de aprendizaje 5e-4. En el split de test de UAVDT obtiene un mAP@50 del 33,43 % y un mAP@50-95 del 19,56 %, cifras que lo sitúan en la cabeza de la tabla comparativa del propio autor frente a otros detectores YOLO y RF-DETR evaluados con la misma receta.

Su relevancia radica en que pone a disposición de la comunidad de visión por computador un detector especializado en el régimen difícil de objetos aéreos diminutos (la caja mediana cubre solo el 0,14 % del área de la imagen) con latencia de 4,03 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, lo cual facilita prototipos de vigilancia de tráfico con drones y sirve de línea base reproducible en DetectionBench.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detección de objetos de una etapa, libre de NMS) |
| Parametros totales | 21.833.706 (21,9 M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se documenta evaluación con motor TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; tambien se distribuye `best.pt` (PyTorch) |

Otros metadatos relevantes: 193,0 GFLOPs a 1024 px, tamaño del repositorio 0,1 GB, biblioteca `ultralytics`, pipeline `object-detection`, conjunto de datos de entrenamiento `dronefreak/UAVDT`.

## Arquitectura y entrenamiento

El modelo es un fine-tuning de Ultralytics/YOLO26 en su variante mediana. Se trata de un detector de objetos de una sola etapa basado en la familia YOLO, con eliminación de NMS en el estándar YOLO26, lo que reduce la latencia de postprocesado. La entrada se procesa a 1024 px de resolución, coherente con la naturaleza de objetos pequeños del dominio aéreo.

El ajuste se realizó con el framework DetectionBench sobre el dataset UAVDT. El autoinforme indica 30 épocas planificadas con `patience` de 8 (parada efectiva en la época 11), batch automático, AdamW con tasa de aprendizaje 0,0005 y semilla 0. El pipeline no indica métodos de refuerzo por retroalimentación ni destilación: se trata de entrenamiento supervisado de detección con cajas etiquetadas en tres clases (car, truck, bus). El dataset contiene aproximadamente 40,7k imágenes etiquetadas, procedentes de 50 secuencias de vídeo; las 50 secuencias de UAVDT solo dedicadas a seguimiento se excluyeron. El split de validación se separó por secuencia (no por fotograma) para evitar fugas de datos.

## Capacidades

- Detección de objetos de las clases `car`, `truck` y `bus` en imágenes aéreas capturadas desde dron.
- Detección en régimen de objetos muy pequeños (la caja mediana ocupa 0,14 % del área de la imagen; media 0,26 %).
- Inferencia a alta resolución (1024 px) para máxima recuperación de objetos diminutos.
- Detección libre de NMS en el estándar YOLO26, lo que simplifica el postprocesado.
- Integración directa con la biblioteca Ultralytics (`YOLO(...).predict(...)`) y con `huggingface_hub`.
- Exportación a motores TensorRT bf16 (el autor reporta 4,03 ms/imagen a batch 1 en RTX 4070 SUPER).
- Soporte de inferencia por lotes vía la API de Ultralytics (la velocidad citada es con batch 1).
- No soporta visión de imagen general ni generación de texto: es exclusivamente detectora; no hay tool calling, razonamiento multi-paso ni capacidades multilingües en sentido de chat.

## Casos de uso

- Vigilancia de tráfico con drones: detección de coches, camiones y autobuses en fotogramas de vídeo aéreo a 1024 px, aprovechando la baja latencia (4,03 ms/imagen) para procesar en tiempo real flujos de aeronaves no tripuladas.
- Estimación de densidad y ocupación viaria: contar instancias de vehículos por fotograma o por parcela de carretera, contando con que el régimen de objetos pequeños es exigente y las métricas absolutas son bajas.
- Investigación en detección aérea: línea base reproducible para comparar métodos propios contra YOLO26, RF-DETR y modelos YOLOv8/v9/v10/v11 bajo la misma receta de DetectionBench.
- Pipelines de monitorización de parking y carriles en aeropuertos o recintos industriales: la clase `car` domina el dataset y es donde el modelo alcanza su mejor rendimiento (mAP@50 de 73,75 %), lo que lo hace adecuado para aplicaciones centradas en coches.
- Detección de vehículos pesados en autovías: aunque `truck` y `bus` tienen clases minoritarias, el modelo puede integrarse en un sistema de alertas que combine estas detecciones con reglas de negocio y revisión humana.
- Benchmarking de hardware y optimización de exportación a TensorRT: puesto que el autor documenta la latencia en RTX 4070 SUPER con motor bf16, el checkpoint es útil como ejemplo reproducible para medir throughput y latencia en otras GPU.
- Aprendizaje y docencia en visión por computador: el modelo más su dataset y el framework DetectionBench ofrecen un caso de estudio completo de entrenamiento, evaluación y análisis por clase con desbalance extremo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (Ultralytics `val`, confianza 0,001, IoU 0,7; precisión y recall al mejor F1; latencia con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y a 1024 px para YOLO):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 33,43 |
| mAP@50-95 (%) | 19,56 |
| Precision (%) | 38,14 |
| Recall (%) | 39,84 |
| Latencia (ms) | 4,03 |
| FPS | 248 |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 73,75 | 40,42 |
| truck | 12,67 | 8,12 |
| bus | 13,88 | 10,14 |

Nota del autor: la precisión y el recall se miden en PyTorch, no sobre el motor bf16; la latencia corresponde al motor bf16 y no incluye NMS porque YOLO26 es libre de NMS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 21,9 M de parámetros el peso en FP16 ronda decenas de MB, pero no se publica una estimación oficial.
- GPU recomendada por el autor para las métricas: RTX 4070 SUPER, con motor TensorRT bf16 y batch 1.
- Compatibilidad con GPU de consumo: el modelo es pequeño (21,9 M parámetros) y el autor ha medido en una GPU de consumo; el detalle de compatibilidad con otras tarjetas no se documenta.
- Opciones de despliegue: la API de Ultralytics (`Ultralytics/YOLO26`) permite exportación a TensorRT; la información disponible cita el motor TensorRT bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de detección.
- Latencia y throughput estimados: 4,03 ms por imagen (≈248 FPS) a batch 1 con TensorRT bf16 en RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

Tabla del propio autor con todos los modelos evaluados con la misma receta de DetectionBench sobre el split de test de UAVDT (latencia TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO a 1024 px y RF-DETR a 640 px; la latencia de YOLOv8, YOLOv9 y YOLO11 no incluye NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO26m (este modelo)** | **33,43** | **19,56** | **38,14** | **39,84** | **4,03** |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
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

Notas del autor sobre la comparativa: el guion significa no medido; la precisión y el recall en RF-DETR son sustancialmente más altos porque el marco de RF-DETR usa otro criterio de confianza (best-F1) frente al de ultralytics. Aunque YOLO26m lidera en mAP@50, RF-DETR Medium supera en mAP@50-95 y en precisión/recall, y YOLO26s ofrece un mAP@50 cercano con menor latencia (1,79 ms).

## Limitaciones y advertencias

- Desbalance extremo de clases: `car` representa el 94,6 % de las cajas anotadas, mientras que `truck` (3,1 %) y `bus` (2,3 %) son raras. Los resultados sobre las clases minoritarias (mAP@50 de 12,67 % y 13,88 %) se miden sobre muy pocos ejemplos y son poco fiables.
- Régimen de objetos muy pequeños: la caja mediana ocupa 0,14 % del área de la imagen (media 0,26 %); todos los modelos de la comparativa muestran mAP absolutos bajos, por lo que los números deben leerse como comparación relativa y no como calidad de producción.
- Fotogramas correlacionados: las ~40,7k imágenes etiquetadas proceden de 50 secuencias de vídeo, con fotogramas consecutivos casi idénticos; la diversidad efectiva es mucho menor de lo que sugiere el recuento. El split de validación se hizo por secuencia para evitar fugas.
- Densidad distinta por split: 15,7 instancias/imagen en entrenamiento, 28,0 en validación y 22,7 en test, lo que impide extrapolar directamente las métricas de validación al test.
- Datos solo para investigación: UAVDT se distribuye «for research purpose only» sin permiso de redistribución; el autor no replica el dataset y remite a la fuente oficial. El uso comercial de los datos y de modelos derivados debe revisarse legalmente.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes; para uso comercial propietario debe evaluarse la compatibilidad con un producto cerrado.
- Riesgo de sobreajuste a la receta y al dominio UAVDT: el checkpoint se entrenó con una receta fija (30 épocas, parada temprana en 11) y en el dominio concreto de drones; no hay evidencia publicada de generalización a otras plataformas, altitudes o condiciones meteorológicas.
- Sin verificación externa de los resultados: todas las métricas están marcadas como no verificadas (`verified: false`) en el model-index del autor.
- Riesgo de alucinación en detección: en escenas con objetos muy pequeños y clases raras, el modelo puede confundir o ignorar camiones y autobuses ocultos por la baja resolución de los objetos.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo26m
- Dataset utilizado: https://huggingface.co/datasets/dronefreak/UAVDT
- Framework de evaluación DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Demo en vídeo (assets del repositorio): https://huggingface.co/dronefreak/uavdt-yolo26m/resolve/main/assets/demo_banner.mp4
- Referencia arXiv indicada en los tags: arxiv:2606.03748
