# dronefreak/gc10det-yolo26m

## Resumen

`dronefreak/gc10det-yolo26m` es un checkpoint de deteccion de objetos obtenido por ajuste fino (*finetune*) de Ultralytics YOLO26m sobre el conjunto de datos GC10-DET, una coleccion de imagenes industriales en escala de grises de superficies de acero laminado con defectos de superficie. Lo publica el usuario dronefreak y forma parte de una zoologia de modelos de deteccion entrenados con la misma receta (DetectionBench) para permitir comparaciones homogeneas entre familias (YOLO26, YOLOv8, YOLO11 y RF-DETR).

El modelo resuelve un problema concreto de control de calidad en fabricacion: localizar y clasificar diez tipos de defecto metalico (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes de linea de produccion. Cuenta con aproximadamente 21,8 millones de parametros, consume 75,4 GFLOPs a 640 px y alcanza 1,73 ms de latencia por imagen (579 FPS) en una RTX 4070 SUPER con TensorRT en bf16, lo que lo sitúa como una opcion de inspeccion en tiempo real en entorno industrial.

Es relevante ahora porque YOLO26 introduce un pipeline end-to-end sin NMS (segun la model card, no se necesita supresion no maxima) y porque la publicacion de checkpoints sobre un mismo conjunto de datos con una receta y evaluacion identicas permite por fin comparar arquitecturas de deteccion de forma justa en un dominio industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (familia YOLO26 de Ultralytics), detector end-to-end sin NMS |
| Parametros totales | 21.844.500 (21,9 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | bf16 (TensorRT); cuantizaciones adicionales no documentadas en la informacion disponible |
| Idiomas soportados | no disponible (no aplica: tarea de vision, sin salida textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors; checkpoint `best.pt` (PyTorch) para Ultralytics |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en su variante mediana (sufijo `m`, 21,9 M de parametros y 75,4 GFLOPs a 640 px), derivado del checkpoint base `Ultralytics/YOLO26` y ajustado finamente sobre GC10-DET con el framework DetectionBench. La arquitectura pertenece a la familia de detectores de una sola etapa de Ultralytics; segun el articulo citado (arXiv:2606.03748), YOLO26 apuesta por un diseno unificado end-to-end en el que la latencia medida en TensorRT bf16 a batch 1 es de 1,73 ms "solo red, sin NMS". El ajuste fino se realizo durante 180 epocas como maximo (se detuvo en la 79), con paciencia 25, batch automatico, resolucion de entrada de 640 px, optimizador AdamW con tasa de aprendizaje 0,001 y semilla 0.

El conjunto GC10-DET consta de 2.300 imagenes en total (1.840 de entrenamiento) repartidas en 10 clases de defectos sobre acero laminado, con un promedio de 1,55 instancias por imagen (mediana 1, maximo 11). Como el articulo original del dataset no define particion oficial, el adaptador crea una division determinista 80/10/10 sobre la lista ordenada y luego barajada con la semilla indicada. La distribucion de clases es muy desigual: `silk_spot` representa el 24,8 % de todas las cajas, mientras que `crease` apenas suma 74 instancias (2,1 %) en todo el dataset.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica 10 clases de defectos superficiales en acero (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot, welding_line).
- Salida de cajas delimitadoras con clase y puntuacion de confianza, compatible con la API `predict` de Ultralytics.
- Inferencia end-to-end sin postprocesado NMS segun la model card, lo que simplifica el pipeline de despliegue.
- Procesamiento en tiempo real: 579 FPS (1,73 ms por imagen) en TensorRT bf16 a batch 1 sobre RTX 4070 SUPER.
- Ajuste a imagenes industriales de linea de escaneo en escala de grises, con defectos de tamano relativamente grande (mediana del 3,48 % del area de la imagen).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, tool calling, agentes, capacidades multilingues, vision generativa, audio ni modo de razonamiento explicito.

## Casos de uso

- Inspeccion en linea de produccion de acero laminado: el modelo procesa imagenes de camara de linea a 579 FPS, lo que permite analizar cada pieza a velocidad de tren de laminacion sin cuello de botella. Es adecuado por su latencia sub-2 ms y su entrenamiento especifico sobre ese dominio visual.
- Control de calidad automatizado con rechazo de piezas: las detecciones con confianza alta (precision del 75,7 % en el mejor punto F1) alimentan un sistema de descarte que aparta bobinas o chapas con defectos graves como `rolled_pit` (mAP@50 de 99,5) o `crescent_gap` (96,72).
- Monitorizacion estadistica de defectos por turno: agregando las detecciones por clase y por hora se pueden detectar derivas en el proceso (por ejemplo, un aumento repentino de `oil_spot` o `water_spot`) que indiquen un fallo en lubricacion o secado.
- Etiquetado asistido y preanotacion de nuevos lotes: el modelo sirve como anotador previo para que un operario revise y corrija cajas, reduciendo el coste de construir nuevos datasets internos de defectos.
- Despliegue en el borde (*edge*) junto a la camara: al ser un modelo de 21,9 M de parametros y 0,1 GB de repositorio, cabe en GPUs industriales modestas o en equipos embebidos con TensorRT, evitando enviar imagenes a la nube.
- Integracion en pipelines MLOps de DeteccionBench: al compartir receta y evaluacion con el resto de la zoologia, sirve como linea base para comparar mejoras de entrenamiento, cambios de conjunto de datos o nuevas arquitecturas sobre el mismo protocolo.
- Investigacion sobre deteccion de defectos industriales: punto de partida reproducible (semilla fija, division determinista 80/10/10) para experimentos de aumento de datos o reequilibrado de clases en un dataset pequeno y desbalanceado.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test, 640 px, evaluacion `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor punto F1; exactitud medida en PyTorch, no en el motor bf16). Los cuatro resultados estan marcados como `verified: false`.

| Metrica | Valor |
|---|---|
| mAP@50 | 73,97 |
| mAP@50-95 | 36,94 |
| Precision | 75,7 |
| Recall | 68,19 |

Comparativa de la zoologia GC10-DET publicada por el mismo autor (mismas condiciones de evaluacion; latencia en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 640 px y RF-DETR a 384/512/576 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,50 | 67,99 | 0,53 |
| **YOLO26m (este)** | **73,97** | **36,94** | **75,70** | **68,19** | **1,73** |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,80 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,80 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 31,02 | 15,79 |
| crescent_gap | 96,72 | 60,27 |
| inclusion | 38,43 | 9,81 |
| oil_spot | 56,38 | 24,57 |
| punching_hole | 91,87 | 46,21 |
| rolled_pit | 99,50 | 41,10 |
| silk_spot | 52,75 | 24,22 |
| waist_folding | 88,97 | 47,57 |
| water_spot | 87,46 | 52,34 |
| welding_line | 96,63 | 47,50 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 21,9 M de parametros y un checkpoint de 0,1 GB, la huella en bf16 es de decenas a unos pocos cientos de MB segun el batch y la resolucion de entrada.
- GPU de referencia: RTX 4070 SUPER, donde se mide la latencia oficial de 1,73 ms por imagen (579 FPS, TensorRT bf16, batch 1, solo red).
- GPU de clase servidor (A100, H100, L40S): no se han publicado mediciones en la informacion disponible, pero al tratarse de un detector de 21,9 M de parametros es esperable que sature el throughput de la GPU mas que el ancho de banda de memoria (estimacion, no dato confirmado).
- Cabe sobradamente en GPU de consumo (RTX 3060 en adelante) e incluso en equipos embebidos con aceleracion TensorRT o ONNX Runtime.
- Opciones de despliegue: Ultralytics (`YOLO(...).predict`), exportacion a TensorRT (motor bf16 usado en las mediciones), y presumiblemente ONNX y otras exportaciones soportadas por Ultralytics; no se documentan despliegues con vLLM, Ollama o TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: 1,73 ms por imagen, 579 FPS en la configuracion indicada. No se aportan cifras para batch mayor ni para otro hardware.

## Comparativa con modelos similares

La comparativa natural la ofrece la propia zoologia GC10-DET del autor, con receta y evaluacion comunes:

| Modelo | Params | Contexto/Entrada | mAP@50 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| RF-DETR Small | no disponible | 512 px (RF-DETR) | 76,07 | 1,64 | no disponible en la busqueda web | zoologia DetectionBench |
| YOLO26s | no disponible | 640 px | 75,77 | 0,85 | no disponible | zoologia DetectionBench |
| **gc10det-yolo26m** | 21,9 M | 640 px | 73,97 | 1,73 | AGPL-3.0 | Hub: dronefreak/gc10det-yolo26m |
| YOLO11s | no disponible | 640 px | 72,54 | 0,79 | no disponible | zoologia DetectionBench |
| YOLOv8m | no disponible | 640 px | 71,88 | 1,94 | no disponible | zoologia DetectionBench |

En mAP@50 y mAP@50-95, este checkpoint queda por detras de RF-DETR Small y Medium y de YOLO26s y YOLO26n, aunque supera a las variantes YOLOv8 y YOLO11 del mismo conjunto de datos. En latencia es mas lento que los modelos `n` y `s` pero ligeramente mas rapido que YOLOv8m (1,94 ms).

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; antes de usarlo en produccion comercial cerrada hay que revisar con detalle las condiciones de distribucion y si se necesita una licencia comercial alternativa de Ultralytics.
- Sin particion oficial de GC10-DET: el split 80/10/10 es determinista pero propio de este adaptador; los resultados no son directamente comparables con articulos que usen otra division del dataset.
- Conjunto de datos pequeno: 1.840 imagenes de entrenamiento (2.300 totales), por lo que las puntuaciones absolutas son sensibles a la particion concreta y las metricas de las clases raras son ruidosas.
- Desbalanceo severo de clases: `silk_spot` supone el 24,8 % de las cajas y `crease` solo 74 instancias (2,1 %); el mAP@50 de `crease` (31,02) e `inclusion` (38,43) se mide sobre muy pocos ejemplos y debe interpretarse con cautela.
- Imagenes con un solo defecto (1,55 por imagen de media, mediana 1): es un problema de localizacion de objetos grandes (mediana del 3,48 % del area) y no un problema de objetos pequenos o escenas densas; el rendimiento decaera en escenarios muy agrupados.
- Dominio visual especifico: imagenes industriales de linea de escaneo en escala de grises de acero laminado; no hay evidencia de su comportamiento en deteccion de escenas naturales o exteriores, ni viceversa.
- Resultados marcados como `verified: false`: las metricas las declara el autor y no han sido comprobadas de forma independiente.
- Riesgo de falsos positivos y alucinaciones de deteccion: con precision del 75,7 % y recall del 68,19 % en el mejor punto F1, aproximadamente una cuarta parte de las detecciones puede ser incorrecta; para uso industrial conviene fijar umbrales de confianza altos y mantener revision humana.
- Ultralytics deja de soportar las tareas de deteccion de orientacion, clasificacion y punto clave, lo que puede afectar a pipelines que compartan el framework.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo26m
- Dataset GC10-DET en Hugging Face: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Articulo de YOLO26: https://arxiv.org/abs/2606.03748
- Articulo original de GC10-DET (Lv et al., Sensors 2020): https://doi.org/10.3390/s20061562
