# dronefreak/gc10det-yolo26n

## Resumen

gc10det-yolo26n es un detector de objetos YOLO26n (variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET para la deteccion de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que aplica una receta de entrenamiento y evaluacion comun a varias familias de detectores.

El modelo resuelve un problema concreto de inspeccion industrial: localizar y clasificar diez tipos de defectos (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) sobre imagenes de linea industrial en escala de grises. Su interes practico esta en el equilibrio entre precision y coste: con 2,6 millones de parametros y 0,53 ms de latencia por imagen en TensorRT bf16 sobre una RTX 4070 SUPER, alcanza un mAP@50 de 74,25 % y un mAP@50-95 de 38,31 % en el split de test.

Es relevante ahora porque forma parte de una comparativa reproducible con RF-DETR y con las familias YOLOv8, YOLO11 y YOLO26, lo que permite evaluar arquitecturas de deteccion sobre un dominio industrial poco habitual en los benchmarks de vision por computador. La licencia AGPL-3.0 condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | 2.526.692 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la velocidad declarada se mide con TensorRT en bf16 |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics/YOLO26 en su variante nano y se ajusta con la receta de DetectionBench. Es un detector de una etapa orientado a tiempo real, con un coste computacional de 6,1 GFLOPs a 640 px. Segun la model card, la inferencia medida con TensorRT bf16 en RTX 4070 SUPER, batch 1 y solo red, es de 0,53 ms por imagen (1893 FPS), sin necesidad de NMS.

El entrenamiento se realizo durante 180 epocas con parada anticipada en la epoca 85, paciencia de 25, batch automatico, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El conjunto GC10-DET contiene 2.300 imagenes y 10 clases, de las que 1.840 se destinan a entrenamiento; la media es de 1,55 instancias por imagen (mediana 1, maximo 11) y las cajas ocupan de mediana un 3,48 % del area. No se menciona el uso de RLHF ni de tecnicas de refinamiento por preferencias, algo ajeno a un detector.

## Capacidades

- Deteccion de objetos en imagenes de superficie metalica: localiza y clasifica las diez clases de defecto de GC10-DET.
- Clasificacion de defectos industriales en imagenes de linea industrial en escala de grises.
- Inferencia de baja latencia (0,53 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, solo red).
- Integracion directa con la libreria Ultralytics mediante `YOLO(...).predict(...)`.
- Exportacion a formatos compatibles con Ultralytics (TensorRT, entre otros), segun la receta de evaluacion descrita.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no aplica (modelo de vision).
- Capacidades especiales: no disponible.

## Casos de uso

- Inspeccion en linea de acero laminado: el modelo analiza imagenes de linea industrial en escala de grises y devuelve cajas con la clase de defecto, aprovechando su latencia de 0,53 ms para procesar flujos continuos de camara.
- Control de calidad en fabricacion: se integra en un pipeline de Ultralytics que descarta o marca piezas con defectos como rolled_pit (mAP@50 de 99,5 %) o crescent_gap (98,26 %), las clases con mejor rendimiento.
- Monitorizacion en dispositivos de borde: con 2,6 M de parametros y 6,1 GFLOPs a 640 px, puede ejecutarse en GPUs de consumo o hardware embebido compatible con TensorRT.
- Clasificacion automatica de defectos superficiales: las salidas se agregan por clase para generar informes de calidad por turno o lote, usando las clases con mayor fiabilidad (welding_line, water_spot, waist_folding por encima del 93 % de mAP@50).
- Comparativa de arquitecturas en I+D: sirve como referencia reproducible dentro del zoo de DetectionBench para contrastar YOLO26n frente a RF-DETR, YOLOv8 y YOLO11 bajo la misma receta.
- Prototipado rapido de sistemas de vision industrial: la carga con `hf_hub_download` y `ultralytics.YOLO` permite tener un detector funcional en pocas lineas para validar una camara o un dominio nuevo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET a 640 px, con `val` de Ultralytics (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. La exactitud se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 (test) | 74,25 % |
| mAP@50-95 (test) | 38,31 % |
| Precision (test) | 80,5 % |
| Recall (test) | 67,99 % |
| Parametros | 2,6 M |
| FLOPs | 6,1 B a 640 px |
| Latencia | 0,53 ms (1893 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo GC10-DET declarada por el autor (misma receta y split de test):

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

Resultados por clase (mAP@50 / mAP@50-95):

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

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 2,6 M de parametros, la huella de pesos es muy reducida (del orden de decenas de MB en precision completa), pero no se publica una cifra de VRAM.
- GPU recomendadas: la latencia declarada se obtuvo en una RTX 4070 SUPER con TensorRT bf16, batch 1 y solo red.
- Cabe en GPU de consumo: si, segun la medicion en RTX 4070 SUPER; el tamano nano delega en la misma gama.
- Opciones de despliegue: Ultralytics con pesos PyTorch (`best.pt`); TensorRT bf16 es el formato en el que se midio la latencia. No se proporcionan instrucciones para otros motores como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector).
- Latencia y throughput estimados: 0,53 ms por imagen y 1893 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (GC10-DET) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| gc10det-yolo26n | 2,6 M | no aplica | 74,25 | 38,31 | 0,53 | AGPL-3.0 | Hugging Face, repo dronefreak/gc10det-yolo26n |
| RF-DETR Small | no disponible | no aplica | 76,07 | 42,51 | 1,64 | no disponible | zoo GC10-DET de DetectionBench |
| YOLOv8n | no disponible | no aplica | 73,25 | 38,74 | 0,44 | no disponible | zoo GC10-DET de DetectionBench |
| YOLO11n | no disponible | no aplica | 70,44 | 40,09 | 0,48 | no disponible | zoo GC10-DET de DetectionBench |

Frente a RF-DETR Small, este modelo obtiene 1,82 puntos menos de mAP@50 pero es unas 3 veces mas rapido; frente a YOLOv8n y YOLO11n, gana en mAP@50 con una latencia intermedia.

## Limitaciones y advertencias

- No existe split oficial de GC10-DET: el autor genera una division determinista 80/10/10 con semilla sobre la lista ordenada y mezclada, de modo que los resultados no son directamente comparables con articulos que usen otra particion.
- Conjunto pequeno (1.840 imagenes de entrenamiento, 2.300 en total) y solo 10 clases: las puntuaciones absolutas son sensibles al split concreto y las clases raras aportan ruido.
- Desequilibrio severo de clases: silk_spot representa el 24,8 % de las cajas, mientras que crease solo tiene 74 instancias (2,1 %), con un mAP@50 de 28,1 % y mAP@50-95 de 9,79 % que deben leerse con cautela.
- Imagenes dispersas, casi siempre con un solo defecto (1,55 instancias por imagen de media, mediana 1): es una tarea de localizacion de cajas grandes (mediana del 3,48 % del area), no de objetos pequenos o escenas densas.
- Dominio visual distinto: GC10-DET son imagenes industriales de linea en escala de grises de acero laminado, no escenas naturales; los resultados no indican el rendimiento en deteccion exterior ni viceversa.
- Riesgo de falsos positivos y negativos en clases con malas metricas por clase (crease, inclusion, oil_spot); antes de produccion conviene validar con datos propios.
- Licencia AGPL-3.0: impone obligaciones de liberacion de codigo derivado, por lo que un uso comercial en producto propietario requiere revision legal o una licencia comercial alternativa de Ultralytics.
- La latencia del zoo excluye el NMS en YOLOv8/YOLO11, pero el modelo declara que YOLO26 no necesita NMS; comparar latencias entre familias exige atencion al mismo detalle.
- No se proporcionan datos de sesgos, idiomas ni cuantizaciones; el modelo no es un modelo de lenguaje y carece de capacidades de tool calling o razonamiento multi-paso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26n
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Articulo de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Articulo original de GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
- Modelo base Ultralytics/YOLO26: no se proporciona URL en la informacion disponible.
