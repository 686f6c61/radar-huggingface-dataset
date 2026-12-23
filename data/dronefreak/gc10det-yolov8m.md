# dronefreak/gc10det-yolov8m

## Resumen

`gc10det-yolov8m` es un checkpoint de deteccion de objetos YOLOv8m (Ultralytics) afinado por el usuario dronefreak sobre el dataset GC10-DET, un conjunto de imagenes industriales en escala de grises de superficies de acero laminado con diez clases de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line). El modelo resuelve la tarea de localizacion y clasificacion de defectos superficiales en inspeccion industrial, un caso de control de calidad en fabricacion.

El checkpoint tiene 25,9 millones de parametros y 78,9 GFLOPs a 640 px, y se distribuye como pesos `best.pt` para la libreria `ultralytics`, con pesos tambien en formato safetensors en el repositorio. Sobre el split de test del autor obtiene 71,88 % de mAP@50 y 38,8 % de mAP@50-95, con precision del 69,77 % y recall del 70,84 %.

Su relevancia es practica: forma parte de un zoo de modelos (YOLOv8n/s/m, YOLO11n/s, YOLO26n/s/m y RF-DETR Nano/Small/Medium) entrenados con la misma receta (DetectionBench) y evaluados sobre el mismo split, lo que permite comparar familias de detectores en un dominio industrial concreto. La licencia AGPL-3.0 condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector convolutional de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 25.895.230 (25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch/safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision; sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`) y safetensors |
| Entrada | imagenes; evaluacion a 640 px |
| Carga computacional | 78,9 GFLOPs a 640 px |
| Libreria | ultralytics |
| Pipeline | object-detection |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset | dronefreak/GC10-DET (1.840 imagenes de entrenamiento, 2.300 totales, 10 clases) |

## Arquitectura y entrenamiento

El modelo es un YOLOv8m estandar de Ultralytics, un detector convolutional de una etapa con backbone CSP y cabeza de deteccion desacoplada (clasificacion y regresion de caja separadas), sin capas de atencion ni componentes de lenguaje. Se parte de los pesos preentrenados de Ultralytics y se afina sobre GC10-DET con la receta de DetectionBench: 180 epocas configuradas, parada temprana en la epoca 104 con paciencia 25, batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0.

El dataset no define un split oficial train/valid/test en su articulo original, por lo que el autor genera una division determinista 80/10/10 sobre la lista de imagenes ordenada y barajada con semilla fija. No se documenta el uso de tecnicas de aumento de datos especificas, destilacion ni ajuste por RLHF/DPO (no aplica a un detector). La innovacion tecnica destacable no es arquitectonica sino metodologica: la inclusion del modelo en un zoo homogeneo con la misma receta y evaluacion, lo que permite comparar YOLOv8m con YOLO11, YOLO26 y RF-DETR sobre el mismo dominio.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica diez tipos de defecto superficial en acero laminado.
- Clasificacion multietiqueta en una misma imagen (hasta 11 instancias por imagen en el dataset).
- Inferencia sobre imagenes en escala de grises de tipo line-scan industrial.
- Salida con cajas delimitadoras, etiquetas de clase y puntuaciones de confianza mediante la API `predict` de Ultralytics.
- Ajuste de umbral de confianza en inferencia (`conf=0.25` en el ejemplo de la model card).
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica.
- Capacidades especiales: no documentadas (sin modo thinking, vision multimodal, audio ni generacion de texto).

## Casos de uso

- Inspeccion automatica de linea de produccion de acero: el modelo se integra en una camara industrial que captura imagenes line-scan de la banda de acero y devuelve cajas de defecto con clase y confianza para descartar o marcar bobinas. Es adecuado porque el checkpoint esta afinado exactamente en ese dominio visual (GC10-DET).
- Control de calidad en fabricacion (QA): uso como filtro previo que clasifica defectos como `rolled_pit`, `waist_folding` o `welding_line` y enruta las piezas sospechosas a revision humana. La clase `rolled_pit` alcanza 99,5 % de mAP@50 en el test del autor.
- Monitorizacion de defectos criticos: para clases con buen rendimiento (`crescent_gap` 91,7 %, `punching_hole` 89,52 %, `water_spot` 96,01 % de mAP@50) el modelo puede operar como alerta automatica en tiempo casi real sobre la linea.
- Analisis de tendencias de defectos: procesar lotes historicos de imagenes para contar instancias por clase y detectar cambios en la tasa de defectos entre turnos o proveedores.
- Integracion en pipelines de vision con Ultralytics: el checkpoint se carga con `YOLO(hf_hub_download(...))` y se despliega en servicios Python existentes que ya usan Ultralytics, sin cambios de infraestructura.
- Benchmarking interno de detectores: al compartir receta y split con el resto del zoo (YOLOv8n/s, YOLO11, YOLO26, RF-DETR), sirve como referencia para elegir el detector mas adecuado en coste/rendimiento para una planta concreta.
- Prototipado de inspeccion en entornos con recursos limitados: con 25,9 M de parametros y 0,1 GB de repositorio, el modelo se ejecuta en GPU de gama media y permite validar un caso de uso antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px (evaluacion `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). No verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 71,88 % |
| mAP@50-95 | 38,8 % |
| Precision | 69,77 % |
| Recall | 70,84 % |
| Parametros | 25,9 M |
| FLOPs | 78,9 B a 640 px |

Comparativa del zoo del autor sobre el mismo split (resultados declarados por el autor):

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
| YOLOv8m (este modelo) | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Resultados por clase de este checkpoint (mAP@50 / mAP@50-95):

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

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 25,9 M de parametros en precision completa (FP32) los pesos ocupan aproximadamente 0,1 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer; el consumo real depende del tamano de lote y de la resolucion de entrada (640 px de referencia).
- GPU recomendadas: no se especifican en la model card. Por tamano, cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; para despliegue en servidor se usarian A100, H100 o L4, aunque no hay datos publicados de latencia.
- GPU consumer: si cabe; el repositorio de 0,1 GB y los 78,9 GFLOPs a 640 px indican que es ejecutable en RTX 3060, RTX 4070, RTX 4090 y GPUs integradas de portatiles con CUDA.
- Opciones de despliegue: inferencia directa con la libreria `ultralytics` (PyTorch), exportacion a ONNX, TensorRT u otros formatos soportados por Ultralytics (no documentados en la model card), y carga de pesos desde Hugging Face con `hf_hub_download`.
- Latencia y throughput estimados: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

Alternativas del mismo zoo, misma receta y mismo split de test (datos declarados por el autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 71,88 | 38,8 | AGPL-3.0 | Hugging Face, 108 descargas |
| YOLOv8n | no disponible | 73,25 | 38,74 | AGPL-3.0 (Ultralytics) | mismo zoo |
| YOLOv8s | no disponible | 72,54 | 37,79 | AGPL-3.0 (Ultralytics) | mismo zoo |
| YOLO11s | no disponible | 72,54 | 35,07 | AGPL-3.0 (Ultralytics) | mismo zoo |
| YOLO26s | no disponible | 75,77 | 38,15 | no disponible | mismo zoo |
| RF-DETR Small | no disponible | 76,07 | 42,51 | no disponible | mismo zoo |
| RF-DETR Medium | no disponible | 75,93 | 41,93 | no disponible | mismo zoo |

Observacion: en mAP@50 el YOLOv8m queda por debajo de YOLOv8n, YOLOv8s, YOLO11s, YOLO26n/s/m y de las tres variantes RF-DETR del zoo, pero mantiene un mAP@50-95 (38,8) superior al de YOLOv8n (38,74), YOLOv8s (37,79) y YOLO11s (35,07), y un recall (70,84) entre los mas altos del grupo. Los datos de parametros de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sin split oficial: GC10-DET no define division train/valid/test en su articulo, por lo que los resultados usan un split 80/10/10 determinista del autor y no son comparables directamente con publicaciones que usen otra division.
- Dataset pequeno: 1.840 imagenes de entrenamiento (2.300 totales) y 10 clases; las puntuaciones absolutas son sensibles al split concreto y las clases raras tienen resultados ruidosos.
- Desequilibrio severo de clases: `silk_spot` concentra el 24,8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2,1 %); su mAP@50 de 30,27 y mAP@50-95 de 14,18 deben leerse con cautela. `inclusion` (28,56 / 9,52) tambien muestra un rendimiento bajo.
- Imagenes dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11), con cajas grandes (mediana 3,48 % del area de la imagen); el modelo no esta entrenado para escenas densas ni para objetos pequenos.
- Dominio visual restringido: GC10-DET son imagenes industriales en escala de grises de tipo line-scan de acero laminado; los resultados no dicen nada sobre deteccion en escenas naturales o exteriores, ni viceversa.
- Riesgo de alucinacion / falsos positivos: como todo detector, puede producir detecciones espurias en imagenes fuera de dominio; no hay datos de calibracion de confianza publicados.
- Sesgos conocidos: no disponibles; no se documenta analisis de sesgo.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red puede obligar a liberar el codigo fuente bajo la misma licencia; revisar antes de desplegar en produccion. La licencia de los pesos de Ultralytics YOLOv8 tambien es AGPL-3.0.
- Resultados no verificados: las metricas del model-index tienen `verified: false`; no hay evaluacion independiente.
- Sin soporte multilingue ni de lenguaje: no es un modelo de texto.
- Mantenimiento: 0 likes y 108 descargas; el autor no documenta plan de mantenimiento ni versionado del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8m
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo del dataset GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
