# dronefreak/visdrone-rfdetr-nano

## Resumen

visdrone-rfdetr-nano es un modelo de deteccion de objetos para imagen aerea y de dron, resultado del ajuste fino de Roboflow/rf-detr-nano sobre el conjunto VisDrone2019-DET. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que unifica receta de entrenamiento y evaluacion para comparar familias de detectores sobre el mismo banco de pruebas. El modelo resuelve la deteccion de objetos pequenos y muy densos (vehiculos, peatones, ciclistas) capturados desde altitud, un escenario donde los detectores genericos pierden recall.

La arquitectura es un Detection Transformer (DETR) de la familia RF-DETR, con 30,5 millones de parametros y entrenamiento a 640 px. Sobre el split de test de VisDrone-DET declara 37,92 de mAP@50 y 20,88 de mAP@50-95, con una latencia de 2,31 ms por imagen (433 FPS) medida en TensorRT bf16 sobre una RTX 4070 SUPER. Su relevancia actual radica en que ofrece una alternativa DETR sin NMS, con precision alta (69,02) y un coste computacional bajo frente a detectores YOLO de tamano equivalente.

El modelo se distribuye con licencia Apache 2.0, pero el conjunto de datos de entrenamiento (VisDrone) es CC BY-NC-SA 3.0, lo que introduce una restriccion de uso no comercial que conviene evaluar antes de llevarlo a produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (RF-DETR, familia DETR) |
| Parametros totales | 30,5 M (dato declarado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrenamiento 640 px |
| Tipos de cuantizacion | No disponible (se menciona ejecucion en TensorRT bf16 para la medicion de latencia) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache 2.0 (modelo); el dataset VisDrone es CC BY-NC-SA 3.0 |
| Formato de pesos | checkpoint_best_total.pth (PyTorch); el repositorio incluye tambien safetensors |

## Arquitectura y entrenamiento

El modelo es un detector basado en transformer de la familia RF-DETR (Real-Time Detection Transformer), derivado de Roboflow/rf-detr-nano. Emplea un backbone con representaciones visuales tipo DINOv2, segun las referencias citadas en la model card, y un decodificador DETR que produce las detecciones directamente sin necesidad de supresion de no maximos (NMS). El modelo cuenta con 30,5 M de parametros y opera a una resolucion de 640 px, que es el tamano usado durante el entrenamiento.

El ajuste fino se realizo con la receta de DetectionBench: 100 epochs planificados, detenidos en el epoch 69 con paciencia 20, batch de 14 imagenes, resolucion de 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto de datos es VisDrone2019-DET, caracterizado por una densidad extrema de objetos pequenos: aproximadamente 53 cajas anotadas por imagen de media, con cerca del 69 % de las cajas cubriendo menos del 0,1 % del area de la imagen. Existe un desequilibrio severo de clases: `car` (42,21 %) y `pedestrian` (23,12 %) suman dos tercios de las anotaciones, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras, y `others` no tiene ninguna instancia anotada en el conjunto de entrenamiento.

## Capacidades

- Deteccion de objetos en imagen aerea y de dron a 640 px, con 11 clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion en escenarios de alta densidad de objetos pequenos (cerca de 53 cajas por imagen).
- Inferencia sin NMS: el decodificador DETR elimina la necesidad de postprocesado con supresion de no maximos.
- Salida con umbral de confianza configurable en la API de prediccion (`threshold=0.25` en el ejemplo de la model card).
- Ejecucion en tiempo real: 2,31 ms por imagen (433 FPS) en TensorRT bf16 sobre RTX 4070 SUPER.
- Integracion con la libreria `rfdetr` y carga de pesos mediante `huggingface_hub`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni procesamiento de lenguaje natural, ni de tool calling o modo agente: es un modelo puramente de vision por ordenador.

## Casos de uso

- Videovigilancia urbana con drones: el modelo detecta vehiculos, peatones y ciclistas en imagenes capturadas desde altitud con una latencia de 2,31 ms por fotograma, lo que permite procesar video a tiempo real en un flujo de vigilancia.
- Analisis de trafico aereo y conteo de vehiculos: la clase `car` alcanza 74,24 de mAP@50, por lo que es adecuada para estimar densidad de trafico y ocupacion viaria a partir de capturas de dron.
- Busqueda y rescate en entornos abiertos: la deteccion de `people` y `pedestrian` (30,04 y 23,86 de mAP@50) permite localizar personas en imagenes aereas de zonas extensas con objetos pequenos.
- Inspeccion de infraestructuras y obras: combinada con un pipeline de captura periodica por dron, el modelo puede inventariar vehiculos y maquinaria en obra con una precision del 69,02 %.
- Sistemas de gestion de flotas de drones: la inferencia sin NMS y el bajo coste (30,5 M de parametros) permiten desplegar el detector en el borde (edge) sobre hardware de bajo consumo para navegacion reactiva.
- Benchmarking de detectores: el modelo forma parte del zoo de DetectionBench sobre VisDrone-DET, por lo que sirve como referencia comparable frente a las familias YOLO con la misma receta de entrenamiento y evaluacion.
- Prototipado de deteccion aerea en investigacion: con licencia Apache 2.0 en los pesos y soporte de la libreria `rfdetr`, es util para experimentos academicos sobre objetos pequenos y comparativas de arquitecturas DETR frente a YOLO.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de test de VisDrone-DET, medidos con Supervision mAP a 640 px. La precision y el recall se calculan en la confianza que maximiza F1 con IoU 0,5. La latencia corresponde a TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente (sin NMS). La exactitud se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 37,92 |
| mAP@50-95 (%) | 20,88 |
| Precision (%) | 69,02 |
| Recall (%) | 46,21 |
| Parametros | 30,5 M |
| FLOPs | No disponible |
| Latencia | 2,31 ms (433 FPS) |

Resultados por clase declarados en la model card:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 30,04 | 12,08 |
| people | 23,86 | 8,43 |
| bicycle | 16,54 | 6,70 |
| car | 74,24 | 45,23 |
| van | 39,92 | 24,77 |
| truck | 48,56 | 30,87 |
| tricycle | 25,28 | 12,42 |
| awning-tricycle | 21,91 | 11,85 |
| bus | 62,48 | 42,59 |
| motor | 36,35 | 13,84 |
| others | 0,00 | 0,00 |

Comparativa dentro del zoo VisDrone-DET de DetectionBench (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | No medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | No medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | No medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Nota: la latencia de YOLO se midio a 1280 px y la de RF-DETR a 640 px; el NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26 no esta incluido en las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 30,5 M de parametros, el peso en fp32 ronda los 122 MB y en bf16 unos 61 MB, por lo que el consumo de memoria es bajo y el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: la medicion oficial de latencia se realizo sobre una NVIDIA RTX 4070 SUPER con TensorRT bf16. Por su bajo coste, es adecuado tambien para GPUs de gama media y para hardware de borde, aunque no se han publicado mediciones en esos dispositivos.
- Cabe en GPU consumer: si, dado el reducido numero de parametros y las resoluciones de entrada de 640 px; no se especifican modelos concretos adicionales a la RTX 4070 SUPER.
- Opciones de despliegue: TensorRT (bf16, usado para la latencia declarada), libreria `rfdetr` en PyTorch para carga e inferencia, y carga de pesos via `huggingface_hub`. No se especifica soporte de llama.cpp, Ollama, vLLM ni TGI (runtimes orientados a modelos de lenguaje).
- Latencia y throughput estimados: 2,31 ms por imagen y 433 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (VisDrone) | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| visdrone-rfdetr-nano | 30,5 M | 640 px | 37,92 | 2,31 (TensorRT bf16, RTX 4070 SUPER) | Apache 2.0 (pesos); dataset CC BY-NC-SA 3.0 | Hugging Face (dronefreak/visdrone-rfdetr-nano) |
| RF-DETR Small (zoo VisDrone) | No disponible | 640 px | 39,13 | 2,36 | No disponible | Zoo DetectionBench |
| RF-DETR Medium (zoo VisDrone) | No disponible | 640 px | 39,62 | 2,42 | No disponible | Zoo DetectionBench |
| YOLO11n (zoo VisDrone) | No disponible | 1280 px | 39,52 | 1,30 (sin NMS) | No disponible | Zoo DetectionBench |
| YOLO26n (zoo VisDrone) | No disponible | 1280 px | 39,90 | 1,32 (sin NMS) | No disponible | Zoo DetectionBench |

Frente a los detectores YOLO de tamano nano, el modelo obtiene un mAP@50 algo inferior (37,92 frente a 39,52 de YOLO11n y 39,90 de YOLO26n), pero presenta una precision notablemente superior (69,02 frente a 51,49 y 51,14) y evita el NMS. Dentro de la propia familia RF-DETR, las variantes Small y Medium mejoran ligeramente el mAP (39,13 y 39,62) a costa de una latencia muy similar.

## Limitaciones y advertencias

- Restriccion de licencia por el dataset: aunque los pesos se publican con Apache 2.0, VisDrone se distribuye bajo CC BY-NC-SA 3.0 (uso no comercial, investigacion), y la model card advierte de que esta restriccion aplica a cualquier modelo entrenado con el, no solo a las imagenes originales. Es un caveat critico para uso comercial en produccion.
- Clase `others` inutilizable: no tiene ninguna instancia anotada en el conjunto de entrenamiento, por lo que su AP es siempre 0 y las detecciones de esa clase no son fiables.
- Desequilibrio severo de clases: `car` y `pedestrian` concentran dos tercios de las anotaciones, mientras que `awning-tricycle` y `tricycle` son raras; las clases minoritarias (bicycle con 16,54 mAP@50, awning-tricycle con 21,91, tricycle con 25,28) presentan un rendimiento bajo.
- Objetos pequenos y densidad extrema: cerca del 69 % de las cajas cubren menos del 0,1 % del area de la imagen, lo que limita el recall en escenas aerea muy lejanas (recall global del 46,21 %).
- Dominio especifico: el modelo esta ajustado a imagenes aereas de dron a 640 px; no hay datos que respalden su rendimiento en imagen natural, terrestre o a otras resoluciones.
- Metricas no verificadas: los resultados de benchmarks estan declarados por el autor (verified: false) y la exactitud se midio en PyTorch, no sobre el motor TensorRT bf16 usado para la latencia.
- Riesgo de falsos negativos y positivos: el recall moderado y el umbral de confianza seleccionado implican que, en produccion, debera calibrarse el umbral segun el caso de uso y validarse con datos propios.
- Ausencia de soporte linguistico o multimodal: no sirve para tareas de texto, agente o tool calling, solo para deteccion de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-nano
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
