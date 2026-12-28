# dronefreak/visdrone-yolo26n

## Resumen

visdrone-yolo26n es un modelo de deteccion de objetos YOLO26n de Ultralytics afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET (Voxel51/VisDrone2019-DET), orientado a deteccion de objetos pequenos en imagenes aereas capturadas desde dron. Con 2,53 millones de parametros y un coste de 24,4 GFLOPs a 1280 px, es la variante nano de la familia YOLO26, pensada para inferencia en tiempo real en hardware modesto.

El modelo resuelve la tarea de deteccion en 10 clases de VisDrone (peatones, personas, bicicletas, coches, furgonetas, camiones, triciclos, ciclomotores, autobuses y otros) y se distribuye con el formato de pesos `best.pt` de Ultralytics. Su relevancia radica en que ofrece una linea base reproducible (receta DetectionBench) para el reto de deteccion aerea con objetos extremadamente pequenos y densos: una media de unas 53 cajas anotadas por imagen, con cerca del 69 % de las cajas ocupando menos del 0,1 % del area de la imagen.

Los resultados declarados por el autor sobre el split de test son mAP@50 de 39,9 %, mAP@50-95 de 22,95 %, precision de 51,14 % y recall de 42,08 %, con una latencia de red de 1,32 ms (757 FPS) en TensorRT bf16 sobre RTX 4070 SUPER. La licencia del codigo es AGPL-3.0, mientras que el conjunto de datos original (VisDrone) esta bajo CC BY-NC-SA 3.0, restriccion que el propio autor advierte que se traslada a cualquier modelo entrenado sobre el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (familia Ultralytics YOLO26, detector end-to-end) |
| Parametros totales | 2.527.082 (~2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `best.pt`; latencia medida con TensorRT bf16) |
| Idiomas soportados | no disponible |
| Licencia | agpl-3.0 (codigo/modelo); dataset VisDrone CC BY-NC-SA 3.0 |
| Formato de pesos | PyTorch (`best.pt`), libreria `ultralytics`; tags de Hub incluyen `safetensors` |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics/YOLO26 en su variante nano (YOLO26n) y se ajusta por fine-tuning sobre VisDrone-DET. Segun la model card, la familia YOLO26 corresponde a "Unified Real-Time End-to-End Vision Models" (arXiv:2606.03748), y el regimen de entrenamiento empleado fue de 100 epocas con paciencia 25, batch automatico, resolucion de 1280 px, optimizador SGD con learning rate 0,01 y semilla 0. No se detallan en la informacion disponible la composicion exacta del dataset de entrenamiento ni si hubo tecnicas adicionales de aumento de datos o regularizacion.

El conjunto de datos presenta un desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) suponen dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras; la clase `others` no tiene ninguna instancia anotada en entrenamiento y queda efectivamente inutilizable (AP siempre 0). El autor declara que todos los modelos de su zoo comparten receta y evaluacion mediante DetectionBench.

## Capacidades

- Deteccion de objetos en imagenes aereas en 10 clases de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos extremadamente pequenos y de alta densidad (media ~53 cajas por imagen, ~69 % por debajo del 0,1 % del area).
- Inferencia en tiempo real a 1280 px con 1,32 ms de latencia de red en TensorRT bf16 (757 FPS, sin NMS).
- Salida compatible con el pipeline de Ultralytics (cajas, clases, confianzas) y visualizacion con `results[0].show()`.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.
- No se declara soporte multilingue ni capacidades de audio o multimodalidad texto-imagen.
- No incluye modo "thinking" ni capacidades de razonamiento simbolico; los tags de Hub no mencionan etiquetas think.

## Casos de uso

- Vigilancia aerea con drones: el modelo detecta vehiculos y peatones desde alturas elevadas a 1280 px, adecuado para el seguimiento en tiempo real por su baja latencia (1,32 ms en TensorRT).
- Analisis de trafico urbano: la clase `car` obtiene 78,7 % de mAP@50, lo que permite conteo y supervision de trafico en imagenes de dron con una linea base ligera.
- Gestion de aforo y aglomeraciones: las clases `pedestrian` (40,04 % mAP@50) y `people` (23,38 %) permiten estimar densidad de personas, con precision limitada en grupos muy pequenos.
- Sistemas embebidos en el propio dron: con 2,6 M de parametros y 24,4 GFLOPs, el modelo cabe en GPUs de borde o Jetson para inferencia a bordo.
- Linea base de investigacion (benchmarking): al usar la receta DetectionBench y el split de test estandar de VisDrone, sirve como punto de comparacion reproducible frente a YOLO11n, YOLOv8n, YOLOv10n y RF-DETR Nano.
- Prototipado rapido de pipelines de vision con Ultralytics: la integracion via `YOLO(hf_hub_download(...))` permite desplegar el detector en minutos dentro de un flujo existente.
- Deteccion de vehiculos pesados en entorno aereo: `bus` (59,69 % mAP@50) y `truck` (45,19 %) son clases relativamente bien resueltas para aplicaciones de logistica o control de accesos.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, no verificados) sobre el split de test de VisDrone-DET a 1280 px, con validacion de Ultralytics (`val`, conf 0,001, IoU 0,7); precision y recall medidos en la confianza de mejor F1.

| Metrica | Valor |
|---|---|
| mAP@50 | 39,9 % |
| mAP@50-95 | 22,95 % |
| Precision | 51,14 % |
| Recall | 42,08 % |
| Parametros | 2,6 M |
| FLOPs | 24,4 B @ 1280 px |
| Latencia | 1,32 ms (757 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo VisDrone-DET del autor (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLO26n (este modelo) | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase del modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 40,04 | 16,47 |
| people | 23,38 | 8,33 |
| bicycle | 17,7 | 7,7 |
| car | 78,7 | 50,42 |
| van | 43,34 | 29,67 |
| truck | 45,19 | 29,48 |
| tricycle | 27,26 | 14,29 |
| awning-tricycle | 22,33 | 13,11 |
| bus | 59,69 | 42,51 |
| motor | 41,41 | 17,54 |
| others | 0,0 | 0,0 |

Nota: la latencia se midio con TensorRT bf16 en RTX 4070 SUPER, batch 1, solo red; YOLO a 1280 px y RF-DETR a 640 px, con NMS excluido para YOLOv8/9/11/26. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM para inferencia: no se proporciona una cifra explicita; con 2,53 M de parametros y un repositorio de 0,1 GB, el modelo es muy ligero y cabe en cualquier GPU consumer actual (inferencia de una sola imagen en menos de 1 GB de VRAM estimada a 1280 px, no confirmado por el autor).
- GPU recomendadas: el autor midio en RTX 4070 SUPER con TensorRT bf16; no se mencionan A100, H100 ni otros modelos empresariales.
- Cabe en GPU consumer: si, cualquier GPU NVIDIA moderna; el autor reporta 1,32 ms por inferencia en RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (PyTorch) y TensorRT bf16; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 1,32 ms (757 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO26n (este modelo) | 2,6 M | 39,9 | 22,95 | 1,32 | AGPL-3.0 (dataset CC BY-NC-SA 3.0) | Hugging Face (dronefreak) |
| YOLO11n | no disponible | 39,52 | 23,0 | 1,30 | no disponible (repo del autor) | Zoo DetectionBench |
| YOLOv8n | no disponible | 39,69 | 23,03 | 1,18 | no disponible (repo del autor) | Zoo DetectionBench |
| YOLOv10n | no disponible | 39,8 | 23,08 | no medido | no disponible (repo del autor) | Zoo DetectionBench |
| RF-DETR Nano | no disponible | 37,92 | 20,88 | 2,31 | no disponible (repo del autor) | Zoo DetectionBench |

Las cifras proceden del zoo del mismo autor con la misma receta DetectionBench y el mismo split de test; las licencias de los modelos comparables no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases: `car` y `pedestrian` dominan el entrenamiento; las clases raras (`awning-tricycle`, `tricycle`) tienen rendimiento bajo y `others` es inutilizable (AP 0).
- Objetos extremadamente pequenos: las metricas son modestas (mAP@50-95 de 22,95 %), coherente con el reto de VisDrone; la precision/recall dependen del umbral de confianza.
- Sesgo de dominio: entrenado sobre imagenes aereas de dron; probable degradacion en vistas terrestres o dominios distintos.
- Riesgo de alucinacion en deteccion: no aplica al texto, pero si a falsos positivos y detecciones de baja confianza; el umbral `conf` debe ajustarse por aplicacion.
- Restriccion de licencia para uso comercial: el modelo se distribuye AGPL-3.0, y el dataset VisDrone esta bajo CC BY-NC-SA 3.0 (solo investigacion no comercial); el autor advierte que esta restriccion aplica a cualquier modelo entrenado sobre el dataset.
- Sin idiomas soportados declarados y sin soporte de texto; no es apto para tareas de lenguaje.
- Latencia sin NMS: la cifra de 757 FPS no incluye el postprocesado NMS, que reduce el throughput real.
- La exactitud se midio en PyTorch y la latencia en TensorRT bf16; no se verifico la exactitud del motor bf16.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo26n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone: https://arxiv.org/abs/1804.07437
- Paper YOLO26: https://arxiv.org/abs/2606.03748
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Demo banner: https://huggingface.co/dronefreak/visdrone-yolo26n/resolve/main/assets/demo_banner.mp4
