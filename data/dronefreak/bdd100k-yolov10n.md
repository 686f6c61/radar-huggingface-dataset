# dronefreak/bdd100k-yolov10n

## Resumen

El modelo `dronefreak/bdd100k-yolov10n` es un detector de objetos YOLOv10n (variante nano) ajustado mediante fine-tuning sobre el conjunto de datos BDD100K para deteccion de objetos en escenas de conduccion. Lo publica el usuario de Hugging Face `dronefreak` y se apoya en el modelo base `Ultralytics/YOLOv10`, del que hereda la arquitectura de deteccion en una sola etapa.

Resuelve la tarea de deteccion 2D de clases de trafico (persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico) en imagenes de carretera a resolucion de 960 px, con un coste computacional muy bajo: 2,8 millones de parametros y 19,6 GFLOPs a 960 px. Su relevancia actual radica en que ofrece un punto de partida ligero y reproducible (receta comun y evaluacion compartida en el repositorio DetectionBench) para prototipos de vision en conduccion autonoma, con resultados comparables a otros detectores nano de la misma familia.

La ficha se basa en los datos publicados en la model card; no hay informacion sobre idiomas (no es un modelo de lenguaje) ni sobre despliegue en produccion a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (detector en una etapa, libreria Ultralytics) |
| Parametros totales | 2.731.068 (2,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica / no disponible (modelo de vision; entrada de imagen a 960 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | agpl-3.0 (ademas, el dataset BDD100K restringe la redistribucion a uso no comercial) |
| Formato de pesos | safetensors (tag), `best.pt` (PyTorch) |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de ajuste | dronefreak/BDD100K |
| FLOPs | 19,6 B @ 960 px |
| Descargas / Likes | 277 / 0 |
| Fecha de creacion / actualizacion | 2026-09-20 / 2026-12-28 |

## Arquitectura y entrenamiento

El modelo es un YOLOv10n, detector de objetos en una sola etapa de la familia YOLOv10 de Ultralytics. Se ajusto sobre BDD100K con la receta comun de DetectionBench: 50 epocas, paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0.01 y semilla 0. No se indica el numero de tokens (no es un modelo de lenguaje); tampoco se menciona uso de RLHF o DPO. No se documentan innovaciones tecnicas adicionales mas alla de las propias de YOLOv10n y de la receta de ajuste.

Un detalle relevante es el protocolo de evaluacion: no es comparable con el leaderboard oficial de test de BDD100K porque el split de test oficial no tiene etiquetas liberadas. El `test` usado aqui corresponde al conjunto de validacion oficial de BDD100K (10.000 imagenes) y se reserva un 15% del train oficial (con semilla) para validacion. Las etiquetas provienen de la anotacion original de 2018, no de la publicacion del paper de 2020.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion para 10 clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia via Ultralytics (`YOLO(hf_hub_download(...)).predict(...)`) con parametros de confianza (por ejemplo, `conf=0.25`).
- Soporte de salida visual de detecciones (`results[0].show()`).
- No cubre segmentacion de carril ni area transitable: esas anotaciones de BDD100K se descartan; solo tarea de deteccion 2D.
- Sin capacidades de tool calling, agentes, razonamiento multi-paso, texto, audio ni multilingue (es un modelo de vision).

## Casos de uso

- **Prototipado de ADAS de bajo coste**: usar YOLOv10n a 960 px para detectar coches, peatones y semaforos en imagenes de camara con una GPU consumer o incluso CPU en pruebas de concepto, gracias a sus 2,8 M parametros.
- **Deteccion de senales y semaforos en proyectos de investigacion**: clases `traffic sign` (mAP@50 67,48) y `traffic light` (64,58) permiten construir pipelines academicos de reconocimiento vial sin salir del entorno BDD100K.
- **Aplicaciones educativas sobre vision por computador**: la model card con `Quick start` y la comparativa del zoo de BDD100K facilitan docencia y reproduccion de experimentos con Ultralytics.
- **Evaluacion comparativa de detectores nano**: usar este modelo como referencia basal (mAP@50 51,95, mAP@50-95 29,31) frente a YOLO26n, YOLOv9t, YOLOv8n o YOLO11n con la misma receta.
- **Sistemas de alerta en flotas no comerciales**: analisis offline de grabaciones de trafico (deteccion de vehiculos, personas y motos) para estudios de seguridad vial en instituciones academicas, respetando la restriccion de uso no comercial de BDD100K.
- **Integracion en demos con Hugging Face Hub y Ultralytics**: descarga directa con `hf_hub_download` y prediccion inmediata, util para validar un flujo de trabajo antes de escalar a modelos `s` o `m`.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el `test` split de BDD100K (en realidad, validacion oficial de 10.000 imagenes), a 960 px, con `val` de Ultralytics (conf 0.001, IoU 0.7). Precision y recall medidos en la confianza de mejor F1. No verificados por terceros (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 51,95 |
| mAP@50-95 (%) | 29,31 |
| Precision (%) | 71,58 |
| Recall (%) | 46,62 |
| Parametros | 2,8 M |
| FLOPs | 19,6 B @ 960 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 60,9 | 30,39 |
| rider | 42,03 | 21,44 |
| car | 79,34 | 49,14 |
| truck | 61,53 | 44,66 |
| bus | 60,44 | 46,56 |
| train | 0,0 | 0,0 |
| motor | 40,0 | 18,88 |
| bike | 43,25 | 21,6 |
| traffic light | 64,58 | 24,6 |
| traffic sign | 67,48 | 35,84 |

Comparacion con el zoo BDD100K del autor (misma receta; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente; YOLO a 960 px; NMS no incluido para v8, v9, v11 y v26; guion = no medido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| **YOLOv10n (este)** | **51,95** | **29,31** | **71,58** | **46,62** | **–** |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada; con 2,8 M parametros el modelo es muy ligero (el peso cabe en unos pocos megabytes), pero la memoria de inferencia depende de la resolucion de entrada (960 px) y del batch.
- GPU recomendadas: cualquier GPU moderna; el autor mide latencias con TensorRT bf16 en una RTX 4070 SUPER (datos de latencia para otras variantes del zoo, no para YOLOv10n).
- Cabe sobradamente en GPU consumer (series RTX 40xx y anteriores de gama media), y en CPU puede usarse para demos dado el bajo numero de parametros, aunque el autor no publica latencias en CPU.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (usada en las mediciones del zoo). Otras opciones habituales (ONNX, vLLM, llama.cpp, Ollama, TGI) no estan documentadas para este modelo.
- Latencia y throughput: no disponibles para YOLOv10n (en la tabla del autor figura "–"); como referencia del mismo zoo, YOLO26n alcanza 0,91 ms y YOLOv8n 0,77 ms en RTX 4070 SUPER con TensorRT bf16, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Precisión/Recall | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLOv10n (este) | 2,8 M | 51,95 | 29,31 | 71,58 / 46,62 | agpl-3.0 | Hugging Face (`dronefreak/bdd100k-yolov10n`) |
| YOLO26n | no disponible | 52,25 | 29,23 | 72,56 / 46,87 | no disponible | zoo BDD100K del autor |
| YOLOv9t | no disponible | 52,04 | 29,46 | 71,34 / 46,72 | no disponible | zoo BDD100K del autor |
| YOLOv8n | no disponible | 51,67 | 29,09 | 70,95 / 46,59 | no disponible | zoo BDD100K del autor |
| YOLO11n | no disponible | 51,63 | 29,06 | 71,68 / 46,34 | no disponible | zoo BDD100K del autor |
| RF-DETR Nano | no disponible | 56,9 | 31,58 | 80,68 / 64,78 | no disponible | zoo BDD100K del autor |
| YOLOv10m | no disponible | 61,13 | 35,63 | 76,78 / 55,65 | no disponible | zoo BDD100K del autor |

En la categoria nano, YOLOv10n queda practicamente empatado con YOLOv9t y YOLO26n en mAP y precision/recall, por delante de YOLOv8n y YOLO11n, pero las variantes `s` y `m` de la misma familia mejoran entre 5 y 10 puntos de mAP@50.

## Limitaciones y advertencias

- **Desbalanceo severo de clases**: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y `train` (unas 150 cajas en todo el dataset) son raras, y el rendimiento en `train` (0,0 mAP) es practicamente ruido.
- **Objetos pequenos**: la caja mediana ocupa solo el 0,09% de un fotograma de 1280x720; semaforos y senales son las clases mas pequenas (medianas de unos 16 y 21 px a resolucion nativa), por lo que sus puntuaciones dependen mucho de la resolucion de entrada.
- **Solo deteccion 2D**: no cubre segmentacion de carril ni area transitable (anotaciones descartadas de BDD100K).
- **Condiciones no desglosadas**: las puntuaciones se agregan sobre clima, hora del dia y escena; no hay evaluacion por condicion y la generalizacion fuera de escenas viales de EE. UU. (las que cubre BDD100K) no esta probada.
- **No comparable con el leaderboard oficial**: el `test` usado es la validacion oficial de 10.000 imagenes por falta de etiquetas publicas en el test oficial.
- **Restriccion de uso del dataset**: la licencia de BDD100K permite redistribucion solo para fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso aparte de UC Berkeley (Office of Technology Licensing).
- **Licencia del modelo**: agpl-3.0, que impone obligaciones de copyleft en servicios en red; revisar compatibilidad antes de integrar en productos.
- **Vintage de etiquetas**: anotaciones originales de 2018 heredadas de un espejo de Kaggle; no se ha podido localizar ni verificar una version posterior.
- **Riesgo de alucinacion**: no aplica como modelo de lenguaje, pero el detector puede producir falsos positivos en clases raras o pequenas; usar umbrales de confianza (`conf`) calibrados en produccion.
- **Metricas no verificadas**: todos los valores del model-index estan marcados como `verified: false`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10n
- Dataset de ajuste: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
- Paper de YOLOv10 (arXiv): https://arxiv.org/abs/2405.14458
- Paper de BDD100K (referencia incluida en la model card): Yu et al., BDD100K, CVPR 2020
- Ultralytics (libreria de inferencia): https://github.com/ultralytics/ultralytics
