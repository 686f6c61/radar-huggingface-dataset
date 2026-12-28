# dronefreak/seadronessee-rfdetr-nano

## Resumen
RF-DETR Nano Finetuned on SeaDronesSee es un modelo de deteccion de objetos en tiempo real, ajustado especificamente para escenas maritimas captadas desde drones. Lo desarrolla el usuario `dronefreak` sobre la base `Roboflow/rf-detr-nano` y ha sido entrenado sobre el conjunto de datos SeaDronesSee, un benchmark orientado a la deteccion de personas en agua abierta para labores de busqueda y rescate. El problema que resuelve es la localizacion fiable de nadadores, embarcaciones, motos de agua, boyas y dispositivos de salvamento en imagenes aereas tomadas desde altitud, donde los objetivos ocupan muy pocos pixeles y presentan poco contraste frente al agua.

El modelo sigue la arquitectura RF-DETR (Real-Time Detection Transformer), una familia de detectores tipo DETR de Roboflow que combina un backbone basado en DINOv2 con un decoder de transformers, y que prescinde de la supresion no maxima (NMS) gracias a la prediccion directa de conjuntos de puntos. La variante Nano es la de menor coste computacional de la familia, con 30,5 millones de parametros, y se entrenó a 384 px sobre el split `valid` del dataset. En la evaluacion declarada por el autor obtiene un mAP@50 de 72,38 % y un mAP@50-95 de 39,83 %, con una latencia declarada de 1,20 ms (830 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia ahora reside en que las tareas de vigilancia maritima con UAV exigen detectores rapidos y ligeros que puedan ejecutarse a bordo o en infraestructura de borde, y este modelo se publica con una receta reproducible (DetectionBench), comparativas frente a YOLO11, YOLO26 y YOLOv8, y licencia Apache-2.0 que permite uso comercial. La tarjeta de modelo reconoce limitaciones de equilibrio de clases y de generalizacion fuera del dominio maritimo probado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector transformer tipo DETR con backbone DINOv2 y decoder transformer, sin NMS); variante Nano de la familia RF-DETR |
| Parametros totales | 30,5 M (referido al modelo, segun model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de inferencia 384 px en la evaluacion publicada) |
| Tipos de cuantizacion | TensorRT bf16 (medicion declarada por el autor); no se listan otras cuantizaciones |
| Idiomas soportados | no disponible (tarea de deteccion visual, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (identificador de la libreria `rfdetr`); la model card menciona descarga de `checkpoint_best_total.pth` |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Roboflow/rf-detr-nano |
| Pipeline | object-detection |
| Libreria | rfdetr |

## Arquitectura y entrenamiento
RF-DETR es una arquitectura de deteccion de objetos basada en transformers (DETR) que combina un backbone DINOv2 con un decoder transformer y que predice directamente conjuntos de cajas y clases, sin necesidad de NMS. La variante Nano es la mas ligera de la familia y esta pensada para inferencia en tiempo real en entornos con recursos limitados. El modelo es un ajuste fino (finetune) del checkpoint `Roboflow/rf-detr-nano` sobre el conjunto SeaDronesSee.

El entrenamiento se realizo con DetectionBench y la receta publicada indica: 500 epocas planificadas (detenido en la epoca 175), paciencia 100, batch de 7, resolucion de 384 px, optimizador AdamW con learning rate 0,0001 y semilla 42. La model card no detalla si hubo RLHF/DPO (no aplica en un detector) ni composicion exacta del dataset, pero si advierte de un fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) suman en torno al 87 % de las cajas anotadas del conjunto de entrenamiento, frente a `life_saving_appliances` (1,60 %). Aproximadamente el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen, lo que confirma el caracter de objetos pequenos y de bajo contraste tipico de la vision aerea maritima.

## Capacidades
- Deteccion de objetos en imagenes aereas maritimas: nadadores (`swimmer`), embarcaciones (`boat`), motos de agua (`jetski`), dispositivos de salvamento (`life_saving_appliances`) y boyas (`buoy`).
- Deteccion sin NMS: prediccion directa de conjuntos de cajas y clases, simplificando el post-procesado.
- Inferencia a 384 px con latencia declarada de 1,20 ms (830 FPS) en TensorRT bf16 sobre RTX 4070 SUPER, en batch 1.
- Integracion con la libreria `rfdetr` mediante `RFDETRNano` y funcion `predict(image, threshold=0.25)`.
- Peso reducido (30,5 M de parametros, 0,2 GB de repositorio), adecuado para entornos de borde y UAV.
- No dispone de capacidades textuales, multimodales conversacionales, tool calling ni de agentes: es un detector visual.
- Capacidades multilingues: no aplicables (salida etiquetada por clases en ingles del dataset).

## Casos de uso
- Busqueda y rescate en mar abierto: el modelo detecta nadadores y dispositivos de salvamento en imagenes tomadas desde un dron, cuyo dominio coincide con SeaDronesSee; su latencia y peso permiten procesar video en borde sobre la propia aeronave o en estaciones de tierra.
- Vigilancia maritima desde UAV: localizacion de embarcaciones y motos de agua en trayectos costeros; el modelo alcanza mAP@50 de 93,44 en `boat` y 91,41 en `jetski`, los dos objetivos mas faciles del dataset.
- Seguridad en playas y zonas de bano: monitorizacion automatizada de nadadores, apoyandose en su recall del 74,08 % a umbral de F1 sobre la validacion, aunque conviene combinarlo con un umbral conservador para reducir falsos negativos.
- Monitorizacion de embalses y puertos deportivos: deteccion de boyas y embarcaciones mediante la clase `buoy` (mAP@50 de 69,06) y `boat`; el modelo puede alimentar un sistema de conteo o alerta.
- Investigacion sobre deteccion de objetos pequenos: el modelo proporciona una linea base reproducible (receta DetectionBench, semilla 42, mismas metricas) frente a YOLO11n, YOLOv8n y YOLO26s.
- Integracion en pipelines de video en tiempo real: al prescindir de NMS y alcanzar 830 FPS en TensorRT bf16, puede encadenarse a un tracker (por ejemplo, ByteTrack) para seguimiento de objetivos maritimos.
- Despliegue en hardware de borde: modelos de 30,5 M y 0,2 GB son candidatos razonables para GPU integradas en el dron, siempre que la cuantizacion y latencia se validen en ese hardware.
- Experimentacion docente o prototipado: facil de cargar con `rfdetr` y `huggingface_hub.hf_hub_download`, permite montar demos de deteccion aerea en pocas lineas.

## Benchmarks y rendimiento
Resultados declarados por el autor en el `model-index` de la model card, sobre el split de validacion de SeaDronesSee a 384 px (metricas de Supervision; precision y recall al umbral de confianza que maximiza F1, IoU 0,5). No estan verificados por un evaluador independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 72,38 |
| mAP@50-95 | 39,83 |
| Precision | 81,37 |
| Recall | 74,08 |
| Parametros | 30,5 M |
| FLOPs | no disponible |
| Latencia | 1,20 ms (830 FPS) |

Comparativa publicada en el zoo de SeaDronesSee (mismo reparto de validacion, mismo recipe; latencias TensorRT bf16 en RTX 4070 SUPER, batch 1; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px; sin NMS en YOLOv8/YOLO11):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83,47 | 47,49 | 87,01 | 83,33 | 2,20 |
| YOLO26m | 82,38 | 49,57 | 90,01 | 81,18 | 1,73 |
| RF-DETR Small | 80,97 | 45,31 | 85,68 | 80,16 | 1,63 |
| YOLO26s | 80,14 | 47,35 | 88,50 | 77,51 | 0,85 |
| YOLO11x | 74,82 | 45,56 | 87,37 | 72,46 | 4,32 |
| YOLOv8s | 72,94 | 43,05 | 84,52 | 71,25 | 0,79 |
| RF-DETR Nano | 72,38 | 39,83 | 81,37 | 74,08 | 1,20 |
| YOLO11n | 69,93 | 40,41 | 82,87 | 69,04 | 0,46 |
| YOLOv8n | 69,22 | 40,35 | 82,46 | 68,36 | 0,44 |
| YOLOv8m | 62,08 | 34,41 | 77,30 | 61,01 | 1,93 |

Resultados por clase declarados en la model card:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 64,81 | 22,55 |
| boat | 93,44 | 65,44 |
| jetski | 91,41 | 57,52 |
| life_saving_appliances | 43,20 | 14,53 |
| buoy | 69,06 | 39,14 |

Nota: la latencia se midio con TensorRT bf16 solo sobre la red (sin NMS), mientras que la precision se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como dato publicado; el modelo pesa 30,5 M de parametros y el repositorio ocupa 0,2 GB, por lo que en bf16/fp16 el checkpoint de pesos adicionales es muy reducido y cabe con holgura en GPU de consumo.
- GPU recomendadas: la referencia de latencia publicada es una RTX 4070 SUPER (1,20 ms, 830 FPS en TensorRT bf16); no se han publicado mediciones en A100, H100 ni en GPU integradas.
- GPU de consumo: cabe en cualquier GPU de consumo con TensorRT o PyTorch; la latencia real en otras tarjetas no esta publicada.
- Opciones de despliegue: `rfdetr` (PyTorch) segun la model card; TensorRT para inferencia de baja latencia; no se han documentado despliegues en vLLM, llama.cpp, Ollama ni TGI, ya que es un detector visual y no un modelo de lenguaje.
- Latencia y throughput: 1,20 ms y 830 FPS por inferencia individual en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red.
- Estado del arte de cuantizacion: solo bf16; no se han publicado resultados en INT8/FP8.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (SeaDronesSee val) | mAP@50-95 | Latencia (ms) | Licencia | Formato |
|---|---:|---:|---:|---:|---|---|
| RF-DETR Nano (este modelo) | 30,5 M | 72,38 | 39,83 | 1,20 | Apache-2.0 | safetensors / .pth |
| RF-DETR Small | no disponible | 80,97 | 45,31 | 1,63 | no disponible (no aplicable en esta ficha) | safetensors / .pth |
| YOLO26s | no disponible | 80,14 | 47,35 | 0,85 | no disponible | no disponible |
| YOLO11n | no disponible | 69,93 | 40,41 | 0,46 | no disponible | no disponible |
| YOLOv8n | no disponible | 69,22 | 40,35 | 0,44 | no disponible | no disponible |

Nota: las cifras de modelos alternativos proceden de la comparativa del propio autor y no se han verificado de forma independiente en esta ficha; sus datos de parametros, licencia y formato no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias
- Fuerte desequilibrio de clases: `swimmer` (64,22 %) y `boat` (22,55 %) dominan el conjunto, mientras que `life_saving_appliances` es minoritaria (1,60 %) y su rendimiento por clase (mAP@50 43,20) se mide sobre pocos ejemplos; la precision en clases raras es menos fiable.
- Objetos muy pequenos: el 79 % de las cajas ocupan menos del 0,1 % del area de la imagen; nadadores y boyas son pequenos y de bajo contraste, por lo que el mAP@50-95 cae al 39,83 %.
- Sin split de test publico con etiquetas: los resultados se reportan sobre `valid`; no son directamente comparables a envios al leaderboard oficial de SeaDronesSee.
- Generalizacion no probada fuera del dominio maritimo aereo de SeaDronesSee: otras condiciones de iluminacion, tipo de agua, altitud o escenas aereas no maritimas no han sido evaluadas.
- Riesgo de falsos negativos y falsos positivos: con recall de 74,08 % al umbral de F1, en contextos de busqueda y rescate un umbral alto podria perder objetivos; conviene calibrar el umbral para cada aplicacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se han publicado las condiciones de uso previstas por el autor ni la licencia de los pesos del modelo base (`Roboflow/rf-detr-nano`).
- No es un modelo de lenguaje: no soporta prompts, tool calling, agentes ni conversacion; su salida es exclusivamente cajas y clases.
- Las metricas de la model card no estan verificadas por terceros (`verified: false` en el `model-index`).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dronefreak/seadronessee-rfdetr-nano
- Dataset SeaDronesSee (Hugging Face): https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Paper SeaDronesSee (arXiv 2105.01922): https://arxiv.org/abs/2105.01922
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
- Documentacion de la libreria rfdetr: no disponible en los enlaces proporcionados
