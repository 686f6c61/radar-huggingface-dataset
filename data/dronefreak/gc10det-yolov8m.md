# dronefreak/gc10det-yolov8m

## Resumen

`dronefreak/gc10det-yolov8m` es un detector de objetos YOLOv8m afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, una coleccion de imagenes industriales en escala de grises de superficies de acero laminado con diez clases de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line). El modelo parte de los pesos preentrenados Ultralytics YOLOv8m y se ha reentrenado con el pipeline DetectionBench, un marco de evaluacion homogeneo que permite comparar familias de detectores bajo la misma receta.

El problema que resuelve es la inspeccion automatica de calidad en lineas de produccion metalurgica: localizar y clasificar defectos superficiales en imagenes de escaneo lineal. Con 25,9 millones de parametros y 78,9 GFLOPs a 640 px, ofrece una relacion precision/coste adecuada para despliegue en planta, con una latencia de red de 1,94 ms (516 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER. Es relevante ahora porque DetectionBench publica comparativas reproducibles frente a RF-DETR y la familia YOLO26/YOLO11, lo que facilita decidir que detector usar en un caso industrial concreto.

El repositorio ocupa 0,1 GB, esta bajo licencia AGPL-3.0 y se distribuye en formato PyTorch (`best.pt`) para la libreria Ultralytics, con metadatos en safetensors. El modelo fue creado el 27 de septiembre de 2026 y actualizado el 24 de diciembre de 2026, con 136 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, CNN con cabeza de deteccion anclaje-libre) |
| Parametros totales | 25.895.230 (25,9 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada de 640 px) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | No aplica (modelo de vision; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) para Ultralytics; metadatos en safetensors |

## Arquitectura y entrenamiento

YOLOv8m es un detector de objetos de una etapa basado en una red convolutional con backbone CSPDarknet, cuello PAN-FPN y cabeza de deteccion desacoplada anclaje-libre. El modelo afinado conserva la arquitectura original de Ultralytics YOLOv8 y sustituye la cabeza de clasificacion por las diez clases de GC10-DET. El coste computacional declarado es de 78,9 GFLOPs a 640 px de resolucion de entrada.

El entrenamiento se realizo con la receta DetectionBench: 180 epocas configuradas con parada temprana en la epoca 104, paciencia de 25, batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. No hay informacion sobre tecnicas de RLHF/DPO ni aumento de datos especifico mas alla de las transformaciones por defecto de Ultralytics. El conjunto GC10-DET contiene 2.300 imagenes totales (1.840 de entrenamiento) repartidas en un split determinista 80/10/10 generado por el autor, ya que el articulo original del dataset no define una division oficial.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficie metalica en escala de grises, con diez clases de defecto: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Localizacion de cajas delimitadoras con puntuaciones de confianza y clases por instancia, en el formato estandar de Ultralytics (`results[0].boxes`).
- Inferencia a 640 px con una media de 1,55 instancias por imagen (mediana 1, maximo 11), orientada a deteccion de defectos grandes y visibles (mediana del 3,48 % del area de la imagen).
- Exportacion a formatos compatibles con Ultralytics (TensorRT, ONNX, etc.) mediante la libreria `ultralytics`, aunque el autor solo reporta mediciones sobre un motor TensorRT bf16.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento explicito ni capacidades de vision-lenguaje (no genera descripciones textuales).

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo se integra en una camara de linea que captura imagenes a 640 px y devuelve cajas de defecto en menos de 2 ms de red en GPU, permitiendo descartar o marcar bobinas en tiempo real antes de pasar a la siguiente etapa del proceso.
- Control de calidad en fabricacion de chapa: se usa como filtro primario para detectar defectos como `rolled_pit` (mAP@50 de 99,5) o `water_spot` (96,01), clases con rendimiento alto que justifican su uso en preclasificacion automatica.
- Auditoria post-produccion de lotes: el modelo procesa lotes de imagenes historicas almacenadas para generar informes de defectos por clase y comparar la tasa de defectos entre turnos o lineas de produccion.
- Sistemas de vision en el borde: con 25,9 M de parametros y formato `best.pt`, puede desplegarse en GPU de consumo (RTX 4070 SUPER reportada por el autor) o en equipos industriales con TensorRT para plantas sin infraestructura de centro de datos.
- Etiquetado asistido para nuevos conjuntos de datos: el modelo sirve como preetiquetador para que anotadores humanos revisen y corrijan detecciones en imagenes de nuevas superficies metalicas, reduciendo el coste de crear datasets propios.
- Investigacion comparativa de detectores: al formar parte del zoo de DetectionBench con la misma receta y split, se usa como linea base reproducible para evaluar RF-DETR, YOLO26 o YOLO11 en el dominio de inspeccion industrial.
- Deteccion de defectos en imagenes de dron o camaras fijas en plantas: el pipeline Ultralytics acepta imagenes arbitrarias, por lo que puede alimentarse desde camaras montadas en drone o cables de linea, siempre que el dominio visual se parezca al de GC10-DET.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 71,88 |
| mAP@50-95 (%) | 38,8 |
| Precision (%) | 69,77 |
| Recall (%) | 70,84 |
| Parametros | 25,9 M |
| FLOPs | 78,9 B @ 640 px |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) | 1,94 ms (516 FPS) |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 30,27 | 14,18 |
| crescent_gap | 91,7 | 55,7 |
| inclusion | 28,56 | 9,52 |
| oil_spot | 47,6 | 20,49 |
| punching_hole | 89,52 | 50,32 |
| rolled_pit | 99,5 | 79,6 |
| silk_spot | 58,12 | 21,88 |
| waist_folding | 94,5 | 50,04 |
| water_spot | 96,01 | 56,75 |
| welding_line | 83,0 | 29,49 |

Comparativa dentro del zoo GC10-DET del autor (misma receta, mismo split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m (este modelo) | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Las latencias corresponden a TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. Para YOLOv8 y YOLO11 no se incluye NMS. La precision se midio en PyTorch y no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un YOLOv8m a 640 px suele requerir del orden de 1-2 GB en fp16 con batch pequeno, pero el autor no publica esta cifra.
- GPU recomendadas: el autor reporta mediciones sobre una RTX 4070 SUPER. No se especifican requisitos minimos ni soporte en A100, H100 u otras GPU.
- Cabe en GPU de consumo: si, segun el punto de medicion del autor (RTX 4070 SUPER). No hay datos para GPUs de gama inferior.
- Opciones de despliegue: libreria Ultralytics con `best.pt` (via `huggingface_hub.hf_hub_download`), exportacion a TensorRT (el autor usa TensorRT bf16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 1,94 ms (516 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin incluir NMS. No hay datos de throughput con NMS ni en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| gc10det-yolov8m (este) | 25,9 M | 640 px | 71,88 | 38,8 | 1,94 | AGPL-3.0 |
| YOLO26s (fino en GC10-DET) | No disponible | 640 px | 75,77 | 38,15 | 0,85 | No disponible en la informacion |
| YOLOv8s (fino en GC10-DET) | No disponible | 640 px | 72,54 | 37,79 | 0,80 | No disponible en la informacion |
| RF-DETR Small (fino en GC10-DET) | No disponible | 512 px | 76,07 | 42,51 | 1,64 | No disponible en la informacion |
| RF-DETR Nano (fino en GC10-DET) | No disponible | 384 px | 70,17 | 38,06 | 1,20 | No disponible en la informacion |

Todos los modelos comparados pertenecen al zoo GC10-DET del autor, evaluados con la misma receta y el mismo split, por lo que la comparativa es homogenea. Este YOLOv8m queda por debajo de RF-DETR Small y YOLO26s en mAP@50, mientras que en mAP@50-95 supera a YOLO26s y YOLOv8s, y en recall (70,84) se situa cerca de YOLO26s (74,07). Para alternativas preentrenadas en deteccion generica (YOLOv8m oficial, YOLO11m, RF-DETR) no hay datos de evaluacion en GC10-DET dentro de la informacion disponible.

## Limitaciones y advertencias

- Split no oficial: el articulo original de GC10-DET no define division train/valid/test, por lo que el autor crea un split 80/10/10 con semilla determinista. Los resultados no son directamente comparables con articulos que usen otra division.
- Conjunto de datos pequeno: 2.300 imagenes totales (1.840 de entrenamiento) en 10 clases. Las puntuaciones absolutas son sensibles al split y las clases raras son ruidosas.
- Desbalance severo de clases: `silk_spot` representa el 24,8 % de todas las cajas mientras que `crease` tiene solo 74 instancias (2,1 %). Los resultados por clase de `crease` (mAP@50 30,27) e `inclusion` (28,56) deben leerse con cautela por el escaso numero de ejemplos.
- Imagenes dispersas: media de 1,55 instancias por imagen (mediana 1, maximo 11) y cajas grandes (mediana del 3,48 % del area). No es un modelo validado para escenas densas ni para objetos pequenos.
- Dominio visual restringido: GC10-DET son imagenes industriales en escala de grises de escaneo lineal de acero laminado. Los resultados no indican nada sobre su rendimiento en deteccion de escenas naturales o exteriores, y viceversa.
- Licencia AGPL-3.0: impone obligaciones de copyleft y de puesta a disposicion del codigo fuente modificado para servicios en red. Es un caveat relevante para uso comercial en produccion sin licencia comercial alternativa de Ultralytics.
- Riesgo de alucinacion: como todo detector de objetos, puede producir falsos positivos y cajas con confianza sobre defectos inexistentes, especialmente en clases con mAP@50 bajo (`inclusion`, `crease`). Se recomienda umbral de confianza calibrado por clase.
- Metrics no verificadas: el author marca `verified: false` en el model-index; no hay verificacion independiente de los resultados.
- No hay informacion sobre sesgos adicionales, rendimiento fuera del dominio, ni sobre el comportamiento en otras resoluciones o cuantizaciones distintas de bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8m
- Dataset GC10-DET (Hugging Face): https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Paper GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
- Otros enlaces (papers, blogs, demos): no disponible en la informacion proporcionada.
