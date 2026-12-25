# dronefreak/bdd100k-yolov8s

## Resumen

`dronefreak/bdd100k-yolov8s` es un detector de objetos YOLOv8s (variante "small" de Ultralytics) afinado sobre el conjunto de datos BDD100K para escenas de conduccion. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, que agrupa una familia de detectores reentrenados con la misma receta y evaluados sobre el mismo split, lo que permite comparar arquitecturas de forma homogenea.

El modelo resuelve la deteccion 2D de diez clases relevantes para conduccion autonoma: persona, ciclista, coche, camion, autobus, tren, moto, bicicleta, semaforo y senal de trafico. Con 11,2 millones de parametros y 64,4 GFLOPs a 960 px, esta pensado para escenarios donde el coste computacional importa, como sistemas embarcados o pipelines de video en tiempo real.

Su relevancia actual es doble: por un lado ofrece una linea base reproducible y ligera para deteccion en escenas de trafico; por otro, su model card documenta de forma inusualmente explicita las limitaciones del conjunto (desequilibrio extremo de clases, objetos pequenos, etiquetas de 2018 y restricciones de licencia), algo poco habitual en modelos publicados en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de una etapa, CNN, familia Ultralytics) |
| Parametros totales | 11.159.502 (11,2 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no textual) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo del Hub; el ejemplo de uso descarga `best.pt` (PyTorch/Ultralytics) |

Datos adicionales: 64,4 GFLOPs a 960 px, tamano del repo 0,1 GB, libreria `ultralytics`, pipeline `object-detection`.

## Arquitectura y entrenamiento

Se trata de un YOLOv8s estandar de Ultralytics, un detector de una etapa con backbone CSP y cabeza anchor-free con asignacion dinamica de etiquetas, afinado sobre BDD100K. No hay innovaciones arquitectonicas propias: el aporte del autor es la receta de ajuste fino y la evaluacion homogenea dentro de DetectionBench.

El entrenamiento se realizo durante 50 epocas con paciencia de 10, batch automatico, resolucion de entrada de 960 px, optimizador SGD con learning rate 0.01 y semilla 0. El split de test usado corresponde a la validacion oficial de BDD100K (10.000 imagenes) mas un 15% reservado del split de entrenamiento oficial, porque el test oficial no tiene etiquetas publicas. Las etiquetas de deteccion proceden de la publicacion de anotaciones de 2018 de BDD100K, no de la version de 2020 del paper.

## Capacidades

- Deteccion de objetos 2D en imagenes de escenas de conduccion con diez clases: person, rider, car, truck, bus, train, motor, bike, traffic light y traffic sign.
- Inferencia en imagen individual o en video mediante la API de Ultralytics (`model.predict`).
- Salida con cajas, clases, confianza y, opcionalmente, visualizacion (`results[0].show()`).
- Integracion directa en el ecosistema Ultralytics (entrenamiento, validacion, exportacion a TensorRT y otros formatos).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision.
- No incluye etiquetas de carril ni area transitable de BDD100K; solo deteccion de objetos.

## Casos de uso

- Deteccion de vehiculos y peatones en video de camara frontal para prototipos de asistencia a la conduccion: el modelo procesa frames a 960 px con baja latencia y distingue coche, camion, autobus, persona, motor y bicicleta.
- Linea base academica para comparar detectores sobre BDD100K: el zoo de DetectionBench permite contrastar YOLOv8s con YOLOv10s, YOLO11s, RF-DETR Nano y otros bajo la misma evaluacion.
- Analisis offline de flotas o grabaciones: al ser ligero (11,2 M de parametros) puede ejecutarse en GPU de consumo o incluso CPU para procesar lotes de video.
- Localizacion de semaforos y senales de trafico en imagenes de alta resolucion: con 69,54 y 73,59 de mAP@50 respectivamente, es util como preprocesador para modulos de reconocimiento de senales.
- Sistemas de conteo de trafico: deteccion de car, truck, bus y bike sobre secuencias permite estimar flujos por carril.
- Educacion e investigacion en vision por computador: la receta reproducible (50 epocas, SGD, lr 0.01, 960 px) y el codigo de DetectionBench facilitan replicar experimentos.
- Prototipos de conduccion autonoma en entornos simulados o de investigacion: adecuado para validar pipelines antes de pasar a modelos de mayor capacidad.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test descrito (validacion oficial de BDD100K + 15% reservado del train). Metricas sin verificar (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (test) | 57,93 |
| mAP@50-95 (test) | 33,25 |
| Precision (mejor F1) | 75,38 |
| Recall (mejor F1) | 51,63 |
| Parametros | 11,2 M |
| FLOPs | 64,4 B @ 960 px |
| Latencia | 1,62 ms (617 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS |

Comparativa del zoo BDD100K de DetectionBench (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 61,55 | 35,88 | 77,04 | 56,05 | 3,71 |
| YOLOv10m | 61,13 | 35,63 | 76,78 | 55,65 | – |
| YOLO11m | 61,1 | 35,57 | 66,78 | 55,61 | 3,61 |
| YOLOv8m | 60,89 | 35,47 | 66,52 | 55,42 | 3,87 |
| YOLO26s | 58,76 | 33,86 | 75,49 | 53,07 | 1,73 |
| **YOLOv8s** | **57,93** | **33,25** | **75,38** | **51,63** | **1,62** |
| YOLOv10s | 57,64 | 33,34 | 75,02 | 52,12 | – |
| YOLO11s | 57,63 | 33,1 | 74,31 | 52,42 | 1,61 |
| RF-DETR Nano | 56,9 | 31,58 | 80,68 | 64,78 | 2,10 |
| YOLO26n | 52,25 | 29,23 | 72,56 | 46,87 | 0,91 |
| YOLOv9t | 52,04 | 29,46 | 71,34 | 46,72 | 1,38 |
| YOLOv10n | 51,95 | 29,31 | 71,58 | 46,62 | – |
| YOLOv8n | 51,67 | 29,09 | 70,95 | 46,59 | 0,77 |
| YOLO11n | 51,63 | 29,06 | 71,68 | 46,34 | 0,84 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| person | 68,66 | 35,81 |
| rider | 49,98 | 25,82 |
| car | 82,76 | 51,63 |
| truck | 67,84 | 49,79 |
| bus | 65,96 | 51,43 |
| train | 0,21 | 0,13 |
| motor | 49,06 | 23,65 |
| bike | 51,68 | 26,9 |
| traffic light | 69,54 | 27,44 |
| traffic sign | 73,59 | 39,89 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 11,2 M de parametros (del orden de 22 MB en fp32 y 11 MB en fp16/bf16); con buffers de activacion a 960 px cabe comodamente en cualquier GPU con 4 GB o mas, y en cuantizacion no documentada se espera un consumo aun menor.
- GPU recomendadas: el autor reporta latencia de 1,62 ms con TensorRT bf16 en una RTX 4070 SUPER. Para produccion en servidor serian adecuadas T4, L4, A10, A100 o H100, aunque el modelo no necesita GPUs de datacenter.
- Cabe en GPU de consumo: si, en cualquier RTX 30xx/40xx con 6 GB o mas; tambien en iGPU y CPU para inferencia por lotes sin requisitos de tiempo real.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT, ONNX u otros backends soportados por Ultralytics. No se documenta soporte especifico de vLLM, llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,62 ms por imagen (617 FPS) a batch 1, TensorRT bf16 en RTX 4070 SUPER, solo red y sin NMS. No hay datos de throughput en CPU ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (BDD100K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8s (este) | 11,2 M | No aplica | 57,93 | AGPL-3.0 | Hugging Face (dronefreak/bdd100k-yolov8s) |
| YOLO11s | No disponible | No aplica | 57,63 | AGPL-3.0 (Ultralytics) | DetectionBench / Ultralytics |
| YOLOv10s | No disponible | No aplica | 57,64 | AGPL-3.0 (Ultralytics) | DetectionBench / Ultralytics |
| RF-DETR Nano | No disponible | No aplica | 56,9 | No disponible | DetectionBench |
| YOLOv8m | No disponible | No aplica | 60,89 | AGPL-3.0 (Ultralytics) | DetectionBench / Ultralytics |

YOLOv8s ocupa una posicion intermedia: supera ligeramente a YOLO11s y YOLOv10s en mAP@50 con una latencia comparable (1,62 ms frente a 1,61 ms de YOLO11s), pero queda por debajo de las variantes medianas (YOLOv8m, YOLO11m, YOLOv10m, YOLO26m) a cambio de una latencia mas de dos veces menor. RF-DETR Nano ofrece mejor precision y recall con peor mAP y latencia algo mayor.

## Limitaciones y advertencias

- Desequilibrio extremo de clases: `car` (55,4%), `traffic sign` (18,6%) y `traffic light` (14,5%) dominan las cajas; `rider` (0,4%), `motor` (0,2%) y sobre todo `train` (unos 150 cajas en todo el conjunto) son raros. El mAP@50 de 0,21 en `train` esta practicamente en el nivel de ruido.
- Objetos pequenos: la mediana de las cajas cubre solo el 0,09% del fotograma de 1280x720; semaforos y senales tienen medianas de unos 16 y 21 px a resolucion nativa, por lo que su rendimiento depende fuertemente de la resolucion de entrada.
- Solo deteccion de objetos: se descartan las anotaciones de marcas viales y area transitable de BDD100K.
- Condiciones no desglosadas: las metricas se agregan sobre todas las condiciones meteorologicas, de iluminacion y de escena, y la generalizacion fuera de las carreteras estadounidenses de BDD100K no se ha probado.
- El split de test no es el leaderboard oficial de BDD100K: se usa la validacion oficial (10.000 imagenes) mas un 15% reservado del train, ya que el test oficial no tiene etiquetas publicas. Los resultados no son comparables con el leaderboard del paper.
- Etiquetas de 2018, no de 2020: las anotaciones proceden de la publicacion original de BDD100K y se obtuvieron via un espejo de Kaggle; el autor no pudo localizar ni verificar una version posterior.
- Licencia del modelo AGPL-3.0, con obligaciones de copyleft para uso en red. Ademas, la licencia de los datos BDD100K solo permite redistribucion con fines educativos, de investigacion y sin animo de lucro; el uso comercial requiere permiso expreso de UC Berkeley Office of Technology Licensing.
- Metricas declaradas por el autor y sin verificar (`verified: false`); la precision y el recall se miden al mejor F1, una convencion distinta a la de otros frameworks, por lo que no son directamente comparables con las de RF-DETR.
- La latencia se midio en TensorRT bf16 pero la precision en PyTorch: no hay garantia de que la exactitud se mantenga en el motor bf16.
- Riesgo de alucinacion: presente en cualquier detector (falsos positivos en clases raras como `train` y confusiones entre clases de dos ruedas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-yolov8s
- Dataset en Hugging Face: https://huggingface.co/datasets/dronefreak/BDD100K
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLOv8
- Demo (video en la model card): https://huggingface.co/dronefreak/bdd100k-yolov8s/resolve/main/assets/demo_banner.mp4
