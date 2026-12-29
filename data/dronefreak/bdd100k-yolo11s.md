# dronefreak/bdd100k-yolo11s

## Resumen

`dronefreak/bdd100k-yolo11s` es un modelo de deteccion de objetos obtenido mediante ajuste fino de Ultralytics YOLO11s sobre el conjunto de datos BDD100K (escenas de conduccion). Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion compartida por una familia completa de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) para permitir comparaciones homogeneas sobre el mismo dataset.

El modelo resuelve el problema de detectar 10 clases de objetos relevantes para conduccion autonoma (persona, ciclista, coche, camion, autobus, tren, motocicleta, bicicleta, semaforo y senal de trafico) en imagenes de 960 px. Con 9,46 millones de parametros y 48,8 GFLOPs a 960 px, es un detector compacto orientado a inferencia de baja latencia (1,61 ms por imagen, 622 FPS en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS).

Su relevancia radica en que proporciona una linea base reproducible y comparada con otras 13 configuraciones sobre el mismo split, ademas de resultados por clase que exponen carencias concretas (tren con 0,2 mAP@50, motor y rider por debajo de 49). La licencia AGPL-3.0 del codigo Ultralytics y la licencia no comercial de los datos BDD100K condicionan su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (detector de objetos de una etapa, CNN con backbone y neck tipo C3k2/SPPF segun Ultralytics) |
| Parametros totales | 9.461.646 (~9,5 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada de entrenamiento 960 px |
| Tipos de cuantizacion | no disponibles en la informacion proporcionada; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 (codigo/modelo); datos BDD100K con licencia no comercial |
| Formato de pesos | safetensors (tag del Hub) y `best.pt` (PyTorch, usado en el quick start); libreria `ultralytics` |

## Arquitectura y entrenamiento

Se trata de un detector YOLO11 de escala "s" (small) de Ultralytics, con 9,5 millones de parametros y 48,8 GFLOPs a 960 px. La arquitectura sigue el esquema de una etapa con backbone convolucional, neck de fusion multiescala y cabeza de deteccion acoplada; no hay componente Transformer ni mecanismo de atencion destacado en la informacion disponible. Se anuncia como detector 2D de objetos, sin anotaciones de lineas de carril ni areas transitables.

El ajuste fino se realizo durante 50 epocas con paciencia 10, batch automatico, resolucion de 960 px, optimizador SGD con lr 0,01 y semilla 0. El conjunto de datos es BDD100K (10 clases de deteccion), con un slice aleatorio del 15 % del train oficial reservado para validacion y el split `test` equivalente al validation oficial de 10.000 imagenes. No se mencionan tecnicas de RLHF/DPO (no aplican), ni aumento de datos, ni decodificacion especulativa. La evaluacion se hizo con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7) a 960 px; precision y recall se reportan en la confianza de mejor F1.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion, con 10 clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Devuelve cajas delimitadoras con puntuacion de confianza; en el ejemplo de uso se filtra con `conf=0.25`.
- Integracion directa con la libreria `ultralytics` (`YOLO(...).predict(...)`) y carga desde el Hub mediante `hf_hub_download`.
- Exportacion a formatos de despliegue de Ultralytics (TensorRT bf16, segun la medicion reportada); no se detallan otros formatos exportados en la informacion proporcionada.
- Sin capacidades linguisticas, de tool calling, agentes, razonamiento o generacion de texto.
- Sin modo de vision-lenguaje ni audio.
- No cubre segmentacion ni deteccion de lineas de carril o area transitable (las anotaciones correspondientes de BDD100K se descartaron).

## Casos de uso

- Prototipado de percepcion para conduccion autonoma: el modelo detecta vehiculos, peatones y ciclistas en imagenes de 1280x720 reescaladas a 960 px con 33,1 mAP@50-95, suficiente para validar pipelines de percepcion antes de pasar a modelos mayores.
- Deteccion de trafico en tiempo real en vehiculos embarcados: con 9,5 M de parametros y 1,61 ms por imagen en TensorRT bf16 (sin NMS), es viable en GPUs de gama media y en plataformas con presupuesto termico limitado, como sistemas de asistencia a la conduccion.
- Deteccion de senales y semaforos para analisis de escenas urbanas: obtiene 73,48 mAP@50 en senales y 69,56 mAP@50 en semaforos, siendo util para inventario de senalizacion en grabaciones de flota, aunque con dependencia fuerte de la resolucion de entrada.
- Procesado por lotes de datasets de video de trafico: al procesar cientos de miles de fotogramas sin GPU de gran VRAM, sirve para etiquetado asistido y curacion de datasets de conduccion.
- Linea base de comparacion en investigacion: el model zoo de DetectionBench publica resultados homogeneos de 13 configuraciones, por lo que este modelo sirve como referencia "small" para justificar elecciones de arquitectura en articulos o informes tecnicos.
- Monitorizacion de aforo y ocupacion viaria en camaras fijas: la clase `car` alcanza 82,48 mAP@50 y `truck` 67,33, adecuado para conteo aproximado de vehiculos en tramos con iluminacion y clima variados, con la advertencia de generalizacion fuera de escenas de EE. UU.
- Filtrado previo en pipelines de vision multimodal: usar el detector como etapa de regiones de interes antes de un VLM mas costoso, reduciendo el numero de crop a procesar.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados, split `test` = validation oficial de BDD100K, 10.000 imagenes, 960 px, `val` de Ultralytics con conf 0,001 e IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 57,63 |
| mAP@50-95 | 33,1 |
| Precision | 74,31 |
| Recall | 52,42 |

Comparativa dentro del model zoo de DetectionBench (mismo recipe, test split, latencia TensorRT bf16 batch 1 en RTX 4070 SUPER, solo red, sin NMS para YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| **YOLO11s** | **57,63** | **33,1** | **74,31** | **52,42** | **1,61** |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,1 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,04 | 35,42 |
| rider | 48,69 | 25,05 |
| car | 82,48 | 51,56 |
| truck | 67,33 | 49,54 |
| bus | 66,07 | 51,25 |
| train | 0,2 | 0,12 |
| motor | 48,18 | 24,03 |
| bike | 52,33 | 26,59 |
| traffic light | 69,56 | 27,52 |
| traffic sign | 73,48 | 39,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona de forma explicita; con 9,5 M de parametros en FP32 serian ~38 MB de pesos y ~76 MB en FP16/BF16, mas activaciones a 960 px, lo que cabe holgadamente en cualquier GPU de 8 GB o incluso en GPUs integradas.
- GPU recomendadas: cualquiera con soporte de TensorRT o PyTorch; el autor midio latencia en RTX 4070 SUPER (1,61 ms por imagen, 622 FPS, TensorRT bf16, batch 1, sin NMS). Para volumen alto, A100/H100 permitirian batching mayor, aunque no se aportan mediciones.
- Cabe en GPU de consumo: si, la medicion reportada es justamente sobre una RTX 4070 SUPER de consumo; tambien seria esperable en RTX 3060, RTX 4060, RTX 3090 o RTX 4090 dado el tamano reducido, pero solo la RTX 4070 SUPER esta documentada.
- Opciones de despliegue: libreria `ultralytics` (PyTorch, con descarga del `best.pt` desde el Hub) y TensorRT bf16 (formato testado); por arquitectura YOLO11 tambien serian compatibles ONNX, OpenVINO, CoreML y llama.cpp no aplica, aunque no estan documentados en la informacion disponible.
- Latencia y throughput: 1,61 ms por imagen y ~622 FPS en la configuracion mencionada (solo red neuronal, batch 1, TensorRT bf16, RTX 4070 SUPER). La precision de los resultados se midio en PyTorch, no sobre el motor bf16.
- FLOPs: 48,8 GFLOPs a 960 px. Entrada recomendada: 960 px (resolucion de entrenamiento); subir la resolucion mejora clases de objetos pequenos como semaforos y senales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| YOLO11s (este) | ~9,5 M | 960 px | 57,63 | 33,1 | 1,61 | AGPL-3.0 (modelo) + datos no comerciales | Hub (374 descargas) |
| YOLOv8s | no disponible en la informacion | 960 px | 57,93 | 33,25 | 1,62 | AGPL-3.0 (Ultralytics) | mismo zoo DetectionBench |
| YOLOv10s | no disponible | 960 px | 57,64 | 33,34 | – (no medido) | AGPL-3.0 (Ultralytics) | mismo zoo DetectionBench |
| YOLO26s | no disponible | 960 px | 58,76 | 33,86 | 1,73 | AGPL-3.0 (Ultralytics) | mismo zoo DetectionBench |
| RF-DETR Nano | no disponible | 576 px | 56,9 | 31,58 | 2,1 | no disponible | mismo zoo DetectionBench |

Lectura: YOLO11s queda practicamente empatado con YOLOv8s y YOLOv10s dentro del margen de ~0,3 puntos de mAP@50, por debajo de YOLO26s (58,76) y por encima de RF-DETR Nano en mAP@50-95 pese a que RF-DETR Nano reporta precision y recall superiores (80,68 / 64,78 frente a 74,31 / 52,42 en sus respectivas convenciones de mejor F1). La latencia de YOLO11s (1,61 ms) es la menor entre los modelos "s" medidos.

## Limitaciones y advertencias

- `train` es practicamente inutilizable: 0,2 mAP@50 con unas 150 cajas en todo el dataset; los resultados de esa clase equivalen a ruido.
- Desbalance severo de clases: `car` (55,4 % de las cajas), `traffic sign` (18,6 %) y `traffic light` (14,5 %) dominan; `rider` (0,4 %), `motor` (0,2 %) y `train` son muy minoritarias, con rendimiento bajo (rider 48,69, motor 48,18 mAP@50).
- Objetos pequenos: la caja mediana ocupa solo el 0,09 % del fotograma de 1280x720; semaforos y senales tienen medianas de ~16 px y ~21 px, por lo que su rendimiento depende criticamente de la resolucion de entrada. A 960 px el recall global es 52,42, con falsos negativos frecuentes.
- No comparable con la leaderboard oficial de BDD100K: el test oficial no tiene etiquetas publicadas; el `test` aqui es el validation oficial (10.000 imagenes) y el train reserva un 15 % con semilla fija para validacion.
- Etiquetas de la version 2018, no las de la publicacion de 2020, procedentes de un espejo intermedio de Kaggle segun la model card.
- Solo deteccion 2D: no incluye lineas de carril ni area transitable de BDD100K.
- Resultados agregados sin desglose por clima, hora del dia o tipo de escena, y sin pruebas de generalizacion fuera de las escenas viales de EE. UU. que cubre BDD100K.
- Licencia AGPL-3.0 del codigo Ultralytics: uso comercial y distribucion requieren cumplir las obligaciones copyleft; la licencia de los datos BDD100K permite redistribucion solo con fines educativos, de investigacion y sin animo de lucro, y el uso comercial necesita permiso separado de UC Berkeley (Office of Technology Licensing), no una simple autorizacion de no redistribucion.
- Riesgo de alucinacion en el sentido de falsos positivos: la precision se mide en la confianza de mejor F1 (74,31) y el umbral de ejemplo es 0,25; en produccion conviene calibrar el umbral segun la aplicacion.
- Las metricas de latencia se midieron sobre TensorRT bf16 pero las de precision en PyTorch, por lo que el rendimiento del motor cuantizado no esta validado numericamente.
- 0 likes y 374 descargas: modelo con escasa validacion comunitaria, publicado en 2026-09-24 y actualizado en 2026-12-28.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolo11s
- Dataset BDD100K usado: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Articulo arXiv referenciado en los tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Demo en video del modelo: https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/assets/demo_banner.mp4
- Poster del demo: https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion normalizada: https://huggingface.co/dronefreak/bdd100k-yolo11s/resolve/main/confusion_matrix_normalized.png
