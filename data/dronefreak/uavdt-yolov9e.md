# dronefreak/uavdt-yolov9e

## Resumen

`dronefreak/uavdt-yolov9e` es un modelo de deteccion de objetos basado en YOLOv9e (familia Ultralytics/YOLOv9) afinado sobre el conjunto de datos UAVDT, compuesto por imagenes aereas captadas desde drones. Lo publica el usuario `dronefreak` como parte de su banco de pruebas DetectionBench, un zoo de modelos de deteccion entrenados con una receta y una evaluacion comunes para comparar arquitecturas en el mismo regimen de datos. El modelo resuelve la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas de vigilancia de trafico con objetos muy pequenos.

La arquitectura es una red convolucional de deteccion en una sola etapa con 58,2 millones de parametros y 494,1 GFLOPs a 1024 px de resolucion de entrada. El repositorio ocupa 0,2 GB y los pesos se distribuyen en formato `safetensors` y `best.pt` para la libreria `ultralytics`. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

Su relevancia es acotada pero util: con solo 1425 descargas y sin likes, no es un modelo de produccion, sino una referencia reproducible para estudiar el rendimiento de detectores genericos en el regimen dificil de objetos pequenos en vuelo. Los resultados son bajos en terminos absolutos (mAP@50 de 28,1) y el propio autor advierte de que deben leerse como comparativa relativa entre arquitecturas, no como calidad lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9e (detector convolucional de una etapa, familia Ultralytics YOLOv9) |
| Parametros totales | 58.248.601 (58,2 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; el autor reporta latencia con motor TensorRT bf16, no cuantizacion publicada) |
| Idiomas soportados | no disponibles (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (Ultralytics/PyTorch) |
| Carga computacional | 494,1 GFLOPs a 1024 px |
| Datasets de entrenamiento | dronefreak/UAVDT |
| Libreria | ultralytics |
| Tarea | object-detection |

## Arquitectura y entrenamiento

El modelo es un YOLOv9e, detector de objetos de una etapa de la familia YOLOv9 (arXiv:2402.13616). No incorpora componentes MoE, SSM ni atencion de contexto largo: opera sobre imagenes mediante capas convolucionales y una cabeza de deteccion, con entrada a 1024 px. Los pesos base provienen de `Ultralytics/YOLOv9` y se han ajustado por transferencia sobre UAVDT.

El ajuste fino se realizo con la receta de DetectionBench: 30 epocas planificadas con parada temprana en la 10, paciencia 8, lote de 8, resolucion de 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT etiqueta tres clases (car, truck, bus) sobre unas 40,7 mil imagenes derivadas de 50 secuencias de video; la particion de validacion se separa por secuencia y no por fotograma para evitar fuga de datos. No se especifica en la informacion disponible si hubo ninguna fase de RLHF o DPO (no aplicaria a un detector).

## Capacidades

- Deteccion de objetos en imagenes aereas con tres clases: coche, camion y autobus.
- Deteccion de objetos muy pequenos: la caja mediana ocupa solo el 0,14 % del area de la imagen (media 0,26 %), que es el regimen objetivo del ajuste.
- Inferencia sobre imagenes e impulsada por la libreria Ultralytics, con trazado a TensorRT bf16 (latencia reportada de 23,43 ms a lote 1 en RTX 4070 SUPER, red sin NMS).
- Capacidad de procesamiento en frames de video derivados de secuencias de drone (aplicable a flujo de vigilancia).
- No dispone de generacion de texto, razonamiento, codigo, matematicas ni capacidades multimodales de lenguaje.
- No soporta tool calling, function calling ni uso como agente.
- No soporta idiomas: es un modelo puramente de vision.

## Casos de uso

- Vigilancia de trafico aereo con drones: el modelo puede procesar fotogramas de camara aerea y localizar vehiculos (coches, camiones, autobuses) para estimar densidad de trafico o detectar congestion; encaja con el regimen de objetos pequenos para el que fue ajustado.
- Monitorizacion de aparcamiento en imagen aerea: las detecciones de clase `car` (mAP@50 de 69,03 en el test) permiten contar vehiculos por zona o detectar ocupacion, aunque conviene validar el rendimiento en el dominio concreto.
- Analisis de infraestructura vial con drones: como componente de un pipeline de conteo y clasificacion de vehiculos (car/truck/bus) sobre grabaciones ya existentes, empleando el detector como referencia de las arquitecturas disponibles en el zoo UAVDT.
- Investigacion comparativa de detectores: usar el modelo como punto de referencia en estudios de deteccion de objetos pequenos en vision aerea, junto con el resto de entradas del zoo (YOLOv8, YOLO11, YOLO26, RF-DETR) evaluados con la misma receta.
- Integracion como "detector de referencia" en pipelines de vision aerea: con la API de Ultralytics en Python se puede incorporar el `best.pt` a prototipos o notebooks de investigacion sobre trafico de drone.
- Benchmarking de frameworks de despliegue: la latencia reportada en TensorRT bf16 (23,43 ms, 43 FPS) soporta casos de uso en tiempo real sobre GPU moderna, incluso en despliegue en borde con GPU compacta.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, test split, 1024 px, `conf` 0,001, IoU 0,7, medicion en PyTorch). Precisión/recall a la confianza de mejor F1. No verificados externamente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 28,1 |
| mAP@50-95 | 16,6 |
| Precision | 35,51 |
| Recall | 32,54 |
| Latencia (TensorRT bf16, lote 1, RTX 4070 SUPER, red sin NMS) | 23,43 ms (43 FPS) |

Resultados por clase en el split de test:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,03 | 38,85 |
| truck | 5,5 | 3,63 |
| bus | 9,77 | 7,32 |

El modelo ocupa el puesto mas bajo en mAP@50 del zoo UAVDT del autor, por debajo de YOLO26m (33,43), RF-DETR Medium (33,28) y YOLOv9s (31,82), y por encima solo de YOLOv8n (27,8), YOLOv10n (27,17) y YOLOv8s (27,12).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia de tamano, el repo pesa 0,2 GB y los parametros son 58,2 M; una ejecucion en precision de entrenamiento con lote 1 cabe sobradamente en GPUs consumer, aunque no se ha declarado la cifra exacta de VRAM minima.
- GPU recomendada segun el autor: RTX 4070 SUPER para el benchmark de latencia (TensorRT bf16).
- Cabe en GPU consumer: si (por tamano de modelo y latencia reportada en RTX 4070 SUPER; no se ha declarado detalle para GPUs con menos VRAM).
- Opciones de despliegue: libreria Ultralytics (Python), exportacion a TensorRT (reportada como motor bf16 en el benchmark), y desplegables del ecosistema Ultralytics (no se mencionan explicitamente vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo).
- Latencia y throughput: 23,43 ms por imagen a lote 1 (43 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, red sin contar NMS. Medicion de 1024 px.

## Comparativa con modelos similares

Dentro del zoo UAVDT del mismo autor, comparativa con modelos de la misma familia/tarea (mAP@50-95 mostrado entre parentesis; latencia en TensorRT bf16, lote 1, RTX 4070 SUPER):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 | no disponible |
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 | no disponible |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 | AGPL-3.0 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 | AGPL-3.0 |
| **YOLOv9e (este modelo)** | **28,1** | **16,6** | **35,51** | **32,54** | **23,43** | **AGPL-3.0** |

Todos los modelos comparten la misma receta DetectionBench y el mismo split, por lo que la comparacion es interna y relativa. Las latencias no incluyen NMS para los YOLO, y RF-DETR se midio a 640 px frente a 1024 px en los YOLO.

## Limitaciones y advertencias

- Desbalanceo severo de clases: `car` supone el 94,6 % de las cajas etiquetadas frente al 3,1 % de `truck` y el 2,3 % de `bus`, de modo que el rendimiento en estas dos ultimas clases es muy bajo (mAP@50 de 5,5 y 9,77 respectivamente) y se mide sobre un numero reducido de ejemplos.
- Objetos muy pequenos: la caja mediana ocupa el 0,14 % del area de la imagen, lo que provoca que los valores absolutos de mAP sean bajos en todas las arquitecturas. El propio autor indica que los numeros deben leerse como comparativa relativa, no como calidad de produccion.
- Datos correlacionados: las unas 40,7 mil imagenes provienen de 50 secuencias de video, con fotogramas consecutivos casi duplicados. La diversidad efectiva es muy inferior al numero de imagenes.
- Tamano de los splits: los splits tienen densidades de instancias distintas (15,7 en entrenamiento, 28,0 en validacion y 22,7 en test) al contener secuencias distintas, por lo que las metricas de validacion no predicen directamente las del test.
- Licencia del dataset: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; no se incluye copia en el repo y debe obtenerse de la fuente oficial.
- Licencia del modelo: AGPL-3.0, lo que exige liberar el codigo derivado y condiciona su uso en productos propietarios.
- Adiccion: no se han publicado metricas en produccion ni evaluacion externa, y los resultados son declarados por el autor (no verificados).
- Limitaciones del dominio: el modelo se ha ajustado a camaras aereas de drone con un regimen de objetos pequenos; no hay evidencia de generalizacion a otras resoluciones, angulos o fuentes de imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9e
- Dataset UAVDT (referenciado en la model card, no alojado en el repo): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv9: arXiv:2402.13616 (https://arxiv.org/abs/2402.13616)
- Modelo base Ultralytics/YOLOv9: https://huggingface.co/Ultralytics/YOLOv9
- Demo y assets incrustados en la model card: https://huggingface.co/dronefreak/uavdt-yolov9e/resolve/main/assets/demo_banner.mp4
