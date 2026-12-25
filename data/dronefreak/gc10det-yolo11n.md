# dronefreak/gc10det-yolo11n

## Resumen

`dronefreak/gc10det-yolo11n` es un detector de objetos YOLO11n (variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET, una coleccion de imagenes de linea en escala de grises de superficies de acero laminado con diez clases de defectos industriales. Lo publica el usuario dronefreak como parte de DetectionBench, un banco de pruebas que aplica una misma receta de entrenamiento y evaluacion a distintos datasets de deteccion.

El modelo resuelve el problema de la inspeccion automatica de calidad en entornos de fabricacion: localizar y clasificar defectos superficiales como pliegues, inclusiones, manchas de aceite o lineas de soldadura sobre metal. Su interes practico radica en que ofrece un checkpoint de 2,6 millones de parametros y 6,6 GFLOPs a 640 px que alcanza 70,44 % de mAP@50 y 40,09 % de mAP@50-95 en el split de test, con una latencia declarada de 0,48 ms (unos 2100 FPS) sobre TensorRT bf16 en una RTX 4070 SUPER, lo que lo hace apto para inferencia en linea.

Al ser un modelo de vision, no dispone de ventana de contexto textual ni de parametros activos tipo MoE; la informacion relevante para evaluarlo es su resolucion de entrada, su coste computacional y su licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), red de deteccion de un solo paso; variante nano (n) |
| Parametros totales | 2.607.166 (aproximadamente 2,6 M) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de evaluacion 640 px |
| Tipos de cuantizacion | no disponible (la model card solo menciona TensorRT bf16 para la medicion de latencia) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repositorio), con checkpoint `best.pt` para Ultralytics/PyTorch |

Datos adicionales declarados por el autor: 6,6 B FLOPs a 640 px, latencia de 0,48 ms (2100 FPS) con TensorRT bf16 en RTX 4070 SUPER (batch 1, sin NMS), 180 epocas planificadas (parada efectiva en la 64), paciencia 25, batch automatico, 640 px, AdamW con lr 0,001 y semilla 0.

## Arquitectura y entrenamiento

El modelo parte del checkpoint `Ultralytics/YOLO11` en su version nano y se ajusta con la receta comun de DetectionBench. YOLO11 es una familia de detectores de un solo paso de Ultralytics que no cuenta con paper oficial publicado por la empresa; la model card cita como referencia el analisis independiente de Khanam y Hussain (arXiv:2410.17725). La variante nano prioriza un coste de calculo muy bajo (6,6 B FLOPs a 640 px) a cambio de una precision media inferior a las variantes s, m o superiores del zoo.

El entrenamiento se realizo sobre `dronefreak/GC10-DET`, que consta de 2300 imagenes totales (1840 de entrenamiento) repartidas en 10 clases de defectos de superficie metalica. Como el articulo original de GC10-DET no define una particion oficial, el autor genera un split determinista 80/10/10 con semilla sobre la lista de imagenes ordenada y luego permutada, lo que condiciona la comparabilidad de los resultados. El conjunto presenta un desequilibrio severo de clases: `silk_spot` concentra el 24,8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2,1 %). Ademas, las imagenes son dispersas: 1,55 instancias por imagen de media (mediana 1, maximo 11) y cajas grandes (mediana del 3,48 % del area de la imagen), por lo que la tarea se parece mas a localizacion sobre objetos visibles que a deteccion de objetos pequenos en escenas densas. No se menciona el uso de RLHF, DPO u otras tecnicas de alineacion, que no aplican a un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficie metalica con 10 clases: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Localizacion con cajas delimitadoras y puntuaciones de confianza, en el formato nativo de Ultralytics.
- Inferencia muy rapida: 0,48 ms por imagen a 640 px (red sin NMS) sobre RTX 4070 SUPER con TensorRT bf16.
- Entrada de hasta 640 px de resolucion en la evaluacion declarada; se puede ajustar el tamano de imagen en inferencia segun los parametros de Ultralytics.
- No soporta generacion de texto, razonamiento simbolico, codigo, tool calling, agentes, capacidades multilingues, audio ni modo de pensamiento.

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo detecta en 0,48 ms por imagen (2100 FPS en TensorRT bf16) defectos como `rolled_pit` o `welding_line`, lo que permite procesar una linea de produccion a velocidad industrial sin cuello de botella en la inferencia.
- Control de calidad en fabricacion de acero: integrado en una camara de linea con iluminacion controlada, clasifica y cuenta defectos por clase para activar alarmas o rechazar lotes segun umbrales de confianza configurables.
- Monitorizacion y registro de defectos en una planta: al ser un modelo de 2,6 M de parametros y 0,0 GB de repo, cabe en hardware embebido o en un PC industrial modesto y puede ejecutarse cerca del sensor sin depender de la nube.
- Muestreo offline de lotes archivados: con `hf_hub_download` y `YOLO("best.pt")` se pueden revisar imagenes almacenadas y generar informes por clase para auditar la calidad de proveedores.
- Prototipo de sistemas de vision en tiempo real en Jetson o GPUs de gama baja, donde las variantes s o m de YOLO11 no cumplen el presupuesto de latencia pero la precision media de la nano es suficiente.
- Generacion de datos etiquetados y reentrenamiento iterativo: los 2,6 M de parametros permiten afinar en una GPU de consumo (por ejemplo, una RTX 4090) sobre miles de imagenes nuevas en horas, lo que encaja en un ciclo de mejora continua de modelos de inspeccion.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET, con Ultralytics `val` a 640 px (confianza 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. La precision numerica se obtuvo en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 (%) | 70,44 |
| mAP@50-95 (%) | 40,09 |
| Precision (%) | 78,93 |
| Recall (%) | 62,64 |
| Parametros | 2,6 M |
| FLOPs | 6,6 B a 640 px |
| Latencia | 0,48 ms (2100 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS |

Comparativa del zoo GC10-DET publicado por el autor en la misma receta (test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,70 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n (este) | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS); YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px.

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 21,51 | 7,38 |
| crescent_gap | 98,61 | 61,02 |
| inclusion | 23,34 | 6,56 |
| oil_spot | 50,87 | 20,04 |
| punching_hole | 85,94 | 42,31 |
| rolled_pit | 99,50 | 99,50 |
| silk_spot | 52,26 | 21,20 |
| waist_folding | 89,45 | 46,16 |
| water_spot | 93,27 | 55,56 |
| welding_line | 89,66 | 41,12 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 M de parametros (unos 10 MB en fp32 y 5 MB en bf16) el peso de la red es despreciable y la VRAM dominante es la de las activaciones a 640 px, que tipicamente se mantiene por debajo de 1 GB.
- GPU recomendadas: la model card solo reporta mediciones en una RTX 4070 SUPER con TensorRT bf16 (0,48 ms por imagen, 2100 FPS). No se han publicado cifras para A100, H100 u otras GPUs.
- Cabe en GPU de consumo: por su tamano y coste (6,6 B FLOPs a 640 px), es apto para cualquier GPU de consumo con soporte de TensorRT o CUDA; no se detallan modelos concretos distintos de la RTX 4070 SUPER.
- Opciones de despliegue: el modelo se distribuye para Ultralytics (`from ultralytics import YOLO`, con `best.pt`), por lo que se puede ejecutar con el runtime de Ultralytics. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision); no se menciona exportacion a ONNX, TensorRT o TFLite mas alla de la medicion de latencia en TensorRT bf16.
- Latencia y throughput: 0,48 ms y 2100 FPS en TensorRT bf16 (batch 1, RTX 4070 SUPER, red sin NMS) segun el autor.

## Comparativa con modelos similares

Modelos del mismo zoo GC10-DET publicados por el autor (misma receta y evaluacion):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| YOLO11n (este) | 2,6 M | 70,44 | 40,09 | 0,48 | AGPL-3.0 | Hugging Face |
| RF-DETR Nano | no disponible | 70,17 | 38,06 | 1,20 | no disponible | dentro de DetectionBench |
| YOLOv8n | no disponible | 73,25 | 38,74 | 0,44 | no disponible | dentro de DetectionBench |
| YOLO26n | no disponible | 74,25 | 38,31 | 0,53 | no disponible | dentro de DetectionBench |
| RF-DETR Small | no disponible | 76,07 | 42,51 | 1,64 | no disponible | dentro de DetectionBench |

La firma YOLO11n queda por detras en mAP@50 de YOLOv8n y YOLO26n del mismo zoo, pero supera a ambos en mAP@50-95 (40,09 frente a 38,74 y 38,31) y es competitiva en latencia (0,48 ms). Frente a RF-DETR Small, el detector de mayor precision del zoo, YOLO11n rinde 5,6 puntos menos de mAP@50 a cambio de una latencia tres veces menor. Para el resto de campos (parametros y licencia de los modelos comparables), la informacion disponible en la model card no los detalla.

## Limitaciones y advertencias

- Ausencia de split oficial: GC10-DET no define particion train/valid/test; el autor construye un 80/10/10 determinista con semilla sobre la lista de imagenes ordenada y permutada. Los resultados no son directamente comparables con articulos que usen otra particion.
- Conjunto pequeno: solo 1840 imagenes de entrenamiento (2300 en total) en 10 clases; las puntuaciones absolutas son sensibles al split y las clases raras tienen ruido alto.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas y `crease` solo el 2,1 % (74 instancias). El mAP@50 de `crease` (21,51) y `inclusion` (23,34) se mide sobre muy pocos ejemplos y debe interpretarse con cautela.
- Dominio visual distinto: GC10-DET es imagen industrial de linea en escala de grises sobre acero laminado, no fotografia natural. Los resultados no dicen nada sobre el rendimiento de estos checkpoints en deteccion en escenas naturales, y viceversa.
- Tarea de localizacion sobre objetos grandes: 1,55 instancias por imagen de media y cajas con mediana del 3,48 % del area; no es un problema de objetos pequenos o escenas densas.
- Precision declarada por el autor y no verificada: las metricas del model-index estan marcadas como `verified: false`.
- Riesgo de alucinacion: como detector, el riesgo se traduce en falsos positivos y cajas con confianza baja; no se han publicado curvas de precision-recall ni umbrales recomendados, por lo que hay que validar umbrales en cada linea de produccion.
- Licencia AGPL-3.0: el uso comercial es posible, pero implica obligaciones de copyleft (p. ej., ofrecer el codigo fuente de la aplicacion que combine el modelo si se distribuye o se ofrece como servicio en red). Conviene revisar la compatibilidad con el modelo de negocio antes de integrarlo en produccion.
- No apto para tareas de lenguaje, razonamiento o generacion; cualquier uso fuera de deteccion de objetos en imagenes de superficie metalica carece de garantia.
- La latencia se midio con TensorRT bf16 y sin NMS; en PyTorch, ONNX u otro backend y con NMS activo el coste real por imagen sera mayor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11n
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Analisis de arquitectura YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Articulo de GC10-DET, "Deep Metallic Surface Defect Detection: The New Benchmark and Detection Network", Sensors 20(6), 1562 (2020): doi 10.3390/s20061562
- Checkpoint base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
