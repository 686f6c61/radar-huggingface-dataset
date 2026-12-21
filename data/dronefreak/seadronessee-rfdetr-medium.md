# dronefreak/seadronessee-rfdetr-medium

## Resumen

`dronefreak/seadronessee-rfdetr-medium` es un modelo de deteccion de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) de Roboflow, afinado por el usuario `dronefreak` sobre el conjunto de datos SeaDronesSee, un benchmark maritimo de vision por computador orientado a la deteccion de personas y embarcaciones en mar abierto desde drones (UAV). El modelo resuelve la tarea de localizar y clasificar cinco clases: nadador (`swimmer`), barco (`boat`), moto de agua (`jetski`), equipamiento de salvamento (`life_saving_appliances`) y boya (`buoy`).

Se trata de un detector en tiempo real con 33,7 millones de parametros, derivado del checkpoint `Roboflow/rf-detr-medium` y entrenado con la receta de DetectionBench. Su relevancia actual radica en que aplica un transformer de deteccion moderno a un escenario de busqueda y salvamento maritimo donde predominan objetos pequenos y de bajo contraste, un caso historicamente dominado por detectores tipo YOLO. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en PyTorch `.pth`; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best_total.pth`); el repo declara `safetensors` en metadatos |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer con backbone DINOv2, disenado para deteccion en tiempo real y presentado en ICLR 2026. El modelo parte del checkpoint preentrenado `Roboflow/rf-detr-medium` y se afina sobre SeaDronesSee con la receta de DetectionBench: 500 epocas planificadas con parada temprana en la epoca 123 (paciencia 100), batch de 5, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. La evaluacion se realiza sobre el split `valid` a 576 px con las metricas de Supervision mAP, y la precision/recall se calculan en el umbral de confianza que maximiza F1 con IoU 0,5.

El conjunto de datos presenta un desequilibrio de clases severo: `swimmer` (64,22 %) y `boat` (22,55 %) concentran aproximadamente el 87 % de las cajas anotadas en entrenamiento, mientras que `life_saving_appliances` (1,60 %) es una clase rara. Ademas, cerca del 79 % de las cajas cubren menos del 0,1 % del area de la imagen, lo que convierte el problema en un caso de deteccion de objetos pequenos de bajo contraste sobre agua.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas en cinco clases: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`.
- Inferencia en tiempo real: arquitectura RF-DETR pensada para deteccion de baja latencia.
- Deteccion de objetos pequenos: entrenado sobre un dataset donde el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen.
- Uso directo mediante la libreria `rfdetr` con el metodo `predict(image, threshold=...)`.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Busqueda y salvamento maritimo desde drones: el modelo localiza nadadores y embarcaciones en mar abierto a partir de imagenes capturadas desde altura, con una ventana de deteccion adaptada a objetos pequenos y bajo contraste.
- Vigilancia costera automatizada: integrado en un pipeline de drones o camaras fijas para detectar barcos, motos de agua y boyas en tiempo real y generar alertas.
- Monitorizacion de zonas de bano: deteccion de nadadores para estimar ocupacion y apoyar protocolos de seguridad.
- Gestion de trafico nautico: conteo y localizacion de embarcaciones y motos de agua en puertos o zonas de navegacion.
- Localizacion de equipamiento de salvamento y boyas: aunque la clase `life_saving_appliances` es rara en entrenamiento (1,60 %), el modelo puede apoyar la cartografia de elementos de senalizacion.
- Investigacion en vision aerea: como baseline reproducible (receta DetectionBench, semilla 42) para comparar detectores YOLO frente a transformers en escenarios maritimos.
- Analisis post-mision: procesado por lotes de grabaciones de UAV para generar inventarios de detecciones y revisar incidentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `valid` de SeaDronesSee a 576 px:

| Metrica | Valor |
|---|---:|
| mAP@50 | 83,47 % |
| mAP@50-95 | 47,49 % |
| Precision (mejor F1, IoU 0,5) | 87,01 % |
| Recall (mejor F1, IoU 0,5) | 83,33 % |
| Parametros | 33,7 M |
| FLOPs | no disponible |

Comparativa del zoo SeaDronesSee (misma receta DetectionBench, split `valid`):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| **RF-DETR Medium** | **83,47** | **47,49** | **87,01** | **83,33** |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 |
| YOLO26s | 80,14 | 47,35 | 88,5 | 77,51 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 |
| YOLOv8m | 62,08 | 34,41 | 77,3 | 61,01 |

Resultados por clase (RF-DETR Medium):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 76,06 | 30,44 |
| boat | 95,71 | 69,35 |
| jetski | 93,55 | 64,16 |
| life_saving_appliances | 70,55 | 25,24 |
| buoy | 81,49 | 48,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,7 M de parametros y pesos en `float32` el modelo ocupa en torno a 135 MB, por lo que la inferencia a 576 px cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: no documentadas por el autor. Dado el tamano y el caracter en tiempo real de RF-DETR, cabria esperar buen rendimiento en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100, aunque no se publican cifras de latencia ni throughput.
- Cabe en GPU de consumo: si, por el tamano del modelo (0,3 GB de repositorio, 33,7 M de parametros).
- Opciones de despliegue: libreria `rfdetr` (PyTorch) y descarga de pesos via `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| RF-DETR Medium (este) | 33,7 M | no aplica | 83,47 | 47,49 | Apache 2.0 | Hugging Face |
| YOLO26m | no disponible | no aplica | 82,38 | 49,57 | no disponible | zoo SeaDronesSee |
| RF-DETR Small | no disponible | no aplica | 80,97 | 45,31 | Apache 2.0 (base) | Hugging Face |
| YOLO11x | no disponible | no aplica | 74,82 | 45,56 | no disponible | zoo SeaDronesSee |

RF-DETR Medium lidera en mAP@50 y recall del zoo, mientras que YOLO26m obtiene mejor mAP@50-95 (49,57 frente a 47,49) y mayor precision (90,01 frente a 87,01). RF-DETR Small queda 2,5 puntos por debajo en mAP@50 con un modelo presumiblemente mas ligero.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `swimmer` y `boat` suponen cerca del 87 % de las cajas; `life_saving_appliances` (1,60 %) se evalua sobre muy pocos ejemplos, por lo que su rendimiento es menos fiable.
- Objetos pequenos: el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen; el rendimiento puede degradarse con resoluciones menores a 576 px.
- Sin etiquetas publicas del split `test`: la evaluacion se hace sobre `valid`, por lo que los numeros no son directamente comparables con el leaderboard oficial de SeaDronesSee.
- Generalizacion no probada: no se ha validado en escenas aereas no maritimas, otras condiciones de agua o iluminacion, ni altitudes fuera del rango del dataset.
- Modelo de vision sin capacidades linguisticas ni de razonamiento; no apto para tareas de texto.
- Riesgo de falsos positivos y negativos en condiciones de bajo contraste, reflejos o agua agitada, no cuantificado en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- Resultados de benchmarks declarados por el autor y marcados como no verificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-medium
- Dataset SeaDronesSee: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper SeaDronesSee (arXiv 2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
