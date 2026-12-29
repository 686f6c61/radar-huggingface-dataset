# dronefreak/rdd2022-yolov8m

## Resumen

`rdd2022-yolov8m` es un modelo de deteccion de objetos (object detection) obtenido al afinar Ultralytics YOLOv8m sobre el conjunto de datos RDD2022 de danos en la calzada, publicado en Hugging Face por el usuario `dronefreak`. Detecta cuatro clases de deterioro del firme: grieta longitudinal, grieta transversal, grieta de cocodrilo y bache. Se distribuye con 25,89 millones de parametros y un coste computacional de 78,9 GFLOPs a 640 px, lo que lo situa en el rango medio de la familia YOLOv8.

Su relevancia practica esta en la inspeccion automatizada de carreteras: permite sustituir o priorizar revisiones visuales manuales con un detector ligero que corre en GPU de consumo a 518 FPS (1,93 ms por imagen, TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS). Frente a los otros modelos del zoo del mismo autor, es el YOLO con mejor mAP@50 (62,03 %) y mejor mAP@50-95 (34,08 %), aunque por debajo de las variantes RF-DETR Small y Medium.

El modelo no es un modelo de lenguaje: no procesa texto ni idiomas, por lo que las secciones de capacidades, contexto e idiomas se adaptan al ambito de vision por computador. La informacion disponible procede de la model card, el model-index y los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos de una etapa, Ultralytics) |
| Parametros totales | 25.891.756 (~25,9 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible en la model card; los pesos se publican como safetensors y `best.pt` (PyTorch) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (`best.pt`), gestionado con la libreria `ultralytics` |
| Tarea | object-detection (`pipeline_tag: object-detection`) |
| Modelo base | Ultralytics/YOLOv8 (finetune) |
| Dataset de entrenamiento | `dronefreak/RDD2022` (RDD2022 Road Damage) |
| Coste computacional | 78,9 GFLOPs a 640 px |
| Tamano del repositorio | 0,1 GB |
| Descargas / likes | 569 descargas, 0 likes (a 29-12-2026) |
| Creado / actualizado | 2026-09-20 / 2026-12-28 |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8 en su variante `m` (medium) de Ultralytics: un detector de una sola etapa basado en una red backbone con bloques C2f y cuello FPN/PAN, con cabecera anchor-free. El modelo parte de los pesos preentrenados `Ultralytics/YOLOv8` y se afina sobre el conjunto RDD2022 de danos en carretera mediante el framework DetectionBench del autor.

El entrenamiento se realizo durante 50 epocas con paciencia 10, batch 16, resolucion de entrada de 640 px, optimizador Adam con tasa de aprendizaje 0,001 y semilla 0. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo. Las etiquetas se limitan a cuatro clases, descartando el quinto bucket "other" del dataset original (~6.500 cajas de bloqueos, reparaciones y codigos especificos de pais) para alinearse con la taxonomia de CRDDC2022.

## Capacidades

- Deteccion de objetos en imagenes de carretera en cuatro clases: `longitudinal_crack`, `transverse_crack`, `alligator_crack` y `pothole`.
- Inferencia de una etapa a 640 px con coste de 78,9 GFLOPs y 25,9 M de parametros.
- Integracion directa con la libreria `ultralytics` (`YOLO(...).predict()`), con salida de cajas, etiquetas y confianzas.
- Carga desde Hugging Face via `hf_hub_download` con `best.pt`.
- Compatibilidad con exportacion a TensorRT bf16 (medicion de latencia reportada con ese backend).
- No soporta tool calling, agentes, multi-step reasoning ni generacion de texto: es un modelo puramente visual.
- No dispone de modo thinking, vision-lenguaje, audio ni capacidades multilingues.
- Rendimiento por clase desigual: `pothole` 74,15 % mAP@50 frente a `transverse_crack` 55,52 %.

## Casos de uso

- Inspeccion de firmes con camara de vehiculo: se procesan fotogramas capturados por dashcam o dron y se localizan grietas y baches con cajas y confianza, lo que permite generar inventarios de deterioro sin revision manual exhaustiva.
- Priorizacion de obras de mantenimiento: agregando detecciones por tramo de carretera se ordenan los segmentos con mayor densidad de baches (clase con mejor mAP@50, 74,15 %) para intervenir primero.
- Procesado por lotes de imagenes aereas: el coste de 78,9 GFLOPs a 640 px y 1,93 ms por imagen en RTX 4070 SUPER (red, sin NMS) permiten barrer miles de fotos de dron en minutos.
- Integracion en pipelines de vision existentes: al ser compatible con `ultralytics`, se incorpora en scripts de deteccion ya desplegados sin cambiar la API de inferencia.
- Monitorizacion periodica de una misma via: ejecutando el modelo sobre capturas fechadas se puede comparar la evolucion de grietas longitudinales y transversales entre campanas.
- Prototipado academico o de investigacion: el repositorio de 0,1 GB y la receta documentada (50 epocas, Adam lr 0,001, 640 px) permiten reproducir el finetune y comparar contra otros detectores del zoo.
- Analisis comparativo de detectores: el modelo sirve como referencia dentro del zoo del autor (mAP@50 62,03 %) frente a RF-DETR y YOLO26 en la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor (test split, 640 px, `Ultralytics val`, conf 0,001, IoU 0,7; precision y recall a la confianza de mejor F1). No estan verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 62,03 % |
| mAP@50-95 | 34,08 % |
| Precision | 65,61 % |
| Recall | 57,42 % |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) | 1,93 ms (~518 FPS) |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 55,97 | 30,69 |
| transverse_crack | 55,52 | 26,60 |
| alligator_crack | 62,50 | 32,91 |
| pothole | 74,15 | 46,12 |

Comparativa dentro del zoo RDD2022 del autor (misma receta DetectionBench y mismo test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | 2,22 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | 1,64 |
| **YOLOv8m** | **62,03** | **34,08** | **65,61** | **57,42** | **1,93** |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | 0,79 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 | 0,85 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 | 1,73 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 | 1,21 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 | 0,44 |

Nota de la model card: la latencia se midio con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 25,9 M de parametros (~100 MB en fp32, ~52 MB en fp16/bf16) el modelo es muy ligero y cualquier GPU de consumo moderna lo aloja con holgura.
- GPU recomendadas: el autor reporta latencias sobre RTX 4070 SUPER (1,93 ms, TensorRT bf16, batch 1). Por tamano, cabe con margen en RTX 4090, RTX 3090, RTX 4070 y similares; tambien en GPUs de datacenter (A100, H100) sin restriccion de memoria.
- Cabe en GPU de consumo: si. No se han publicado medidas en GTX/GTX-series mas antiguas ni en CPU.
- Opciones de despliegue: libreria `ultralytics` (PyTorch) y exportacion a TensorRT bf16, backend con el que se midio la latencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos. La model card no documenta exportacion a ONNX ni a otros formatos.
- Latencia y throughput estimados: 1,93 ms por imagen (~518 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, solo red y sin NMS.

## Comparativa con modelos similares

Comparativa con otros detectores del mismo zoo RDD2022 (mismos datos, receta y evaluacion):

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **YOLOv8m (rdd2022)** | 25,9 M | no aplica | 62,03 | 34,08 | AGPL-3.0 | Hugging Face (`dronefreak/rdd2022-yolov8m`) |
| YOLOv8s | no disponible | no aplica | 61,45 | 33,53 | no disponible | mismo zoo del autor |
| YOLO26m | no disponible | no aplica | 61,24 | 33,38 | no disponible | mismo zoo del autor |
| RF-DETR Small | no disponible | no aplica | 64,71 | 35,73 | no disponible | mismo zoo del autor |
| RF-DETR Medium | no disponible | no aplica | 65,08 | 36,02 | no disponible | mismo zoo del autor |
| YOLOv8n | no disponible | no aplica | 58,80 | 32,05 | no disponible | mismo zoo del autor |

Fuera del zoo del autor no se dispone de comparativas publicadas de este finetune concreto con otros detectores de danos en carretera. RF-DETR Small y Medium superan a este modelo en mAP@50 y mAP@50-95; YOLOv8s y YOLO26 ofrecen resultados ligeramente inferiores con menor latencia.

## Limitaciones y advertencias

- Sesgos y desequilibrio de clases: `longitudinal_crack` representa el 44,0 % de las cajas, mientras que `pothole` (18,1 %) y `alligator_crack` (17,9 %) son las clases mas raras; el rendimiento por clase varia notablemente.
- Taxonomia incompleta: solo detecta cuatro clases. El quinto bucket "other" del dataset original (~6.500 cajas: bloqueos, reparaciones y codigos especificos de pais) fue descartado, por lo que esos danos no se detectan.
- Objetivos finos y poco frecuentes: cerca de un tercio de las imagenes no contiene dano dentro de la taxonomia y el promedio es de 1,5 cajas por imagen; las grietas son estructuras delgadas que se pierden al reescalar imagenes grandes (algunas de mas de 4000 px) a la entrada de 640 px.
- Generalizacion no validada: las imagenes provienen de seis paises y varios sistemas de captura (smartphone, dashcam, dron) en proporciones muy desiguales, por lo que el rendimiento puede variar mucho entre paises y regiones no vistas.
- No comparable con el leaderboard oficial CRDDC2022: el test set del reto no tiene etiquetas publicas; el `test` usado aqui es un 15 % reservado (split 70/15/15) de las imagenes etiquetadas publicamente, agregadas entre paises. Las cifras solo son comparables entre los modelos del zoo de la model card.
- Metricas no verificadas: los resultados del model-index figuran con `verified: false`; son declaraciones del autor.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposicion del codigo fuente en servicios en red. Para uso comercial en producto cerrado es necesario revisar el cumplimiento o negociar una licencia alternativa con Ultralytics.
- Licencia de los datos: las imagenes de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y share-alike; conviene revisar la dataset card.
- Riesgo de alucinacion: no aplica el termino en sentido generativo, pero si hay riesgo de falsos positivos y falsos negativos, reflejado en una precision de 65,61 % y un recall de 57,42 %.
- Contexto e idiomas: no aplican; el modelo no procesa texto. El tamano de entrada efectivo es 640 px.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolov8m
- Dataset RDD2022 del autor: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper del dataset RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
