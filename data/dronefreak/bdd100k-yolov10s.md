# dronefreak/bdd100k-yolov10s

## Resumen
`dronefreak/bdd100k-yolov10s` es un modelo de deteccion de objetos en imagenes de conduccion autonoma, resultado del ajuste fino (fine-tuning) de `Ultralytics/YOLOv10s` sobre el conjunto de datos BDD100K. Lo publica el usuario dronefreak bajo el paraguas del proyecto DetectionBench, una receta comun de entrenamiento y evaluacion aplicada a una zoo de detectores YOLO y RF-DETR.

Resuelve el problema de deteccion 2D de objetos en escenas de trafico (coches, peatones, camiones, autobuses, semaforos, senales, motocicletas, bicicletas y trenes) con un modelo pequeno de 8,1 millones de parametros, entrenado a 960 px de resolucion. Su relevancia radica en que ofrece el rendimiento de una familia YOLO de ultima generacion con un coste computacional muy bajo, y ademas publica una comparativa exhaustiva con otras doce variantes bajo la misma receta, lo que permite comparar familias de forma homogenea.

El modelo tiene 8.116.396 parametros, consume 56,5 GFLOPs a 960 px y alcanza 57,64 de mAP@50 y 33,34 de mAP@50-95 en la particion de test. Se distribuye en safetensors y con licencia AGPL-3.0, con pesos compatibles con la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector de objetos basado en CNN, familia Ultralytics YOLOv10) |
| Parametros totales | 8.116.396 (8,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Resolucion de entrenamiento | 960 px |
| Coste computacional | 56,5 GFLOPs a 960 px |
| Tipos de cuantizacion | no disponible (se menciona bf16 en el contexto de latencia TensorRT, no es una opcion de cuantizacion del repo) |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; el codigo de ejemplo carga `best.pt` |
| Libreria | ultralytics |
| Modelo base | Ultralytics/YOLOv10 |

## Arquitectura y entrenamiento
El modelo es un detector YOLOv10 en su variante "s", una red convolucional de una sola etapa de la familia Ultralytics. Estos detectores se entrenan sin necesidad de non-maximum suppression (NMS) en la cabecera, lo que reduce postprocesado, aunque la model card aclara que la latencia reportada para otras familias YOLO no incluye NMS.

El ajuste fino se realizo sobre el dataset BDD100K con la receta de DetectionBench: 50 epocas, paciencia 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0,01 y semilla 0. La evaluacion se hizo con el comando `val` de Ultralytics con confianza 0,001 e IoU 0,7; la precision y el recall declarados corresponden a la confianza con mejor F1.

La model card detalla que el split de test usado no es el test oficial de BDD100K (sin etiquetas publicas): se ha usado la validacion oficial (10.000 imagenes) como test y una muestra aleatoria del 15% del train oficial como validacion. Las etiquetas de deteccion corresponden a la version de 2018, con etiquetas de lane marking y drivable area descartadas, por lo que el modelo cubre solo deteccion 2D de objetos.

## Capacidades
- Deteccion de objetos 2D en escenas de conduccion en las diez clases de BDD100K: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia sobre imagenes individuales mediante `model.predict()` con umbral de confianza configurable.
- Funcionamiento como red de una sola etapa apta para despliegue de baja latencia.
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidades de agentes ni multilingue, por ser un detector de vision.
- No se describe vision-language, audio ni modos "thinking".

## Casos de uso
- Deteccion de vehiculos y peatones en imagenes de trafico: el modelo identifica clases como car, truck, bus y person con mAP@50 de 82,49, 67,45, 66,24 y 68,54 respectivamente, por lo que se puede usar para analisis de aforos y conteo en imagenes archivadas.
- Analisis de seguridad vial: detecta semaforos y senales (mAP@50 de 69,46 y 73,45), lo que permite construir pipelines de revision de escenas donde la percepcion de senales y semaforos es critica.
- Prototipado rapido de sistemas ADAS sobre BDD100K: al estar ajustado sobre este dataset y con 8,1M de parametros, sirve como linea base de deteccion en trabajos de investigacion academica y benchmarks comparativos.
- Aplicaciones de conteo de trafico en escenas urbanas: la alta precision (75,02%) con un mAP@50 de 57,64 lo hace adecuado para detectar vehiculos en imagenes de camara a 960 px; no se recomienda para trenes dado que la clase train obtiene 0,0.
- Despliegue en hardware de bajo coste: 56,5 GFLOPs a 960 px y 8,1 M de parametros permiten ejecucion en GPU de consumo o incluso CPU, con latencias del orden de 1,6 ms en TensorRT bf16 sobre RTX 4070 SUPER segun la comparativa de la zoo (no se mide directamente YOLOv10s en el documento).
- Integracion en herramientas de etiquetado y validacion: el formato `.pt` y la API de Ultralytics permiten incorporar el modelo como pre-etiquetador en pipelines de anotacion supervisada.
- Investigacion sobre desequilibrio de clases: al exponer resultados por clase y advertir de clases raras (rider, motor, train), sirve para estudiar tecnicas de reponderacion o aumento de datos en deteccion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre BDD100K, split de test a 960 px, Ultralytics `val` con conf 0,001 e IoU 0,7:

| Metrica | Valor |
|---|---|
| mAP@50 | 57,64 |
| mAP@50-95 | 33,34 |
| Precision | 75,02 |
| Recall | 52,12 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,54 | 35,76 |
| rider | 50,32 | 26,53 |
| car | 82,49 | 51,66 |
| truck | 67,45 | 49,63 |
| bus | 66,24 | 51,65 |
| train | 0,0 | 0,0 |
| motor | 47,39 | 24,12 |
| bike | 51,03 | 26,61 |
| traffic light | 69,46 | 27,47 |
| traffic sign | 73,45 | 40,02 |

Comparativa dentro de la zoo de BDD100K (misma receta, split de test, todas las filas son datos del autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | no medido |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| YOLOv8s | 57,93 | 33,25 | 75,38 | 51,63 | 1,62 |
| **YOLOv10s** | **57,64** | **33,34** | **75,02** | **52,12** | no medido |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,1 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | no medido |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Nota de la model card: la latencia se midio con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; YOLO a 960 px y RF-DETR a 576 px; para YOLOv8, YOLOv9, YOLO11 y YOLO26 no se incluye NMS. Un guion significa no medido.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 8,1 M de parametros el peso en bf16 ocupa aproximadamente decenas de MB (dato no confirmado en la informacion proporcionada), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: por encima de cualquier umbral de memoria relevante; la model card reporta latencias medidas en RTX 4070 SUPER con TensorRT bf16.
- Cabe en GPU de consumo: si, incluidas GPUs de gama de entrada; la zoo reporta latencias de 0,77-3,87 ms para modelos YOLO de 3 a 25 M de parametros en RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (pipeline principal con `.pt` y exportacion a TensorRT, ONNX y otros formatos que soporte la libreria); no se mencionan vLLM, llama.cpp, Ollama ni TGI por tratarse de un modelo de vision.
- Latencia y throughput: para YOLOv10s no hay latencia medida en la model card ("–"); las familias comparables alrededor de este tamano se situan en 1,61-1,73 ms (YOLO11s, YOLOv8s, YOLO26s) con TensorRT bf16 sin NMS.

## Comparativa con modelos similares
La comparativa mas directa es la proporcionada por el propio autor en la zoo de BDD100K, evaluada con la misma receta. Frente a modelos de tamano similar:

| Aspecto | YOLOv10s (este) | YOLOv8s (BDD100K) | YOLO11s (BDD100K) | YOLO26s (BDD100K) |
|---|---:|---:|---:|---:|
| mAP@50 | 57,64 | 57,93 | 57,63 | 58,76 |
| mAP@50-95 | 33,34 | 33,25 | 33,1 | 33,86 |
| Precision | 75,02 | 75,38 | 74,31 | 75,49 |
| Recall | 52,12 | 51,63 | 52,42 | 53,07 |
| Latencia (ms) | no medido | 1,62 | 1,61 | 1,73 |
| Parametros | 8,1 M | no disponible en la info | no disponible | no disponible |
| Licencia | AGPL-3.0 | no disponible | no disponible | no disponible |

Los modelos de tamano medio (YOLOv10m, YOLO11m, YOLO26m) obtienen 60,9-61,6 de mAP@50 con latencias de 3,6-3,9 ms, mientras que las variantes "n" se quedan en 51,6-52,3 de mAP@50; el YOLOv10s se situa claramente por encima de estas ultimas. RF-DETR Nano obtiene 56,9 de mAP@50 con una precision y recall sustancialmente mayores (80,68 y 64,78) a 576 px.

Para el resto de modelos de referencia en deteccion de trafico no cubiertos por la zoo no hay datos disponibles.

## Limitaciones y advertencias
- Los resultados no son comparables con la leaderboard oficial de test de BDD100K: el split de test usados es la validacion oficial (10.000 imagenes) y un 15% del train oficial se reserva para validacion.
- Desequilibrio severo de clases: car (55,4%), traffic sign (18,6%) y traffic light (14,5%) dominan las cajas, mientras que rider (0,4%), motor (0,2%) y sobre todo train (unas 150 cajas en todo el dataset) son raros; la metrica de train es 0,0 y se mide sobre muy pocos ejemplos.
- Objetos pequenos: la caja mediana cubre solo el 0,09% del fotograma 1280x720 y las clases mas dificiles (semaforos y senales) tienen medianas de aproximadamente 16 y 21 px a resolucion nativa, por lo que sus resultados dependen mucho de la resolucion de entrada.
- Solo deteccion 2D de objetos: no cubre lane marking ni drivable area.
- Las condiciones no se desglosan por clima, hora del dia o tipo de escena; la generalizacion fuera de las carreteras estadounidenses de BDD100K no ha sido probada.
- Licencia del modelo AGPL-3.0: uso en produccion y distribucion con copyleft de red.
- Licencia de los datos BDD100K: permite redistribucion para fines educativos, de investigacion y sin animo de lucro con aviso; el uso comercial requiere permiso separado de la Office of Technology Licensing de UC Berkeley, no es una autorizacion generica de no redistribucion.
- Las etiquetas de deteccion son de la version de 2018 (no de la publicacion de 2020), obtenidas a traves de un espejo de Kaggle; ver la tarjeta del dataset para el detalle.
- Riesgo de alucinacion de detecciones: con umbrales de confianza bajos como 0,001 (los usados en evaluacion) aparecen falsos positivos; en produccion se recomienda un umbral de inferencia mayor, como 0,25 en el ejemplo de la model card.
- No se han realizado mas comprobaciones de sesgo o robustez fuera de los datos proporcionados.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov10s
- Dataset: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
- Demo (poster y video): https://huggingface.co/dronefreak/bdd100k-yolov10s/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/bdd100k-yolov10s/resolve/main/assets/demo_banner.mp4
- Paper YOLOv10 (referencia arXiv indicada en las etiquetas): https://arxiv.org/abs/2405.14458
