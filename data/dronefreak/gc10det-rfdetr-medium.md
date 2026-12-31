# dronefreak/gc10det-rfdetr-medium

## Resumen

gc10det-rfdetr-medium es un detector de objetos de tipo transformer (RF-DETR Medium) afinado por el usuario dronefreak sobre el conjunto de datos GC10-DET, un benchmark de defectos superficiales en acero laminado. El modelo parte de Roboflow/rf-detr-medium y se ha entrenado mediante el framework DetectionBench para la tarea de deteccion de defectos industriales en imagenes de linea de inspeccion en escala de grises.

El modelo resuelve el problema de la inspeccion automatica de calidad en superficies metalicas, clasificando y localizando diez tipos de defecto (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line). Es relevante ahora porque RF-DETR introduce una arquitectura de detection transformer en tiempo real que compite con las familias YOLO clasicas sin necesidad de NMS, y este checkpoint ofrece una referencia reproducible para el dominio de inspeccion industrial.

La arquitectura es un detection transformer con backbone DINOv2, con 33,7 millones de parametros y un tamaño de repositorio de 0,3 GB. El modelo se evalua a 576 px y alcanza 75,93 de mAP@50 en el split de test del dataset GC10-DET.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (RF-DETR Medium) con backbone DINOv2 |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | no disponible (el autor menciona motor TensorRT en bf16 para medir latencia) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (checkpoint_best_total.pth) |

## Arquitectura y entrenamiento

El modelo es un RF-DETR Medium, un detection transformer en tiempo real que utiliza un backbone DINOv2 para la extraccion de caracteristicas y un decodificador de transformers para la prediccion de cajas y clases, eliminando la necesidad de post-procesado NMS. El checkpoint base es Roboflow/rf-detr-medium y se ha afinado sobre el dataset dronefreak/GC10-DET con el framework DetectionBench.

El entrenamiento se realizo durante 180 epocas con parada temprana en la epoca 44, paciencia de 25, batch de 4, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset GC10-DET contiene 2.300 imagenes (1.840 de entrenamiento segun el split determinista 80/10/10 generado por el autor, ya que el paper original no define division oficial). La model card no menciona el uso de RLHF ni DPO, al tratarse de un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficies metalicas (acero laminado) en escala de grises.
- Localizacion y clasificacion de diez clases de defecto superficial: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia en tiempo real: 2,22 ms (451 FPS) con TensorRT bf16 en RTX 4070 SUPER, solo red, sin NMS.
- No soporta tool calling ni function calling (es un modelo de vision puro).
- No dispone de modo de razonamiento ni capacidades multilingues.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Inspeccion automatica de calidad en lineas de laminado de acero: el modelo detecta y localiza defectos superficiales en imagenes de linea de inspeccion, permitiendo descartar o marcar bobinas defectuosas en tiempo real gracias a su latencia de 2,22 ms.
- Control de calidad en fabricacion de componentes metalicos: integrado en una camara industrial, el modelo clasifica defectos como oil_spot o water_spot para activar alarmas o parar la linea.
- Monitorizacion de procesos de soldadura: la clase welding_line permite detectar cordones de soldadura defectuosos en imagenes de produccion.
- Clasificacion de defectos de inclusion y punching_hole en auditorias de materiales: el modelo ayuda a priorizar revisiones manuales en lotes con alta incidencia de estos defectos.
- Integracion en pipelines de vision por computador con PyTorch: el checkpoint se carga via rfdetr.RFDETRMedium y se puede desplegar en entornos de produccion existentes con `model.predict`.
- Generacion de datos etiquetados para entrenamiento de modelos mas grandes: las detecciones del modelo pueden utilizarse como pre-etiquetado en un flujo de active learning sobre nuevas imagenes de acero.
- Investigacion en deteccion de defectos industriales: el checkpoint sirve como linea base reproducible para comparar con otras familias (YOLO, etc.) dentro del proyecto DetectionBench.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET (576 px, Supervision mAP, confianza que maximiza F1 con IoU 0,5; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Metrica | Valor |
|---|---|
| mAP@50 | 75,93 |
| mAP@50-95 | 41,93 |
| Precision | 78,25 |
| Recall | 67,76 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 26,32 | 15,56 |
| crescent_gap | 96,50 | 60,33 |
| inclusion | 45,13 | 9,98 |
| oil_spot | 65,61 | 25,00 |
| punching_hole | 87,56 | 47,93 |
| rolled_pit | 100,00 | 70,00 |
| silk_spot | 63,55 | 29,36 |
| waist_folding | 91,21 | 50,75 |
| water_spot | 86,43 | 59,12 |
| welding_line | 96,96 | 51,31 |

Comparativa del zoo GC10-DET (todas las filas con la misma receta DetectionBench, split de test; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| **RF-DETR Medium** | **75,93** | **41,93** | **78,25** | **67,76** | **2,22** |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

## Requisitos de hardware

- Parametros del modelo: 33,7 M. Tamano del repositorio: 0,3 GB (incluye pesos y artefactos).
- Latencia medida: 2,22 ms (451 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red. La precision se midio en PyTorch, no en el motor bf16.
- El autor no publica cifras de VRAM; segun el tamano del checkpoint (0,3 GB) y los 33,7 M de parametros, la inferencia en precision completa ocupa del orden de unos pocos GB de VRAM, compatible con GPUs de consumo.
- GPU recomendadas: el autor referencia una RTX 4070 SUPER para las mediciones. No se dispone de datos probados en A100, H100 o RTX 4090.
- Opciones de despliegue: inferencia directa con la libreria `rfdetr` (PyTorch) y exportacion a TensorRT bf16 (usada para medir latencia). No se mencionan soporte de llama.cpp, Ollama ni TGI.
- El modelo no requiere NMS, lo que simplifica el pipeline de post-procesado.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| RF-DETR Medium (este) | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 | Apache 2.0 | Hugging Face (dronefreak/gc10det-rfdetr-medium) |
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 | no disponible en esta ficha | mismo zoo DetectionBench |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 | no disponible en esta ficha | mismo zoo DetectionBench |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 | no disponible en esta ficha | mismo zoo DetectionBench |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 | no disponible en esta ficha | mismo zoo DetectionBench |

## Limitaciones y advertencias

- Sin split oficial: GC10-DET no define division train/valid/test, por lo que el autor genera un split determinista 80/10/10 sobre la lista de imagenes ordenada y mezclada; los resultados no son directamente comparables con papers que usen otro split.
- Dataset pequeno: solo 1.840 imagenes de entrenamiento (2.300 en total) para 10 clases, lo que hace las puntuaciones absolutas sensibles al split concreto y ruidosas en las clases mas raras.
- Desequilibrio de clases severo: silk_spot representa el 24,8 % de todas las cajas, mientras que crease solo tiene 74 instancias (2,1 %) en todo el dataset; la puntuacion de crease (mAP@50 de 26,32) se mide sobre muy pocos ejemplos y debe interpretarse con cautela.
- Escenas dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11); es una tarea de localizacion de cajas grandes (mediana del 3,48 % del area de la imagen), no de deteccion densa u objetos pequenos.
- Dominio visual distinto: GC10-DET son imagenes industriales en escala de grises de linea de escaneo de acero laminado, no escenas naturales; los resultados no informan del rendimiento en deteccion de escenas naturales y viceversa.
- Riesgo de alucinacion y sesgos: no se han publicado analisis de sesgos ni tasas de falsos positivos especificas en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base (Roboflow/rf-detr-medium) y el dataset GC10-DET deben verificarse por separado para asegurar el cumplimiento de sus terminos.
- La metrica de precision/recall se calcula en la confianza que maximiza F1 con IoU 0,5, lo que puede no reflejar el punto de operacion deseado en produccion.
- La latencia se midio con TensorRT bf16 pero la precision se midio en PyTorch, por lo que las cifras no corresponden exactamente al mismo entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-medium
- Dataset GC10-DET (dronefreak): https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: Roboflow/rf-detr-medium (referenciado en la model card como `base_model: Roboflow/rf-detr-medium`)
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193)
- Paper GC10-DET: https://doi.org/10.3390/s20061562
