# dronefreak/gc10det-yolo26n

## Resumen

gc10det-yolo26n es un modelo de deteccion de objetos basado en YOLO26n (Ultralytics), ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET para la deteccion de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, una iniciativa que estandariza recetas de entrenamiento y evaluacion para comparar familias de detectores sobre un mismo protocolo.

El modelo resuelve la tarea de inspeccion industrial automatizada: localizar y clasificar diez tipos de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes de linea de escaneo en escala de grises. Su relevancia radica en que es el primer checkpoint de inspeccion industrial publicado con una receta reproducible y comparativa abierta frente a RF-DETR y otras variantes de YOLO.

Con 2,53 millones de parametros y un coste de 6,1 GFLOPs a 640 px, es un modelo pensado para inferencia en tiempo real en entornos de fabrica, con latencias inferiores al milisegundo en GPU de gama consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26n (detector de objetos de una etapa, familia Ultralytics YOLO26) |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y best.pt; el autor reporta ejecucion en TensorRT bf16) |
| Idiomas soportados | No disponible (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (.pt, best.pt) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26 en su variante nano (YOLO26n), un detector de objetos de una etapa con backbone y cabeza de deteccion propios de la familia YOLO26 descrita en el articulo arXiv:2606.03748. Sobre esa base se realizo un fine-tuning supervisado sobre GC10-DET, un conjunto de imagenes industriales en escala de grises de superficies de acero laminado con 10 clases de defecto.

El entrenamiento se ejecuto durante 180 epocas con parada temprana en la epoca 85 (paciencia 25), batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. El conjunto original no define particion oficial, por lo que el autor creo una division determinista 80/10/10 sobre la lista de imagenes ordenada y barajada, lo que implica 1.840 imagenes de entrenamiento sobre un total de 2.300.

## Capacidades

- Deteccion de objetos en imagenes industriales en escala de grises con 10 clases de defecto superficial.
- Localizacion de cajas delimitadoras con puntuacion de confianza por instancia.
- Clasificacion de defectos especificos: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Inferencia en tiempo real (0,53 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, sin NMS).
- Integracion con el ecosistema Ultralytics (API `YOLO`, `predict`, exportacion a TensorRT y otros formatos).
- No soporta tool calling, agentes, generacion de texto ni capacidades multimodales.

## Casos de uso

- Inspeccion en linea de produccion de acero laminado: el modelo procesa fotogramas de camaras de linea de escaneo a 640 px y marca defectos en tiempo real, con una latencia inferior a 1 ms que permite integrarlo en bucles de control industrial sin cuello de botella.
- Control de calidad automatizado en planta: con 2,6 M de parametros y 6,1 GFLOPs cabe en GPUs de gama consumer o en dispositivos edge, lo que permite desplegar inspeccion en estaciones de fabrica sin infraestructura de servidor dedicada.
- Clasificacion y triaje de defectos por tipo: las 10 clases permiten enrutar automaticamente piezas hacia rechazo, retrabajo o aprobacion segun la naturaleza del defecto detectado.
- Monitorizacion de deriva de proceso: al registrar la distribucion de clases detectadas por turno o lote se pueden identificar cambios en la linea (por ejemplo, aumento de inclusiones o manchas de aceite) que indiquen problemas en el proceso.
- Etiquetado asistido para nuevos conjuntos de datos: el modelo puede preanotar imagenes de dominio similar para acelerar la creacion de datasets de inspeccion superficial con revision humana posterior.
- Investigacion comparativa en deteccion industrial: forma parte del zoo GC10-DET de DetectionBench, por lo que sirve como linea base reproducible para evaluar nuevas arquitecturas o recetas de entrenamiento sobre el mismo protocolo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1; no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| mAP@50 | 74,25 % |
| mAP@50-95 | 38,31 % |
| Precision | 80,5 % |
| Recall | 67,99 % |
| Parametros | 2,6 M |
| FLOPs | 6,1 B @ 640 px |
| Latencia | 0,53 ms (1.893 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo GC10-DET publicado por el autor (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n (este modelo) | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase de YOLO26n en GC10-DET:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 28,1 | 9,79 |
| crescent_gap | 98,26 | 62,42 |
| inclusion | 34,08 | 9,78 |
| oil_spot | 49,98 | 21,25 |
| punching_hole | 90,71 | 47,01 |
| rolled_pit | 99,5 | 59,7 |
| silk_spot | 61,07 | 24,27 |
| waist_folding | 93,67 | 46,43 |
| water_spot | 93,72 | 55,46 |
| welding_line | 93,39 | 46,96 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para inferencia en FP32/FP16 a 640 px y batch 1, dado el tamano de 2,6 M de parametros y 6,1 GFLOPs por imagen.
- GPU recomendadas: cualquier GPU NVIDIA moderna es sobrada; el autor reporta 0,53 ms en una RTX 4070 SUPER con TensorRT bf16. En A100, H100 o L40S la latencia sera aun menor y el limite lo marcara el coste de preprocesado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer (RTX 3060, 4060, 4070, 4090), asi como en iGPU modernas o dispositivos edge con NPU.
- Opciones de despliegue: PyTorch nativo con Ultralytics, exportacion a TensorRT (formato usado en las mediciones del autor), ONNX, OpenVINO, CoreML y TFLite a traves de la API de exportacion de Ultralytics.
- Latencia y throughput: 0,53 ms por imagen (1.893 FPS) en RTX 4070 SUPER, TensorRT bf16, batch 1, sin contabilizar NMS. La medicion de precision se realizo en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (GC10-DET) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gc10det-yolo26n | 2,6 M | 74,25 | 38,31 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO26s (misma receta) | No disponible | 75,77 | 38,15 | AGPL-3.0 | Zoo DetectionBench |
| YOLO11n (misma receta) | No disponible | 70,44 | 40,09 | AGPL-3.0 | Zoo DetectionBench |
| YOLOv8n (misma receta) | No disponible | 73,25 | 38,74 | AGPL-3.0 | Zoo DetectionBench |
| RF-DETR Small (misma receta) | No disponible | 76,07 | 42,51 | No disponible | Zoo DetectionBench |

Frente a RF-DETR Small, gc10det-yolo26n sacrifica 1,8 puntos de mAP@50 y 4,2 de mAP@50-95 a cambio de una latencia tres veces menor (0,53 ms frente a 1,64 ms). Dentro de la familia YOLO, YOLO26n supera a YOLO11n y YOLOv8n en mAP@50 con una latencia comparable.

## Limitaciones y advertencias

- Split no oficial: GC10-DET no define particion train/valid/test en su articulo original, por lo que el autor creo una division 80/10/10 determinista. Los resultados no son directamente comparables con publicaciones que usen otra division.
- Conjunto pequeno: 1.840 imagenes de entrenamiento (2.300 en total) para 10 clases, lo que hace que las puntuaciones absolutas y por clase sean sensibles al split concreto.
- Desbalance severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %) en todo el conjunto. Las clases raras (crease, inclusion) presentan mAP@50 muy bajos (28,1 y 34,08 respectivamente) y deben interpretarse con cautela.
- Escenas dispersas: promedio de 1,55 instancias por imagen (mediana 1, maximo 11), con cajas grandes (mediana 3,48 % del area). No es un modelo entrenado para deteccion densa ni de objetos pequenos.
- Dominio visual especifico: imagenes industriales en escala de grises de linea de escaneo, no escenas naturales. El rendimiento fuera de ese dominio no esta caracterizado.
- Licencia AGPL-3.0: impone obligaciones de copyleft en red. Para uso comercial en productos propietarios es necesario evaluar la implicacion legal o solicitar licencia alternativa a Ultralytics.
- Metricas no verificadas: todos los resultados del model-index tienen `verified: false` y proceden del propio autor; la precision se midio en PyTorch y las latencias en TensorRT bf16 sin NMS.
- Riesgo de alucinacion en deteccion: como cualquier detector, puede generar falsos positivos en texturas de acero que no son defectos, especialmente en clases con datos escasos.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26n
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
- Articulo YOLO26 (Jocher et al., arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
