# dronefreak/gc10det-rfdetr-medium

## Resumen

`dronefreak/gc10det-rfdetr-medium` es un modelo de deteccion de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) en su variante Medium, afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET de defectos superficiales en acero laminado. El modelo parte de los pesos preentrenados de `Roboflow/rf-detr-medium` y se ha entrenado con el framework DetectionBench, con 33,7 millones de parametros y un regimen de entrenamiento de 180 epocas (detenido en la 43) a 576 px de resolucion.

Resuelve un problema concreto de inspeccion industrial: la deteccion automatica de diez tipos de defectos superficiales (arrugas, inclusiones, manchas de aceite o agua, poros, lineas de soldadura, etc.) en imagenes de linea de produccion de acero. Es relevante porque RF-DETR combina un backbone DINOv2 con un decoder tipo DETR para deteccion en tiempo real, y esta variante afinada ofrece resultados competitivos frente a familias YOLO en el mismo dataset, con licencia Apache 2.0 y un flujo de inferencia sencillo mediante la libreria `rfdetr`.

El modelo se publica con pesos en formato PyTorch (`checkpoint_best_total.pth`) y un tamano de repositorio de 0,3 GB. No dispone de datos declarados de idiomas ni de cuantizaciones oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), backbone DINOv2 con decoder DETR |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`, safetensors en el repo) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos en tiempo real que combina un backbone de vision DINOv2 con un decoder basado en transformers al estilo DETR, disenado para obtener precision de detectores tipo transformer manteniendo latencias compatibles con aplicaciones en tiempo real. El modelo base es `Roboflow/rf-detr-medium`, con 33,7 M de parametros.

El afinado se realizo con DetectionBench sobre GC10-DET: 180 epocas configuradas (con parada temprana en la epoca 43, paciencia 25), batch de 4, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El conjunto GC10-DET contiene 2.300 imagenes (1.840 de entrenamiento) repartidas en 10 clases de defectos. Como el paper original de GC10-DET no define particion oficial train/valid/test, este adaptador crea una particion determinista 80/10/10 sobre la lista de imagenes ordenada y luego barajada. No se reporta uso de RLHF, DPO ni tecnicas especulativas; el entrenamiento es supervisado de deteccion estandar.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficies metalicas (acero laminado), con 10 clases de defectos: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion, con umbral configurable en inferencia (`threshold`).
- Inferencia sobre imagenes individuales a traves de la API `rfdetr.RFDETRMedium(...).predict(...)`.
- Procesamiento de imagenes en escala de grises de linea de escaneo industrial (dominio especifico del dataset).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo de razonamiento, vision multimodal generativa ni audio.

## Casos de uso

- Control de calidad en linea de produccion de acero: el modelo inspecciona imagenes de linea de escaneo y marca defectos superficiales (poros, inclusiones, manchas) para que el operario o el sistema de rechazo actue automaticamente. Es adecuado porque se ha afinado especificamente sobre ese dominio y ofrece mAP@50 de 75,93 en el split de test.
- Clasificacion y triaje de defectos por tipo: al devolver la clase de cada deteccion, permite enrutar cada pieza defectuosa a la estacion de reparacion o rechazo correspondiente segun el tipo de defecto (por ejemplo, distinguir `welding_line` de `oil_spot`).
- Monitorizacion de deriva de proceso: integrando el modelo en un pipeline que registra la frecuencia de cada clase de defecto a lo largo del turno, se pueden detectar cambios en la linea (aumento de `silk_spot` o `crease`) que indiquen un problema mecanico.
- Auditoria offline de lotes: procesar lotes de imagenes almacenadas para generar informes de calidad retrospectivos y comparar la tasa de defectos entre proveedores o turnos.
- Etiquetado asistido y preanotacion: usar las detecciones del modelo como propuesta inicial para acelerar el etiquetado humano de nuevas imagenes de defectos, reduciendo el coste de anotacion.
- Prototipado rapido de sistemas de inspeccion: al ser un modelo ligero (33,7 M de parametros, 0,3 GB de repo) y con licencia Apache 2.0, sirve para validar una prueba de concepto de inspeccion automatica antes de invertir en un sistema a mayor escala.
- Integracion en pipelines de vision con Supervision: la evaluacion del autor usa la libreria Supervision, de modo que el modelo encaja en flujos de postprocesado, visualizacion y calculo de metricas ya existentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (576 px, metrica mAP de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5):

| Metrica | Valor |
|---|---|
| mAP@50 | 75,93 |
| mAP@50-95 | 41,93 |
| Precision | 78,25 |
| Recall | 67,76 |
| Parametros | 33,7 M |
| FLOPs | no disponible |

Comparativa del zoo GC10-DET publicado por el autor (mismo recipe de DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| **RF-DETR Medium (este modelo)** | **75,93** | **41,93** | **78,25** | **67,76** |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 26,32 | 15,56 |
| crescent_gap | 96,5 | 60,33 |
| inclusion | 45,13 | 9,98 |
| oil_spot | 65,61 | 25,0 |
| punching_hole | 87,56 | 47,93 |
| rolled_pit | 100,0 | 70,0 |
| silk_spot | 63,55 | 29,36 |
| waist_folding | 91,21 | 50,75 |
| water_spot | 86,43 | 59,12 |
| welding_line | 96,96 | 51,31 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 33,7 M de parametros y entrada de 576 px, el modelo es ligero y cabe con holgura en GPUs de consumo, pero no se publica una cifra oficial.
- GPU recomendadas: no disponible; por tamano (33,7 M de parametros, 0,3 GB de repo) es apto para GPUs de consumo tipo RTX 3060/4060 o superiores, aunque el autor no especifica requisitos.
- Cabe en GPU de consumo: si, por el tamano de parametros, aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: libreria `rfdetr` (PyTorch) y descarga de pesos via `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Medium (este) | 33,7 M | no aplica | 75,93 | Apache 2.0 | Hugging Face |
| RF-DETR Small | no disponible | no aplica | 76,07 | no disponible en la ficha | zoo GC10-DET del autor |
| RF-DETR Nano | no disponible | no aplica | 70,17 | no disponible en la ficha | zoo GC10-DET del autor |
| YOLO26s | no disponible | no aplica | 75,77 | no disponible en la ficha | zoo GC10-DET del autor |
| YOLOv8s | no disponible | no aplica | 72,54 | no disponible en la ficha | zoo GC10-DET del autor |
| YOLO11s | no disponible | no aplica | 72,54 | no disponible en la ficha | zoo GC10-DET del autor |

Dentro del mismo zoo, RF-DETR Medium queda muy cerca de RF-DETR Small en mAP@50 (75,93 frente a 76,07) y por delante de las variantes YOLO comparadas, con un recall superior al de RF-DETR Small (67,76 frente a 65,03) pero una precision inferior (78,25 frente a 87,86).

## Limitaciones y advertencias

- El dataset GC10-DET no tiene particion oficial train/valid/test; este adaptador genera una particion determinista 80/10/10, por lo que los resultados no son directamente comparables con papers que usen otra particion.
- Conjunto pequeno: solo 1.840 imagenes de entrenamiento (2.300 totales) en 10 clases, lo que hace que las puntuaciones absolutas sean sensibles al split concreto y que las clases raras sean ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de todas las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %) en todo el dataset; su mAP@50 de 26,32 debe interpretarse con cautela.
- Imagenes dispersas y con un solo defecto por imagen de media (1,55 instancias/imagen, mediana 1, maximo 11): es una tarea de localizacion sobre cajas grandes (mediana del 3,48 % del area de la imagen), no de deteccion de objetos pequenos o escenas densas.
- Dominio visual distinto: GC10-DET son imagenes industriales en escala de grises de linea de escaneo de acero, no fotos de escenas naturales; los resultados no dicen nada sobre el rendimiento en deteccion outdoor o de escenas naturales, ni viceversa.
- Riesgo de alucinacion: como todo detector, puede producir falsos positivos y falsos negativos, especialmente en clases raras y con umbrales de confianza bajos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre la idoneidad para aplicaciones criticas de seguridad.
- No se han publicado datos de sesgos, idiomas (no aplica) ni cuantizaciones oficiales.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-medium
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
