# dronefreak/gc10det-yolo11s

## Resumen

`dronefreak/gc10det-yolo11s` es un adaptador de deteccion de objetos derivado de YOLO11s (Ultralytics) y ajustado por el usuario dronefreak sobre el dataset GC10-DET, un corpus de imagenes industriales en escala de grises de superficies de acero laminado. El modelo detecta diez clases de defectos superficiales (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) y resuelve un problema concreto de inspeccion automatica en linea de produccion: localizar defectos en tiras de acero antes de que el material avance a fases posteriores.

Se trata de un detector convolucional de un solo paso con 9,46 millones de parametros y 21,7 GFLOPs a 640 px, entrenado dentro del proyecto DetectionBench con una receta comun y evaluado sobre un split propio 80/10/10. Su relevancia actual es metodologica: forma parte de un zoo de modelos de deteccion (YOLOv8, YOLO11, YOLO26 y RF-DETR) evaluados bajo la misma receta sobre GC10-DET, lo que permite comparar familias en igualdad de condiciones en un dominio industrial poco representado en los benchmarks habituales.

El checkpoint se distribuye en formato PyTorch (`best.pt`) y safetensors bajo licencia AGPL-3.0, con 156 descargas y sin likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector convolucional de un solo paso, Ultralytics) |
| Parametros totales | 9.461.646 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |
| Coste computacional | 21,7 GFLOPs a 640 px |
| Resolucion de entrenamiento | 640 px |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Dataset de ajuste | dronefreak/GC10-DET (10 clases, 2.300 imagenes) |

## Arquitectura y entrenamiento

La arquitectura base es YOLO11s de Ultralytics, un detector de un solo paso con backbone y cuello convolucionales y cabeza de deteccion anclada libre, sin componente transformer. El modelo se ha ajustado por transferencia desde los pesos oficiales de Ultralytics/YOLO11 sobre GC10-DET, un dataset de imagenes line-scan en escala de grises de superficies de acero laminado con 2.300 imagenes y 10 clases de defecto.

El ajuste se realizo con 180 epocas configuradas, detenidas en la epoca 93 por paciencia 25, batch automatico, entrada de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. Al no existir split oficial en el paper de GC10-DET, el adaptador genera un split determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla, lo que implica que los resultados no son directamente comparables con publicaciones que usen otra particion. No se documenta uso de RLHF, DPO ni tecnicas de aumentacion especificas mas alla de las del pipeline de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes industriales, especificamente defectos superficiales en acero laminado.
- Clasificacion y localizacion simultanea de diez clases de defecto: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia sobre imagenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Exportacion a formatos de despliegue de Ultralytics (ONNX, TensorRT, OpenVINO, TFLite) segun la documentacion de la libreria, aunque el autor no documenta variantes exportadas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.
- No dispone de modo thinking, vision multimodal ni audio.

## Casos de uso

- Inspeccion en linea de tiras de acero: el modelo se integra en la salida de una camara line-scan para marcar en tiempo real defectos como rolled_pit o crescent_gap, que en la evaluacion alcanzan mAP@50 de 99,5 y 96,35 respectivamente, permitiendo descartar o marcar secciones defectuosas antes del siguiente proceso.
- Control de calidad en fabricacion de bobinas: con 9,5 M de parametros y 21,7 GFLOPs a 640 px, el modelo puede ejecutarse en GPUs de gama media junto a la linea de produccion y generar registros por lote de los defectos detectados.
- Clasificacion de defectos para trazabilidad: las diez clases permiten etiquetar cada defecto y alimentar bases de datos de calidad que correlacionen tipos de defecto con parametros de proceso (temperatura, velocidad de laminacion, etc.).
- Prototipado rapido de sistemas de vision industrial: al cargarse con `YOLO(hf_hub_download(...))` en pocas lineas, sirve como punto de partida para equipos que quieran validar la viabilidad de la deteccion automatica antes de invertir en un sistema propietario.
- Benchmarking de detectores en dominio industrial: el checkpoint forma parte del zoo de DetectionBench, por lo que se usa como referencia para comparar YOLOv8, YOLO11, YOLO26 y RF-DETR bajo la misma receta y split en GC10-DET.
- Filtrado previo en lineas de recubrimiento o galvanizado: la deteccion de water_spot (mAP@50 de 89,66) y oil_spot (52,9) permite activar alarmas tempranas de contaminacion superficial antes de que el material entre en el horno o la cuba.
- Analisis offline de imagenes historicas: el modelo puede procesarse en lote sobre archivos de imagenes de produccion para reconstruir la evolucion de defectos por turno o por lote.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px, con la funcion `val` de Ultralytics (conf 0,001, IoU 0,7); precision y recall se miden en la confianza de mejor F1. Los valores no estan verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 | 72,54 % |
| mAP@50-95 | 35,07 % |
| Precision | 72,39 % |
| Recall | 66,8 % |
| Parametros | 9,5 M |
| FLOPs | 21,7 B a 640 px |

Comparativa dentro del zoo de GC10-DET del mismo autor (misma receta y split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| **YOLO11s (este modelo)** | **72,54** | **35,07** | **72,39** | **66,8** |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 32,91 | 11,09 |
| crescent_gap | 96,35 | 58,8 |
| inclusion | 30,37 | 9,4 |
| oil_spot | 52,9 | 22,06 |
| punching_hole | 89,63 | 47,11 |
| rolled_pit | 99,5 | 49,75 |
| silk_spot | 54,59 | 21,13 |
| waist_folding | 88,5 | 46,43 |
| water_spot | 89,66 | 56,37 |
| welding_line | 91,01 | 28,56 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la documentacion; con 9,5 M de parametros en FP32 el peso ocupa aproximadamente 38 MB, por lo que la huella de memoria viene dominada por las activaciones a 640 px y suele situarse en el rango de 1 a 2 GB en GPUs consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para inferencia; para entrenamiento se recomienda RTX 3090/4090 o superior, y A100/H100 para lotes grandes.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante `model.export()`; tambien es posible usar el checkpoint con `huggingface_hub` y `ultralytics` como en el ejemplo de la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; con 21,7 GFLOPs a 640 px se espera inferencia en decenas de milisegundos en GPUs consumer modernas, pero no hay mediciones publicadas por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 GC10-DET | mAP@50-95 GC10-DET | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| gc10det-yolo11s (este) | 9,5 M | 72,54 | 35,07 | AGPL-3.0 | Hugging Face (dronefreak) |
| gc10det-yolo11n | no disponible | 70,44 | 40,09 | AGPL-3.0 | Hugging Face (dronefreak) |
| gc10det-yolov8s | no disponible | 72,54 | 37,79 | AGPL-3.0 | Hugging Face (dronefreak) |
| gc10det-yolo26s | no disponible | 75,77 | 38,15 | AGPL-3.0 | Hugging Face (dronefreak) |
| gc10det-rfdetr-small | no disponible | 76,07 | 42,51 | no disponible | Hugging Face (dronefreak) |

Dentro del zoo, RF-DETR Small y YOLO26s superan a YOLO11s en mAP@50 y mAP@50-95; YOLOv8s empata en mAP@50 pero mejora en mAP@50-95 y precision. YOLO11s se situa en la zona media del conjunto evaluado.

## Limitaciones y advertencias

- Sesgos de dominio: el modelo se ha ajustado exclusivamente sobre imagenes line-scan en escala de grises de acero laminado; no hay evidencia de que generalice a escenas naturales, deteccion aerea o dominios con color.
- Sin split oficial: GC10-DET no define particion train/valid/test en su paper, por lo que el autor crea un split 80/10/10 con semilla; los resultados no son comparables con publicaciones que usen otra particion.
- Dataset pequeno: 1.840 imagenes de entrenamiento y 2.300 totales en 10 clases; las puntuaciones absolutas son sensibles al split concreto.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %); las metricas por clase en clases raras son ruidosas (crease: mAP@50 32,91; inclusion: 30,37).
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11) y cajas grandes (mediana 3,48 % del area de la imagen), por lo que el modelo no esta disenado para deteccion de objetos pequenos ni escenas densas.
- Riesgo de alucinacion: como cualquier detector, puede producir falsos positivos en texturas o reflejos que se parezcan a defectos; no se documenta calibracion de confianza ni umbrales recomendados por clase.
- Licencia AGPL-3.0: uso comercial permitido solo si se cumplen las obligaciones de copyleft de la AGPL, incluida la publicacion del codigo fuente de la obra derivada y de los servicios en red que la utilicen; para productos propietarios puede ser restrictiva.
- Resultados no verificados: todas las metricas del model-index tienen `verified: false` y proceden del propio autor.
- No se documentan pesos cuantizados, versiones ONNX/TensorRT listas para produccion ni pruebas de robustez frente a cambios de iluminacion o resolucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de YOLOv11 (analisis independiente): https://arxiv.org/abs/2410.17725
- Paper original de GC10-DET: https://doi.org/10.3390/s20061562
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
