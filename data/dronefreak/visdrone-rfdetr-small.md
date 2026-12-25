# dronefreak/visdrone-rfdetr-small

## Resumen

`dronefreak/visdrone-rfdetr-small` es un modelo de deteccion de objetos en imagenes aereas obtenido por ajuste fino del transformer de deteccion en tiempo real RF-DETR Small de Roboflow sobre el conjunto de datos VisDrone-DET. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que evalua de forma homogenea distintas familias de detectores sobre el mismo dataset y la misma receta de entrenamiento. El modelo resuelve la deteccion de objetos pequenos captados desde dron (peatones, vehiculos, bicicletas, autobuses y clases afines) en imagenes de 640 px.

Arquitectonicamente es un detector basado en transformer (DETR) con backbone DINOv2 y 32,1 millones de parametros, derivado del checkpoint base `Roboflow/rf-detr-small`. Frente a los detectores YOLO de tamano similar, no requiere supresion de no maximos (NMS) y alcanza una latencia de red de 2,36 ms (423 FPS) en un motor TensorRT bf16 sobre una RTX 4070 SUPER. Su interes actual es doble: por un lado, ofrece una alternativa DETR ligera y desplegable en tiempo real para vision aerea; por otro, sirve como referencia reproducible de comparacion entre familias de detectores sobre un dataset especialmente dificil por densidad de objetos y desequilibrio de clases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector transformer (DETR) RF-DETR Small con backbone DINOv2 |
| Parametros totales | 32,1 M (32.1M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | bf16 (motor TensorRT); el resto no disponible |
| Idiomas soportados | no disponible (modelo de vision sin capacidades linguisticas) |
| Licencia | apache-2.0 en el repositorio (ver advertencias sobre la licencia del dataset) |
| Formato de pesos | safetensors y checkpoint en PyTorch (`checkpoint_best_total.pth`) |
| Tamano del repositorio | 0,4 GB |
| Tarea (pipeline) | object-detection |
| Libreria | `rfdetr` |
| Modelo base | Roboflow/rf-detr-small |
| Dataset de ajuste | Voxel51/VisDrone2019-DET |
| Descargas / likes | 88 / 0 |
| Creado / actualizado | 2026-08-06 / 2026-12-24 |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-small`, un detector de la familia RF-DETR (Real-Time Detection Transformer) presentada en ICLR 2026, con backbone DINOv2 y cabeza de deteccion tipo DETR que produce conjuntos de cajas sin necesidad de NMS. Se ha ajustado sobre VisDrone-DET con la receta comun de DetectionBench: 100 epocas con parada temprana en la epoca 54, paciencia de 20, tamano de lote 12, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. No se informa del numero total de tokens ni de si se aplicaron tecnicas de RLHF o DPO, algo que no aplica a un detector.

El dataset de ajuste presenta un desequilibrio de clases severo: `car` (42,21 %) y `pedestrian` (23,12 %) concentran dos tercios de las anotaciones, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son residuales; la clase `others` no tiene ninguna instancia anotada en entrenamiento. Ademas, la densidad de objetos es extrema, con unas 53 cajas anotadas por imagen de media y alrededor del 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen, lo que refleja el reto de deteccion de objetos pequenos a gran altitud propio de VisDrone.

## Capacidades

- Deteccion de objetos en imagenes aereas y captadas desde dron, con 10 clases utiles: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus y motor.
- Inferencia en tiempo real: 2,36 ms por imagen (423 FPS) en TensorRT bf16 con lote 1 sobre RTX 4070 SUPER.
- Deteccion sin NMS, lo que simplifica el postprocesado y reduce latencia de extremo a extremo.
- Manejo de escenas de alta densidad (decenas de objetos por imagen) y de objetos muy pequenos a 640 px.
- Salida de cajas delimitadoras con puntuacion de confianza y clase; el umbral de confianza es configurable (`threshold`, por ejemplo 0,25 en el ejemplo de la model card).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Vigilancia y monitorizacion de trafico con drones: el modelo detecta vehiculos y peatones en imagenes aereas de 640 px con 75,39 de mAP@50 en `car` y 63,38 en `bus`, adecuado para conteo y clasificacion de flujo en tiempo real gracias a sus 423 FPS.
- Inspeccion de infraestructuras y obras: permite localizar vehiculos, maquinaria y personas en imagenes captadas desde altura, donde los objetos ocupan menos del 0,1 % del area de la imagen.
- Busqueda y rescate: la deteccion de `people` y `pedestrian` (24,43 y 30,6 de mAP@50 respectivamente) sirve como primera etapa de cribado en imagenes de dron para localizar personas en zonas abiertas.
- Analisis de movilidad urbana offline: integrado en un pipeline de procesado por lotes de imagenes VisDrone o capturas propias para generar estadisticas de ocupacion y densidad de trafico.
- Linea base de investigacion en deteccion aerea: el modelo y su evaluacion reproducen la receta de DetectionBench, lo que permite comparar nuevas variantes o tecnicas de aumento de datos contra una referencia publica y con metricas conocidas.
- Prototipado embebido y en el borde: con 32,1 M de parametros y 2,36 ms de latencia de red, es candidato para despliegue en sistemas con GPU de consumo o aceleradores tipo Jetson, siempre que la licencia del dataset se respete.
- Filtrado previo en sistemas de videovigilancia: al no requerir NMS ni postprocesado complejo, puede encadenarse con un segundo detector mas pesado que refine las regiones de interes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de VisDrone-DET (evaluacion con Supervision mAP, 640 px; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). La latencia corresponde a TensorRT bf16, lote 1, RTX 4070 SUPER, solo red, sin NMS; la precision se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (test) | 39,13 |
| mAP@50-95 (test) | 21,68 |
| Precision (test) | 64,38 |
| Recall (test) | 49,47 |
| Parametros | 32,1 M |
| FLOPs | no disponible |
| Latencia | 2,36 ms (423 FPS) |

Comparativa del zoo VisDrone-DET de DetectionBench (misma receta y mismo split; latencia TensorRT bf16, lote 1, RTX 4070 SUPER; YOLO a 1280 px y RF-DETR a 640 px; sin incluir NMS en YOLOv8, YOLOv9 y YOLO11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,3 |
| RF-DETR Small (este modelo) | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase de este modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 30,6 | 12,26 |
| people | 24,43 | 8,76 |
| bicycle | 18,09 | 7,29 |
| car | 75,39 | 46,12 |
| van | 42,47 | 26,51 |
| truck | 50,76 | 32,62 |
| tricycle | 26,06 | 12,98 |
| awning-tricycle | 22,85 | 12,62 |
| bus | 63,38 | 43,41 |
| motor | 37,26 | 14,25 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. El repositorio ocupa 0,4 GB y el modelo tiene 32,1 M de parametros, por lo que la inferencia en bf16 o fp16 deberia caber holgadamente en cualquier GPU de consumo con 4-8 GB.
- GPU de referencia usada por el autor: RTX 4070 SUPER con TensorRT bf16, lote 1, 2,36 ms por imagen (423 FPS) solo de red.
- GPU de datacenter: no se publican medidas en A100, H100 ni similares; el modelo es lo bastante pequeno para no requerirlas en inferencia.
- Cabe en GPU de consumo: si, con margen amplio segun el tamano de pesos y la cuantizacion; no se detallan medidas concretas por tarjeta.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) para entrenamiento e inferencia; motor TensorRT bf16 para produccion en tiempo real. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 2,36 ms y 423 FPS en RTX 4070 SUPER con TensorRT bf16, lote 1.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (VisDrone) | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 39,13 | 2,36 | apache-2.0 (dataset CC BY-NC-SA 3.0) | Hugging Face |
| RF-DETR Medium | no disponible | 39,62 | 2,42 | apache-2.0 (dataset CC BY-NC-SA 3.0) | Hugging Face (mismo zoo) |
| RF-DETR Nano | no disponible | 37,92 | 2,31 | apache-2.0 (dataset CC BY-NC-SA 3.0) | Hugging Face (mismo zoo) |
| YOLO11s | no disponible | 43,64 | 2,49 | no disponible en la informacion | zoo DetectionBench |
| YOLOv8s | no disponible | 43,47 | 2,53 | no disponible en la informacion | zoo DetectionBench |

Dentro de la familia RF-DETR, Small obtiene 39,13 de mAP@50 frente a 39,62 de Medium y 37,92 de Nano, con latencias muy parecidas (2,31-2,42 ms). Los YOLO de gama media y pequena superan a RF-DETR Small en mAP@50 (YOLO11s 43,64; YOLOv8s 43,47; YOLO26s 44,87), pero con latencias ligeramente mayores y midiendo YOLO a 1280 px frente a 640 px de RF-DETR. RF-DETR destaca en precision (64,38) y en recall (49,47), superiores a los de YOLO11s y YOLOv8s en precision.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` y `pedestrian` dominan el entrenamiento, mientras que `awning-tricycle` y `tricycle` tienen pocas anotaciones y `others` no tiene ninguna, por lo que su AP es siempre 0.
- Clases con rendimiento bajo: `bicycle` (18,09 mAP@50), `people` (24,43) y `awning-tricycle` (22,85) son poco fiables; conviene validar umbrales por clase antes de usar en produccion.
- Objetos muy pequenos: el modelo esta pensado para imagenes de 640 px con objetos que en su mayoria ocupan menos del 0,1 % del area; objetos mayores o escenas no aereas pueden requerir reentrenamiento.
- Alucinacion y falsos positivos: precision de 64,38 con recall de 49,47 implican una tasa apreciable de falsos positivos y falsos negativos en escenas densas; no debe usarse como unica fuente en aplicaciones criticas.
- Licencia del dataset: los autores originales de VisDrone lo publican bajo CC BY-NC-SA 3.0, solo para investigacion no comercial. Segun la propia model card, esta restriccion se extiende a cualquier modelo entrenado con el, aunque el repositorio declare apache-2.0.
- Uso comercial: debe revisarse la aplicabilidad de la licencia del dataset antes de desplegar el modelo en productos comerciales.
- Sin capacidades de lenguaje ni multilingues; no es un modelo de proposito general.
- Metricas no verificadas: la model card marca los resultados de benchmarks como `verified: false`; la precision y el recall se midieron en PyTorch y no sobre el motor TensorRT bf16.
- No se dispone de informacion sobre sesgos demograficos u otros sesgos mas alla del desequilibrio de clases del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-small
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper Vision meets drones (VisDrone, arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Video de demostracion: https://huggingface.co/dronefreak/visdrone-rfdetr-small/resolve/main/assets/demo_banner.mp4
