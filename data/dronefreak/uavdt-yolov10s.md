# dronefreak/uavdt-yolov10s

## Resumen

`dronefreak/uavdt-yolov10s` es un ajuste fino del detector YOLOv10s (Ultralytics) sobre el conjunto de datos UAVDT, orientado a la deteccion de vehiculos en imagenes aereas captadas por drones. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa una familia de detectores de objetos entrenados y evaluados con la misma receta para permitir comparativas homogeneas entre arquitecturas (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR).

El modelo emplea la arquitectura YOLOv10s, una red convolucional de deteccion en una sola etapa con asignacion de etiquetas consistente y doble cabeza (one-to-one y one-to-many), con 8,1 millones de parametros. Es relevante porque aborda un regimen especialmente dificil: objetos muy pequenos (la caja mediana cubre solo el 0,14 % del area de la imagen) y un desequilibrio de clases extremo (el 94,6 % de las anotaciones son coches). Los resultados absolutos son bajos (mAP@50 del 28,85 %), por lo que la utilidad principal del artefacto es la comparacion relativa entre arquitecturas y la investigacion, no su despliegue directo en produccion.

El repositorio se actualizo por ultima vez el 24 de diciembre de 2026 y acumula 159 descargas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10s (detector CNN en una etapa, Ultralytics; base `Ultralytics/YOLOv10`) |
| Parametros totales | 8.110.978 (~8,1 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se documentan variantes GGUF, ONNX ni TensorRT) |
| Idiomas soportados | No disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `best.pt` (PyTorch) y safetensors segun los tags del Hub |

## Arquitectura y entrenamiento

YOLOv10s es un detector de objetos en una sola etapa basado en convoluciones, sin supresion no maxima (NMS) en inferencia gracias a su asignacion de etiquetas consistente y a la cabeza one-to-one, combinada con una cabeza one-to-many para el entrenamiento. El modelo usa 64,3 GFLOPs a 1024 px y deriva del checkpoint `Ultralytics/YOLOv10`.

El ajuste fino se realizo con el framework DetectionBench sobre UAVDT: 30 epocas configuradas con parada temprana en la epoca 12 (paciencia 8), batch automatico, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. La evaluacion emplea la funcion `val` de Ultralytics con confianza 0,001 e IoU 0,7; la precision y la exhaustividad se reportan en el umbral de mejor F1. No se documenta el numero de imagenes procesadas en entrenamiento, la composicion exacta del split ni si hubo tecnicas adicionales como aumento de datos especifico.

Un elemento importante del proceso es la division por secuencias de video (no por fotogramas) para evitar fuga de informacion entre entrenamiento y validacion, dado que las ~40,7 mil imagenes etiquetadas provienen de 50 secuencias y contienen fotogramas casi duplicados.

## Capacidades

- Deteccion de objetos en imagenes aereas (UAV) en tres clases: `car`, `truck` y `bus`.
- Localizacion de objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen.
- Inferencia de una sola pasada sin NMS (caracteristica nativa de YOLOv10), con menor latencia post-procesado.
- Integracion directa con la API de Ultralytics (`YOLO(...).predict(...)`) y con `huggingface_hub.hf_hub_download`.
- Capacidad de procesar fotogramas de video de forma secuencial (los datos de origen son clips de dron).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, generacion de texto ni modalidades de audio o lenguaje.

## Casos de uso

- Investigacion comparativa de detectores: el modelo esta disenado para insertarse en la tabla comparativa de DetectionBench junto a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR bajo la misma receta, lo que permite evaluar el impacto de la arquitectura YOLOv10s en deteccion aerea sin reentrenar.
- Analisis de trafico con drones como prueba de concepto: se puede desplegar en un pipeline de inferencia offline sobre clips aereos para estimar densidad de coches, aprovechando los 159 descargas del artefacto como indicador de uso experimental.
- Generacion de lineas base para modelos de deteccion de vehiculos: sirve como referencia (mAP@50 = 28,85 %) contra la que medir mejoras de modelos propios entrenados sobre UAVDT o datasets aereos similares.
- Deteccion de vehiculos pequenos en escenas urbanas desde altura: aunque el rendimiento global es bajo, la clase `car` alcanza 71,51 % de mAP@50, por lo que es util en escenarios donde solo interesa la clase mayoritaria.
- Monitorizacion de aparcamiento o conteo de vehiculos en secuencias de video: la arquitectura YOLOv10 sin NMS reduce latencia de post-procesado y elimina uno de los cuellos de botella habituales en pipelines de video.
- Evaluacion de tecnicas de reequilibrado de clases: el desequilibrio extremo del dataset (coche 94,6 %, camion 3,1 %, autobus 2,3 %) lo convierte en un banco de pruebas concreto para estrategias de loss weighting, oversampling o focal loss.
- Integracion como modulo de vision en experimentos de UAV: al cargarse con la API estandar de Ultralytics, se puede conectar a controladores o simuladores que consuman detecciones a 1024 px.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por el Hub) sobre el test split de UAVDT a 1024 px, con `val` de Ultralytics (confianza 0,001, IoU 0,7; precision y recall en el mejor F1):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 28,85 |
| mAP@50-95 | 16,48 |
| Precision | 36,53 |
| Recall | 33,16 |

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 71,51 | 39,02 |
| truck | 4,86 | 3,16 |
| bus | 10,19 | 7,25 |

Comparacion con modelos del mismo zoo (misma receta y evaluacion; latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | — |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| **YOLOv10s** | **28,85** | **16,48** | **36,53** | **33,16** | **—** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | — |

Nota del autor: YOLOv8, YOLOv9 y YOLO11 miden con NMS por defecto, no incluido en la latencia; YOLO a 1024 px y RF-DETR a 640 px.

## Requisitos de hardware

- Modelo de 8,1 M parametros y 64,3 GFLOPs a 1024 px: la VRAM de inferencia es reducida, aunque no se publica un valor concreto por cuantizacion; en bf16 el peso de red es de aproximadamente 16 MB, por lo que la mayor parte de la memoria la ocupa la activacion a 1024 px y los batches.
- Cabe con holgura en GPU de consumo: el propio autor reporta latencias en una RTX 4070 SUPER.
- GPU recomendadas: RTX 4070 SUPER (referencia medida por el autor); cualquier A100, H100, L40S o RTX 4090 sirve con gran margen y permite batches mayores o resoluciones superiores a 1024 px.
- Latencia reportada en la familia: entre 0,83 ms (YOLOv8n) y 23,43 ms (YOLOv9e) con TensorRT bf16 y batch 1 en RTX 4070 SUPER. Para YOLOv10s no se midio la latencia (guion en la tabla).
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportacion a TensorRT (formato usado para las latencias), ONNX u otros formatos de Ultralytics habituales. No se documentan recetas GGUF, Ollama, vLLM ni TGI (no aplica a un detector CNN).
- Throughput estimado: no disponible.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| YOLOv10s (este modelo) | 28,85 | 16,48 | AGPL-3.0 | Hugging Face, 159 descargas |
| YOLO11s (misma receta UAVDT) | 29,10 | 17,16 | AGPL-3.0 (Ultralytics) | Disponible en el zoo DetectionBench |
| YOLOv9s (misma receta UAVDT) | 31,82 | 18,71 | GPL-3.0 (Ultralytics) | Disponible en el zoo DetectionBench |
| YOLO26s (misma receta UAVDT) | 32,98 | 19,61 | No disponible en la ficha | Disponible en el zoo DetectionBench |
| RF-DETR Small (misma receta UAVDT) | 32,62 | 20,21 | No disponible en la ficha | Disponible en el zoo DetectionBench |

En la comparativa del zoo, YOLOv10s queda por debajo de casi todas las variantes de tamano small recientes (YOLO11s, YOLOv9s, YOLO26s, RF-DETR Small), aunque por encima de YOLOv10n, YOLOv8s y YOLO11n.

## Limitaciones y advertencias

- Desequilibrio de clases muy fuerte: `car` concentra el 94,6 % de las cajas anotadas; `truck` (3,1 %) y `bus` (2,3 %) se miden sobre muy pocos ejemplos y todos los modelos del zoo obtienen resultados mucho peores que en `car` (mAP@50 de 4,86 % y 10,19 %).
- Objetos muy pequenos: la caja mediana ocupa el 0,14 % del area (media 0,26 %), lo que deja los mAP absolutos muy bajos y hace que las cifras deban leerse como comparacion relativa, no como calidad de produccion.
- Datos derivados de video con fotogramas altamente correlacionados: alrededor de 40,7 mil imagenes provienen de 50 secuencias, con fotogramas consecutivos casi duplicados; la diversidad efectiva es mucho menor que el numero de imagenes sugiere.
- Las 50 secuencias de solo seguimiento de UAVDT no tienen etiquetas de deteccion y se excluyeron del entrenamiento.
- Densidad distinta por split (15,7 instancias/imagen en entrenamiento, 28,0 en validacion y 22,7 en test) porque contienen secuencias distintas; las metricas de validacion no predicen directamente las de test.
- Restriccion de datos: UAVDT se distribuye "solo para investigacion", sin permiso de redistribucion, por lo que el dataset no se replica en el Hub y debe obtenerse de la fuente oficial comprobando sus terminos.
- Licencia AGPL-3.0: cualquier uso en red o redistribucion del modelo obliga a publicar el codigo fuente modificado bajo la misma licencia; es una restriccion relevante para uso comercial cerrado.
- Riesgo de falsos positivos y falsos negativos elevado: la precision (36,53 %) y el recall (33,16 %) son bajos, por lo que no se recomienda confiar en detecciones individuales sin post-procesado ni validacion humana en entornos reales.
- Entrenamiento interrumpido en la epoca 12 de 30 (parada temprana con paciencia 8); no se indica si un entrenamiento mas largo mejoraria las metricas.
- No se documenta cuantizacion ni despliegue en formatos ligeros (INT8, GGUF), por lo que la unica referencia de latencia disponible es TensorRT bf16 en una GPU de escritorio.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10s
- Dataset UAVDT en el Hub: https://huggingface.co/datasets/dronefreak/UAVDT
- Codigo de entrenamiento y evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Demo (video): https://huggingface.co/dronefreak/uavdt-yolov10s/resolve/main/assets/demo_banner.mp4
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base: https://huggingface.co/Ultralytics/YOLOv10
