# dronefreak/gc10det-yolo11s

## Resumen

`gc10det-yolo11s` es un detector de objetos YOLO11s (9,46 millones de parametros) afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, una coleccion de imagenes industriales en escala de grises de superficies de acero laminado con defectos superficiales. El modelo puede localizar y clasificar diez tipos de defectos metalicos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line).

Su relevancia radica en que es un checkpoint pequeno y rapido (0,79 ms por imagen en TensorRT bf16, 1268 FPS, segun el autor) que se puede desplegar en inspectores de linea de produccion. Los datos de evaluacion disponibles son los declarados por el autor: 72,54 % de mAP@50 y 35,07 % de mAP@50-95. Segun la model card, el entrenamiento y la evaluacion siguen el mismo recipe de DetectionBench, por lo que el modelo se puede comparar con otras familias del zoo de ese proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (Ultralytics, familia YOLO basada en red conv). Segun la model card base_model: Ultralytics/YOLO11 |
| Parametros totales | 9.461.646 (9,46 M) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; imagenes de entrada, evaluado a 640 px) |
| Tipos de cuantizacion | No disponible (el autor menciona ejecucion con TensorRT bf16 en las mediciones de latencia) |
| Idiomas soportados | No aplica (modelo de vision); el repositorio no declara idiomas |
| Licencia | AGPL-3.0 |
| Formato de pesos | Safetensors (tag del Hub) y `best.pt` usado en el ejemplo de Ultralytics |
| Tarea | Object detection (`pipeline_tag: object-detection`) |
| Biblioteca | `ultralytics` (PyTorch) |
| Tamano del repo | 0.0 GB (metadatos del Hub) |
| Fecha de creacion / actualizacion | 2026-09-27 / 2026-12-28 |
| Descargas / likes | 227 / 0 |

## Arquitectura y entrenamiento

El modelo es un YOLO11s (`base_model: Ultralytics/YOLO11`), una red detectóra de una sola etapa de la familia YOLO de Ultralytics. Tiene 9,5 M de parametros y 21,7 GFLOPs a 640 px, segun la model card. El autor no detalla cambios de arquitectura respecto al YOLO11s original; la informacion disponible indica unicamente que es un fine-tuning (tag `base_model:finetune:Ultralytics/YOLO11`).

Segun la model card, el entrenamiento se realizo con:
- 180 epocas planificadas, detenidas en la epoca 93, con paciencia 25.
- Batch automatico, imagenes a 640 px.
- Optimizador AdamW con learning rate 0,001.
- Semilla fija (seed 0).
- Conjunto GC10-DET, 2.300 imagenes en total y 1.840 de entrenamiento, en 10 clases.

Segun la model card, no existe un split oficial en el articulo de GC10-DET, por lo que el autor crea un split determinista 80/10/10 sembrado sobre la lista de imagenes ordenada y barajada. El autor advierte de que los resultados no son directamente comparables con articulos que usen otro split. No se mencionan RLHF, DPO ni tecnicas de decodificacion especulativa, lo cual es esperable en un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes con bounding boxes y clases, via el pipeline `object-detection` de Ultralytics.
- Clasificacion y localizacion de 10 clases de defectos superficiales en acero laminado: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Evaluacion con metricas mAP@50, mAP@50-95, precision y recall en el split de test.
- Inferencia rapida: 0,79 ms por imagen (1268 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS, segun el autor.
- Uso directo desde Python con Ultralytics (`YOLO(...)` y `model.predict(...)`).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision general fuera de deteccion, ni capacidades multilingues. No tiene modo thinking ni etiquetas think.

## Casos de uso

- Inspeccion en linea de produccion de acero: el modelo se ejecuta sobre imagenes de camara industrial (line-scan en escala de grises) y devuelve cajas y etiquetas de defectos; su latencia sub-milisegundo a 640 px hace viable procesar la linea a velocidad de fabricacion.
- Control de calidad automatizado en fabrica: integrado en un pipeline que recibe cada fotograma y avisa cuando aparece un defecto de clase relevante, con umbrales de confianza ajustables (`conf=0.25` en el ejemplo del autor).
- Clasificacion y triaje de defectos: las 10 clases permiten separar defectos como `rolled_pit` o `crescent_gap` (mAP@50 de 99,5 y 96,35 respectivamente segun la model card) de otros mas dificiles de detectar.
- Clasificacion previa a revision humana: el modelo marca regiones candidatas y un operario revisa solo las detecciones; util con imagenes de 1,55 instancias por imagen de media y cajas grandes (mediana 3,48 % del area de la imagen, segun el autor).
- Integracion en pipelines de vision por computador: al ser un `.pt` compatible con `ultralytics`, se puede exportar y servir junto al resto de modelos del zoo de DetectionBench para comparar familias (YOLO11, YOLOv8, YOLO26, RF-DETR).
- Investigacion en deteccion de defectos metalicos: como baseline afinado y reproducible (receta, semilla y split documentados) para comparar contra otros detectores en GC10-DET.
- Despliegue en sistemas embebidos o edge con GPU de gama media: 9,5 M de parametros y 21,7 GFLOPs a 640 px, mas la latencia de 0,79 ms medida en una RTX 4070 SUPER, son datos relevantes para planificar despliegues.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall en la confianza de mejor F1). El campo `verified` del model-index es `false` en todas las metricas.

| Metrica | Valor |
|---|---|
| mAP@50 | 72,54 % |
| mAP@50-95 | 35,07 % |
| Precision | 72,39 % |
| Recall | 66,80 % |
| Parametros | 9,5 M |
| FLOPs | 21,7 B a 640 px |
| Latencia | 0,79 ms (1268 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Comparativa del zoo GC10-DET declarada por el autor (mismo recipe; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; YOLO a 640 px, RF-DETR Nano/Small/Medium a 384/512/576 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| **YOLO11s (este modelo)** | **72,54** | **35,07** | **72,39** | **66,80** | **0,79** |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase declarados por el autor (mAP@50 / mAP@50-95, %):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 32,91 | 11,09 |
| crescent_gap | 96,35 | 58,80 |
| inclusion | 30,37 | 9,40 |
| oil_spot | 52,90 | 22,06 |
| punching_hole | 89,63 | 47,11 |
| rolled_pit | 99,50 | 49,75 |
| silk_spot | 54,59 | 21,13 |
| waist_folding | 88,50 | 46,43 |
| water_spot | 89,66 | 56,37 |
| welding_line | 91,01 | 28,56 |

## Requisitos de hardware

- Parametros: 9,46 M; FLOPs: 21,7 B a 640 px. El modelo es lo bastante pequeno para caber en cualquier GPU consumer moderna.
- Latencia declarada por el autor: 0,79 ms por imagen (1268 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS; la exactitud se midio en PyTorch, no en el motor bf16.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 9,5 M de parametros, la memoria de pesos en bf16 ronda las decenas de MB y los requisitos dominantes son los buffers de activaciones y el tamano del batch; no hay cifras verificadas en la ficha.
- GPU recomendadas: el autor midio latencia en una RTX 4070 SUPER; no se han publicado mediciones para A100, H100 ni otras GPU en la informacion disponible.
- Cabe en GPU consumer: si, dados los 9,5 M de parametros y la medicion del autor en RTX 4070 SUPER; no hay datos para GPU consumer inferiores.
- Opciones de despliegue: Ultralytics (`ultralytics` en PyTorch) y TensorRT (el autor midio con TensorRT bf16). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector YOLO.
- Throughput estimado: 1268 FPS en las condiciones indicadas (bf16, batch 1, RTX 4070 SUPER, red sin NMS).

## Comparativa con modelos similares

Todos los modelos de la tabla siguiente son checkpoints de GC10-DET evaluados con el mismo recipe de DetectionBench segun el autor (resultados declarados por el autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| YOLO11s (este modelo) | 9,5 M | 72,54 | 35,07 | 0,79 | AGPL-3.0 | Hugging Face (`dronefreak/gc10det-yolo11s`) |
| YOLOv8s | No disponible | 72,54 | 37,79 | 0,80 | No disponible | No disponible |
| YOLO26s | No disponible | 75,77 | 38,15 | 0,85 | No disponible | No disponible |
| RF-DETR Small | No disponible | 76,07 | 42,51 | 1,64 | No disponible | No disponible |

Lectura de la comparativa: frente a YOLOv8s empata en mAP@50 (72,54 %) y tiene una latencia practicamente identica (0,79 vs 0,80 ms), pero YOLOv8s obtiene 37,79 % en mAP@50-95 frente al 35,07 % de este modelo. Frente a YOLO26s y RF-DETR Small, este modelo queda por debajo en mAP@50 y mAP@50-95, aunque es el mas rapido de los tres (0,79 ms frente a 0,85 ms y 1,64 ms). No se dispone de parametros, licencias ni enlaces de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: implica obligaciones de copyleft para uso comercial y distribucion; conviene revisar las condiciones antes de desplegarlo en un producto cerrado.
- Dominio visual restringido: GC10-DET son imagenes industriales en escala de grises de acero laminado (line-scan), no escenas naturales. El propio autor advierte de que los resultados no dicen nada sobre el rendimiento en deteccion en exteriores o escenas naturales, ni viceversa.
- Sin split oficial: el autor define un split determinista 80/10/10 sembrado; los resultados no son directamente comparables con articulos que usen otro split.
- Dataset pequeno: 2.300 imagenes totales y 1.840 de entrenamiento en 10 clases; los scores absolutos son sensibles al split y las clases raras son ruidosas.
- Desequilibrio severo de clases: `silk_spot` supone el 24,8 % de todas las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %); su mAP@50 de 32,91 y mAP@50-95 de 11,09 se miden sobre muy pocos ejemplos. `inclusion` tambien es baja (30,37 / 9,40).
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11), con cajas grandes (mediana 3,48 % del area de la imagen); es un problema de localizacion de defectos grandes, no de objetos pequenos o escenas densas.
- Metricas no verificadas: el model-index marca `verified: false` en mAP@50, mAP@50-95, precision y recall.
- La latencia reportada no incluye NMS y la exactitud se midio en PyTorch, no en el motor TensorRT bf16; las cifras de latencia y precision no corresponden a la misma configuracion de ejecucion.
- Sin informacion sobre sesgos demograficos o de otro tipo, al no tratarse de un modelo de lenguaje natural.
- Riesgo de falsos positivos y negativos propio de un detector con precision 72,39 % y recall 66,80 %; en produccion conviene calibrar umbrales y prever revision humana.
- El autor no documenta si se balancearon clases durante el entrenamiento ni metodos de aumento de datos; no disponible.
- No se declaran idiomas ni aplicaciones fuera del dominio de deteccion de defectos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11s
- Dataset en el Hub: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de YOLOv11 citado en la card: https://arxiv.org/abs/2410.17725
- Paper del dataset GC10-DET (Lv et al., 2020): https://doi.org/10.3390/s20061562
- Showcase de detecciones (archivo en el repo): `gc10det_yolo11s_showcase.jpg`
- Matriz de confusion (archivo en el repo): `confusion_matrix_normalized.png`
