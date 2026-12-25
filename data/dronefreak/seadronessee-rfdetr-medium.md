# dronefreak/seadronessee-rfdetr-medium

## Resumen

SeaDronesSee RF-DETR Medium es un modelo de deteccion de objetos afinado por el usuario dronefreak sobre la arquitectura RF-DETR Medium de Roboflow, especializado en escenas maritimas captadas desde drones. El modelo parte de los pesos preentrenados `Roboflow/rf-detr-medium` y se ha entrenado sobre el conjunto de datos SeaDronesSee para localizar nadadores, embarcaciones, motos acuaticas, equipos de salvamento y boyas en mar abierto.

Resuelve un problema concreto de vision por computador para busqueda y salvamento maritimo: la deteccion de personas y objetos pequenos, de bajo contraste, vistos desde altitud sobre agua. Segun la model card, alrededor del 79 % de las cajas del conjunto ocupan menos del 0,1 % del area de la imagen, lo que convierte el caso en un escenario de objetos pequenos con desequilibrio de clases severo.

El modelo tiene 33,7 millones de parametros y alcanza un mAP@50 del 83,47 % en el split de validacion a 576 px, con una latencia de 2,20 ms (455 FPS) medida con TensorRT bf16 en una RTX 4070 SUPER. Es relevante ahora porque RF-DETR combina un transformer de deteccion con un backbone DINOv2 y prescinde de NMS, y esta variante concreta ofrece pesos abiertos bajo licencia Apache 2.0 para un caso de uso de alto impacto social.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con backbone DINOv2 |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada de 576 px en evaluacion) |
| Tipos de cuantizacion | no disponible (la model card reporta ejecucion en bf16 con TensorRT) |
| Idiomas soportados | no aplica (modelo de deteccion de objetos, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); el repo tambien se etiqueta como safetensors |
| Tarea | Object detection (pipeline `object-detection`) |
| Libreria | `rfdetr` |
| Dataset de entrenamiento | `dronefreak/SeaDronesSee` |
| Modelo base | `Roboflow/rf-detr-medium` |
| Tamano del repositorio | 0,3 GB |
| FLOPs | no disponible |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer (DETR) que emplea un backbone DINOv2 para la extraccion de caracteristicas visuales y un decodificador de transformer para predecir cajas y clases de forma conjunta. Al ser un detector end-to-end no requiere supresion de no maximos (NMS), lo que simplifica el despliegue y reduce la latencia de postprocesado. Esta variante Medium parte de los pesos preentrenados de Roboflow y se afina sobre SeaDronesSee.

El entrenamiento se realizo con 500 epocas planificadas (detenido en la epoca 123), paciencia de 100, tamano de lote 5, resolucion de 576 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. El conjunto presenta un desequilibrio de clases marcado: `swimmer` (64,22 %) y `boat` (22,55 %) concentran aproximadamente el 87 % de las cajas anotadas, mientras que `life_saving_appliances` (1,60 %) es una clase minoritaria. La evaluacion se hizo en el split `valid` con la metrica de Supervision; precision y recall se calculan en la confianza que maximiza F1 con IoU 0,5.

## Capacidades

- Deteccion de objetos en imagenes aereas y maritimas en cinco clases: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`.
- Deteccion de objetos pequenos y de bajo contraste sobre agua, con resolucion de trabajo de 576 px.
- Inferencia end-to-end sin NMS, con salida directa de cajas y clases.
- Ejecucion en tiempo real: 2,20 ms por imagen (455 FPS) en TensorRT bf16 sobre RTX 4070 SUPER.
- Integracion sencilla via la libreria `rfdetr` (`RFDETRMedium`) y descarga de pesos con `huggingface_hub`.
- No dispone de generacion de texto, razonamiento linguistico, tool calling, capacidades de agente ni soporte multilingue: es exclusivamente un modelo de vision.

## Casos de uso

- Busqueda y salvamento maritimo con drones: el modelo detecta nadadores y embarcaciones en mar abierto desde altitud, permitiendo priorizar zonas de busqueda en operaciones de rescate gracias a su capacidad para objetos pequenos.
- Vigilancia de costas y playas: integrado en el flujo de video de un dron, identifica personas en el agua, boyas y motos acuaticas para alertar de situaciones de riesgo.
- Monitorizacion de regatas y eventos nauticos: detecta `boat`, `jetski` y `buoy` para seguimiento automatizado de participantes y balizas.
- Auditoria de equipos de salvamento: la clase `life_saving_appliances` permite inventariar y localizar dispositivos de salvamento desplegados en el agua.
- Analisis posterior de vuelos: procesado por lotes de imagenes capturadas por UAV para generar informes de presencia de embarcaciones o personas en una zona.
- Sistemas de alerta en tiempo real embarcados: con 2,20 ms de latencia en TensorRT bf16, el modelo es apto para procesar video a alta frecuencia de fotogramas en hardware de gama media-alta.
- Linea base de investigacion en deteccion aerea: el modelo y su receta en DetectionBench sirven como referencia reproducible para comparar detectores en el dominio maritimo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de validacion de SeaDronesSee (576 px, metrica de Supervision). Los valores no estan verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 83,47 |
| mAP@50-95 | 47,49 |
| Precision | 87,01 |
| Recall | 83,33 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) | 2,20 ms (455 FPS) |
| Parametros | 33,7 M |

Comparativa del zoo SeaDronesSee publicado por el autor (misma receta y evaluacion en `valid`):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| **RF-DETR Medium** | **83,47** | **47,49** | **87,01** | **83,33** | **2,20** |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 | 1,93 |

Resultados por clase del modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 76,06 | 30,44 |
| boat | 95,71 | 69,35 |
| jetski | 93,55 | 64,16 |
| life_saving_appliances | 70,55 | 25,24 |
| buoy | 81,49 | 48,26 |

Nota de la model card: las latencias se midieron con TensorRT bf16, batch 1, en RTX 4070 SUPER y solo la red; los modelos YOLO se evaluaron a 640 px y los RF-DETR Nano/Small/Medium a 384/512/576 px. La precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 33,7 M de parametros y ejecucion en bf16, las necesidades de memoria son reducidas y compatibles con GPU de consumo, pero no se publica una cifra concreta.
- GPU recomendadas: el autor reporta mediciones en RTX 4070 SUPER; no se documentan cifras para A100, H100 u otras GPU de centro de datos.
- GPU de consumo: el modelo cabe en GPU de consumo; la latencia publicada (2,20 ms) corresponde a una RTX 4070 SUPER.
- Opciones de despliegue: libreria `rfdetr` (Python) y exportacion/evaluacion con TensorRT en bf16; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de objetos).
- Latencia y throughput: 2,20 ms por imagen y 455 FPS en TensorRT bf16, batch 1, solo red, sobre RTX 4070 SUPER.
- Reporte de dependencias: `pip install rfdetr huggingface_hub`; los pesos se descargan con `hf_hub_download(..., "checkpoint_best_total.pth")`.

## Comparativa con modelos similares

Dentro del mismo zoo SeaDronesSee (misma receta y evaluacion en `valid`):

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---|---:|---:|---:|---:|---|
| RF-DETR Medium (este modelo) | 33,7 M | 576 px | 83,47 | 47,49 | 2,20 | Apache 2.0 |
| RF-DETR Small | no disponible | 512 px | 80,97 | 45,31 | 1,63 | no disponible |
| RF-DETR Nano | no disponible | 384 px | 72,38 | 39,83 | 1,20 | no disponible |
| YOLO26m | no disponible | 640 px | 82,38 | 49,57 | 1,73 | no disponible |
| YOLO26s | no disponible | 640 px | 80,14 | 47,35 | 0,85 | no disponible |

RF-DETR Medium obtiene el mayor mAP@50 del zoo, con una latencia superior a YOLO26m y YOLO26s; en cambio, YOLO26m supera a este modelo en mAP@50-95 (49,57 frente a 47,49) y en precision (90,01 frente a 87,01). Las latencias de YOLO no incluyen NMS.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `swimmer` y `boat` concentran aproximadamente el 87 % de las cajas de entrenamiento; `life_saving_appliances` (1,60 %) se evalua sobre muy pocos ejemplos, por lo que su rendimiento es menos fiable (mAP@50-95 de 25,24).
- Objetos pequenos: alrededor del 79 % de las cajas ocupan menos del 0,1 % del area de la imagen; nadadores y boyas son objetivos de bajo contraste sobre agua.
- Sin etiquetas publicas del split de test oficial: las metricas son sobre `valid` y no son directamente comparables con el leaderboard oficial de SeaDronesSee, que evalua contra el test reservado mediante su servidor.
- Generalizacion no probada: el modelo es especifico de busqueda y salvamento maritimo con drones; no se ha validado en escenas aereas no maritimas, otras condiciones de agua o iluminacion, ni altitudes fuera del rango del dataset.
- Riesgo de falsos positivos y negativos en condiciones de agua, reflejos o mala visibilidad no representadas en el conjunto; no se publican curvas de calibracion ni umbrales recomendados para produccion (la model card usa 0,25 en el ejemplo de inferencia y confianza optima de F1 para precision/recall).
- Precision y recall siguen la convencion de mejor F1 de cada framework, lo que dificulta la comparacion directa con otras familias.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft; conviene revisar tambien las condiciones del dataset SeaDronesSee para el uso de datos derivados.
- Los pesos son de la epoca 123 de un plan de 500: no se documenta si un entrenamiento mas largo mejora los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-medium
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- DetectionBench (receta y evaluacion): https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper SeaDronesSee: https://arxiv.org/abs/2105.01922
- Paper DINOv2: https://arxiv.org/abs/2304.07193
