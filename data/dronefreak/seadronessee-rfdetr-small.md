# dronefreak/seadronessee-rfdetr-small

## Resumen

`dronefreak/seadronessee-rfdetr-small` es un modelo de deteccion de objetos entrenado por el usuario dronefreak mediante un ajuste fino de `Roboflow/rf-detr-small` sobre el conjunto de datos SeaDronesSee, un benchmark maritimo de imagenes aereas tomadas desde drones para la deteccion de personas y embarcaciones en mar abierto. El modelo emplea la arquitectura RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2 que Roboflow propuso como alternativa en tiempo real a los detectores YOLO.

El modelo resuelve la deteccion de cinco clases concretas: nadador (`swimmer`), barco (`boat`), moto de agua (`jetski`), material de salvamento (`life_saving_appliances`) y boya (`buoy`). Su relevancia radica en que combina un rendimiento competitivo en deteccion de objetos pequenos y de bajo contraste sobre agua con una latencia muy baja: 1,63 ms por imagen (aproximadamente 612 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER, sin necesidad de NMS.

El modelo tiene 32,1 millones de parametros y se distribuye en un repositorio de 0,3 GB bajo licencia Apache 2.0. Esta orientado a aplicaciones de busqueda y rescate maritimo, vigilancia con UAV y analisis de escenas acuaticas desde dron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se menciona bf16 en TensorRT; no se documentan otras) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); el repo incluye safetensors segun las etiquetas |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `Roboflow/rf-detr-small`, un detector de objetos basado en transformer (DETR) que utiliza DINOv2 como backbone visual y una cabeza de deteccion especifica para la tarea. A diferencia de los detectores YOLO clasicos, RF-DETR no requiere supresion de no maximos (NMS) en inferencia, lo que simplifica el pipeline y reduce la latencia. La arquitectura se describe en el articulo RF-DETR presentado en ICLR 2026 (arXiv:2511.09554).

El ajuste fino se realizo con el recetario de DetectionBench sobre el conjunto SeaDronesSee: 500 epocas configuradas, detenidas en la epoca 148 por paciencia de 100, batch de 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset de entrenamiento presenta un fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran aproximadamente el 87 % de las cajas anotadas, mientras que `life_saving_appliances` apenas representa el 1,60 %. Ademas, es un dataset dominado por objetos pequenos: alrededor del 79 % de las cajas cubren menos del 0,1 % del area de la imagen.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas con cinco clases: nadador, barco, moto de agua, material de salvamento y boya.
- Deteccion de objetivos pequenos y de bajo contraste sobre agua, gracias al backbone DINOv2 y a la resolucion de entrenamiento de 512 px.
- Inferencia en tiempo real con latencia de 1,63 ms por imagen (612 FPS) en TensorRT bf16 sobre RTX 4070 SUPER.
- No requiere NMS en el posprocesado, lo que reduce la complejidad del pipeline de despliegue.
- Soporte de umbral de confianza configurable en la API (`threshold=0.25` en el ejemplo de uso).
- Capacidad de integracion via la libreria `rfdetr` y `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni procesamiento de lenguaje natural: es un modelo exclusivamente de vision por computador.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y material de salvamento en imagenes aereas sobre agua, adecuado para sistemas de vigilancia que analizan flujos de video en tiempo real gracias a su latencia de 1,63 ms por frame.
- Vigilancia costera automatizada: deteccion de embarcaciones y motos de agua en zonas de navegacion para alertas de trafico maritimo o control de areas restringidas.
- Monitorizacion de competiciones y eventos acuaticos: identificacion de nadadores y boyas en pruebas de natacion en aguas abiertas o triatlones.
- Analisis de imagenes de UAV para investigacion en vision por computador: punto de partida para experimentos sobre deteccion de objetos pequenos en escenarios maritimos, con pesos disponibles y recetario reproducible en DetectionBench.
- Sistemas de alerta temprana en playas y puertos: deteccion de personas en el agua y embarcaciones en zonas de bano para activar protocolos de seguridad.
- Procesamiento por lotes de archivos de imagen para catalogacion y anotacion asistida de datasets maritimos, aprovechando que el modelo no necesita NMS y simplifica el pipeline.
- Integracion en plataformas de analisis de video con GPU consumer: al caber en tarjetas como la RTX 4070 SUPER con margen amplio, permite desplegar inferencia en tiempo real en estaciones de trabajo o equipos embarcados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (evaluados en el split `valid` a 512 px con Supervision mAP; los valores de precision y recall se miden en el umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 (val split) | 80,97 |
| mAP@50-95 (val split) | 45,31 |
| Precision (val split) | 85,68 |
| Recall (val split) | 80,16 |

Comparativa con otros modelos del zoo de SeaDronesSee del mismo autor (mismos datos de evaluacion, latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS para YOLOv8/YOLO11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| **RF-DETR Small** | **80,97** | **45,31** | **85,68** | **80,16** | **1,63** |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 72,98 | 28,46 |
| boat | 95,32 | 68,1 |
| jetski | 91,65 | 58,78 |
| life_saving_appliances | 66,46 | 24,96 |
| buoy | 78,44 | 46,23 |

Precision y recall se miden en el umbral que maximiza F1 con IoU 0,5. La latencia se midio en TensorRT bf16 sobre RTX 4070 SUPER, batch 1, solo red y sin NMS; la precision se midio en PyTorch, no en el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 32,1 M de parametros en bf16, el modelo es ligero y deberia caber en practicamente cualquier GPU consumer moderna, pero no se documenta una cifra exacta.
- GPU recomendadas: la latencia medida se obtuvo en una RTX 4070 SUPER. No se documentan requisitos minimos ni resultados en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, con amplio margen, segun el tamano de parametros (32,1 M) y la latencia medida en RTX 4070 SUPER.
- Opciones de despliegue: libreria `rfdetr` (API `RFDETRSmall` con `predict`); el autor reporta latencia con TensorRT bf16. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput estimados: 1,63 ms por imagen (aproximadamente 612 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS.
- Resolucion de inferencia: 512 px para RF-DETR Small (la model card indica 384/512/576 px para Nano/Small/Medium respectivamente).

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia |
|---|---:|---:|---:|---|---|
| RF-DETR Medium | 83,47 | 47,49 | 2,20 | no disponible | no disponible |
| YOLO26m | 82,38 | 49,57 | 1,73 | no disponible | no disponible |
| **RF-DETR Small** | **80,97** | **45,31** | **1,63** | 32,1 M | Apache 2.0 |
| YOLO26s | 80,14 | 47,35 | 0,85 | no disponible | no disponible |
| RF-DETR Nano | 72,38 | 39,83 | 1,20 | no disponible | no disponible |

Todos los modelos de la comparativa se evaluaron con la misma receta de DetectionBench sobre el split `valid` de SeaDronesSee y latencia TensorRT bf16 en RTX 4070 SUPER. RF-DETR Small obtiene un mAP@50 superior a YOLO26s (80,97 frente a 80,14) pero inferior a YOLO26m y RF-DETR Medium; su latencia (1,63 ms) es menor que la de RF-DETR Medium y YOLO26m, y mayor que la de YOLO26s (0,85 ms) y YOLOv8s (0,79 ms). Los datos de parametros y licencia de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en el entrenamiento: `swimmer` (64,22 %) y `boat` (22,55 %) dominan el dataset, mientras que `life_saving_appliances` (1,60 %) es muy rara, por lo que la precision en clases minoritarias se mide sobre pocos ejemplos.
- Dataset dominado por objetos pequenos: aproximadamente el 79 % de las cajas cubren menos del 0,1 % del area de la imagen, lo que condiciona el rendimiento en escenas con objetos grandes.
- Sin etiquetas publicas del split de test oficial: el split `images/test/` es un conjunto de competicion retenido sin ground truth, por lo que los resultados se reportan en `valid` y no son directamente comparables con las puntuaciones del leaderboard oficial de SeaDronesSee.
- Generalizacion no validada: el modelo se entreno especificamente para escenas aereas maritimas de busqueda y rescate; no se ha probado en escenas aereas no maritimas, otras condiciones de agua o iluminacion, u otras altitudes fuera del rango de captura del dataset.
- Riesgo de alucinacion de detecciones: como cualquier detector, puede producir falsos positivos en condiciones de baja visibilidad o texturas de agua complejas; no se documenta una evaluacion especifica de falsos positivos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni condiciones de atribucion especificas mas alla de la licencia estandar.
- No hay resultados de precision medidos en el motor TensorRT bf16; la precision reportada se midio en PyTorch.
- No se documentan sesgos conocidos ni limitaciones de idioma (no aplica, es un modelo de vision).

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-small
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Articulo RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Articulo SeaDronesSee (arXiv:2105.01922): https://arxiv.org/abs/2105.01922
- Articulo DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
