# dronefreak/rareplanes-rfdetr-large

## Resumen

`dronefreak/rareplanes-rfdetr-large` es un modelo de deteccion de objetos aereos obtenido al afinar (fine-tuning) RF-DETR Large de Roboflow sobre el conjunto de datos RarePlanes, que contiene imagenes satelitales WorldView-3 en RGB con resolucion de 0,31-0,40 m por pixel. Lo publica el usuario dronefreak como parte de un zoo de modelos RarePlanes entrenados y evaluados con una receta comun denominada DetectionBench. El modelo detecta aeronaves en imagenes de teledeteccion, clasificandolas en siete categorias: transporte/utilidad civil pequeno, mediano y grande, transporte/utilidad/AWAC militar, bombardero militar, caza/interceptor/ataque militar y entrenador militar.

La arquitectura subyacente es RF-DETR (Real-Time Detection Transformer), un detector basado en transformer con backbone DINOv2, presentado en ICLR 2026. El checkpoint cuenta con 33,9 M de parametros y opera sobre recortes de 704 px, sin necesidad de NMS en posprocesado. Sobre el split de test de RarePlanes alcanza 80,2 de mAP@50, 62,81 de mAP@50-95, 92,22 % de precision y 92,54 % de recall, con una latencia de red de 3,04 ms (329 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual reside en que demuestra que un detector en tiempo real basado en transformer puede igualar o superar a la familia YOLO en dominios especializados como la teledeteccion, manteniendo precision y recall altos, y se distribuye bajo licencia Apache 2.0 con un flujo de uso sencillo mediante la libreria `rfdetr`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 33,9 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 704 px) |
| Tipos de cuantizacion | no disponible (el autor reporta inferencia en TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 (pesos del modelo); el dataset RarePlanes es CC BY-SA 4.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); el repo incluye tambien safetensors segun los tags |

## Arquitectura y entrenamiento

El modelo es un detector de objetos transformer (DETR-like) de la familia RF-DETR, afinado a partir de `Roboflow/rf-detr-large`. El backbone es DINOv2, y la cabeza de deteccion produce las cajas y clases sin requerir supresion de no maximos (NMS), lo que simplifica el posprocesado y reduce la latencia en produccion. El modelo tiene 33,9 M de parametros y se evalua sobre imagenes de 704 px.

El entrenamiento se realizo con DetectionBench sobre el dataset RarePlanes, compuesto por teselas satelitales WorldView-3 de 512x512 px en RGB con 0,31-0,40 m por pixel. La receta empleada fue de 60 epocas (detenidas en la 40), paciencia 15, batch 9, resolucion 704 px, optimizador AdamW con learning rate 0,0001 y semilla 42. Las teselas de entrenamiento y test proceden de escenas diferentes. El checkpoint publicado (`checkpoint_best_total.pth`) corresponde a las ultimas epocas, dado que el split de validacion contiene muy pocas cajas (5 cajas para tres de las clases militares combinadas), lo que impide seleccionar una epoca por mejor rendimiento. No se menciona uso de RLHF, DPO ni otras tecnicas de ajuste por preferencias, al tratarse de un modelo de vision.

## Capacidades

- Deteccion de aeronaves en imagenes satelitales y aereas de alta resolucion (WorldView-3, 0,31-0,40 m/px).
- Clasificacion en siete categorias: transporte/utilidad civil (pequeno, mediano, grande), transporte/utilidad/AWAC militar, bombardero militar, caza/interceptor/ataque militar y entrenador militar.
- Deteccion en tiempo real: 3,04 ms de latencia de red (329 FPS) en TensorRT bf16 sobre RTX 4070 SUPER.
- Salida de cajas delimitadoras con puntuacion de confianza por clase (umbral configurable en `predict`, p. ej. 0,25).
- No requiere NMS en el posprocesado.
- No dispone de capacidades de generacion de texto, codigo, tool calling, agentes, multilingue, vision general (VLM) ni audio. Es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia de trafico aereo en aeropuertos: el modelo detecta y clasifica aeronaves civiles y militares en teselas satelitales de 704 px, permitiendo inventariar ocupacion de pistas y plataformas en imagenes de teledeteccion recurrentes.
- Analisis de instalaciones militares: la clasificacion en categorias militares (bombardero, caza/interceptor/ataque, transporte/AWAC, entrenador) permite monitorizar composicion de flotas en bases aereas a partir de imagenes WorldView-3, con precision del 92,22 % y recall del 92,54 % en el test de RarePlanes.
- Planificacion de misiones de observacion: al ejecutarse a 329 FPS en TensorRT bf16, permite procesar grandes volumenes de teselas en pipelines casi en tiempo real para priorizar zonas de interes antes de un analisis manual.
- Integracion en pipelines de teledeteccion en la nube: al distribuirse bajo Apache 2.0 y cargarse con la libreria `rfdetr` y `huggingface_hub`, se puede desplegar en servicios de procesamiento por lotes para catalogar aeronaves sobre mosaicos satelitales.
- Control de fronteras y espacios aereos restringidos: la deteccion de aeronaves en zonas de exclusión aerea con imagenes de 0,31-0,40 m/px sirve como capa de verificacion visual complementaria a datos de radar.
- Investigacion en teledeteccion: como baseline afinado sobre RarePlanes con receta publicada en DetectionBench, permite comparar arquitecturas DETR-like frente a YOLO en el mismo dataset y mismo esquema de evaluacion (Supervision mAP).
- Auditoria de datos sinteticos frente a reales: RarePlanes combina imagenes reales y sinteticas; el modelo permite detectar discrepancias de deteccion entre ambas fuentes en estudios de transferencia sim-a-real.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RarePlanes (704 px, Supervision mAP; precision y recall con el umbral de confianza que maximiza F1, IoU 0,5). La verificacion esta marcada como `false` en el model-index.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 80,2 |
| mAP@50-95 (%) | 62,81 |
| Precision (%) | 92,22 |
| Recall (%) | 92,54 |
| Parametros | 33,9 M |
| FLOPs | no disponible |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER) | 3,04 ms (329 FPS) |

Comparativa del zoo RarePlanes publicada por el autor (mismos datos y receta; latencia TensorRT bf16, batch 1, RTX 4070 SUPER; YOLO y RF-DETR Nano/Small/Medium a 640 px, RF-DETR Large a 704 px; la latencia de YOLO no incluye NMS):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Common | Latencia (ms) |
|---|---:|---:|---:|---:|---:|---:|
| RF-DETR Medium | 85,12 | 64,05 | 92,77 | 91,78 | 74,8 | 2,42 |
| RF-DETR Nano | 84,96 | 63,04 | 92,53 | 91,37 | 73,8 | 2,32 |
| RF-DETR Small | 84,48 | 61,02 | 91,12 | 92,57 | 73,9 | 2,38 |
| YOLO26s | 81,8 | 63,08 | 79,95 | 78,06 | 74,2 | 0,85 |
| RF-DETR Large | 80,2 | 62,81 | 92,22 | 92,54 | 75,3 | 3,04 |
| YOLO26m | 75,02 | 62,47 | 76,4 | 73,39 | 75,2 | 1,74 |
| YOLOv8m | 74,53 | 62,21 | 69,03 | 75,81 | 74,6 | 1,94 |
| YOLO26n | 70,84 | 56,47 | 84,88 | 64,33 | 69,9 | 0,53 |
| YOLOv8s | 68,08 | 55,7 | 68,87 | 67,88 | 71,4 | 0,79 |
| YOLOv8n | 65,56 | 52,92 | 81,76 | 59,17 | 69,0 | 0,44 |
| YOLO11n | 62,76 | 50,11 | 79,58 | 60,81 | 68,5 | 0,46 |

Resultados por clase del RF-DETR Large afinado:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Small Civil Transport/Utility | 96,92 | 78,25 |
| Medium Civil Transport/Utility | 95,87 | 84,94 |
| Large Civil Transport/Utility | 95,05 | 83,87 |
| Military Transport/Utility/AWAC | 89,83 | 76,2 |
| Military Bomber | 66,24 | 32,94 |
| Military Fighter/Interceptor/Attack | 78,46 | 52,98 |
| Military Trainer | 39,02 | 30,44 |

Notas del autor: bombardero (4 cajas de test) y entrenador (10 cajas) son clases muy raras, pero cada una supone una septima parte del mAP; sobre las cinco clases comunes el modelo alcanza 75,3 de mAP@50-95.

## Requisitos de hardware

- Parametros: 33,9 M, segun el autor. El alcance del recuento de parametros no esta verificado; no se infiere tamano de pesos ni VRAM a partir de el.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el tamano del repo es de 0,3 GB, dato insuficiente para estimar VRAM).
- GPU recomendadas: el autor reporta mediciones en RTX 4070 SUPER con TensorRT bf16 (batch 1, 3,04 ms de latencia de red, 329 FPS). No se proporcionan datos para A100, H100 u otras GPU.
- Viabilidad en GPU de consumo: el unico punto de medida publicado es una RTX 4070 SUPER, una GPU de gama de consumo; no hay datos para otras tarjetas de consumo.
- Opciones de despliegue: libreria oficial `rfdetr` (llamada a `RFDETRLarge(pretrain_weights=...)` y `predict`), y TensorRT bf16 segun la medicion de latencia del autor. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a LLM y no aplican a este detector).
- Latencia y throughput: 3,04 ms y 329 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS. No disponibles otras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | mAP@50 RarePlanes | mAP@50-95 RarePlanes | Parametros | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| RF-DETR Large fine-tuned (este) | Detector DETR-like | 80,2 | 62,81 | 33,9 M | Apache 2.0 | Hugging Face (dronefreak/rareplanes-rfdetr-large) |
| RF-DETR Medium fine-tuned | Detector DETR-like | 85,12 | 64,05 | no disponible | no disponible | Zoo RarePlanes del autor |
| RF-DETR Nano fine-tuned | Detector DETR-like | 84,96 | 63,04 | no disponible | no disponible | Zoo RarePlanes del autor |
| YOLO26s fine-tuned | Detector CNN/YOLO | 81,8 | 63,08 | no disponible | no disponible | Zoo RarePlanes del autor |
| YOLOv8m fine-tuned | Detector CNN/YOLO | 74,53 | 62,21 | no disponible | no disponible | Zoo RarePlanes del autor |

En el mismo zoo, RF-DETR Medium y Nano obtienen mejor mAP@50 y mAP@50-95 que RF-DETR Large con menor latencia (2,42 ms y 2,32 ms frente a 3,04 ms), pero RF-DETR Large lidera en la metrica "Common" (75,3 sobre las cinco clases comunes) y mantiene precision y recall superiores al 92 % a 704 px. Frente a YOLO26s y YOLOv8m, el modelo afinado presenta mayor recall y precision, aunque con mayor latencia que las variantes YOLO.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre teselas satelitales WorldView-3 de 512x512 px en RGB con 0,31-0,40 m por pixel; no ha sido probado con fotos de dron ni con otras resoluciones o sensores.
- Las aeronaves situadas en los bordes de las teselas quedan cortadas y no se detectan correctamente.
- Rendimiento bajo en clases raras: bombardero militar (66,24 mAP@50, 32,94 mAP@50-95 con 4 cajas de test) y entrenador militar (39,02 mAP@50, 30,44 mAP@50-95 con 10 cajas). Cada clase rara pesa una septima parte del mAP.
- El split de validacion contiene solo 5 cajas para tres de las clases militares combinadas, por lo que no fue posible seleccionar la mejor epoca; `checkpoint_best_total.pth` corresponde a las ultimas epocas.
- Las metricas del model-index estan marcadas como no verificadas (`verified: false`).
- La exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 empleado para medir latencia; ambos datos pueden no ser directamente coextensivos.
- Riesgo de sobreajuste o generalizacion limitada por usar distintas escenas en train y test; no se reportan pruebas fuera de distribucion.
- Licencia de pesos Apache 2.0, pero el dataset RarePlanes es CC BY-SA 4.0: es obligatorio acreditar a los autores del dataset y compartir datos derivados bajo la misma licencia CC BY-SA 4.0. Esto puede afectar al uso comercial de datos generados o adaptados.
- Es un modelo unicamente de vision: no soporta texto, tool calling, agentes ni multilingue.
- Para aplicaciones criticas (defensa, seguridad) se recomienda validacion en el dominio objetivo antes de produccion, dado que las clases militares raras tienen bajo rendimiento y los datos de test son escasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rareplanes-rfdetr-large
- Dataset RarePlanes (Hugging Face): https://huggingface.co/datasets/dronefreak/RarePlanes
- Repositorio DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Paper de RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper de DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
- Modelo base Roboflow RF-DETR Large: https://huggingface.co/Roboflow/rf-detr-large
- Paper RarePlanes (WACV 2021, DOI): https://doi.org/10.1109/WACV48630.2021.00025
