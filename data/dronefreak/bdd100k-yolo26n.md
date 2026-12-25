# dronefreak/bdd100k-yolo26n

## Resumen

`dronefreak/bdd100k-yolo26n` es un detector de objetos YOLO26 en su variante nano (`n`), afinado sobre el conjunto de datos BDD100K de escenas de conduccion y publicado por el usuario de Hugging Face `dronefreak`. El modelo parte de los pesos base `Ultralytics/YOLO26` y se ha entrenado con la receta y el pipeline de evaluacion del proyecto DetectionBench. Resuelve la deteccion 2D de 10 clases relevantes para conduccion autonoma: persona, ciclista con casco (rider), coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico.

Su relevancia practica reside en el equilibrio entre coste computacional y precision dentro de la familia nano: con 2,6 millones de parametros y 13,7 GFLOPs a 960 px declara 52,25 mAP@50 y 29,23 mAP@50-95 en el split de test interno, con una latencia de red de 0,91 ms (1097 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es un modelo pensado para despliegue en tiempo real en placas embebidas o GPU de consumo, no para competicion en el leaderboard oficial de BDD100K.

La licencia del codigo y los pesos es AGPL-3.0, mientras que los datos BDD100K subyacentes tienen su propia restriccion de redistribucion no comercial, lo que condiciona de forma importante su uso en producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no especificada por el autor; exportable a TensorRT bf16 segun la model card |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria ultralytics, archivo `best.pt` en el repo) |

Datos adicionales aportados por el autor: 13,7 GFLOPs a 960 px, tarea `object-detection`, biblioteca Ultralytics, modelo base `Ultralytics/YOLO26`.

## Arquitectura y entrenamiento

YOLO26 es un detector de objetos de una sola etapa de la familia Ultralytics. La model card no detalla la arquitectura interna (backbone, neck y cabeza), por lo que ese detalle figura como no disponible. La variante publicada es la `n` (nano), con 2,6 millones de parametros y 13,7 GFLOPs con entrada de 960 px. Segun la comparativa de latencias de la model card, esta familia no requiere NMS, a diferencia de YOLOv8, YOLOv9 y YOLO11, lo que reduce el coste de postprocesado en produccion.

El afinado se realizo sobre BDD100K (`dronefreak/BDD100K`) con el pipeline DetectionBench, durante 50 epocas con paciencia de 10, `auto batch`, resolucion de 960 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. La evaluacion se hizo en PyTorch con `val` de Ultralytics (confianza 0,001, IoU 0,7); la latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER, considerando solo la red. El split denominado "test" corresponde a la validacion oficial de BDD100K (10.000 imagenes) mas un 15% muestreado del train oficial reservado para validacion; no es comparable con el leaderboard oficial del test server, cuyas etiquetas no estan publicadas. No se menciona uso de RLHF/DPO ni tecnicas de decodificacion especulativa, algo por otro lado ajeno a un detector de este tipo.

## Capacidades

- Deteccion de objetos 2D en escenas de trafico con 10 clases: `person`, `rider`, `car`, `truck`, `bus`, `train`, `motor`, `bike`, `traffic light` y `traffic sign`.
- Inferencia en una sola etapa, sin NMS en la familia YOLO26 segun la model card.
- Entrada de imagen a 960 px en la evaluacion, con sensibilidad a la resolucion en objetos pequenos.
- Exportacion a TensorRT bf16 verificada para medir latencia; el formato `best.pt` es compatible con el ecosistema Ultralytics (`YOLO(...).predict(...)`).
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento: es exclusivamente un modelo de vision por computador.

## Casos de uso

- Deteccion de obstaculos en vehiculos autonomos o ADAS: el modelo identifica peatones, ciclistas, vehiculos, semaforos y senales en el mismo paso de inferencia, con 0,91 ms de red en GPU de consumo, lo que permite procesar flujos de camara a 30 o 60 FPS con margen.
- Analisis de flotas y camaras de trafico: clasificar y contar coches, camiones, autobuses y motocicletas en grabaciones o streaming de camaras urbanas; la ventana de inferencia tan baja permite procesar decenas de camaras por GPU.
- Asistencia a la conduccion en Raspberry Pi o Jetson: con 2,6 M de parametros, es desplegable en dispositivos con poca VRAM usando TensorRT o formatos cuantizados, aunque la model card solo valida la latencia en bf16 en RTX 4070 SUPER.
- Auditoria y anotacion de datasets de trafico: usar el modelo como pre-anotador para acelerar el etiquetado de nuevas imagenes de carretera, aprovechando los pesos afinados en BDD100K como punto de partida.
- Monitorizacion de seguridad en cruces peatonales: detectar `person`, `rider` y semaforos para alertas de conflicto; las clases `person` (61,39 mAP@50) y `traffic light` (65,81 mAP@50) son las mas fiables dentro de la matriz por clase.
- Investigacion academica en conduccion autonoma: servir como baseline nano reproducible con receta publica (50 epocas, SGD lr 0,01, 960 px) para comparar tecnicas sobre BDD100K o datasets propios.
- Prototipado rapido de pipelines con Ultralytics: la integracion via `YOLO(hf_hub_download(...))` permite incorporar el modelo a un script Python en pocas lineas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test interno (validacion oficial de BDD100K mas particion del train) a 960 px:

| Metrica | Valor |
|---|---|
| mAP@50 | 52,25 |
| mAP@50-95 | 29,23 |
| Precision (best-F1) | 72,56 |
| Recall (best-F1) | 46,87 |
| Parametros | 2,6 M |
| FLOPs | 13,7 B @ 960 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, red) | 0,91 ms (1097 FPS) |

Comparativa declarada por el autor en el zoo de BDD100K (mismo pipeline DetectionBench, mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,10 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,10 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,90 | 31,58 | 80,68 | 64,78 | 2,10 |
| **YOLO26n** (este modelo) | **52,25** | **29,23** | **72,56** | **46,87** | **0,91** |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Desglose por clase declarado por el autor (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 61,39 | 30,65 |
| rider | 41,68 | 20,22 |
| car | 79,54 | 49,08 |
| truck | 61,51 | 44,87 |
| bus | 60,53 | 46,58 |
| train | 0,00 | 0,00 |
| motor | 42,38 | 19,60 |
| bike | 41,07 | 19,99 |
| traffic light | 65,81 | 25,06 |
| traffic sign | 68,57 | 36,23 |

Notas del autor sobre la medicion: latencias con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 576 px; la precision se midio en PyTorch, no sobre el motor bf16; las latencias de YOLOv8, YOLOv9 y YOLO11 excluyen NMS.

## Requisitos de hardware

- Inferencia en GPU: el autor reporta 0,91 ms por imagen (batch 1) con TensorRT bf16 en una RTX 4070 SUPER, excluyendo NMS. Con 2,6 M de parametros y 13,7 GFLOPs a 960 px, cabe holgadamente en cualquier GPU de consumo actual.
- GPU recomendadas: RTX 4070 SUPER (referencia medida por el autor), cualquier RTX 30/40/50; A100, H100 o L4 son sobredimensionadas para una sola instancia y solo tienen sentido para servir muchos flujos en paralelo.
- GPU de consumo: si, cabe en RTX 3060, RTX 4060, RTX 4070 y equivalentes; no se aportan mediciones en otras GPU ni en cuantizacion INT8/FP16.
- Despliegue: libreria Ultralytics (PyTorch), exportacion a TensorRT (bf16 validado por el autor). La model card no menciona soporte verificado en ONNX Runtime, OpenVINO, vLLM (no aplica), llama.cpp ni Ollama (no aplica a un detector).
- VRAM estimada: no disponible en la informacion proporcionada; por tamano del modelo (2,6 M de parametros) el peso en memoria es de decenas de MB, pero el autor no publica cifra.
- Latencia y throughput: 0,91 ms y 1097 FPS (red, batch 1, TensorRT bf16, RTX 4070 SUPER). No se reportan latencias en CPU ni en placas embebidas.

## Comparativa con modelos similares

Comparativa de la misma categoria (detectores nano/tiny afinados en el mismo pipeline BDD100K, segun el zoo del autor):

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLO26n (este modelo) | 2,6 M | imagen 960 px | 52,25 | 29,23 | 0,91 | AGPL-3.0 (pesos) | Hugging Face |
| YOLOv9t | no disponible | imagen 960 px | 52,04 | 29,46 | 1,38 | no disponible | no disponible en el zoo del autor |
| YOLOv10n | no disponible | imagen 960 px | 51,95 | 29,31 | no medido | no disponible | no disponible en el zoo del autor |
| YOLOv8n | no disponible | imagen 960 px | 51,67 | 29,09 | 0,77 (sin NMS) | no disponible | no disponible en el zoo del autor |
| YOLO11n | no disponible | imagen 960 px | 51,63 | 29,06 | 0,84 (sin NMS) | no disponible | no disponible en el zoo del autor |
| RF-DETR Nano | no disponible | imagen 576 px | 56,90 | 31,58 | 2,10 | no disponible | no disponible en el zoo del autor |

Observaciones: YOLO26n es el modelo nano con mayor mAP@50 del zoo, con una ventaja de ~0,2-0,6 puntos sobre YOLOv9t, YOLOv10n, YOLOv8n y YOLO11n; su desventaja es mAP@50-95 ligeramente inferior a YOLOv9t. Frente a variantes `s` (YOLO26s, 58,76 mAP@50) la diferencia es de 6,5 puntos a cambio de reducir la latencia a menos de la mitad. No se dispone de parametros ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- BDD100K no etiqueta el split de test oficial, por lo que los resultados declarados corresponden a validacion oficial mas un 15% de train; no son comparables con el leaderboard oficial del test server.
- Fuerte desbalanceo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y `train` (~150 cajas en todo el dataset) son raras; `train` obtiene 0,00 mAP@50, 0,00 mAP@50-95 y sus resultados son ruido estadistico.
- Objetos pequenos: la mediana de las cajas es de 0,09% del cuadro a 1280x720; semaforos y senales median ~16 px y ~21 px a resolucion nativa, de modo que las metricas dependen fuertemente de la resolucion de entrada.
- El modelo cubre solo deteccion 2D; las anotaciones de marcas viales y area transitable de BDD100K no se usan.
- Los resultados no estan desglosados por condiciones meteorologicas, hora del dia o tipo de escena, y la generalizacion fuera de escenas de carretera de EE. UU. no se ha evaluado.
- La licencia del modelo es AGPL-3.0, lo que impone obligaciones de copyleft en codigo derivado. Ademas, la licencia de los datos BDD100K permite redistribucion no comercial con aviso; el uso comercial requiere permiso aparte de la Oficina de Licencias de Tecnologia de UC Berkeley.
- La precision/recall usan la convencion de mejor F1, no la del leaderboard de BDD100K; la precision se midio en PyTorch y no sobre el motor TensorRT bf16.
- Las etiquetas proceden de la publicacion de BDD100K de 2018 (no de la publicacion de 2020) via un mirror de Kaggle en dos saltos, segun explica el autor.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos con umbral `conf` mal calibrado; el umbral recomendado en el ejemplo rapido es 0,25.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo26n
- Dataset BDD100K usado en el entrenamiento: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base (Ultralytics YOLO26): https://huggingface.co/Ultralytics/YOLO26
- Articulo referenciado en tags (arXiv 2606.03748): https://arxiv.org/abs/2606.03748
- Demo en video: https://huggingface.co/dronefreak/bdd100k-yolo26n/resolve/main/assets/demo_banner.mp4
