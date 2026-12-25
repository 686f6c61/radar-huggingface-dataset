# dronefreak/uavdt-yolov9s

## Resumen

`dronefreak/uavdt-yolov9s` es un detector de objetos YOLOv9s (familia Ultralytics) ajustado con el enfoque de DetectionBench sobre el conjunto de datos UAVDT para detección de vehículos en imágenes aéreas capturadas desde drones. Lo publica el usuario dronefreak y está pensado para tareas de vigilancia de tráfico y detección de objetos pequeños en entornos UAV.

El modelo tiene 7,3 millones de parámetros y un coste computacional de 70,7 GFLOPs a resolución de 1024 píxeles. Está orientado a la detección de tres clases: coche, camión y autobús. Su relevancia práctica radica en que forma parte de un zoo de modelos comparados bajo una receta y evaluación homogéneas (DetectionBench), lo que permite comparar YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR sobre los mismos datos, algo poco habitual en el ámbito de detección aérea.

Los resultados no son de calidad de producción: mAP@50 de 31,82 % y mAP@50-95 de 18,71 % en el split de test, con un rendimiento muy bajo en las clases minoritarias (camión y autobús). Aun así, es un punto de referencia útil para investigadores que necesiten una línea base ligera y de baja latencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv9s (familia Ultralytics), red de detección tipo convolutional/anchor-free de una etapa, base Ultralytics/YOLOv9 |
| Parámetros totales | 7.319.353 (7,3 M) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantización | No disponible en la información proporcionada; el autor reporta latencia con motor TensorRT en bf16 |
| Idiomas soportados | No disponible (modelo de detección de objetos; clases: coche, camión, autobús) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y pesos PyTorch (`best.pt`, según el ejemplo de inferencia con Ultralytics) |

## Arquitectura y entrenamiento

YOLOv9s es un detector de una etapa basado en la arquitectura YOLOv9 con las mejoras propias de la implementación de Ultralytics. El modelo ofrece al reusar los pesos base de Ultralytics/YOLOv9, que se ajustan al conjunto UAVDT mediante la receta de DetectionBench. El coste computacional reportado es de 70,7 GFLOPs a 1024 píxeles, lo que indica que la inferencia se realiza sobre imágenes de resolución alta, habitual en detección aérea con objetos pequeños.

El ajuste se realizó durante un máximo de 30 épocas (detenido en la época 15 con paciencia 8), con batch automático, resolución de 1024 px, optimizador AdamW con tasa de aprendizaje de 0,0005 y semilla 0. No se documenta el volumen total de tokens ni datos de RLHF/DPO, dado que es un modelo de visión supervisado. El conjunto UAVDT contiene aproximadamente 40,7 mil imágenes etiquetadas procedentes de 50 secuencias de vídeo, con una profunda desproporción entre clases (coche 94,6 %, camión 3,1 %, autobús 2,3 %) y objetos muy pequeños (mediana del área de caja 0,14 % de la imagen).

## Capacidades

- Detección de objetos en imágenes aéreas o de dron con las clases coche, camión y autobús.
- Detección de objetos pequeños en resoluciones altas (entrenado/evaluado a 1024 px).
- Inferencia con la librería Ultralytics (`YOLO.predict`) a partir de `best.pt`.
- Despliegue con exportación a TensorRT (latencia reportada en bf16).
- No es un modelo multimodal: no genera texto, no tiene modo thinking, no realiza tool calling ni razonamiento multi-step, y no soporta visión más allá de la detección de cajas.
- No se ha documentado soporte multilingüe (irrelevante en un detector).

## Casos de uso

- Vigilancia de tráfico aéreo con drones: el modelo puede procesar fotogramas de un vídeo UAV y detectar coches, camiones y autobuses para estimar densidad de tráfico o contar vehículos en carreteras, aprovechando su bajo coste computacional.
- Análisis de vídeo pregrabado en plataformas de investigación: la latencia reportada (2,35 ms por fotograma con TensorRT en una RTX 4070 SUPER sin NMS) permite procesar secuencias largas offline para extraer métricas agregadas.
- Línea base para investigación en detección de objetos pequeños: las métricas publicadas y la receta homogénea de DetectionBench sirven como referencia reproducible al proponer nuevos detectores en el régimen aéreo.
- Prototipado de sistemas de alerta temprana en vías interurbanas: integrando el detector con lógica de postprocesado por clases, puede alertarse ante presencia de camiones o autobuses en zonas restringidas, siempre con validación previa.
- Evaluación comparativa de familias YOLO/RF-DETR: el usuario puede replicar la receta y medir la mejora que supondría cambiar de YOLOv9s a alternativas más precisas como YOLO26s o RF-DETR Nano según la tabla del zoo.
- Despliegue en edge con presupuesto de cómputo reducido: con 7,3 M de parámetros y posibilidad de exportación a TensorRT o formatos más ligeros, puede integrarse en hardware embarcado de drones o estaciones base para filtrar fotogramas candidatos antes de un análisis más costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de UAVDT (Ultralytics `val`, conf 0,001, IoU 0,7; precisión y recall al mejor F1):

| Métrica | Valor |
|---|---|
| mAP@50 | 31,82 % |
| mAP@50-95 | 18,71 % |
| Precision | 39,83 % |
| Recall | 38,12 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 2,35 ms (426 FPS) |

Por clase sobre el test split:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,93 | 40,38 |
| truck | 9,73 | 6,34 |
| bus | 12,80 | 9,42 |

Comparativa del zoo UAVDT (Métricas y latencia reportadas por el autor; YOLO a 1024 px, RF-DETR a 640 px; latencia sin NMS para YOLOv8/9/11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| **YOLOv9s** | **31,82** | **18,71** | **39,83** | **38,12** | **2,35** |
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

## Requisitos de hardware

- VRAM estimada: no disponible explícitamente; con 7,3 M de parámetros y entrada a 1024 px, la inferencia cabe holgadamente en GPUs de consumo (menos de 2 GB de pesos en fp32, aproximadamente 1-2 GB de activaciones a 1024 px, estimación orientativa).
- GPU recomendadas: RTX 4070 SUPER (el autor reporta 2,35 ms con TensorRT bf16 sin incluir NMS); GPUs superiores como RTX 4090, A100 o H100 reducirían aún más la latencia. También es viable en GPUs de gama media (RTX 3060, RTX 4060) y en hardware embarcado modesto.
- Cabe en GPU de consumo: sí, con margen amplio; también en placas como Jetson (si se exporta a TensorRT).
- Opciones de despliegue: Ultralytics (PyTorch), exportación a TensorRT (probado por el autor en bf16), y en principio ONNX/OpenVINO mediante las utilidades de Ultralytics (no verificados en la ficha).
- Latencia y throughput: 2,35 ms por imagen a 1024 px (426 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, sólo red (sin NMS).

## Comparativa con modelos similares

Alternativas directas dentro del mismo zoo UAVDT:

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **YOLOv9s (este modelo)** | 31,82 | 18,71 | 2,35 | AGPL-3.0 | Hugging Face, descarga pública |
| YOLO26s | 32,98 | 19,61 | 1,79 | AGPL-3.0 (según Ultralytics) | según zoo del autor |
| RF-DETR Nano | 32,78 | 20,31 | 2,31 | no documentada aquí | según zoo del autor |
| YOLOv8m | 31,42 | 18,80 | 4,16 | AGPL-3.0 (según Ultralytics) | disponible en zoo |
| YOLO11s | 29,10 | 17,16 | 1,69 | AGPL-3.0 (según Ultralytics) | disponible en zoo |

YOLOv9s queda por debajo en precisión de YOLO26s y RF-DETR Nano (que además son más rápidos), y sólo ligeramente por encima de YOLOv8m; frente a YOLO11s mejora el mAP a costa de algo más de latencia. La comparativa debe tomarse como referencia relativa, según advierte el propio autor, no como calidad absoluta.

## Limitaciones y advertencias

- Desequilibrio severo de clases: coche supone el 94,6 % de las cajas etiquetadas; camión (3,1 %) y autobús (2,3 %) tienen métricas muy bajas (mAP@50 de 9,7 y 12,8 respectivamente) y poca muestra de evaluación.
- Régimen de objetos muy pequeños: la mediana del área de caja es 0,14 % de la imagen, con mAP absolutos bajos; los números sirven para comparar modelos, no como detector de calidad de producción.
- Frames derivados de vídeo con alta correlación: las ~40,7 mil imágenes provienen de 50 secuencias, por lo que la diversidad efectiva es mucho menor de lo que sugiere el recuento; puede haber sobreajuste a las secuencias concretas.
- Densidad distinta por split (15,7 instancias/imagen en train, 28,0 en valid, 22,7 en test): las métricas de validación no son predictoras directas de test.
- Licencia AGPL-3.0: restringe el uso comercial en productos propietarios si no se libera el código derivado; revisar antes de integrar en producción.
- Datos con restricciones: UAVDT se distribuye "for research purpose only" sin permiso de redistribución; el conjunto no se replica en el repositorio y debe obtenerse de la fuente oficial.
- Riesgo de alucinación: en detección se traduce en falsos positivos y detecciones espurias sobre objetos pequeños o en condiciones de baja visibilidad; sin NMS incluida en la latencia reportada, el coste real de inferencia en un pipeline es algo mayor.
- No se documentan sesgos demográficos ni de dominio (cámaras, altitud, climatología), pero el entrenamiento en UAVDT implica un dominio muy concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9s
- Dataset UAVDT (autor): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper referenciado (arXiv:2402.13616): https://arxiv.org/abs/2402.13616
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Recursos del repositorio (ejemplo): https://huggingface.co/dronefreak/uavdt-yolov9s/resolve/main/assets/demo_banner.mp4
