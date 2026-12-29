# dronefreak/kitti-yolo11s

## Resumen

kitti-yolo11s es un modelo de deteccion de objetos obtenido por ajuste fino de Ultralytics YOLO11s sobre el conjunto de datos KITTI, orientado a escenas de conducion autonoma y sistemas avanzados de asistencia al conductor (ADAS). Lo publica el usuario dronefreak en Hugging Face y forma parte de un zoo de modelos KITTI comparados bajo una misma receta de entrenamiento y evaluacion.

El modelo cuenta con 9.460.872 parametros (9,5 M) y 86,8 GFLOPs a 1280 px de entrada. Esta disenado para detectar 8 clases del benchmark KITTI (Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck, Van) en imagenes de calle con una relacion de aspecto inusual de aproximadamente 1242x375.

Su relevancia actual es doble: por un lado, actua como referencia reproducible en KITTI con latencias de 2,49 ms por imagen (401 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER; por otro, su licencia AGPL-3.0 combinada con la licencia CC BY-NC-SA 3.0 de KITTI restringe el uso comercial, algo relevante para equipos que evaluan modelos de percepcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector convolucional single-stage de Ultralytics); 86,8 GFLOPs a 1280 px |
| Parametros totales | 9.460.872 (9,5 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin ventana de texto) |
| Tipos de cuantizacion | no se especifican en la model card; el autor reporta inferencia en TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | agpl-3.0 |
| Formato de pesos | PyTorch (best.pt) y safetensors segun metadatos del Hub |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una sola etapa basado en una backbone y una neck de tipo convolucional con cabezas de deteccion ancladas, desarrollado por Ultralytics. El modelo aqui publicado es un ajuste fino del checkpoint Ultralytics/YOLO11 sobre el dataset KITTI (split train 3.712 imagenes / valid 3.769 imagenes, siguiendo la particion estandar Chen et al. 2015 3DOP), con entrada de 1280 px y cabezas configuradas para las 8 clases KITTI.

El entrenamiento empleo 100 epochs con early stopping en el epoch 39, paciencia 20, batch automatico, optimizador AdamW con learning rate 0,001 y semilla 0. No se documenta una fase posterior de RLHF, DPO ni entrenamiento por refuerzo, al tratarse de un modelo de vision supervisado. La receta y la evaluacion son compartidas por todos los modelos del zoo KITTI del autor, gestionado desde el proyecto DetectionBench.

## Capacidades

- Deteccion de objetos en imagenes de escenas de calle con 8 clases: Car, Cyclist, Misc, Pedestrian, Person_sitting, Tram, Truck y Van.
- Localizacion y clasificacion por imagen individual (salida de cajas, etiquetas y confianzas).
- Inferencia en tiempo real: 2,49 ms por imagen en red (sin NMS) en TensorRT bf16 sobre RTX 4070 SUPER.
- Compatible con el ecosistema Ultralytics (carga directa con la clase YOLO y `predict`).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling ni agentes.
- Multilingue: no aplica.
- No se documentan modos especiales (thinking, audio, video nativo).

## Casos de uso

- Deteccion de vehiculos en sistemas ADAS embebidos: integracion del modelo en pipelines que procesan fotogramas de camara para emitir alertas de proximidad, aprovechando la latencia de 2,49 ms en GPU de gama media.
- Analisis de trafico en video almacenado: conteo de coches, camiones y autobuses en secuencias de carretera con un modelo de 9,5 M de parametros que cabe en GPUs modestas.
- Investigacion academica sobre deteccion de objetos en KITTI: uso como baseline reproducible con receta y metrica publicadas (mAP@50, mAP@50-95, precision y recall).
- Prototipado de funciones de percepcion en vehiculos autonomas a escala de laboratorio: evaluar rapidamente deteccion de ciclistas y peatones antes de invertir en modelos mayores.
- Comparativa de familias de detectores: el zoo publicado permite contrastar YOLO11s con YOLO26 y YOLOv8s/v9 en las mismas condiciones de hardware y resolucion.
- Extraccion de regiones de interes para pipelines posteriores: usar las detecciones de peatones, ciclistas y vehiculos como entrada a modulos de seguimiento o estimacion de profundidad.
- Validacion de despliegue TensorRT: comprobar el flujo de exportacion a bf16 y la latencia real sobre GPU de consumo antes de apostar por una arquitectura de percepcion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), calculados en PyTorch sobre el split valid de KITTI a 1280 px con Ultralytics `val` (conf 0,001, IoU 0,7):

| Metrica | Valor |
|---|---|
| mAP@50 | 42,0 |
| mAP@50-95 | 25,1 |
| Precision (mejor F1) | 47,27 |
| Recall (mejor F1) | 43,71 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Car | En 91,53 | 68,26 |
| Cyclist | 56,87 | 31,82 |
| Misc | 6,56 | 2,94 |
| Pedestrian | 62,53 | 28,78 |
| Person_sitting | 17,85 | 6,69 |
| Tram | 33,88 | 18,22 |
| Truck | 28,75 | 18,63 |
| Van | 38,02 | 25,51 |

Compara dentro del propio zoo KITTI del autor (misma receta, mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26x | 43,73 | 25,96 | 64,17 | 41,28 | 16,35 |
| YOLO26n | 42,54 | 25,43 | 48,62 | 42,84 | 1,35 |
| YOLO11s (este) | 42,0 | 25,1 | 47,27 | 43,71 | 2,49 |
| YOLOv8s | 41,99 | 25,2 | 49,02 | 43,66 | 2,54 |
| YOLO26m | 41,91 | 25,78 | 63,34 | 39,71 | 6,33 |
| YOLO26s | 41,79 | 26,54 | 59,64 | 42,42 | 2,65 |
| YOLOv9t | 41,6 | 25,73 | 48,3 | 44,2 | 1,96 |
| YOLOv9s | 40,84 | 25,92 | 54,27 | 41,51 | 3,32 |
| YOLOv8m | 40,48 | 25,37 | 50,81 | 39,86 | 6,51 |
| YOLOv8n | 40,11 | 24,75 | 46,05 | 41,85 | 1,18 |
| YOLO11x | 39,18 | 23,6 | 46,28 | 41,69 | 16,23 |
| YOLO11n | 38,77 | 23,97 | 52,84 | 40,19 | 1,29 |

Latencia medida con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red, sin NMS. La precision se midio en PyTorch, no en el motor bf16. No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU o HumanEval), al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no se detalla en la informacion disponible; con 9,5 M de parametros el modelo en precision completa ocupa del orden de decenas de MB de pesos, mas memoria de activaciones para entradas de 1280 px. Los datos concretos de VRAM no se han publicado.
- GPU recomendadas: el autor reporta 2,49 ms por imagen en una RTX 4070 SUPER con TensorRT bf16; deberia funcionar tambien en GPUs de gama consumer como RTX 4060/4070/4080/4090 y en accelerators de datacenter (A100, H100) si se prioriza throughput.
- Cabe en GPU consumer: si, segun los datos de parametros y latencias reportadas; no hay medicion oficial en GPUs especificas mas alla de la RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (medido por el autor), y otras exportaciones soportadas por Ultralytics como ONNX. No se documenta uso con vLLM, llama.cpp u Ollama (no aplica a un modelo de vision de este tipo).
- Latencia y throughput estimados: 2,49 ms (401 FPS) en RTX 4070 SUPER, TensorRT bf16, batch 1, red sin NMS, a 1280 px.

## Comparativa con modelos similares

Misma tarea y receta (zoo KITTI del autor, latencia en TensorRT bf16 sobre RTX 4070 SUPER, 1280 px):

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLO26n | 42,54 | 25,43 | 1,35 | no disponible en la informacion | zoo del autor |
| YOLO11s | 42,0 | 25,1 | 2,49 | agpl-3.0 | Hugging Face |
| YOLOv8s | 41,99 | 25,2 | 2,54 | agpl-3.0 | zoo del autor |
| YOLO26s | 41,79 | 26,54 | 2,65 | no disponible en la informacion | zoo del autor |
| YOLOv9t | 41,6 | 25,73 | 1,96 | no disponible en la informacion | zoo del autor |

A igualdad de tarea, YOLO26n ofrece latencia menor y mAP@50 ligeramente superior; YOLO26s mejora mAP@50-95. YOLO11s mantiene mejor recall (43,71) que YOLO26n (42,84) o YOLO26s (42,42) y una precision intermedia. Los parametros, contexto y disponibilidad detallados de los modelos alternativos no se facilitan en la informacion disponible.

## Limitaciones y advertencias

- Sesgo del dataset: KITTI proviene de escenas de conducion en entorno urbano y rural aleman, con condiciones de camara y sensor especificas; el rendimiento fuera de ese dominio no esta medido.
- Desbalance severo de clases: Car representa el 70,8% de las cajas, mientras que Person_sitting tiene solo 222 instancias (0,5%) en 7.481 imagenes; la metrica por clase de Person_sitting (mAP@50 17,85) se calcula sobre muy pocos ejemplos.
- Riesgo de confusion y baja deteccion en clases raras: Misc obtiene mAP@50 de 6,56 y Truck 28,75, lo que limita su uso en aplicaciones donde esas clases sean criticas.
- Relacion de aspecto inusual de KITTI (~1242x375, ~3,3:1): el letterboxing cuadrado desperdicia canvas; conviene usar resoluciones altas como en la receta (1280 px) para compensar la perdida de resolucion efectiva.
- Tamano reducido del dataset: solo 3.712 imagenes de entrenamiento, lo que produce puntuaciones absolutas inferiores a otros benchmarks.
- No existe ground truth publico del split test real de KITTI; todas las metricas se calculan sobre el split valid (3.769 imagenes), que tambien actua como senal de early stopping.
- Restricciones de licencia: el modelo se publica bajo AGPL-3.0, y los datos KITTI originales bajo CC BY-NC-SA 3.0 (no comercial y share-alike). El autor advierte que esta ultima restriccion se aplica a cualquier modelo entrenado con KITTI, no solo a las imagenes. Para uso comercial conviene revisar los terminos con el equipo legal.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos o cajas imprecisas en imagenes con condiciones de iluminacion, oclusion o angulos distintos a los de entrenamiento.
- Metrica de rendimiento medida solo en red sin NMS: la latencia real en produccion sera mayor al incorporar postprocesado.
- La demo en video mostrada en la model card no es parte del split de evaluacion; las cajas que aparecen son predicciones sin ground truth.
- No se han verificado por terceros las metricas publicadas (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/kitti-yolo11s
- Dataset KITTI en Hugging Face: https://huggingface.co/datasets/dronefreak/KITTI
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper KITTI (Geiger et al., 2012): https://doi.org/10.1109/CVPR.2012.6248074
- Paper referenciado en los tags del Hub (arXiv 2410.17725): https://arxiv.org/abs/2410.17725
