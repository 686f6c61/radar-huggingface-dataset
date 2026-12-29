# dronefreak/gc10det-yolo11n

## Resumen

`dronefreak/gc10det-yolo11n` es un detector de objetos YOLO11n (variante nano) ajustado fino sobre el conjunto de datos GC10-DET para la deteccion de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que proporciona una receta comun de entrenamiento y evaluacion para una familia de modelos de deteccion sobre multiples datasets. El modelo base es Ultralytics/YOLO11 y los pesos se publican en formato PyTorch (`best.pt`), con 2.607.166 parametros.

Resuelve un caso concreto de inspeccion industrial: localizar diez tipos de defecto (pliegues, inclusiones, manchas de aceite, poros, rayas de soldadura, etc.) en imagenes de linea en escala de grises de superficies metalicas. Con 2.6 M de parametros, 6.6 GFLOPs a 640 px y una latencia de red de 0.48 ms en TensorRT bf16 sobre una RTX 4070 SUPER, el modelo esta pensado para inferencia de muy baja latencia en entornos de control de calidad en fabrica.

Es relevante ahora porque el ecosistema de deteccion industrial open source dispone de pocos baselines reproducibles con splits deterministas y comparativas entre familias (YOLO11, YOLOv8, YOLO26 y RF-DETR) bajo una misma receta; este checkpoint forma parte de esa matriz comparativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red convolucional de una etapa, tarea object-detection |
| Parametros totales | 2.607.166 (2.6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 640 px en evaluacion) |
| Tipos de cuantizacion | no disponible (el autor reporta latencia en TensorRT bf16; no se documentan cuantizaciones INT8/FP16 adicionales) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; etiquetas de clase en ingles: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`); safetensors listado en metadatos del Hub; exportacion a otros formatos via Ultralytics (TensorRT bf16 usado en las mediciones) |

## Arquitectura y entrenamiento

Arquitectura YOLO11n de Ultralytics: detector de una etapa con backbone y neck convolucionales, sin mecanismos de atencion declarados en la informacion disponible. El modelo tiene 2.6 M de parametros y 6.6 GFLOPs a 640 px. La informacion del proyecto no detalla innovaciones tecnicas adicionales mas alla del propio diseño YOLO11; el paper de referencia citado es la revision arquitectonica de Khanam y Hussain (arXiv:2410.17725).

El ajuste fino se hizo sobre GC10-DET (dataset `dronefreak/GC10-DET`), con 2.300 imagenes totales y 1.840 de entrenamiento, 10 clases de defectos en acero laminado en escala de grises. Receta: 180 epocas maximas, parada temprana en la epoca 64 con paciencia 25, batch automatico, entrada de 640 px, optimizador AdamW con lr 0.001 y semilla 0. El autor crea un split determinista 80/10/10 (ordenado y luego barajado con semilla) porque el paper original de GC10-DET no define division train/valid/test. No se reporta uso de RLHF/DPO ni tecnicas de refuerzo; es entrenamiento supervisado estandar con anotaciones de cajas.

## Capacidades

- Deteccion de objetos de una etapa sobre imagenes: devuelve cajas delimitadoras con puntuacion de confianza y clase.
- Deteccion de 10 tipos de defecto en superficies de acero laminado: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia de baja latencia: 0.48 ms por imagen en red (TensorRT bf16, batch 1, RTX 4070 SUPER, 640 px, sin NMS).
- Exportacion a multiples formatos mediante la libreria Ultralytics (PyTorch, TensorRT y otros formatos soportados por la propia libreria; no se enumeran en la informacion disponible).
- Pipeline integrable con el framework Ultralytics: `model.predict(...)`, `val(...)` y entrenamiento adicional.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision-lenguaje ni audio.

## Casos de uso

- Inspeccion de superficie en linea de produccion: el modelo detecta porosidades, inclusiones y pliegues sobre imagenes de linea en escala de grises a 640 px con 0.48 ms de latencia de red, lo que permite evaluar fotogramas de camara industrial a velocidad de linea.
- Control de calidad automatizado sobre acero laminado: clasificacion y localizacion de los diez tipos de defecto del catalogo GC10-DET antes del embalaje o expedicion.
- Triaje de lotes en fabrica: filtrar imagenes sin defecto (las imagenes tienen de media 1.55 instancias, mediana 1) y enviar solo las que superan un umbral de confianza a revision humana.
- Integracion en pipelines de vision existentes: al ser un modelo Ultralytics, se carga con `YOLO(hf_hub_download(...))` y se incorpora a scripts de Python sin reentrenar desde cero.
- Baseline y comparativa de deteccion industrial: util como punto de partida reproducible (semilla 0 y split determinista) para comparar contra RF-DETR, YOLOv8, YOLO26 u otros backbones en la misma tarea.
- Prototipado en dispositivos de borde: con 2.6 M de parametros y 6.6 GFLOPs cabe en GPUs de consumo y en hardware embebido con TensorRT, lo que permite desplegar pruebas piloto en camaras o lineas de inspeccion sin GPUs de centro de datos.
- Auditoria y priorizacion de defectos raros: aunque el recall global es 62.64 %, clases como `rolled_pit` alcanzan mAP@50 de 99.5 y pueden usarse para un primer filtrado de defectos criticos.

## Benchmarks y rendimiento

Los siguientes datos son los declarados por el autor en la model card (metricas del split de test a 640 px, evaluacion Ultralytics `val` con conf 0.001 e IoU 0.7; precision y recall al mejor F1). No verificados (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 70.44 |
| mAP@50-95 | 40.09 |
| Precision | 78.93 |
| Recall | 62.64 |

Comparativa de zoo del mismo proyecto (split de test, misma receta DetectionBench):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76.07 | 42.51 | 87.86 | 65.03 | 1.64 |
| RF-DETR Medium | 75.93 | 41.93 | 78.25 | 67.76 | 2.22 |
| YOLO26s | 75.77 | 38.15 | 77.16 | 74.07 | 0.85 |
| YOLO26n | 74.25 | 38.31 | 80.5 | 67.99 | 0.53 |
| YOLO26m | 73.97 | 36.94 | 75.7 | 68.19 | 1.73 |
| YOLOv8n | 73.25 | 38.74 | 67.99 | 70.87 | 0.44 |
| YOLO11s | 72.54 | 35.07 | 72.39 | 66.8 | 0.79 |
| YOLOv8s | 72.54 | 37.79 | 78.54 | 65.23 | 0.80 |
| YOLOv8m | 71.88 | 38.8 | 69.77 | 70.84 | 1.94 |
| **YOLO11n (este modelo)** | **70.44** | **40.09** | **78.93** | **62.64** | **0.48** |
| RF-DETR Nano | 70.17 | 38.06 | 77.08 | 71.04 | 1.20 |

Resultados por clase de este modelo (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 21.51 | 7.38 |
| crescent_gap | 98.61 | 61.02 |
| inclusion | 23.34 | 6.56 |
| oil_spot | 50.87 | 20.04 |
| punching_hole | 85.94 | 42.31 |
| rolled_pit | 99.5 | 99.5 |
| silk_spot | 52.26 | 21.2 |
| waist_folding | 89.45 | 46.16 |
| water_spot | 93.27 | 55.56 |
| welding_line | 89.66 | 41.12 |

Nota de comparabilidad: las latencias son de red con TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS para YOLOv8, YOLO11 y YOLO26; los YOLO se evaluan a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2.6 M de parametros y 6.6 GFLOPs a 640 px el modelo es muy ligero y cabe con holgura en cualquier GPU de consumo (estimacion basada en el tamaño de pesos y FLOPs, no reportada por el autor).
- GPU de referencia usada por el autor: RTX 4070 SUPER, con TensorRT bf16 y latencia de red de 0.48 ms (aproximadamente 2100 FPS, sin NMS).
- GPU recomendadas: RTX 4070 SUPER como referencia medida; cualquier GPU NVIDIA con soporte TensorRT o CUDA es adecuada por el tamaño del modelo. No hay datos de A100 o H100 en la informacion disponible.
- Cabe en GPU de consumo: si, incluidas gamas de entrada compatibles con CUDA; no se especifican modelos concretos mas alla de la RTX 4070 SUPER.
- Opciones de despliegue: Ultralytics (`YOLO(...)`, `model.predict`), exportacion a TensorRT (bf16 usado en la medicion) y los demas formatos que soporta Ultralytics. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de imagenes).
- Latencia y throughput: 0.48 ms por imagen (red, batch 1, TensorRT bf16, RTX 4070 SUPER, 640 px, sin NMS); el autor indica aproximadamente 2100 FPS.

## Comparativa con modelos similares

Alternativas en la misma tarea (deteccion de defectos GC10-DET) segun la propia receta DetectionBench:

| Modelo | Parametros | Contexto / entrada | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLO11n (este modelo) | 2.6 M | imagen 640 px | 70.44 | 40.09 | AGPL-3.0 | Hugging Face (`dronefreak/gc10det-yolo11n`) |
| YOLOv8n | no disponible | imagen 640 px | 73.25 | 38.74 | no disponible | en el zoo de DetectionBench (repo del autor) |
| YOLO26n | no disponible | imagen 640 px | 74.25 | 38.31 | no disponible | en el zoo de DetectionBench (repo del autor) |
| RF-DETR Nano | no disponible | imagen 384 px | 70.17 | 38.06 | no disponible | en el zoo de DetectionBench (repo del autor) |

En terminos de mAP@50-95 este YOLO11n (40.09) supera a YOLOv8n (38.74), YOLO26n (38.31) y RF-DETR Nano (38.06), pero queda por debajo en mAP@50 frente a los tres. Su latencia de red (0.48 ms) es mejor que la de RF-DETR Nano (1.20 ms) y YOLO26n (0.53 ms), y ligeramente peor que la de YOLOv8n (0.44 ms). No hay datos de parametros, licencia ni repositorio publicados para los modelos comparados en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y dominio: GC10-DET son imagenes industriales de linea en escala de grises de acero laminado; los resultados no dicen nada sobre deteccion en escenas naturales o fotografias exteriores, y viceversa.
- Split no oficial: el paper de GC10-DET no define division train/valid/test; el autor crea un split determinista 80/10/10 con semilla. Las puntuaciones no son directamente comparables con articulos que usen otro split.
- Dataset pequeño: solo 1.840 imagenes de entrenamiento y 2.300 totales para 10 clases, lo que hace que las metricas absolutas dependan mucho del split concreto.
- Desequilibrio severo de clases: `silk_spot` supone el 24.8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2.1 %) en todo el dataset. Clases como `crease` (mAP@50 21.51), `inclusion` (23.34) e `oil_spot` (50.87) tienen rendimiento muy bajo y sus metricas son ruidosas por falta de ejemplos.
- Recall moderado: 62.64 % de recall al mejor F1, lo que implica que se escapan defectos; para un uso de control de calidad no conviene operar sin revision humana ni como unico filtro.
- Tarea de localizacion relativamente facil: las cajas son grandes (mediana del 3.48 % del area de la imagen) y las imagenes son escasas en objetos (1.55 instancias de media, maximo 11). El modelo no esta entrenado especificamente para objetos pequeños o escenas densas.
- Riesgo de alucinacion: no aplica como en modelos de lenguaje, pero si existe riesgo de falsos positivos; su precision es 78.93 %, por lo que aproximadamente una de cada cinco detecciones es incorrecta segun el test reportado.
- Licencia AGPL-3.0: es una licencia copyleft; el uso en productos o servicios comerciales puede obligar a liberar codigo del servicio o del producto derivado segun la interpretacion de AGPL, por lo que conviene revisarlo legalmente antes de produccion. Ademas, el modelo se deriva de Ultralytics/YOLO11, sujeto a las condiciones de licencia de Ultralytics.
- Metricas no verificadas: el model-index marca `verified: false`; los numeros proceden del autor y no de un proceso de verificacion independiente.
- Despliegue: las latencias reportadas son de red sin NMS; el coste real de postprocesado (NMS) anade tiempo no contabilizado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/dronefreak/gc10det-yolo11n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Paper dataset GC10-DET (Lv et al., Sensors 2020, doi 10.3390/s20061562): https://doi.org/10.3390/s20061562
- Analisis arquitectonico de YOLO11 (Khanam y Hussain, arXiv:2410.17725): https://arxiv.org/abs/2410.17725
