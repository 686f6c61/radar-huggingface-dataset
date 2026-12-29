# dronefreak/rdd2022-rfdetr-nano

## Resumen

`dronefreak/rdd2022-rfdetr-nano` es un modelo de detección de objetos especializado en daños en la calzada (grietas longitudinales, transversales, tipo cocodrilo y baches), obtenido mediante fine-tuning de `Roboflow/rf-detr-nano` sobre el conjunto de datos RDD2022. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, una receta y banco de evaluación comunes para comparar arquitecturas de detección sobre el mismo dato.

El modelo resuelve la inspección automática de firmes mediante visión por computador: recibe una imagen de carretera y devuelve cajas delimitadoras con la clase de daño correspondiente. Su relevancia práctica radica en que ofrece cifras de detección competitivas con solo 30,5 M de parámetros y una latencia de red de 1,21 ms en TensorRT bf16 sobre una RTX 4070 SUPER, lo que lo sitúa en el rango de despliegue en tiempo real sobre hardware de gama media, incluso embarcado en vehículos o drones.

Arquitectura RF-DETR (Real-Time Detection Transformer) en su variante Nano, entrenada a 384 píxeles de resolución de entrada con una taxonomía de cuatro clases. Los pesos se distribuyen bajo licencia Apache 2.0, aunque los datos de origen RDD2022 están bajo CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (Real-Time Detection Transformer, familia DETR con backbone DINOv2) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada de 384 px) |
| Tipos de cuantizacion | bf16 (motor TensorRT usado para medir latencia); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible (tarea de visión, sin componente de lenguaje) |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento CC BY-SA 4.0 |
| Formato de pesos | safetensors y checkpoint `.pth` (PyTorch); biblioteca `rfdetr` |

## Arquitectura y entrenamiento

El modelo es un detector de la familia DETR en tiempo real: transformador de detección con asignación bipartita de cajas que no requiere supresión no máxima (NMS) en inferencia. La variante Nano emplea un backbone derivado de DINOv2 y una entrada de 384 píxeles. El autor indica que el modelo mide 30,5 M de parámetros y una latencia de 1,21 ms (828 FPS) de red en TensorRT bf16 con batch 1 sobre RTX 4070 SUPER.

El fine-tuning se realizó sobre el conjunto RDD2022 (imágenes de carretera de seis países, con capturas de smartphone, cámara de salpicadero y dron) usando la receta DetectionBench: 50 épocas con parada temprana en la época 36 (paciencia 10), batch 7, resolución 384 px, optimizador AdamW con lr 0,0001 y semilla 42. El conjunto público etiquetado se dividió 70/15/15; la partición de test es un 15 % reservado y no el test oficial de CRDDC2022 (sin etiquetas públicas). La taxonomía se limitó a cuatro clases, descartando la categoría «other» del dato original (~6,5 k cajas). No se documentan procesos de RLHF, DPO ni técnicas de decodificación especulativa, por no ser aplicables a un modelo de detección.

## Capacidades

- Detección de objetos en imágenes de carretera con cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Salida de cajas delimitadoras con puntuación de confianza por clase; umbral configurable en la llamada a `predict` (por ejemplo, `threshold=0.25`).
- Inferencia rápida en PyTorch y exportable a TensorRT bf16 (sin NMS).
- Integración con la biblioteca `rfdetr` y descarga de pesos mediante `huggingface_hub`.
- Capacidad multilingüe: no disponible (no procesa texto).
- Tool calling, agentes, razonamiento multi-paso, visión generalista, audio o modo «thinking»: no disponibles; es un detector de una sola pasada.

## Casos de uso

- Inspección automatizada de carreteras con dron: procesar fotogramas a 384 px y geolocalizar los daños detectados para generar mapas de baches y grietas por tramo; la latencia de 1,21 ms en TensorRT permite procesar vídeo a velocidad superior a tiempo real incluso a 828 FPS de red.
- Escaneo embarcado en vehículo de mantenimiento: ejecutar el detector en un equipo con GPU de gama media para marcar daños conforme circula el vehículo, dada su baja huella de parámetros (30,5 M) y ausencia de NMS.
- Priorización de obras municipales: volcar detecciones por clase y confianza sobre imágenes de inventario vial para ordenar reparaciones, con mAP@50 de 72,71 en baches como clase mejor detectada.
- Control de calidad en procesos de repavimentación: comparar detecciones antes y después de una intervención para verificar reducción de grietas, usando la taxonomía de cuatro clases.
- Sistemas de percepción para conducción autónoma o ADAS: señalizar firme degradado como entrada adicional de planificación de trayectoria, aprovechando la compatibilidad con motores TensorRT y el bajo coste por fotograma.
- Aplicación móvil de reporte ciudadano: procesar fotos de calzada tomadas con smartphone y clasificar el daño detectado, condicionado al aviso de que el modelo es sensible al dominio de captura y puede degradar fuera de los países de entrenamiento.
- Benchmarking de arquitecturas de detección: reutilizar la receta y partición de DetectionBench para comparar RF-DETR Nano con YOLOv8n/s/m y YOLO26s/m bajo el mismo protocolo.

## Benchmarks y rendimiento

Métricas declaradas por el autor (no verificadas por Hugging Face) sobre el split de test de `dronefreak/RDD2022`, a 384 px, con mAP de Supervision; precisión y recall medidos en la confianza que maximiza F1 (IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 60,85 |
| mAP@50-95 | 33,22 |
| Precision | 65,49 |
| Recall | 54,30 |
| Latencia (red, TensorRT bf16, batch 1, RTX 4070 SUPER) | 1,21 ms (828 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 51,24 | 26,12 |
| transverse_crack | 55,01 | 26,95 |
| alligator_crack | 64,45 | 34,20 |
| pothole | 72,71 | 45,60 |

Comparativa del zoo RDD2022 del autor (misma receta y split de test; latencias en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | 1,93 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| **RF-DETR Nano** | **60,85** | **33,22** | **65,49** | **54,30** | **1,21** |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Nota del autor: las latencias de YOLO se midieron a 640 px y las de RF-DETR Nano/Small/Medium a 384/512/576 px respectivamente, y la latencia de YOLO no incluye NMS. La precisión se midió en PyTorch, no sobre el motor bf16. Las cifras no son comparables con el leaderboard oficial de CRDDC2022.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. No deben inferirse tamaños a partir del recuento de parámetros, que el propio repositorio marca como no verificado.
- GPU recomendadas: no disponible de forma explícita; la latencia de referencia se midió en una RTX 4070 SUPER con TensorRT bf16.
- Encaje en GPU de consumo: no disponible como afirmación del autor; el experimento de latencia se realizó en una GPU de consumo (RTX 4070 SUPER), lo que indica que el modelo es ejecutable en ese hardware.
- Opciones de despliegue: biblioteca `rfdetr` en PyTorch; exportación a TensorRT bf16 (usada en las mediciones). Otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas y no son aplicables a un detector visual.
- Latencia y throughput: 1,21 ms por imagen (828 FPS) solo de red, batch 1, TensorRT bf16, RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (RDD2022 test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | 384 px | 60,85 | Apache 2.0 | Hugging Face, biblioteca `rfdetr` |
| RF-DETR Small | no disponible | 512 px | 64,71 | no disponible | Zoo del mismo autor |
| YOLOv8n | no disponible | 640 px | 58,80 | no disponible en la información | Zoo del mismo autor |
| YOLOv8s | no disponible | 640 px | 61,45 | no disponible en la información | Zoo del mismo autor |
| YOLO26s | no disponible | 640 px | 61,27 | no disponible en la información | Zoo del mismo autor |

Los parámetros y licencias de los modelos comparados no se detallan en la información disponible. Todos comparten la misma receta de entrenamiento y el mismo split de test, por lo que sus cifras son comparables entre sí según el autor.

## Limitaciones y advertencias

- Las métricas declaradas no están verificadas (`verified: false` en el model-index) y proceden de un split de test reservado del 15 %, no del test oficial de CRDDC2022, cuyas etiquetas no son públicas.
- Desbalanceo de clases: `longitudinal_crack` representa el 44,0 % de las cajas, frente al 18,1 % de `pothole` y el 17,9 % de `alligator_crack`; el rendimiento por clase varía notablemente (mAP@50 de 51,24 en grietas longitudinales frente a 72,71 en baches).
- Taxonomía limitada a cuatro clases: se descartó la categoría «other» (~6,5 k cajas), por lo que no detecta grietas en bloque, reparaciones ni códigos específicos de país.
- Objetos escasos y finos: alrededor de un tercio de las imágenes no contiene daños de la taxonomía y hay 1,5 cajas por imagen de media; las grietas son estructuras delgadas que se pierden al reducir fotogramas de más de 4000 px a 384 px.
- Mezcla desigual de países y dispositivos de captura (smartphone, cámara de salpicadero, dron): el rendimiento puede variar sustancialmente por país y la generalización a regiones o convenciones de daño no vistas no está evaluada.
- Riesgo de falsos positivos y omisiones en imágenes fuera de dominio; no se documentan sesgos específicos más allá del desbalanceo y la mezcla de países.
- Licencia de uso: los pesos son Apache 2.0 y permiten uso comercial, pero los datos RDD2022 son CC BY-SA 4.0, por lo que se debe respetar la atribución y las condiciones share-alike del conjunto de datos.
- El recuento de parámetros del repositorio está marcado como no verificado.
- Las comparativas de latencia con YOLO no son homogéneas (resolución de entrada distinta, NMS excluido).
- El tamaño del repositorio es de 0,2 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-nano
- Conjunto de datos: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022: https://arxiv.org/abs/2209.08538
- Paper RF-DETR: https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
