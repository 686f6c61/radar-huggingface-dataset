# dronefreak/hituav-yolo26m

## Resumen

`hituav-yolo26m` es un modelo de deteccion de objetos en imagenes termicas infrarrojas aereas, obtenido por ajuste fino (*fine-tuning*) de Ultralytics YOLO26m sobre el conjunto de datos HIT-UAV. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, junto con el dataset en el Hub y una metodologia de evaluacion comun para toda una familia de detectores. Su proposito concreto es localizar personas, vehiculos y bicicletas vistos desde un UAV a distancias de entre 60 y 130 m, donde el objeto mediano mide unas 20 px de ancho.

El modelo cuenta con 21,8 millones de parametros, consume 75,4 GFLOPs a 640 px y alcanza 1,74 ms de latencia por imagen (576 FPS) sobre una RTX 4070 SUPER con TensorRT bf16, sin incluir NMS. En el split de test obtiene 89,34 de mAP@50, 60,45 de mAP@50-95, 90,93 % de precision y 86,11 % de recall, valores que lo sitúan al frente de la tabla comparativa publicada por el autor frente a RF-DETR y a otros YOLO de la misma receta.

Es relevante ahora porque la deteccion aerea termica es una aplicacion critica en vigilancia, busqueda y rescate y monitorizacion industrial, y este modelo aporta un punto de partida listo para usar con pesas en formato PyTorch y safetensors, licencia AGPL-3.0 y codigo de evaluacion reproducible. Ademas, el autor publica resultados por clase y advertencias explicitas sobre la validez de la metrica, algo poco habitual en este tipo de checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos en una etapa, Ultralytics); cabeza con NMS opcional |
| Parametros totales | 21.835.248 (21,9 M); FLOPs 75,4 B a 640 px |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | No disponible formalmente; el autor evalua latencia con TensorRT bf16 |
| Idiomas soportados | No aplica (vision por computador); no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors; repo de 0,1 GB |
| Resolucion de entrada | 640 px (entrenamiento y evaluacion) |
| Tarea (pipeline) | `object-detection` |
| Dataset de ajuste | `dronefreak/HIT-UAV` (CC BY 4.0) |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en variante `m` (medium) de Ultralytics, una arquitectura de deteccion en una sola etapa que en esta version soporta una cabeza sin NMS (`nms=False`) ademas del flujo clasico con NMS. El autor indica que los resultados publicados se obtuvieron con Ultralytics 8.4.153, que aplica NMS por defecto; con la cabeza libre de NMS el mAP@50-95 baja a 59,00. No se detalla en la informacion disponible el esquema interno de capas, el mecanismo de asignacion de etiquetas ni los datos de preentrenamiento de YOLO26m.

El ajuste fino se realizo sobre HIT-UAV (17.518 cajas de entrenamiento y 4.780 de test) durante 150 epocas con parada temprana en la epoca 118, paciencia 30, batch 16, entrada de 640 px, optimizador SGD con learning rate 0,01 y semilla 0. Las clases son Person, Car, Bicycle y OtherVehicle. No se menciona RLHF, DPO ni tecnicas de aumento o regularizacion especificas en la informacion proporcionada.

## Capacidades

- Deteccion de objetos termicos en imagenes aereas capturadas por UAV en las clases Person, Car, Bicycle y OtherVehicle.
- Inferencia en tiempo real: 1,74 ms por imagen (576 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, solo red.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `model.predict(...)`.
- Cabeza NMS-free opcional (`nms=False`) para pipelines de despliegue que eviten la post-procesado NMS.
- Evaluacion reproducible a traves de DetectionBench (Ultralytics `val`, conf 0.001, IoU 0.7).
- No soporta tool calling, agentes, razonamiento multi-paso, texto ni audio: es exclusivamente un modelo de vision.
- Capacidades multilingues no aplicables; no procesa lenguaje natural.

## Casos de uso

- Vigilancia perimetral con drones: deteccion de personas y vehiculos en imagenes infrarrojas a 60-130 m de altitud, donde el modelo rinde con objetos de ~20 px de ancho y ventanas de latencia compatibles con video en tiempo real.
- Busqueda y rescate: localizacion de personas en escenarios nocturnos o de baja visibilidad usando camaras termicas, aprovechando el recall del 86,11 % y la precision del 90,93 % declarados.
- Monitorizacion de trafico aereo no tripulado: conteo y seguimiento de vehiculos en vias vistas desde UAV, con 72,9 de mAP@50-95 en la clase Car.
- Control de accesos y deteccion de intrusiones: clasificacion de peatones, bicicletas y vehiculos en zonas restringidas mediante el pipeline `object-detection` de Ultralytics.
- Inspeccion industrial aerea: deteccion de presencia de personas en areas de riesgo (subestaciones, obras, cubiertas) en condiciones de poca luz.
- Investigacion en vision termica aerea: punto de partida con receta y evaluacion publicadas en DetectionBench para comparar familias YOLO y RF-DETR en el mismo split.
- Despliegue en edge con GPU de consumo: al requerir 75,4 GFLOPs y caber en una RTX 4070 SUPER con holgura, es viable en estaciones de tierra o payloads embarcados con GPU integrada.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de HIT-UAV a 640 px (Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall al mejor F1). No estan verificados externamente (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 89,34 |
| mAP@50-95 | 60,45 |
| Precision | 90,93 |
| Recall | 86,11 |
| Parametros | 21,9 M |
| FLOPs | 75,4 B @ 640 px |
| Latencia | 1,74 ms (576 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Person | 92,06 | 50,57 |
| Car | 95,99 | 72,90 |
| Bicycle | 92,51 | 59,89 |
| OtherVehicle | 76,81 | 58,45 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de modelo (21,9 M de parametros) y entrada de 640 px, el uso de memoria es bajo, en torno a pocos GB en precision completa con batch 1.
- GPU de referencia usada por el autor: RTX 4070 SUPER con TensorRT bf16, 1,74 ms por imagen (576 FPS), sin contar NMS.
- Cabe con holgura en GPU de consumo: la latencia publicada se midio precisamente en una RTX 4070 SUPER; el modelo es pequeno para la clase de tarjetas 4070/4080/4090.
- Opciones de despliegue: Ultralytics (PyTorch) para entrenamiento e inferencia; TensorRT para produccion; no se reportan resultados con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Throughput: 576 FPS en red con TensorRT bf16 sobre RTX 4070 SUPER; al anadir NMS el throughput efectivo sera menor.
- Formato de despliegue no cubierto: el autor solo menciona `best.pt` y safetensors; no publica motor TensorRT ni ONNX precompilado.

## Comparativa con modelos similares

Comparativa oficial del autor en HIT-UAV (test split, 640 px; RF-DETR Large a 704 px; latencia TensorRT bf16 en RTX 4070 SUPER, solo red, sin NMS en los YOLO):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **YOLO26m (este modelo)** | **89,34** | **60,45** | **90,93** | **86,11** | **1,74** |
| RF-DETR Large | 88,77 | 59,45 | 93,15 | 90,79 | 3,04 |
| RF-DETR Medium | 87,99 | 58,48 | 91,39 | 91,92 | 2,45 |
| YOLO26s | 87,76 | 58,63 | 87,77 | 83,47 | 0,87 |
| RF-DETR Small | 87,22 | 57,54 | 91,93 | 91,11 | 2,38 |
| YOLOv8s | 87,19 | 57,70 | 88,23 | 85,42 | 0,79 |
| YOLO26n | 87,13 | 56,50 | 89,07 | 84,73 | 0,53 |
| YOLOv8n | 86,86 | 57,94 | 88,64 | 84,35 | 0,44 |
| YOLO11x | 86,85 | 58,34 | 90,76 | 84,32 | 4,36 |
| YOLOv8m | 86,55 | 57,38 | 90,20 | 86,22 | 1,94 |
| YOLO11n | 86,40 | 56,95 | 87,92 | 81,66 | 0,46 |
| RF-DETR Nano | 85,83 | 56,74 | 91,52 | 90,73 | 2,33 |

Resumen comparativo:
- Frente a RF-DETR Large: YOLO26m gana en mAP@50 (+0,57) y mAP@50-95 (+1,00) y es mas rapido (1,74 ms frente a 3,04 ms), pero RF-DETR Large tiene mejor precision y recall (93,15/90,79 frente a 90,93/86,11). RF-DETR no requiere NMS.
- Frente a YOLO26s: el modelo medium gana 1,58 de mAP@50 y 1,82 de mAP@50-95, a costa de duplicar la latencia (1,74 frente a 0,87 ms).
- Frente a YOLOv8m: el modelo base YOLO26 con la misma receta supera a YOLOv8m en 2,79 de mAP@50 y 3,07 de mAP@50-95, con latencia ligeramente inferior (1,74 frente a 1,94 ms).
- No se detallan en la informacion recibida los parametros, contexto ni licencias de los modelos competidores comparados.

<｜｜DSML｜｜ parameter name="content" string="true">## Limitaciones y advertencias

- Dominio muy restringido: solo imagenes termicas infrarrojas tomadas por UAV a 60-130 m; no se ha probado en imagenes RGB ni en otras camaras termicas.
- Dependencia de la clase minoritaria: `OtherVehicle` supone solo 102 de 17.518 cajas de entrenamiento y 34 de 4.780 de test, pero cuenta para una cuarta parte del mAP; las diferencias pequenas entre modelos pueden provenir solo de esta clase.
- Fuga potencial en el split oficial: fotogramas del mismo vuelo aparecen en entrenamiento y test, por lo que se esperan puntuaciones mas bajas en vuelos nuevos.
- Riesgo de alucinacion/confusion: el tamano mediano del objeto es de unos 20 px, lo que favorece falsos positivos y omisiones en escenas con clutter termico; no se ofrecen curvas de fiabilidad ni pruebas fuera de distribucion.
- Cabeza NMS-free: los resultados publicados usan NMS por defecto; con `nms=False` el mAP@50-95 cae a 59,00, asi que el despliegue sin NMS debe reevaluarse.
- Licencia AGPL-3.0: uso comercial y redistribucion sujetos a obligaciones de licencia, incluida la publicacion del codigo derivado en determinados escenarios.
- Dataset HIT-UAV bajo CC BY 4.0: es obligatorio acreditar a los autores del dataset en cualquier uso.
- Metricas no verificadas: el model-index marca los resultados como no verificados; el autor declara que la precision se midio en PyTorch y no sobre el motor bf16.
- Modelo recien publicado (2026-12-28) con 0 descargas y 0 likes en el Hub: sin validacion independiente de la comunidad.
- Blog/demo: el video de demostracion usa dos clips publicados por los autores de HIT-UAV a 2x, y algunos de sus fotogramas estan en el conjunto de entrenamiento.
- Sin informacion disponible sobre sesgos demograficos o geograficos de la deteccion de personas, ni sobre calibracion por zona horaria o clima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/hituav-yolo26m
- Dataset HIT-UAV: https://huggingface.co/datasets/dronefreak/HIT-UAV
- Codigo de evaluacion (DetectionBench): https://github.com/dronefreak/DetectionBench
- Video de demostracion: https://huggingface.co/dronefreak/hituav-yolo26m/resolve/main/assets/demo_banner.mp4
- Poster del video: https://huggingface.co/dronefreak/hituav-yolo26m/resolve/main/assets/demo_banner_poster.jpg
- Paper HIT-UAV (Scientific Data, 2023): https://doi.org/10.1038/s41597-023-02066-6
- Paper YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
