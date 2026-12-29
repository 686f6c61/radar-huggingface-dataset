# dronefreak/gc10det-yolov8m

## Resumen

`dronefreak/gc10det-yolov8m` es un ajuste fino del detector de objetos YOLOv8m de Ultralytics especializado en defectos superficiales de acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que evalua de forma homogenea distintos detectores sobre varios datasets. El modelo resuelve la tarea de localizar y clasificar diez tipos de defecto (crease, inclusion, silk_spot, rolled_pit, entre otros) en imagenes industriales de linea de escaneo en escala de grises.

La red parte de los pesos preentrenados de Ultralytics/YOLOv8 y se afina sobre GC10-DET, un dataset pequeno de 2.300 imagenes y 10 clases. El checkpoint pesa unos 25,9 millones de parametros y se sirve en safetensors con un repositorio de 0,1 GB. En el split de test propio del autor obtiene 71,88 de mAP@50 y 38,8 de mAP@50-95.

Su relevancia ahora es practica: se trata de uno de los pocos checkpoints de control de calidad metalurgico listos para usar con la libreria `ultralytics`, con metricas reproducidas con una receta comun y con tiempos medidos (1,94 ms por imagen a 640 px en TensorRT bf16 sobre una RTX 4070 SUPER). Es un punto de partida realista para inspeccion industrial, no una solucion validada en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (familia YOLOv8, detector de una etapa) |
| Parametros totales | 25.895.230 (~25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible como exportaciones oficiales; el autor evalua latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; el quick start descarga `best.pt` (PyTorch) |

## Arquitectura y entrenamiento

Se trata de la red YOLOv8m de Ultralytics: un detector de objetos de una sola etapa con backbone y cuello convolucionales y cabeza desacoplada. El metadato del Hub declara 25.895.230 parametros y el autor cita 78,9 GFLOPs a 640 px. El modelo se usa como checkpoint de deteccion puro: recibe una imagen y devuelve cajas, clases y confianzas; no tiene componente de lenguaje ni de vision-lenguaje.

El ajuste fino se hizo con DetectionBench: 180 epocas con parada temprana en la 104, paciencia 25, batch automatico, entrada de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. No se documenta composicion del dataset mas alla de GC10-DET ni si hubo tecnicas como RLHF (no aplicables aqui). Las imagenes son de acero laminado en escala de grises, con 1.840 imagenes de entrenamiento (2.300 totales), 1,55 instancias por imagen de media y cajas relativamente grandes (mediana del 3,48 % del area de la imagen).

## Capacidades

- Deteccion de objetos en imagenes industriales: localiza y clasifica diez tipos de defecto superficial sobre acero laminado.
- Clases detectables: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`.
- Salida estandar de Ultralytics: cajas delimitadoras, etiquetas de clase y puntuaciones de confianza, con opciones de umbral `conf` e `iou`.
- Integracion directa con la API de `ultralytics` (carga via `hf_hub_download` y `YOLO(...)`) y con exportaciones propias de la libreria.
- Procesamiento de imagenes de linea de escaneo en escala de grises con pocos defectos por imagen (media de 1,55 instancias).
- No soporta tool calling, agentes, capacidades multilingues, audio ni modos de razonamiento: es un modelo exclusivamente de vision.

## Casos de uso

- Inspeccion en linea de acero laminado: desplegar el modelo sobre la salida de camaras de linea de escaneo para marcar defectos como `rolled_pit` (99,5 de mAP@50) o `water_spot` (96,01 de mAP@50) en tiempo real; la latencia de 1,94 ms por imagen en TensorRT bf16 permite procesar a alta cadencia en GPU consumer.
- Control de calidad post-produccion: analizar lotes de imagenes ya capturadas para generar informes de defectos por bobina o turno, aprovechando las clases de mejor rendimiento como `crescent_gap` (91,7) y `waist_folding` (94,5).
- Filtro previo a revision humana: usar el modelo con umbral de confianza conservador para priorizar la revision de operarios, reduciendo el volumen de imagenes revisadas manualmente.
- Investigacion en vision industrial: servir de baseline en detectionbench para comparar familias YOLOv8, YOLO11, YOLO26 y RF-DETR sobre el mismo dataset y receta.
- Prototipado de pipelines de defectologia: validar el flujo completo (captura, inferencia, NMS, registro) antes de invertir en anotacion propia o en reentrenamiento.
- Deteccion de defectos concretos de alto valor, como `punching_hole` (89,52 de mAP@50), donde el modelo ya es fiable en el split de test del autor.
- Analisis por clase en auditorias de proceso: extraer estadisticas por tipo de defecto para identificar que etapa de la linea genera mas incidencias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de GC10-DET (640 px, validacion de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1; metricas no verificadas por terceros):

| Metrica | Valor |
|---|---|
| mAP@50 | 71,88 |
| mAP@50-95 | 38,8 |
| Precision | 69,77 |
| Recall | 70,84 |
| Parametros | 25,9 M |
| FLOPs | 78,9 G @ 640 px |
| Latencia | 1,94 ms (516 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del zoo GC10-DET del propio autor (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| **YOLOv8m** | **71,88** | **38,8** | **69,77** | **70,84** | **1,94** |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,2 |

Rendimiento por clase de YOLOv8m en GC10-DET:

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

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 25,9 M de parametros y 78,9 GFLOPs a 640 px, el modelo es ligero y cabe con holgura en cualquier GPU consumer actual; el autor no publica la huella de VRAM.
- GPU recomendadas: RTX 4070 SUPER (usada por el autor para medir latencia, 1,94 ms por imagen en TensorRT bf16), H100 o A100 para despliegues con muchos flujos concurrentes.
- Cabe en GPU consumer, incluidas RTX 3060, RTX 4060, RTX 4070 y superiores, siempre que se use FP16/BF16 o TensorRT.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`), exportacion a TensorRT (formato usado en las mediciones), y otras salidas estandar de Ultralytics; llama.cpp/Ollama/TGI no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: 1,94 ms por imagen (516 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, red sin NMS. La exactitud se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

Modelos comparables dentro del mismo zoo GC10-DET y receta DetectionBench:

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| **dronefreak/gc10det-yolov8m** | 25,9 M | 71,88 | 38,8 | 1,94 | AGPL-3.0 | Hugging Face |
| dronefreak YOLOv8n | no disponible | 73,25 | 38,74 | 0,44 | no disponible | Hugging Face (zoo DetectionBench) |
| dronefreak YOLO26s | no disponible | 75,77 | 38,15 | 0,85 | no disponible | Hugging Face (zoo DetectionBench) |
| dronefreak RF-DETR Small | no disponible | 76,07 | 42,51 | 1,64 | no disponible | Hugging Face (zoo DetectionBench) |

En mAP@50, YOLOv8m queda por debajo de casi todos sus competidores del zoo, incluidos los mas pequenos (YOLOv8n, YOLO11s, YOLO26n, YOLO26s), y tambien es mas lento que ellos. Sin embargo, mantiene buen mAP@50-95 (38,8) y el mejor recall relativo entre la familia YOLOv8 (70,84 frente a 65,23 y 70,87 de v8s y v8n). No se han ajustado los hiperparametros ni el numero de epocas de forma especifica para YOLOv8m segun la informacion disponible.

## Limitaciones y advertencias

- Split no oficial: el articulo de GC10-DET no define division train/valid/test; DetectionBench crea un split determinista 80/10/10 con semilla, por lo que las cifras no son comparables con publicaciones que usen otro split.
- Dataset pequeno: 1.840 imagenes de entrenamiento (2.300 totales) y diez clases; la varianza entre splits es alta.
- Desbalance severo de clases: `silk_spot` concentra el 24,8 % de las cajas frente a solo 74 instancias (2,1 %) de `crease`; las metricas de clases raras son ruidosas.
- Clases con rendimiento pobre: `inclusion` (28,56 de mAP@50) y `crease` (30,27) son poco fiables; `oil_spot` queda en 47,6.
- Dominio visual muy especifico: imagenes industriales en escala de grises de acero laminado; no hay garantia de transferencia a escenas naturales, detectores aereos o imagenes a color.
- Tarea de localizacion relativamente facil (una media de 1,55 instancias por imagen y cajas grandes); el rendimiento en escenas densas o con objetos pequenos no esta cubierto.
- Riesgo de alucinacion equivalente a falsos positivos y falsos negativos: con precision y recall de ~70 % al mejor F1, un umbral de confianza bajo genera falsas alarmas y uno alto incrementa defectos no detectados.
- Licencia AGPL-3.0: impone obligaciones copyleft; el uso comercial en productos propietarios exige revisar las condiciones o negociar una licencia alternativa con Ultralytics.
- No se publica huella de VRAM, ni cuantizaciones oficiales, ni pruebas en motores distintos de TensorRT bf16; la exactitud solo se midio en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8m
- Dataset GC10-DET (Hub): https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio de Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Articulo de GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
