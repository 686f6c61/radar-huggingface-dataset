# dronefreak/gc10det-yolov8n

## Resumen

gc10det-yolov8n es un ajuste fino de YOLOv8n (Ultralytics) realizado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de deteccion de defectos superficiales en acero laminado. El modelo detecta diez clases de defectos industriales (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes monocromas de inspeccion en linea. Su relevancia radica en que es un detector extremadamente ligero (3,2 M de parametros) que alcanza 0,44 ms de latencia en TensorRT sobre una RTX 4070 SUPER, lo que lo hace apto para inspeccion en tiempo real en entornos de fabricacion con recursos limitados.

El modelo se enmarca en el proyecto DetectionBench, que compara de forma homogenea distintas familias de detectores (YOLOv8, YOLO11, YOLO26 y RF-DETR) bajo una misma receta de entrenamiento y evaluacion sobre GC10-DET, el primer dataset de inspeccion industrial incorporado al benchmark. Esta ficha refleja resultados declarados por el autor, no verificados externamente, y con las advertencias metodologicas que el propio autor documenta (split propio, clase desbalanceada y dominio visual distinto al de escenas naturales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de objetos YOLOv8n (familia YOLOv8) |
| Parametros totales | 3.023.198 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponibles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |
| Libreria | ultralytics |
| Resolucion de entrada | 640 px (evaluacion) |
| FLOPs | 8,7 GFLOPs a 640 px |
| Latencia (TensorRT bf16, RTX 4070 SUPER, batch 1) | 0,44 ms (2256 FPS, sin NMS) |
| Total de imagenes del dataset | 2300 (1840 de entrenamiento) |
| Clases | 10 (defectos en superficie metalica) |

## Arquitectura y entrenamiento

YOLOv8n es una red neuronal convolucional de deteccion de objetos de una etapa, la variante nano de YOLOv8 (desarrollada por Ultralytics), con una arquitectura backbone-neck-head que incorpora un modulo C2f y una cabeza de deteccion sin anclas (anchor-free) con asignacion dinamica de etiquetas. Con 3,2 M de parametros y 8,7 GFLOPs a 640 px, esta variante esta disenada para inferencia de baja latencia en GPU de consumo.

El ajuste fino se realizo con la receta de DetectionBench: 180 epochs (con parada temprana en la epoca 120), paciencia 25, batch automatico, resolucion 640 px, optimizador AdamW con lr 0,001 y semilla 0. El dataset GC10-DET no define una division oficial train/valid/test; el autor crea un split determinista 80/10/10 sobre la lista de imagenes ordenada y barajada. El conjunto tiene 1.840 imagenes de entrenamiento (2.300 totales) y 10 clases, con un promedio de 1,55 instancias por imagen (mediana 1, maximo 11) y una marcada desproporcion: silk_spot supone el 24,8 % de las cajas, mientras que crease solo tiene 74 instancias (2,1 %).

## Capacidades

- Deteccion de objetos en imagenes industriales monocromas de acero laminado, con salida de cajas, clases y confianzas para 10 tipos de defecto superficial.
- Localizacion de defectos en imagenes con cajas grandes (mediana 3,48 % del area de imagen) y escenas mayoritariamente de un solo defecto (1,55 instancias por imagen).
- Inferencia de baja latencia (0,44 ms en TensorRT bf16 sobre RTX 4070 SUPER) apta para lineas de produccion en tiempo real.
- Compatible con el ecosistema Ultralytics, incluyendo el pipeline de prediccion, validacion y exportacion estandar.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo puede clasificar y localizar defectos en cada fotograma de una linea industrial de paso rapido gracias a su latencia de 0,44 ms y su reducido coste computacional (3,2 M de parametros), permitiendo su despliegue sobre GPUs de gama media en planta.
- Control de calidad automatizado en manufactura: integrar el detector en el pipeline de produccion para rechazar o marcar piezas con defectos como rolled_pit, punching_hole o welding_line antes de pasar a la siguiente fase, reduciendo el coste de inspeccion manual.
- Monitorizacion de superficies metalicas en tiempo real: desplegarlo en camaras line-scan junto con NMS y postprocesado para emitir alertas de defectos cuando la confianza supera un umbral configurable (por ejemplo, conf=0,25 en el ejemplo de la model card).
- Prototipado y evaluacion de pipelines de inspeccion industrial: sirve como baseline ligero y reproducible dentro de DetectionBench para comparar contra detectores mas pesados (RF-DETR, YOLO26, YOLO11) bajo la misma receta de evaluacion.
- Seleccion de modelos en entornos embebidos o edge: al ser la variante nano con solo 3,2 M de parametros, puede compararse con alternativas para elegir el detector que mejor ajuste entre precision (mAP@50 de 73,25 %) y recursos disponibles.
- Investigacion en defectos superficiales de dominio industrial: permite reproducir el split determinista 80/10/10 y el protocolo de evaluacion (conf 0,001, IoU 0,7) para experiments controlados sobre GC10-DET y como base para comparar con otras familias.
- Filtrado previo en sistemas de inspeccion visual: usar el modelo como etapa de primer nivel para descartar imagenes sin defectos y derivar las dudosas a un modelo mayor o a revision humana, aprovechando su bajo coste por inferencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), test split a 640 px, Ultralytics `val` con conf 0,001 e IoU 0,7; precision/recall medidos en el mejor punto de F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 73,25 |
| mAP@50-95 | 38,74 |
| Precision | 67,99 |
| Recall | 70,87 |
| Parametros | 3,2 M |
| FLOPs | 8,7 B a 640 px |
| Latencia (TensorRT bf16, RTX 4070 SUPER, batch 1, sin NMS) | 0,44 ms (2256 FPS) |

Comparativa del zoo GC10-DET del autor (misma receta y evaluacion; latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n (este modelo) | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,8 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,2 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 32,63 | 13,23 |
| crescent_gap | 96,78 | 61,17 |
| inclusion | 40,45 | 9,81 |
| oil_spot | 47,72 | 21,42 |
| punching_hole | 90,23 | 49,13 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 54,39 | 19,51 |
| waist_folding | 94,14 | 56,46 |
| water_spot | 87,65 | 57,78 |
| welding_line | 89,01 | 29,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra explicita en la informacion proporcionada; con 3,2 M de parametros el modelo pesa pocos MB en precision completa y es apto para GPUs de gama de entrada y embebidas.
- GPU recomendada segun el autor: RTX 4070 SUPER (donde se midio la latencia reportada de 0,44 ms en TensorRT bf16).
- Cabe en GPU de consumo: si; el perfil nano (3,2 M de parametros) permite inferencia a 640 px en tarjetas de gama de entrada y media.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16 segun los datos del autor; el resto de backends (vLLM, llama.cpp, Ollama, TGI) no son aplicables a un detector de vision.
- Latencia y throughput: 0,44 ms y 2256 FPS (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS).
- Nota importante: la precision se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 1,64 | no disponible | no disponible | zoo DetectionBench |
| YOLO26n | 74,25 | 38,31 | 0,53 | no disponible | no disponible | zoo DetectionBench |
| YOLOv8n (este modelo) | 73,25 | 38,74 | 0,44 | 3,2 M | AGPL-3.0 | Hugging Face + DetectionBench |
| YOLO11n | 70,44 | 40,09 | 0,48 | no disponible | no disponible | zoo DetectionBench |
| RF-DETR Nano | 70,17 | 38,06 | 1,2 | no disponible | no disponible | zoo DetectionBench |

Lectura: el modelo lidera en latencia (0,44 ms) con un mAP@50 intermedio (73,25) frente a RF-DETR Small (76,07 con 1,64 ms) y YOLO26n (74,25 con 0,53 ms). Las cifras de parametros y licencia de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Split no oficial: GC10-DET no define division train/valid/test; el autor crea un split determinista 80/10/10 sobre la lista ordenada y barajada, por lo que los resultados no son comparables con los de un paper que use otra division.
- Dataset pequeno: 1.840 imagenes de entrenamiento (2.300 totales) y 10 clases; las puntuaciones absolutas son mas sensibles al split concreto y las clases mas raras tienen puntuaciones ruidosas.
- Desbalance severo de clases: silk_spot concentra el 24,8 % de las cajas, mientras que crease tiene solo 74 instancias (2,1 %) en todo el conjunto; su puntuacion (mAP@50 de 32,63 y mAP@50-95 de 13,23) se mide sobre muy pocos ejemplos.
- Escenas dispersas y con un solo defecto: 1,55 instancias por imagen de media (mediana 1, maximo 11); es una tarea de localizacion de cajas grandes (mediana 3,48 % del area) y no de deteccion densa o de objetos pequenos.
- Dominio visual distinto: GC10-DET son imagenes monocromas de inspeccion industrial en linea, no escenas naturales; los resultados no dicen nada sobre el rendimiento en deteccion exterior o natural y viceversa.
- Restriccion de licencia: AGPL-3.0 implica obligaciones de copyleft en red si se ofrece como servicio; revisar compatibilidad para uso comercial cerrado antes de produccion.
- Riesgo de alucinacion aplicable a deteccion: falsos positivos y falsos negativos; precision de 67,99 % y recall de 70,87 % en el mejor punto de F1, por lo que el umbral de confianza debe ajustarse por caso de uso.
- Caveat de evaluacion: la precision se midio en PyTorch, no sobre el motor TensorRT bf16; la latencia se midio solo sobre la red, sin NMS.
- Sin datos de cuantizacion (FP16/INT8/GGUF/ONNX) publicados en la informacion proporcionada para este checkpoint.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, tool calling ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper GC10-DET (Lv et al., 2020): https://doi.org/10.3390/s20061562
