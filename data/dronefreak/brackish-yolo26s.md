# dronefreak/brackish-yolo26s

## Resumen

Brackish YOLO26s es un modelo de deteccion de objetos derivado de Ultralytics YOLO26 (variante small) y ajustado mediante fine-tuning sobre el conjunto de datos Brackish Underwater, una coleccion de imagenes subacuaticas capturadas en agua salobre. Lo desarrolla el usuario dronefreak y se publica en Hugging Face dentro de una coleccion mas amplia de modelos de deteccion subacuatica evaluados con el framework DetectionBench. El modelo resuelve la deteccion de fauna marina (cangrejos, peces, medusas, gambas, peces pequenos y estrellas de mar) en imagenes de 640 px con un coste computacional muy bajo.

Con aproximadamente 10 millones de parametros y un coste de 22,8 GFLOPs a 640 px, el modelo esta disenado para inferencia en tiempo real: en una RTX 4070 SUPER con TensorRT bf16 alcanza 0,86 ms por imagen (1157 FPS) sin necesidad de NMS. Su relevancia actual radica en que demuestra que un detector de ~10M de parametros puede superar el 99% de mAP@50 en un dominio especifico como la monitorizacion submarina, con una licencia AGPL-3.0 y pesos en safetensors/Ultralytics.

Es importante advertir que el entrenamiento y la evaluacion se realizaron sobre un unico conjunto de datos de una sola ubicacion (camara fija a 9 m de profundidad en el puente de Limfjords, Dinamarca), por lo que la generalizacion a otros entornos no ha sido validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), red convolucional de deteccion de objetos de una etapa |
| Parametros totales | 9.990.492 (aprox. 10,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (pesos en safetensors/Ultralytics; el autor reporta latencia con TensorRT bf16) |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors / Ultralytics (best.pt), libreria `ultralytics` |
| Tarea | object-detection (deteccion de objetos) |
| Coste computacional | 22,8 GFLOPs a 640 px |
| Clases | crab, fish, jellyfish, shrimp, small_fish, starfish |
| Modelo base | Ultralytics/YOLO26 |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26 en su variante small, un detector de objetos de una etapa basado en redes convolucionales y disenado para inferencia en tiempo real. Segun la citacion incluida en la model card, YOLO26 se describe como un conjunto de modelos de vision unificados y end-to-end ("Unified Real-Time End-to-End Vision Models", arXiv:2606.03748). Una caracteristica destacada es que el modelo no requiere NMS (supresion de no maximos) en inferencia, segun indica el autor, lo que reduce la latencia de extremo a extremo.

El fine-tuning se realizo con el recetario de DetectionBench sobre el dataset Brackish Underwater: 500 epocas con paciencia 100, batch de 32, resolucion de 640 px (modo auto), learning rate de 0,001 y semilla 0. El dataset original procede de la publicacion de Pedersen et al. (CVPR Workshops, 2019), "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility", que capturo video submarino en agua salobre en el puente de Limfjords (Dinamarca). Los datos fueron convertidos a formato YOLO mediante una exportacion de terceros (Roboflow), no directamente desde la version original de video anotada, y las imagenes se redimensionaron previamente a 1920x1080.

El conjunto presenta un desequilibrio de clases severo: cangrejos (34,6%) y peces pequenos (30,4%) representan aproximadamente dos tercios de todas las cajas anotadas del split de entrenamiento, mientras que gambas (1,46%) y medusas (1,82%) son clases raras. Ademas, aproximadamente el 15% de las imagenes no contienen objetos anotados (marcos solo de fondo, disenados asi dentro del esquema de visibilidad variable del dataset). La captura es de una sola ubicacion y una sola camara fija a 9 metros de profundidad, con agua salobre; la generalizacion a otras camaras, localizaciones o tipos de agua (marina o dulce) no ha sido probada.

## Capacidades

- Deteccion de objetos en imagenes subacuaticas de agua salobre, con seis clases: crab, fish, jellyfish, shrimp, small_fish y starfish.
- Inferencia en tiempo real end-to-end sin NMS (segun el autor), adecuada para procesar flujos de video o secuencias de camaras subacuaticas.
- Alto rendimiento en deteccion de cangrejos y estrellas de mar (mAP@50-95 de 94,53 y 99,4 respectivamente).
- Capacidad de manejar imagenes con visibilidad variable (incluye marcos sin objetos anotados).
- Integracion directa con la libreria Ultralytics mediante `YOLO` y descarga desde Hugging Face.
- No dispone de capacidades linguisticas, de razonamiento, de generacion de codigo, de tool calling, de agentes ni multimodales mas alla de la vision (deteccion). No es un modelo de lenguaje.

## Casos de uso

- Monitorizacion de fauna subacuatica en acuicultura o granjas marinas: la camara sumergida alimenta al modelo a 640 px con inferencia por debajo del milisegundo, permitiendo conteo continuo de cangrejos, peces y gambas en jaulas o tanques con agua salobre.
- Brasil (salvamento marino): procesado automatico de video de camaras fijas para detectar medusas y estrellas de mar, dado su rendimiento (mAP@50-95 de 75,73 y 99,4 respectivamente) y su capacidad para procesar flujos de video en tiempo real.
- Investigacion ecologica en estuarios y agua salobre: el modelo permite etiquetar automaticamente fotogramas de estudios de biodiversidad, reduciendo el trabajo manual de anotacion para el equipo cientifico.
- Vigilancia de infraestructuras subacuaticas (pilares de puentes, tuberias): el detector puede integrarse en un pipeline de camara fija para identificar la presencia de organismos en zonas con visibilidad variable.
- Sistemas de conteo de peces y gambas en granjas de acuicultura: la deteccion de `shrimp` y `small_fish` (aunque con clases minoritarias) permite estimar biomasa o densidad por fotograma.
- Prototipado de vigilancia marina embebida: al tener 10,0 M de parametros y 22,8 GFLOPs, el modelo puede ejecutarse en GPUs de consumo o en dispositivos Jetson con TensorRT bf16, sirviendo como base para pruebas piloto de bajo coste.
- Generacion de etiquetas sinteticas para refinar otros modelos: puede usarse como detector de preetiquetado en un pipeline de destilacion o de anotacion asistida para nuevas colecciones de imagenes subacuaticas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test del dataset Brackish Underwater (640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall medidos en el mejor F1). No estan verificados por un tercero (`verified: false`).

| Metrica | Valor |
|---|---|
| mAP@50 | 99,1 |
| mAP@50-95 | 85,77 |
| Precision | 99,45 |
| Recall | 97,83 |
| Latencia | 0,86 ms (1157 FPS) |
| Parametros | 10,0 M |
| FLOPs | 22,8 B @ 640 px |
| Precision de calculo | TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

Comparativa del propio autor con otros modelos del zoo sobre el mismo conjunto y recetario:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLOv8s | 99,3 | 85,65 | 99,36 | 98,53 | 0,79 |
| YOLOv8m | 99,19 | 86,04 | 98,69 | 98,71 | 1,93 |
| **YOLO26s (este modelo)** | **99,1** | **85,77** | **99,45** | **97,83** | **0,86** |
| YOLO26n | 98,95 | 83,66 | 98,17 | 97,23 | 0,53 |
| YOLO11x | 98,89 | 86,3 | 98,84 | 98,25 | 4,32 |
| YOLO11n | 98,87 | 83,27 | 98,76 | 96,69 | 0,47 |
| YOLO26m | 98,74 | 85,93 | 98,74 | 97,32 | 1,73 |
| YOLOv8n | 98,41 | 83,01 | 99,51 | 96,95 | 0,44 |

Por clase (test split):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crab | 99,5 | 94,53 |
| fish | 99,44 | 90,17 |
| jellyfish | 97,76 | 75,73 |
| shrimp | 99,5 | 78,22 |
| small_fish | 98,88 | 76,55 |
| starfish | 99,5 | 99,4 |

## Requisitos de hardware

- Parametros: 9,99 M, lo que supone un peso aproximado de 40 MB en fp32, ~20 MB en fp16/bf16 y ~10 MB en int8; el tamano del repositorio en Hugging Face es de 0,0 GB.
- VRAM estimada: para inferencia en 640 px con batch 1 en fp16/bf16, del orden de 1-2 GB incluyendo activaciones del modelo small; muy por debajo de lo que ofrece cualquier GPU de consumo actual. No hay cifras oficiales de VRAM publicadas por el autor, por lo que son estimaciones basadas en el tamano del modelo.
- GPU recomendadas: el autor reporta mediciones con TensorRT bf16 sobre una RTX 4070 SUPER (0,86 ms, 1157 FPS). Cualquier GPU NVIDIA con soporte TensorRT (RTX 30/40 series, A10, L4, A100, H100) es adecuada. En GPU consumer cabe con holgura; tambien puede ejecutarse en Jetson (Nano, Orin) en bf16 o int8.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a TensorRT (bf16, como en las mediciones del autor), ONNX Runtime, y despliegue en Triton o TorchScript segun la documentacion de Ultralytics; `vLLM`, `llama.cpp` o `Ollama` no aplican por no ser modelos de lenguaje.
- Latencia y throughput: 0,86 ms por imagen a 640 px con TensorRT bf16 en RTX 4070 SUPER, batch 1, sin NMS, lo que equivale a 1157 FPS en condiciones ideales de este benchmark; en PyTorch el autor indica que la precision se midio en PyTorch pero no en el motor bf16, sin dar latencias de PyTorch.

## Comparativa con modelos similares

Se comparan las alternativas en el mismo dominio (deteccion de fauna subacuatica en Brackish Underwater) segun los datos del zoo del autor. Los parametros exactos no se publican para todos, por lo que se muestra lo disponible.

| Modelo | Familia | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Brackish YOLO26s (este) | YOLO26 | 10,0 M | 99,1 | 85,77 | AGPL-3.0 | Hugging Face `dronefreak/brackish-yolo26s` |
| Brackish YOLOv8s | YOLOv8 | no disponible | 99,3 | 85,65 | AGPL-3.0 (Ultralytics) | modelo del zoo DetectionBench |
| Brackish YOLO11x | YOLO11 | no disponible | 98,89 | 86,3 | AGPL-3.0 (Ultralytics) | modelo del zoo DetectionBench |
| Brackish YOLO26n | YOLO26 | no disponible | 98,95 | 83,66 | AGPL-3.0 | modelo del zoo DetectionBench |
| Brackish YOLO11n | YOLO11 | no disponible | 98,87 | 83,27 | AGPL-3.0 | modelo del zoo DetectionBench |

Observaciones: YOLO11x logra el mayor mAP@50-95 (86,3) pero con latencia 5 veces mayor (4,32 ms frente a 0,86 ms). YOLOv8s obtiene 99,3 de mAP@50 frente a 99,1 de este modelo, con una latencia ligeramente inferior (0,79 ms). YOLO26s se situa en un punto intermedio: alta precision, latencia submilisegundo y ausencia de NMS.

## Limitaciones y advertencias

- Generalizacion no validada: el dataset procede de una unica ubicacion (camara fija en el puente de Limfjords, Dinamarca) a 9 m de profundidad y en agua salobre; el rendimiento en otras camaras, localizaciones, profundidades o tipos de agua (marina, dulce) no ha sido probado y podria degradarse notablemente.
- Desequilibrio de clases severo: `crab` (34,6%) y `small_fish` (30,4%) dominan el conjunto de entrenamiento; `shrimp` (1,46%) y `jellyfish` (1,82%) son minoritarias y su rendimiento se mide sobre pocos ejemplos. Los mAP@50-95 de `jellyfish` (75,73) y `small_fish` (76,55) son sensiblemente inferiores al resto, lo que refleja esta limitacion.
- Aproximadamente el 15% de las imagenes no contienen objetos anotados (marcos solo de fondo); si se aplica el modelo fuera de este dominio, puede haber falsos positivos al estar acostumbrado a un fondo sin objetos como parte del dato.
- Procedencia en dos saltos: los datos se convirtieron a formato YOLO mediante una exportacion de terceros (Roboflow) y se redimensionaron a 1920x1080; esto puede introducir artefactos o perdida de informacion respecto a la version original anotada.
- Riesgo de alucinacion: como todo detector de objetos, el modelo puede producir cajas espurias o etiquetas erroneas en imagenes fuera de distribucion o con baja visibilidad; los falsos positivos en aplicaciones reales deben filtrarse por umbral de confianza.
- Licencia AGPL-3.0 en el modelo y CC BY-SA 4.0 en el dataset: la AGPL-3.0 tiene efectos copyleft fuertes; el uso comercial o la integracion en productos/servicios puede requerir revisar obligaciones de distribucion de codigo fuente. El dataset exige atribucion y compartir igual, lo que afecta a la redistribucion de derivados.
- Los resultados de benchmarks son declarados por el autor y no estan verificados por terceros; la medicion de precision se realizo en PyTorch, no en el motor TensorRT bf16, por lo que las latencias y la precision provienen de configuraciones distintas.
- Sin informacion sobre cuantizaciones int8/fp8 oficiales ni sobre rendimiento en dominios distintos a Brackish; el despliegue en produccion deberia ir acompanado de una evaluacion local sobre datos propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/brackish-yolo26s
- Dataset Brackish Underwater: https://huggingface.co/datasets/dronefreak/Brackish
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper del modelo base YOLO26: https://arxiv.org/abs/2606.03748
- Paper del dataset Brackish (Pedersen et al., CVPR Workshops 2019): "Detection of Marine Animals in a New Underwater Dataset with Varying Visibility" (referencia en la model card; no se incluye URL directa en la informacion proporcionada)
