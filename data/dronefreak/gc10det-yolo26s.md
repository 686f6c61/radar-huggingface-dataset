# dronefreak/gc10det-yolo26s

## Resumen

gc10det-yolo26s es un detector de objetos YOLO26s afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de defectos superficiales en superficies metalicas. El modelo forma parte de DetectionBench, un marco de trabajo que entrena y evalua detectores modernos con recetas de entrenamiento y metricas de evaluacion identicas, lo que permite comparaciones reproducibles entre arquitecturas. El modelo base es Ultralytics/YOLO26 y la libreria de inferencia es ultralytics.

Con 9.993.588 parametros (aproximadamente 10,0 M) y 22,8 GFLOPs a 640 px, el modelo se situa en la gama pequena de la familia YOLO26, pensada para inferencia en tiempo real en hardware moderado. Resuelve la deteccion de diez tipos de defectos industriales (arrugas, inclusiones, manchas de aceite, poros de punzonado, etc.) y es relevante para inspeccion industrial automatizada y control de calidad en produccion metalurgica.

El modelo declara en su model card un mAP@50 de 75,77 % y un mAP@50-95 de 38,15 % sobre el split de test de GC10-DET, con una precision de 77,16 % y un recall de 74,07 %. Estos resultados, no verificados por un tercero, lo colocan en la parte alta de la tabla comparativa del propio autor frente a YOLO11, YOLOv8 y RF-DETR en el mismo conjunto de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 9.993.588 (aprox. 10,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; el autor no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (Ultralytics) |

## Arquitectura y entrenamiento

YOLO26s es un detector de objetos de una etapa perteneciente a la familia YOLO de Ultralytics, sucesora de YOLO11 y YOLOv8. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se afina sobre GC10-DET con el framework Ultralytics YOLO. El autor no detalla en la model card la composicion exacta del backbone, la cabeza de deteccion ni el numero de tokens o imagenes de entrenamiento, por lo que esos datos deben considerarse no disponibles.

El entrenamiento se enmarca en DetectionBench, un marco que aplica recetas de entrenamiento identicas a todos los detectores comparados para que las diferencias de rendimiento reflejen la arquitectura y no el proceso de ajuste. El modelo declara 22,8 GFLOPs a 640 px, lo que confirma que la resolucion de entrada estandar es 640 px. No se documentan tecnicas de aumento de datos, funciones de perdida especificas ni procesos de destilacion o RLHF (no aplicables en vision). La evaluacion se realiza con el pipeline estandar `detectionbench-evaluate`.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defectos superficiales en superficies metalicas (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line).
- Inferencia en tiempo real: con 10,0 M de parametros y 22,8 GFLOPs a 640 px, esta disenado para despliegue de baja latencia en lineas de produccion.
- Integracion con el ecosistema Ultralytics: carga mediante `YOLO()`, prediccion con `model.predict()` y visualizacion con `results[0].show()`.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza; umbral de confianza configurable (por defecto 0,25 en el ejemplo del autor).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision por computador.
- No dispone de modo thinking, vision multimodal, audio ni generacion de texto.

## Casos de uso

- Control de calidad en linea de produccion metalurgica: el modelo inspecciona imagenes de bobinas o chapas y detecta defectos como rolled_pit (mAP@50 de 99,5 %) o crescent_gap (97,88 %), lo que permite descartar piezas defectuosas en tiempo real.
- Inspeccion de superficies en fabricacion de automocion: deteccion de arrugas (waist_folding, 98,59 % mAP@50) y lineas de soldadura (welding_line, 96,75 %) en paneles de carroceria antes del pintado.
- Clasificacion y triaje de defectos en lotes historicos: procesamiento por lotes de imagenes de archivo para etiquetar automaticamente defectos y construir bases de datos de calidad con las diez clases del modelo.
- Deteccion de manchas de aceite y agua en laminacion: las clases oil_spot (47,35 %) y water_spot (89,58 %) permiten identificar contaminacion superficial que afecta al acabado.
- Integracion en pipelines de vision industrial con camaras fijas: el modelo se puede ejecutar sobre fotogramas capturados por camaras en celdas de inspeccion, con umbral de confianza ajustable segun la tolerancia a falsos positivos.
- Prototipado rapido de sistemas de inspeccion: al cargarse con `hf_hub_download` y `YOLO()`, permite montar una demo funcional en pocas lineas de codigo para validar la viabilidad de un caso de uso antes de entrenar un modelo propio.
- Benchmarking de detectores: sirve como referencia reproducible dentro de DetectionBench para comparar YOLO26s con YOLO11, YOLOv8 y RF-DETR bajo la misma receta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (no verificados por un tercero):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 75,77 |
| mAP@50-95 | 38,15 |
| Precision | 77,16 |
| Recall | 74,07 |
| F1 | 75,59 |

Comparativa del model zoo de GC10-DET publicado por el autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s (este modelo) | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 41,14 | 14,24 |
| crescent_gap | 97,88 | 58,77 |
| inclusion | 41,84 | 11,40 |
| oil_spot | 47,35 | 18,75 |
| punching_hole | 90,24 | 48,10 |
| rolled_pit | 99,50 | 49,75 |
| silk_spot | 54,86 | 23,05 |
| waist_folding | 98,59 | 56,29 |
| water_spot | 89,58 | 50,16 |
| welding_line | 96,75 | 51,01 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 10,0 M de parametros, los pesos ocupan decenas de MB en precision completa; la VRAM necesaria depende principalmente de la resolucion de entrada (640 px) y del tamano de lote. Cabe holgadamente en GPU consumer.
- GPU recomendadas: cualquier GPU moderna con al menos 4-6 GB de VRAM para inferencia a 640 px; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. Para entrenamiento o fine-tuning se recomienda al menos una RTX 3090/4090 o superior.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con 4 GB o mas de VRAM.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; tambien es posible servir el modelo con FastAPI o TorchServe. El autor solo documenta el uso con la libreria `ultralytics` y `huggingface_hub`.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los 22,8 GFLOPs a 640 px indican un coste computacional bajo, compatible con inferencia en tiempo real en GPU consumer, pero no se aportan cifras concretas de FPS.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s (este modelo) | 10,0 M | 75,77 | 38,15 | AGPL-3.0 | Hugging Face (dronefreak) |
| RF-DETR Small | no disponible | 76,07 | 42,51 | no disponible | no disponible |
| YOLO11s | no disponible | 72,54 | 35,07 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |
| YOLOv8s | no disponible | 72,54 | 37,79 | AGPL-3.0 (Ultralytics) | Ultralytics / Hugging Face |

Frente a RF-DETR Small, el modelo pierde 0,30 puntos de mAP@50 y 4,36 puntos de mAP@50-95, pero obtiene un recall notablemente superior (74,07 % frente a 65,03 %). Frente a YOLO11s y YOLOv8s, gana 3,23 y 3,23 puntos de mAP@50 respectivamente, y supera a YOLO11s en mAP@50-95 en 3,08 puntos. Los datos de parametros de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados no verificados: las metricas del model-index tienen el campo `verified: false`; proceden del propio autor y no han sido replicadas de forma independiente.
- Dominio muy especifico: el modelo esta entrenado exclusivamente sobre GC10-DET (superficies metalicas); su rendimiento fuera de ese dominio (otros materiales, iluminaciones o tipos de defecto) no esta documentado y probablemente sea pobre.
- Desequilibrio por clase: clases como inclusion (mAP@50-95 de 11,40), crease (14,24) y oil_spot (18,75) tienen un rendimiento muy bajo en localizacion precisa, lo que limita su uso en aplicaciones que requieran cajas ajustadas para esos defectos.
- Riesgo de falsos positivos y negativos: con precision de 77,16 % y recall de 74,07 %, en produccion habria que calibrar el umbral de confianza y anadir verificacion humana para defectos criticos.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones con el equipo legal antes de integrarlo en un producto propietario.
- Sin datos de sesgo documentados: el autor no publica analisis de sesgos por tipo de superficie, condiciones de iluminacion o procedencia de las imagenes.
- Limitaciones de idioma: no aplica, pero el modelo no procesa texto ni instrucciones en lenguaje natural.
- Sin informacion sobre cuantizacion ni latencia: no hay datos publicados de rendimiento en ONNX, TensorRT u otros formatos, ni cifras de FPS, lo que dificulta estimar el coste real de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26s
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
- Paper citado en los tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
