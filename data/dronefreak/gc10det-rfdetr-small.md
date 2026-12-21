# dronefreak/gc10det-rfdetr-small

## Resumen

RF-DETR Small Finetuned on GC10-DET es un modelo de deteccion de objetos ajustado por el usuario dronefreak a partir del modelo base Roboflow/rf-detr-small, con arquitectura RF-DETR (Real-Time Detection Transformer). El modelo se ha especializado en la deteccion de defectos superficiales en acero laminado en caliente (GC10-DET), un dominio de inspeccion industrial en imagenes de linea en escala de grises. Cuenta con 32,1 millones de parametros y una licencia Apache 2.0 que permite uso comercial sin restricciones.

El modelo resuelve el problema de la inspeccion automatica de calidad en superficies metalicas, detectando diez clases de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) con un mAP@50 de 76,07% en el split de test. Es relevante como primera incursion de la familia RF-DETR en un dataset de inspeccion industrial dentro del proyecto DetectionBench, y como ejemplo de fine-tuning reproducible con receta compartida y evaluacion homogenea frente a modelos YOLO de referencia.

La arquitectura combina un backbone DINOv2 con un decodificador de deteccion tipo transformer y se evalua a 512 px de resolucion. El modelo se distribuye como checkpoint PyTorch (.pth) para la libreria rfdetr, con un tamano de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 32,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint PyTorch (.pth); el repo incluye pesos en safetensors segun los tags |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos en tiempo real basado en transformer, con backbone DINOv2 (ViT preentrenado de forma auto-supervisada) y un decodificador de deteccion que produce predicciones de cajas y clases. El modelo base Roboflow/rf-detr-small se ha ajustado sobre el dataset GC10-DET mediante la receta de DetectionBench. El entrenamiento se realizo durante 180 epocas con parada temprana en la epoca 47 (paciencia 25), batch de 6, resolucion de 512 px, optimizador AdamW con learning rate 0,0001 y semilla 42.

El dataset GC10-DET contiene 2.300 imagenes en total, de las cuales 1.840 se usaron para entrenamiento, con 10 clases de defectos y un promedio de 1,55 instancias por imagen (mediana 1, maximo 11). Al no existir un split oficial en el paper original de GC10-DET, el adaptador crea un split determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla fija. Las imagenes son capturas industriales de linea en escala de grises de superficies de acero laminado, con cajas grandes (mediana del 3,48% del area de la imagen), lo que configura una tarea de localizacion sobre objetos visibles y no de deteccion de objetos pequenos o escenas densas.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficies metalicas, con 10 clases de defectos superficiales.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion.
- Inferencia a 512 px de resolucion con umbral de confianza configurable (por ejemplo, threshold=0.25 en el ejemplo de la model card).
- Integracion con la libreria Python rfdetr mediante la clase RFDETRSmall.
- Capacidad de procesamiento por lotes y de ejecucion sobre imagenes individuales.
- No dispone de capacidades de lenguaje, vision-lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No soporta otros dominios visuales (escenas naturales, deteccion aerea, etc.) segun las notas del autor.

## Casos de uso

- Inspeccion automatica de calidad en lineas de laminado en caliente: el modelo detecta defectos como manchas de aceite, inclusiones o porosidad en imagenes de linea en escala de grises, permitiendo clasificar y localizar defectos en tiempo real sin intervencion humana.
- Control de calidad en produccion de acero: integrado en un pipeline de vision industrial, el modelo puede marcar piezas defectuosas antes de su envio, reduciendo el coste de retrabajo y las reclamaciones de clientes.
- Monitorizacion en tiempo real de superficies metalicas: con 32,1 M de parametros y arquitectura en tiempo real, el modelo es adecuado para inferencia en GPU de gama media en la propia linea de produccion.
- Clasificacion y trazabilidad de defectos: las 10 clases del dataset permiten etiquetar automaticamente cada defecto detectado para alimentar sistemas de analisis de causa raiz y trazabilidad por lote.
- Generacion de datasets etiquetados asistida: el modelo puede pre-anotar imagenes nuevas de superficies metalicas para acelerar la creacion de conjuntos de entrenamiento adicionales.
- Investigacion en deteccion de defectos industriales: sirve como punto de partida (fine-tuning) para otros datasets de inspeccion industrial dentro del proyecto DetectionBench o para dominios similares de superficies.
- Evaluacion comparativa de detectores: al compartir receta y evaluacion con el resto del zoo GC10-DET (YOLO26, YOLOv8, YOLO11, RF-DETR Medium/Nano), permite comparar familias de detectores en un mismo split.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET a 512 px (metricas de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados por un tercero.

| Metrica | Valor |
|---|---:|
| mAP@50 | 76,07 |
| mAP@50-95 | 42,51 |
| Precision | 87,86 |
| Recall | 65,03 |

Comparativa con el resto del zoo GC10-DET (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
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
| crease | 25,05 | 12,4 |
| crescent_gap | 97,66 | 60,76 |
| inclusion | 37,42 | 9,83 |
| oil_spot | 69,72 | 26,69 |
| punching_hole | 85,23 | 47,21 |
| rolled_pit | 100,0 | 70,0 |
| silk_spot | 67,2 | 29,15 |
| waist_folding | 88,36 | 55,35 |
| water_spot | 90,57 | 59,33 |
| welding_line | 99,45 | 54,41 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 32,1 M de parametros y entrada de 512 px, el modelo es ligero y cabe con holgura en GPUs de consumo, pero el autor no publica cifras de VRAM.
- GPU recomendadas: no disponibles. Por tamano del modelo, es esperable que funcione en GPUs consumer (RTX 3060, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100), aunque no hay datos confirmados en la informacion disponible.
- Cabe en GPU consumer: si, segun el tamano de parametros (32,1 M), aunque no se especifica el modelo concreto de GPU ni la VRAM exacta.
- Opciones de despliegue: libreria rfdetr (Python) con carga del checkpoint mediante hf_hub_download; el autor no documenta exportacion a ONNX, TensorRT, TFLite ni otros runtimes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 76,07 | 42,51 | Apache 2.0 | Hugging Face (dronefreak) |
| RF-DETR Medium | no disponible | 75,93 | 41,93 | no disponible | Hugging Face (dronefreak) |
| YOLO26s | no disponible | 75,77 | 38,15 | no disponible | Hugging Face (dronefreak) |
| YOLOv8n | no disponible | 73,25 | 38,74 | no disponible | Hugging Face (dronefreak) |
| RF-DETR Nano | no disponible | 70,17 | 38,06 | no disponible | Hugging Face (dronefreak) |

Todos los modelos de la tabla comparten la receta de DetectionBench y la evaluacion en el mismo split de test de GC10-DET, lo que permite compararlos directamente en mAP. RF-DETR Small obtiene el mejor mAP@50 y mAP@50-95 del zoo, con la precision mas alta (87,86%) pero un recall (65,03%) inferior al de YOLO26s (74,07%).

## Limitaciones y advertencias

- No existe split oficial en GC10-DET: el adaptador usa un split 80/10/10 determinista con semilla fija, por lo que los resultados no son directamente comparables con papers que usen otro split.
- Dataset pequeno (2.300 imagenes, 1.840 de entrenamiento): las puntuaciones absolutas son sensibles al split concreto y las metricas por clase en las clases raras son ruidosas.
- Desequilibrio severo de clases: silk_spot representa el 24,8% de todas las cajas, mientras que crease solo tiene 74 instancias (2,1%) en todo el dataset; su mAP@50 de 25,05 se mide sobre muy pocos ejemplos.
- Imagenes dispersas con un solo defecto por imagen (media 1,55 instancias/imagen, mediana 1, maximo 11): la tarea es de localizacion sobre cajas grandes (mediana 3,48% del area de la imagen), no de deteccion de objetos pequenos o escenas densas.
- Dominio visual diferente: GC10-DET son imagenes industriales de linea en escala de grises de acero laminado, no fotos de escenas naturales; los resultados no dicen nada sobre el rendimiento en deteccion exterior o natural, ni viceversa.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos en defectos con baja confianza; el umbral de confianza debe calibrarse para cada linea de produccion.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo base Roboflow/rf-detr-small y el dataset GC10-DET tienen sus propias condiciones que deben revisarse antes de uso en produccion.
- Caveat de despliegue: el checkpoint se distribuye en formato .pth para la libreria rfdetr; no se documentan exportaciones a otros runtimes ni cuantizaciones, lo que puede limitar el despliegue en hardware embebido.
- Metricas no verificadas: todos los valores de benchmarks estan declarados por el autor y no han sido verificados por un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-small
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Paper GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
