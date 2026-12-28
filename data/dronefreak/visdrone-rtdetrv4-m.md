# dronefreak/visdrone-rtdetrv4-m

## Resumen
visdrone-rtdetrv4-m es un modelo de deteccion de objetos de tipo transformer (RT-DETRv4, variante M) afinado sobre el conjunto VisDrone2019-DET para deteccion de objetos pequenos en imagenes aereas capturadas por drones. Lo publica el usuario dronefreak en Hugging Face y esta construido sobre la base RT-DETRv4 preentrenada en COCO, con un codificador ligero destilado de un profesor DINOv3 ViT-B/16 congelado durante el entrenamiento; dicho profesor no es necesario en inferencia.

El modelo cuenta con 19,4 millones de parametros y procesa entradas de 960x960 en evaluacion, con 122,4B FLOPs declarados. Resuelve el problema especifico de la deteccion aerea de objetos muy pequenos y densos: el conjunto VisDrone tiene de media unas 53 cajas anotadas por imagen, con aproximadamente el 69 % de las cajas ocupando menos del 0,1 % del area de la imagen. Es relevante ahora porque aplica la familia RT-DETRv4 (reciente, de finales de 2025) a una tarea de nicho con fuerte desbalance de clases, y lo publica con pesos en safetensors y configuracion reproducible.

La licencia es Apache 2.0, lo que permite uso comercial, aunque el conjunto de datos original VisDrone esta bajo CC BY. El repositorio ocupa 0,2 GB y el modelo declara 42 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv4 (detector transformer end-to-end tipo DETR), variante M, con codificador ligero destilado de DINOv3 ViT-B/16 |
| Parametros totales | 19.827.445 (19,4M segun la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 960x960 en evaluacion) |
| Tipos de cuantizacion | no disponible (se menciona exportacion a ONNX; no se publican recetas de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componentes de lenguaje) |
| Licencia | Apache 2.0 (pesos del modelo); el dataset VisDrone es CC BY |
| Formato de pesos | safetensors y model.pth (PTH/EMA); config.yaml; exportable a ONNX |
| Tarea / pipeline | object-detection |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| FLOPs | 122,4B |
| Resolucion de evaluacion | 960x960 |
| Clases | 11 categorias VisDrone (pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor, others) |

## Arquitectura y entrenamiento
El modelo es un detector RT-DETRv4 en su variante M (medium), una arquitectura de deteccion end-to-end basada en transformer que elimina la necesidad de NMS. El codificador ligero se obtiene mediante destilacion desde un profesor DINOv3 ViT-B/16 congelado (pesos dinov3_vitb16_pretrain_lvd1689m.pth); el profesor solo se usa en entrenamiento y no se requiere en inferencia. El modelo se inicializa desde los pesos RT-DETRv4-M preentrenados en COCO y se afina sobre VisDrone2019-DET.

El entrenamiento se realizo durante 102 epocas con batch 6 y entradas de 960x960, optimizador AdamW con learning rate 7,5e-05, weight decay 0,0001, planificador flat-cosine y semilla 0. El checkpoint publicado es best_stg2.pth con pesos EMA, guardado en la epoca 97. Se uso la base de codigo RT-DETRv4 del autor (no la receta DetectionBench), por lo que los resultados no son directamente comparables con el zoo que el propio autor publica con la receta DetectionBench.

## Capacidades
- Deteccion de objetos en imagenes aereas y capturadas por drones, con enfasis en objetos pequenos y de alta densidad.
- Deteccion de 11 clases VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Inferencia sobre imagenes individuales y sobre video (el script de inferencia acepta rutas de imagen o de video).
- Deteccion end-to-end sin NMS, propia de la familia DETR.
- Exportacion a ONNX con verificacion de paridad (`export_onnx.py --check`) e inferencia via ONNX Runtime.
- No ofrece generacion de texto, razonamiento simbolico, codigo ni capacidades multimodales o de lenguaje; es exclusivamente un modelo de vision para deteccion.
- No declara tool calling, soporte de agentes ni modo de razonamiento.

## Casos de uso
- Vigilancia aerea con drones: deteccion de vehiculos y personas en imagenes de gran altitud, aprovechando el ajuste especifico sobre VisDrone y su rendimiento en clases como car (mAP@50 83,2) y bus (71,11).
- Analisis de trafico en imagenes aereas: conteo y localizacion de coches, furgonetas y camiones en vistas de dron para estudios de flujo vehicular, dado el buen rendimiento en clases vehiculares grandes.
- Videoanalitica en tiempo real: el script de inferencia admite video, y el modelo exporta a ONNX para desplegar en pipelines con latencia controlada (la model card recoge latencias de la familia en el orden de milisegundos por imagen en TensorRT bf16 sobre RTX 4070 SUPER, aunque no medida para este modelo concreto).
- Integracion en plataformas de vision con requisitos de licencia permisiva: al ser Apache 2.0, puede incrustarse en productos comerciales sin las restricciones de licencias copyleft.
- Sistemas de monitorizacion de espacios publicos desde aeronaves: deteccion de peatones y grupos de personas, con la salvedad de que el rendimiento en personas es moderado (pedestrian mAP@50 44,04; people 32,43).
- Investigacion en deteccion de objetos pequenos: sirve como linea base reproducible para experimentos sobre destilacion con DINOv3 y arquitecturas DETR aplicadas a dominios aereos.
- Automatizacion de procesos de etiquetado asistido: uso del modelo para preanotar imagenes aereas antes de revision humana, reduciendo el coste de anotacion en datasets de drones.

## Benchmarks y rendimiento
Resultados declarados por el autor (no verificados) sobre el split test de VisDrone, evaluacion estilo COCO con hasta 100 detecciones por imagen, precision y recall calculados en la confianza de mejor F1 promediada por clase:

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 46,95 |
| mAP@50-95 (%) | 27,81 |
| Precision (%) | 55,62 |
| Recall (%) | 48,95 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 44,04 | 19,30 |
| people | 32,43 | 12,43 |
| bicycle | 25,37 | 12,25 |
| car | 83,20 | 53,94 |
| van | 49,49 | 34,46 |
| truck | 54,31 | 36,87 |
| tricycle | 32,86 | 18,62 |
| awning-tricycle | 28,30 | 17,61 |
| bus | 71,11 | 51,13 |
| motor | 48,42 | 21,52 |
| others | 0,00 | 0,00 |

Contexto comparativo del zoo VisDrone publicado por el autor con la receta DetectionBench (no directamente comparable con este modelo, que uso la base de codigo RT-DETRv4):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

La latencia se midio con TensorRT bf16, batch 1, sobre RTX 4070 SUPER, solo red; YOLO a 1280 px, RF-DETR a 640 px; no incluye NMS para YOLOv8/9/11/26. No se proporciona latencia medida para este checkpoint RT-DETRv4-M.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Con 19,4M de parametros y entradas de 960x960, la inferencia en fp16/bf16 es ligera (del orden de pocos GB incluyendo activaciones); con precision completa tambien cabe en GPU de consumo.
- GPU recomendadas: cualquier GPU NVIDIA moderna con soporte CUDA; el autor uso una RTX 4070 SUPER para las mediciones de latencia del zoo. A100 y H100 son validas pero sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si; el modelo de ~20M de parametros y 122,4B FLOPs a 960x960 es viable en GPUs de gama media. La latencia concreta en RTX 4070 SUPER no se reporta para este checkpoint.
- Opciones de despliegue: PyTorch con la base de codigo RT-DETRv4 (`tools/inference/torch_inf.py`); exportacion e inferencia ONNX (`tools/deployment/export_onnx.py` y `tools/inference/onnx_inf.py`); no hay paquete pip ni integracion declarada con vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia y throughput: la del zoo de referencia (YOLOs y RF-DETR) oscila entre 1,18 y 7,75 ms en RTX 4070 SUPER con TensorRT bf16; para este checkpoint no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / resolucion | mAP@50 (VisDrone) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| visdrone-rtdetrv4-m (este) | 19,4M | 960x960 | 46,95 | 27,81 | Apache 2.0 | Hugging Face |
| YOLO26m (zoo autor) | no disponible | 1280 px | 49,11 | 29,24 | no disponible | zoo del autor |
| YOLO11m (zoo autor) | no disponible | 1280 px | 48,03 | 28,56 | no disponible | zoo del autor |
| YOLOv8m (zoo autor) | no disponible | 1280 px | 45,47 | 26,94 | no disponible | zoo del autor |
| RF-DETR Medium (zoo autor) | no disponible | 640 px | 39,62 | 21,99 | no disponible | zoo del autor |

Nota: las filas del zoo del autor se entrenaron con la receta DetectionBench y no son directamente comparables con este checkpoint, entrenado con la base de codigo RT-DETRv4. Los parametros de los modelos del zoo no se detallan en la informacion disponible.

## Limitaciones y advertencias
- Clases raras y desbalance severo: car (42,21 %) y pedestrian (23,12 %) suponen dos tercios de las cajas anotadas; awning-tricycle (0,95 %) y tricycle (1,40 %) son minoritarias, y la clase "others" no tiene instancias anotadas en entrenamiento, por lo que su AP es siempre 0.
- Objetos extremadamente pequenos: alrededor del 69 % de las cajas ocupan menos del 0,1 % del area de la imagen; el redimensionado a una resolucion cuadrada fija encoge aun mas estos objetos y degrada la deteccion de categorias pequenas.
- Riesgo de falsos positivos y negativos en escenas densas: precision 55,62 % y recall 48,95 % dejan margen a errores considerables en produccion.
- Resultados no verificados: las metricas del model-index tienen `verified: false` y provienen del propio autor.
- Comparabilidad limitada: entrenado con la base de codigo RT-DETRv4 en lugar de la receta DetectionBench, por lo que no es directamente comparable con el zoo publicado.
- Dependencia de codigo externo: no hay paquete pip; la carga de pesos requiere clonar el repositorio RT-DETRv4 y usar `config.yaml` junto con `model.pth`.
- Modelo de dominio especifico: optimizado para imagenes aereas de dron; su comportamiento fuera de ese dominio (vision en interiores, terrestre a baja altura, etc.) no esta documentado.
- Licencia: los pesos son Apache 2.0, pero el dataset original VisDrone esta bajo CC BY; conviene verificar obligaciones de atribucion si se redistribuye el modelo entrenado.
- Sesgos: no se documentan analisis de sesgo geografico, de iluminacion o de condiciones meteorologicas; el dataset VisDrone procede de escenas aereas urbanas y puede no representar otros entornos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rtdetrv4-m
- Repositorio de codigo RT-DETRv4: https://github.com/dronefreak/RT-DETRv4
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Articulo VisDrone (arxiv:1804.07437): https://arxiv.org/abs/1804.07437
- Articulo referenciado (arxiv:2510.25257): https://arxiv.org/abs/2510.25257
- Articulo referenciado (arxiv:2508.10104): https://arxiv.org/abs/2508.10104
- Recursos del repositorio (video/ poster de demo): https://huggingface.co/dronefreak/visdrone-rtdetrv4-m/resolve/main/assets/demo_banner.mp4
