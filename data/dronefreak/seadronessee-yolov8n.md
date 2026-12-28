# dronefreak/seadronessee-yolov8n

## Resumen

dronefreak/seadronessee-yolov8n es un modelo de deteccion de objetos basado en YOLOv8n (variante nano de Ultralytics) afinado por dronefreak sobre el conjunto de datos SeaDronesSee, un benchmark maritimo para la deteccion de personas y embarcaciones en mar abierto capturadas desde drones. El modelo resuelve la tarea de identificar nadadores, barcos, motos de agua, boyas y dispositivos de salvamento en imagenes aereas de escenarios de busqueda y rescate (SAR).

Con 3.022.223 parametros totales y unos 8.7 GFLOPs a 640 px, es un detector extremadamente ligero orientado a despliegue en tiempo real sobre drones o GPUs de consumo. La ficha se publico en agosto de 2026 y se actualizo en diciembre de 2026; suma 212 descargas en Hugging Face. Su interes actual radica en ofrecer una receta reproducible (DetectionBench) y una evaluacion homogenea dentro de una familia de modelos de deteccion para el mismo dataset, lo que permite comparar YOLOv8, YOLO11, YOLO26 y RF-DETR en igualdad de condiciones.

La licencia AGPL-3.0, heredada del framework Ultralytics, condiciona su uso comercial y es el principal caveat para adopcion en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector one-stage convolutional, framework Ultralytics) |
| Parametros totales | 3.022.223 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640 px segun entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (el autor reporta latencia con engine TensorRT bf16) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | agpl-3.0 |
| Formato de pesos | safetensors (tag del Hub), best.pt para Ultralytics/PyTorch |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos one-stage de tipo convolutional con estructura backbone-neck-head propia de la familia YOLOv8 de Ultralytics: el backbone extrae caracteristicas multiescala, el neck las fusiona y la cabeza predice cajas y clases en una pasada. La variante "n" (nano) es la mas pequena de la familia, con 3,2 M de parametros y aproximadamente 8,7 GFLOPs a 640 px, lo que la hace apta para inferencia embebida.

El afinado se realizo con DetectionBench sobre el dataset SeaDronesSee usando 500 epocas configuradas y detencion temprana en la epoca 220 (patience 100), batch 32, resolucion 640 px, learning rate 0.001 y semilla 0. La evaluacion se llevo a cabo con el comando `val` de Ultralytics sobre el split `valid` (confianza 0.001, IoU 0.7), midiendo mAP@50, mAP@50-95, precision y recall al mejor F1. No se menciona uso de RLHF, DPO u otras tecnicas de ajuste de preferencias; se trata de un fine-tuning supervisado clasico de deteccion.

## Capacidades

- Deteccion de objetos en imagenes aereas maritimas en cinco clases: `swimmer`, `boat`, `jetski`, `life_saving_appliances` y `buoy`.
- Inferencia en tiempo real: 0.44 ms por imagen en TensorRT bf16 (batch 1, solo red, sin NMS) sobre RTX 4070 SUPER, equivalente a unas 2256 FPS.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`) y descarga via `huggingface_hub`.
- Uso en pipelines de vision por computador con PyTorch, TensorRT u otros backends compatibles con Ultralytics.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, vision multimodal generativa ni audio.
- Optimizado para objetos pequenos: alrededor del 79% de las cajas del dataset cubren menos del 0.1% del area de la imagen.

## Casos de uso

- Busqueda y rescate maritimo con drones: el modelo detecta nadadores y objetos de salvamento en imagenes de dron a 640 px, y su latencia de 0.44 ms permite procesar video a bordo con hardware modesto.
- Vigilancia de costas y puertos: identificacion de embarcaciones y motos de agua en tiempo real; la clase `boat` alcanza mAP@50 94.83, lo que la hace adecuada para conteo y seguimiento de trafico maritimo.
- Monitorizacion de boyas y balizamiento: deteccion de boyas (`buoy`, mAP@50 60.77) en rutas de navegacion para tareas de mantenimiento o cartografia.
- Analisis post-vuelo en operaciones SAR: procesado por lotes de mosaicos aereos para localizar objetivos y priorizar zonas de rescate tras un incidente.
- Prototipado de investigacion en deteccion aerea: al estar integrado en DetectionBench y comparado en el zoo del mismo autor, sirve como baseline ligero reproducible para nuevos datasets maritimos.
- Despliegue en computo de borde: con 3,2 M de parametros y 8,7 GFLOPs, cabe en Jetson o incluso en microcontroladores con acelerador, permitiendo inferencia local en el dron sin enlace a tierra.
- Sistemas de apoyo a socorristas con camaras fijas: deteccion de nadadores y dispositivos de salvamento en piscinas o playas acotadas, siempre que el dominio visual se parezca al dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor (split `valid`, 640 px, Ultralytics `val`, conf 0.001, IoU 0.7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 69.22 |
| mAP@50-95 | 40.35 |
| Precision | 82.46 |
| Recall | 68.36 |
| Parametros | 3.2 M |
| FLOPs | 8.7 GFLOPs @ 640 px |
| Latencia | 0.44 ms (TensorRT bf16, batch 1, RTX 4070 SUPER, solo red) |

Comparativa del zoo del autor sobre el mismo dataset y protocolo:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Medium | 83.47 | 47.49 | 87.01 | 83.33 | 2.20 |
| YOLO26m | 82.38 | 49.57 | 90.01 | 81.18 | 1.73 |
| RF-DETR Small | 80.97 | 45.31 | 85.68 | 80.16 | 1.63 |
| YOLO26s | 80.14 | 47.35 | 88.5 | 77.51 | 0.85 |
| YOLO11x | 74.82 | 45.56 | 87.37 | 72.46 | 4.32 |
| YOLOv8s | 72.94 | 43.05 | 84.52 | 71.25 | 0.79 |
| RF-DETR Nano | 72.38 | 39.83 | 81.37 | 74.08 | 1.20 |
| YOLO11n | 69.93 | 40.41 | 82.87 | 69.04 | 0.46 |
| **YOLOv8n** | **69.22** | **40.35** | **82.46** | **68.36** | **0.44** |
| YOLOv8m | 62.08 | 34.41 | 77.3 | 61.01 | 1.93 |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| swimmer | 71.85 | 28.15 |
| boat | 94.83 | 69.5 |
| jetski | 89.86 | 57.09 |
| life_saving_appliances | 28.81 | 12.34 |
| buoy | 60.77 | 34.68 |

Metodologia: latencia con TensorRT bf16, batch 1, RTX 4070 SUPER, solo red y sin NMS; YOLO a 640 px y RF-DETR Nano/Small/Medium a 384/512/576 px. La precision se midio en PyTorch, no sobre el engine bf16. Los resultados no son directamente comparables con el leaderboard oficial de SeaDronesSee porque se evaluan sobre `valid` y no sobre el `test` privado.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 3,2 M de parametros, la huella de pesos en float32 es de aproximadamente 12 MB (orden de magnitud), por lo que cabe sobradamente en cualquier GPU de consumo; el autor no reporta cifras exactas de VRAM.
- GPU recomendadas: el autor reporta latencia sobre RTX 4070 SUPER; por tamano cabe en RTX 3050, RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: si, y tambien en plataformas de borde tipo Jetson dado el reducido numero de parametros.
- Opciones de despliegue: Ultralytics (PyTorch), exportacion a TensorRT bf16 (usado por el autor) y otros backends compatibles con Ultralytics; el autor no documenta vLLM, llama.cpp, Ollama ni TGI porque el modelo no es de lenguaje.
- Latencia y throughput: 0.44 ms por imagen a batch 1 sobre RTX 4070 SUPER en TensorRT bf16 sin NMS, unos 2256 FPS teoricos de red; el autor aclara que este valor no incluye NMS ni postprocesado.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo (mismas condiciones de evaluacion y dataset):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8n (este modelo) | 3.2 M | 69.22 | 40.35 | 0.44 | agpl-3.0 | Hugging Face: dronefreak/seadronessee-yolov8n |
| YOLO11n (mismo zoo) | no disponible | 69.93 | 40.41 | 0.46 | no disponible en la informacion | Hugging Face (zoo del autor) |
| RF-DETR Nano (mismo zoo) | no disponible | 72.38 | 39.83 | 1.20 | no disponible en la informacion | Hugging Face (zoo del autor) |
| YOLOv8s (mismo zoo) | no disponible | 72.94 | 43.05 | 0.79 | no disponible en la informacion | Hugging Face (zoo del autor) |

Frente a YOLO11n, el modelo es marginalmente mas rapido (0.44 ms frente a 0.46 ms) pero ligeramente inferior en mAP. Frente a RF-DETR Nano, gana en latencia (0.44 frente a 1.20 ms) y pierde en precision y recall, aunque las resoluciones de evaluacion difieren (640 px frente a 384 px).

Para comparativas con modelos de deteccion genericos fuera de este zoo (por ejemplo YOLOv8n COCO original), no se proporcionan datos en la informacion disponible.

## Limitaciones y advertencias

- Desequilibrio severo de clases en el entrenamiento: `swimmer` (64.22%) y `boat` (22.55%) suman cerca del 87% de las cajas; `life_saving_appliances` (1.60%) es muy minoritaria, por lo que su precision se mide sobre pocos ejemplos y cae a mAP@50-28.81.
- Fuerte predominio de objetos pequenos: aproximadamente el 79% de las cajas cubren menos del 0.1% del area de la imagen, lo que hace que nadadores y boyas de bajo contraste sean dificiles de detectar.
- Evaluacion sobre `valid`, no sobre el split `test` oficial (sin etiquetas publicas): los numeros no son directamente comparables con el leaderboard de SeaDronesSee.
- Generalizacion no validada fuera del dominio maritimo y aereo del dataset: otros entornos, condiciones de luz o altitudes pueden degradar el rendimiento.
- Licencia AGPL-3.0: impone obligaciones de compartir codigo fuente derivado en productos que se distribuyan o sirvan en red; puede no ser compatible con productos cerrados.
- Riesgo de falsos positivos y negativos en deteccion de personas: el recall de un 68.36% indica que cerca de una de cada tres instancias no se detecta, lo que es critico en un contexto de busqueda y rescate.
- Latencia reportada sin NMS ni postprocesado: el coste real en produccion sera mayor que los 0.44 ms indicados.
- Modelo basado en Ultralytics sin paper oficial de YOLOv8; la referencia bibliografica del framework es una citacion de software.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/seadronessee-yolov8n
- Dataset SeaDronesSee en Hugging Face: https://huggingface.co/datasets/dronefreak/SeaDronesSee
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper SeaDronesSee (arXiv): https://arxiv.org/abs/2105.01922
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
