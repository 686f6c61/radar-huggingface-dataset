# dronefreak/seadronessee-rfdetr-nano

## Resumen

SeaDronesSee RF-DETR Nano es un modelo de deteccion de objetos ajustado por el usuario dronefreak a partir de la arquitectura RF-DETR Nano de Roboflow, especializado en escenas aereas maritimas captadas desde drones. Detecta cinco clases: nadadores (`swimmer`), embarcaciones (`boat`), motos de agua (`jetski`), elementos de salvamento (`life_saving_appliances`) y boyas (`buoy`). El modelo resuelve el problema de localizar personas y objetos pequenos en mar abierto, un caso de uso critico en busqueda y rescate (SAR) con UAV.

Se trata de un detector en tiempo real de tipo transformer (DETR) con 30,5 millones de parametros, entrenado sobre el dataset SeaDronesSee a resolucion de 384 px. Segun las metricas declaradas por el autor, alcanza 72,38 de mAP@50 y 39,83 de mAP@50-95 sobre el split de validacion, lo que lo situa en la misma liga que detectores YOLO de tamano nano (YOLO11n, YOLOv8n) en este dominio concreto.

Su relevancia actual radica en que demuestra un flujo reproducible de fine-tuning de detectores modernos para dominios aereos maritimos, con pesos publicados en formato PyTorch (`.pth`) y una receta de entrenamiento documentada. Es un modelo pequeno, desplegable en hardware modesto, pensado para integracion en pipelines de vision por computador embarcados o en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector transformer tipo DETR, base Roboflow/rf-detr-nano) |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pth`; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (tarea de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), fichero `checkpoint_best_total.pth`; repo en safetensors segun tags, pero la carga documentada usa `.pth` |
| Resolucion de entrada | 384 px (usada en entrenamiento y evaluacion) |
| FLOPs | no disponible |
| Clases detectadas | swimmer, boat, jetski, life_saving_appliances, buoy |
| Libreria | rfdetr |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de RF-DETR Nano de Roboflow, un detector de objetos en tiempo real basado en transformer con backbone derivado de DINOv2 (segun las citas de la model card). RF-DETR emplea un enfoque DETR con consultas de objeto y decodificacion end-to-end, disenado para ofrecer precision competitiva frente a detectores YOLO manteniendo latencias de tiempo real. El modelo base se ha ajustado (fine-tuning) sobre el dataset SeaDronesSee.

El entrenamiento se realizo con la receta de DetectionBench: 500 epocas configuradas (detenido en la epoca 175), paciencia de 100, batch size 7, resolucion de 384 px, optimizador AdamW con learning rate 0,0001 y semilla 42. No se detalla en la informacion disponible el numero total de tokens ni el volumen exacto de imagenes del dataset, aunque la model card senala que el conjunto presenta un fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) concentran cerca del 87 % de las cajas anotadas, mientras que `life_saving_appliances` apenas representa el 1,60 %. Ademas, aproximadamente el 79 % de las cajas cubren menos del 0,1 % del area de la imagen, lo que indica un dominio con predominio de objetos pequenos y de bajo contraste sobre agua.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas captadas desde drones (UAV).
- Localizacion y clasificacion de cinco clases especificas: nadadores, embarcaciones, motos de agua, elementos de salvamento y boyas.
- Deteccion de objetos pequenos y de bajo contraste sobre superficies de agua.
- Inferencia en tiempo real gracias al diseno ligero (30,5 M de parametros) y a la resolucion de 384 px.
- API de prediccion sencilla mediante la libreria `rfdetr` (`model.predict(..., threshold=...)`).
- No dispone de capacidades de generacion de texto, razonamiento simbolico, tool calling, agentes ni procesamiento de lenguaje natural: es un modelo exclusivamente de vision por computador.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y elementos de salvamento en imagenes aereas, permitiendo a un UAV identificar personas en el agua durante operaciones SAR. Su entrenamiento especifico en SeaDronesSee y su capacidad para objetos pequenos lo hacen adecuado para este escenario.
- Vigilancia costera y control de fronteras: deteccion de embarcaciones y motos de agua en zonas de agua abierta para monitorizacion de trafico maritimo o alerta temprana.
- Seguridad en playas y zonas de bano: identificacion de nadadores y boyas para sistemas de vigilancia automatica que alerten de personas fuera de zonas delimitadas.
- Analisis de imagenes de drones en post-procesado: integracion del detector en pipelines de procesamiento por lotes para anotar y clasificar grandes volumenes de capturas aereas de operaciones maritimas.
- Monitorizacion medioambiental y de infraestructuras marinas: localizacion de boyas y embarcaciones en campanas de muestreo o inspeccion.
- Prototipado rapido en investigacion de vision aerea: punto de partida con pesos ya ajustados y receta reproducible para experimentar con tecnicas de deteccion de objetos pequenos en dominios maritimos.
- Despliegue en hardware embarcado: por su bajo numero de parametros y resolucion moderada, puede ejecutarse en plataformas con GPU de gama media o en sistemas de borde, siempre que se valide la latencia en el hardware objetivo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de validacion de SeaDronesSee a 384 px (metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados de forma independiente (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 72,38 % |
| mAP@50-95 | 39,83 % |
| Precision | 81,37 % |
| Recall | 74,08 % |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| swimmer | 64,81 | 22,55 |
| boat | 93,44 | 65,44 |
| jetski | 91,41 | 57,52 |
| life_saving_appliances | 43,20 | 14,53 |
| buoy | 69,06 | 39,14 |

Comparativa dentro del zoo SeaDronesSee del mismo autor (misma receta DetectionBench, split de validacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 |
| **RF-DETR Nano** | **72,38** | **39,83** | **81,37** | **74,08** |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 30,5 M de parametros y entrada de 384 px, el modelo es ligero, pero no se documentan cifras de memoria.
- GPU recomendadas: no disponible. Por tamano, es plausible su ejecucion en GPUs de consumo, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma explicita; el tamano reducido del modelo sugiere que si, pero debe validarse en el hardware concreto.
- Opciones de despliegue: inferencia via libreria `rfdetr` en Python (documentada). No se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo SeaDronesSee evaluadas con la misma receta (datos del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Nano (este) | 30,5 M | 72,38 | 39,83 | Apache 2.0 | Hugging Face (dronefreak) |
| RF-DETR Small | no disponible | 80,97 | 45,31 | no disponible | zoo SeaDronesSee del autor |
| YOLO11n | no disponible | 69,93 | 40,41 | no disponible | zoo SeaDronesSee del autor |
| YOLOv8n | no disponible | 69,22 | 40,35 | no disponible | zoo SeaDronesSee del autor |

Frente a YOLO11n y YOLOv8n, RF-DETR Nano obtiene mayor mAP@50 (72,38 frente a 69,93 y 69,22) pero menor mAP@50-95 (39,83 frente a 40,41 y 40,35), lo que indica mejor localizacion a IoU laxos pero menor precision en cajas mas estrictas. Frente a variantes mayores (RF-DETR Small, YOLO26s/m), el rendimiento es inferior, como es esperable por el menor tamano. No se dispone de datos de parametros ni licencias de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases en el entrenamiento: `swimmer` y `boat` dominan el dataset, y `life_saving_appliances` es muy minoritaria (1,60 %), por lo que su rendimiento (mAP@50 de 43,20) se mide sobre pocos ejemplos y es menos fiable.
- Predominio de objetos pequenos: cerca del 79 % de las cajas ocupan menos del 0,1 % del area de imagen; el rendimiento en objetos mas grandes o en otras escalas no esta garantizado.
- Evaluacion sobre el split de validacion, no sobre el test oficial: el test de SeaDronesSee es un conjunto retenido sin etiquetas publicas, por lo que las cifras no son directamente comparables con el leaderboard oficial.
- Generalizacion no validada fuera del dominio maritimo aereo: escenas aereas no maritimas, otras condiciones de iluminacion, otros tipos de agua o altitudes fuera del rango del dataset no han sido probadas.
- Riesgo de falsos positivos y negativos en condiciones de bajo contraste sobre agua, especialmente en nadadores y boyas.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no obstante, el modelo base y el dataset tienen sus propias condiciones que conviene revisar.
- Metricas no verificadas de forma independiente (`verified: false` en el model-index); deben tratarse como declaraciones del autor.
- No es un modelo multimodal ni de lenguaje: no admite prompts textuales ni razonamiento; solo devuelve detecciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-nano
- Dataset SeaDronesSee (Hugging Face): https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Nano: https://huggingface.co/Roboflow/rf-detr-nano
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv): https://arxiv.org/abs/2304.07193
