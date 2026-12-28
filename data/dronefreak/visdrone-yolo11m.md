# dronefreak/visdrone-yolo11m

## Resumen

visdrone-yolo11m es un detector de objetos YOLO11 de tamano medio (variante m) afinado por el usuario dronefreak sobre el conjunto de datos VisDrone-DET, orientado a la deteccion de objetos pequenos en imagenes aereas capturadas desde drones. El modelo parte de los pesos Ultralytics/YOLO11 y se ha reentrenado con la receta del proyecto DetectionBench, que publica una familia completa de detectores evaluados bajo el mismo protocolo para permitir comparaciones homogeneas.

Con 20,1 millones de parametros, el modelo alcanza un mAP@50 del 48,03 % y un mAP@50-95 del 28,56 % en el split de test de VisDrone-DET a 1280 pixeles de resolucion. Su relevancia radica en dos factores: por un lado, ofrece una linea base reproducible y bien documentada para deteccion aerea de objetos pequenos, un dominio especialmente dificil por la densidad de cajas (unas 53 por imagen, con cerca del 69 % de ellas por debajo del 0,1 % del area de la imagen); por otro, queda integrado en el zoo de DetectionBench, donde se compara directamente con YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR en distintas escalas.

Es importante senalar que el entrenamiento hereda las restricciones del conjunto de datos original: VisDrone se distribuye bajo CC BY-NC-SA 3.0, lo que limita el uso a fines academicos no comerciales, ademas de la licencia AGPL-3.0 del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (familia Ultralytics, red neuronal convolucional de deteccion en una etapa) |
| Parametros totales | 20.107.441 (20,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; opera a 1280 px en la evaluacion) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en formato PyTorch `best.pt`; la evaluacion de latencia usa TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, no textual) |
| Licencia | AGPL-3.0 (con la restriccion CC BY-NC-SA 3.0 heredada del dataset VisDrone) |
| Formato de pesos | `best.pt` (PyTorch); el repositorio esta etiquetado como safetensors en el Hub, con un tamano total de 0,2 GB |
| Libreria | ultralytics |
| Pipeline | object-detection |
| FLOPs | 274,0 B a 1280 px |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |

## Arquitectura y entrenamiento

El modelo es un afinado completo (finetune) del YOLO11m oficial de Ultralytics. YOLO11 es una arquitectura CNN de deteccion en una etapa que combina un backbone con bloques C3k2 y modulos de atencion, un cuello con agregacion de caracteristicas multiescala y cabezas de deteccion anchor-free. La variante m empleada tiene 20,1 millones de parametros y 274,0 B FLOPs a una resolucion de entrada de 1280 px, lo que supone un coste computacional alto en relacion con las variantes s, n o t de la misma familia, justificado en este caso por la necesidad de detectar objetos muy pequenos.

El entrenamiento se realizo con la receta de DetectionBench: 100 epocas planificadas (detencion anticipada en la epoca 69), paciencia de 25 epocas, batch de 8, tamano de imagen de 1280 px, optimizador SGD con tasa de aprendizaje de 0,01 y semilla 0. No se documentan etapas de RLHF o DPO, al tratarse de un modelo de vision supervisado. La evaluacion se hizo con `val` de Ultralytics en el split de test, con confianza 0,001 e IoU 0,7; las cifras de precision y recall se reportan con la confianza de mejor F1. La latencia se midio con TensorRT en bf16, batch 1, sobre una RTX 4070 SUPER, ni solo de red, sin incluir NMS; la exactitud se midio en PyTorch, no en el motor bf16.

## Capacidades

- Deteccion de objetos en una sola etapa en imagenes aereas capturadas desde dron, con las 10 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos pequenos y de alta densidad: el modelo esta optimizado para el regimen de VisDrone, con unas 53 cajas anotadas por imagen y ~69 % de ellas con area inferior al 0,1 % de la imagen.
- Inferencia de imagen a 1280 px, que mejora la deteccion de objetos lejanos respecto a resoluciones tipicas de 640 px.
- Salida compatible con el ecosistema Ultralytics: cajas, clases y confianzas devueltas como objetos estandar (`results[0].boxes`), con soporte directo para visualizacion (`show()`), exportacion a diferentes formatos y procesamiento por lotes.
- Integracion sencilla en pipelines Python mediante `hf_hub_download` y `ultralytics.YOLO`.
- Sin capacidades de tool calling, razonamiento textual, generacion de codigo ni procesamiento de lenguaje: es un modelo estrictamente visual.

## Casos de uso

- Deteccion de trafico urbano desde dron: el modelo identifica coches, furgonetas, autocamiones y autobuses en tomas aereas; la clase `car` alcanza un mAP@50 de 83,61 %, lo que lo hace util para conteo y flujos de vehiculos en avenidas.
- Conteo y estimacion de aglomeraciones de personas: las clases `pedestrian` y `people` cubren peatones en vias y concentraciones; el modelo sirve como linea base en tareas de analisis de movilidad peatonal con drones.
- Vigilancia de zonas de transporte ligero: bicicletas, motocicletas, triciclos y awning-tricycles se detectan con rendimiento inferior al de vehiculos grandes, pero util para monitorizar ciclovias o mototaxis en entornos urbanos de alta densidad.
- Prototipado de sistemas de percepcion para UAV: al ser un YOLO11 estandar con pesos en `best.pt`, se integra directamente en el flujo de Ultralytics y permite experimentar con despliegues en Jetson o GPUs embebidas para misiones de vuelo.
- Investigacion comparativa en deteccion de objetos pequenos: el modelo forma parte del zoo de DetectionBench y comparte receta con mas de 15 detectores, lo que lo convierte en una referencia reproducible para estudios academicos.
- Generacion de anotaciones asistidas: en un pipeline de etiquetado se puede usar como preanotador con confianza moderada, acelerando la creacion de datasets propios de imagenes aereas y revisando a posteriori las detecciones.
- Demostraciones y visualizacion rapida: el script de inicio rapido permite probar el detector en una imagen concreta en pocas lineas, util para validar el dominio de aplicacion antes de invertir en reentrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor (split de test de VisDrone-DET, 1280 px, Ultralytics `val`, conf 0,001, IoU 0,7; no verificados):

| Metrica | Valor |
|---|---:|
| mAP@50 | 48,03 % |
| mAP@50-95 | 28,56 % |
| Precision | 59,34 % |
| Recall | 48,3 % |

Rendimiento por clase en el mismo conjunto:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 49,51 | 21,31 |
| people | 32,3 | 12,55 |
| bicycle | 25,54 | 12,2 |
| car | 83,61 | 55,01 |
| van | 51,59 | 36,06 |
| truck | 57,74 | 38,49 |
| tricycle | 34,17 | 19,7 |
| awning-tricycle | 28,5 | 18,21 |
| bus | 67,66 | 49,65 |
| motor | 49,7 | 22,4 |
| others | 0,0 | 0,0 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS: 6,14 ms (163 FPS).

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta. Con 20,1 millones de parametros y entrada de 1280 px, el uso de memoria es modesto (en torno a un rango de gigabytes, dependiendo del checkpoint y del entorno), pero conviene medirlo en el hardware objetivo; el modelo ocupa 0,2 GB en el repositorio.
- GPU recomendadas: el autor reporta 163 FPS en una RTX 4070 SUPER con TensorRT bf16; en GPUs de datacenter como A100, H100 o L40 se espera mayor margen, aunque no se han publicado cifras.
- Cabe en GPUs consumer: si, con el rendimiento citado en RTX 4070 SUPER; tarjetas de gama media/alta como RTX 3000/4000 son suficientes para inferencia en tiempo real.
- Opciones de despliegue: Ultralytics Python (`YOLO`), exportacion a TensorRT (usada en la evaluacion de latencia), y los formatos de exportacion habituales de Ultralytics (ONNX, etc.); no se documentan configuraciones especificas de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 6,14 ms por imagen (163 FPS) en RTX 4070 SUPER con TensorRT bf16, batch 1, sin NMS y sin contar el postprocesado; a mayor resolucion o mayor batch la cifra variara.

## Comparativa con modelos similares

El autor publica un zoo comparativo entrenado con la misma receta (test split de VisDrone-DET):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| **YOLO11m (este modelo)** | **48,03** | **28,56** | **59,34** | **48,3** | **6,14** |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,30 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |

Latencia: TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px; NMS no incluido para las familias YOLO. YOLO11m se situa por debajo de YOLO26m en precision y recall, ligeramente por encima de YOLOv9m y claramente por encima de YOLOv8m y YOLOv10m. Frente a RF-DETR Medium, YOLO11m ofrece mayor mAP pero precision algo menor. En cuanto a licencia, todos los modelos del zoo comparten la restriccion no comercial heredada de VisDrone; el propietario de cada arquitectura impone ademas su propia licencia (AGPL-3.0 en el caso de Ultralytics).

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` (42,21 %) y `pedestrian` (23,12 %) representan dos tercios de las cajas anotadas en el entrenamiento, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son raras.
- La clase `others` no tiene ninguna instancia anotada en el conjunto de entrenamiento y su AP es siempre 0; en la practica es inutilizable.
- Riesgo de falsos positivos y negativos en objetos muy pequenos y densos; el recall global del 48,3 % indica que se pierde mas de la mitad de los objetivos a confianza de mejor F1.
- Las cifras de precision y recall dependen de la convencion de mejor F1 de cada framework y no son directamente comparables entre familias.
- La evaluacion de exactitud se realizo en PyTorch, no en el motor TensorRT bf16 usado para medir la latencia; el rendimiento real en despliegue puede diferir ligeramente.
- Licencia de uso: el modelo se distribuye bajo AGPL-3.0, y ademas el dataset original VisDrone esta bajo CC BY-NC-SA 3.0 (solo investigacion no comercial, segun sus autores originales), restriccion que se extiende a cualquier modelo entrenado con el.
- Detector especializado en dominio aereo: su rendimiento fuera de imagenes de dron/alta altitud no esta documentado y es esperable que degrade.
- No soporta tareas de lenguaje, razonamiento ni agentes; la integracion solo tiene sentido en pipelines de vision por computador.
- El repositorio ocupa 0,2 GB y el archivo de pesos referenciado en el inicio rapido es `best.pt`; conviene verificar el formato exacto disponible antes de integrarlo.
- No se proporcionan resultados de benchmarks en otros datasets (COCO, etc.) ni verificacion independiente de las metricas declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolo11m
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper original de VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Analisis arquitectonico de YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
