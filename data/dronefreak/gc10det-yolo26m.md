# dronefreak/gc10det-yolo26m

## Resumen

YOLO26m Finetuned on GC10-DET es un modelo de deteccion de objetos especializado en la inspeccion de superficies metalicas, desarrollado por el usuario dronefreak mediante ajuste fino del modelo base Ultralytics/YOLO26. Resuelve la deteccion automatica de diez tipos de defectos superficiales en acero laminado (arrugas, inclusiones, manchas de aceite, poros, lineas de soldadura, etc.) a partir de imagenes industriales en escala de grises captadas por camaras de linea.

El modelo cuenta con aproximadamente 21,8 millones de parametros y 75,4 GFLOPs a 640 px, lo que lo situa en la categoria de modelos de deteccion en tiempo real de tamano medio. Se distribuye como checkpoint de Ultralytics (best.pt) con pesos en safetensors y esta pensado para integrarse en pipelines de control de calidad en fabricacion. Su relevancia radica en que forma parte de un zoo comparativo (DetectionBench) que evalua de forma homogenea distintos detectores sobre el mismo conjunto de datos industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos en tiempo real, familia Ultralytics) |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (Ultralytics) |
| Entrada | imagenes, 640 px (resolucion de evaluacion) |
| Coste computacional | 75,4 GFLOPs a 640 px |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de Ultralytics, un detector de objetos en tiempo real de una sola etapa. El ajuste fino se realizo con el framework DetectionBench sobre el conjunto de datos GC10-DET, compuesto por 2.300 imagenes (1.840 de entrenamiento) de superficies de acero laminado en escala de grises, con 10 clases de defectos y una media de 1,55 instancias por imagen (mediana 1, maximo 11).

El entrenamiento se ejecuto durante 180 epocas con parada temprana en la epoca 79, paciencia de 25, batch automatico, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0. El autor no define una particion oficial del dataset (el articulo original de GC10-DET no la especifica), por lo que se creo una particion determinista 80/10/10 mediante barajado con semilla sobre la lista ordenada de imagenes. No se menciona el uso de tecnicas de RLHF, DPO ni aumentos de datos especificos.

## Capacidades

- Deteccion de objetos en imagenes industriales de superficies metalicas en escala de grises.
- Clasificacion de diez defectos superficiales: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Localizacion mediante cajas delimitadoras con puntuaciones de confianza.
- Inferencia en tiempo real gracias a su coste computacional moderado (75,4 GFLOPs a 640 px).
- Integracion directa con la libreria Ultralytics (`YOLO.predict`) y carga desde Hugging Face Hub.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo de vision generativa ni de salida textual; su unica salida son detecciones.

## Casos de uso

- Control de calidad en linea de produccion de acero: el modelo detecta en tiempo real defectos como rolled_pit (mAP@50 de 99,5 %) o crescent_gap (96,72 %) sobre imagenes de camaras de linea, permitiendo descartar o marcar bobinas defectuosas antes de su envio.
- Inspeccion automatizada de superficies tras laminado en caliente: con 75,4 GFLOPs a 640 px, puede ejecutarse en GPU de gama media integrada en la linea de produccion para clasificar cada lamina en milisegundos.
- Sistemas de alerta temprana para defectos criticos: clases como punching_hole (91,87 % mAP@50) o welding_line (96,63 %) se detectan con alta fiabilidad, lo que permite activar alarmas y parar la linea ante defectos estructurales.
- Analisis retroactivo de lotes: el modelo puede procesar archivos de imagenes historicas para auditar la tasa de defectos por turno o por proveedor y generar informes de trazabilidad.
- Clasificacion de defectos en imagenes de inspeccion visual asistida: el operario recibe las detecciones superpuestas (`results[0].show()`) para validar manualmente los casos dudosos, especialmente en clases con bajo rendimiento como inclusion (38,43 % mAP@50).
- Prototipado rapido de pipelines de vision industrial: al cargarse con `hf_hub_download` y la API de Ultralytics, sirve como punto de partida para equipos que quieran evaluar detectores sobre GC10-DET con la misma receta de DetectionBench.
- Investigacion comparativa de detectores: el zoo de DetectionBench incluye RF-DETR, YOLOv8, YOLO11 y YOLO26, lo que permite usar este checkpoint como referencia en estudios de comparacion de arquitecturas sobre datos industriales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET a 640 px, evaluados con Ultralytics `val` (conf 0,001, IoU 0,7). Precision y recall se miden en la confianza de mejor F1. Los valores no estan verificados por un tercero.

| Metrica | Valor |
|---|---|
| mAP@50 | 73,97 % |
| mAP@50-95 | 36,94 % |
| Precision | 75,7 % |
| Recall | 68,19 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| crease | 31,02 | 15,79 |
| crescent_gap | 96,72 | 60,27 |
| inclusion | 38,43 | 9,81 |
| oil_spot | 56,38 | 24,57 |
| punching_hole | 91,87 | 46,21 |
| rolled_pit | 99,5 | 41,1 |
| silk_spot | 52,75 | 24,22 |
| waist_folding | 88,97 | 47,57 |
| water_spot | 87,46 | 52,34 |
| welding_line | 96,63 | 47,5 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo (21,9 M de parametros, 75,4 GFLOPs a 640 px), es esperable que quepa en GPU consumer de gama media, pero no se aportan cifras concretas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la documentacion; el modelo es lo suficientemente pequeno para ejecutarse en tarjetas consumer, pero no se especifica cuales.
- Opciones de despliegue: Ultralytics (libreria oficial, `YOLO.predict`), exportacion a formatos compatibles con Ultralytics (no se detallan en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa sobre el mismo split de test de GC10-DET segun el zoo de DetectionBench del autor:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| **YOLO26m (este modelo)** | **73,97** | **36,94** | **75,7** | **68,19** |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

En mAP@50, este YOLO26m queda por debajo de RF-DETR Small y Medium, de YOLO26s y de YOLO26n, y por encima de YOLOv8n, YOLO11s, YOLOv8s, YOLOv8m, YOLO11n y RF-DETR Nano. En mAP@50-95, su 36,94 % es inferior a la mayoria de alternativas del zoo, incluidas YOLO26s (38,15) y YOLO26n (38,31).

## Limitaciones y advertencias

- No existe particion oficial de GC10-DET: el autor creo una division determinista 80/10/10, por lo que los resultados no son directamente comparables con articulos que usen otra particion.
- Conjunto de datos pequeno (1.840 imagenes de entrenamiento, 2.300 totales) y 10 clases: las puntuaciones absolutas son sensibles a la particion concreta y las clases raras presentan ruido.
- Desequilibrio severo de clases: silk_spot representa el 24,8 % de las cajas, mientras que crease solo tiene 74 instancias (2,1 %) en todo el dataset; su mAP@50 de 31,02 debe interpretarse con cautela.
- Imagenes dispersas con pocos defectos (1,55 instancias por imagen de media, mediana 1): es una tarea de localizacion de cajas grandes (mediana 3,48 % del area de imagen), no de deteccion densa de objetos pequenos.
- Dominio visual distinto: GC10-DET son imagenes industriales en escala de grises de acero laminado, no escenas naturales; los resultados no dicen nada sobre el rendimiento en deteccion de escenas exteriores o naturales.
- Licencia AGPL-3.0: implica obligaciones de copyleft para uso comercial y distribucion de obras derivadas; conviene revisar la compatibilidad con el producto antes de usarlo en produccion.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de falsos positivos y falsos negativos en clases con bajo rendimiento (inclusion, crease, oil_spot, silk_spot).
- Precision (75,7 %) y recall (68,19 %) moderados: en un contexto de control de calidad puede ser necesario ajustar el umbral de confianza o combinar con revision humana.
- No se proporcionan datos de cuantizacion, latencia ni requisitos de hardware, lo que limita la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26m
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de YOLO26 (arXiv:2606.03748): https://arxiv.org/abs/2606.03748
- Paper original de GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
