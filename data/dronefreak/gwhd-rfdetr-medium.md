# dronefreak/gwhd-rfdetr-medium

## Resumen

`dronefreak/gwhd-rfdetr-medium` es un modelo de deteccion de objetos basado en la arquitectura RF-DETR (Real-time Detection Transformer) de Roboflow, afinado por el usuario dronefreak sobre el Global Wheat Head Dataset (GWHD). Su tarea concreta es localizar espigas de trigo (`wheat_head`) en imagenes de campo capturadas con drones o camaras terrestres, un problema de deteccion densa con unas 45 espigas por imagen de media y hasta 129 en un mismo fotograma.

El modelo parte de `Roboflow/rf-detr-medium` y se entrena con el framework DetectionBench, un pipeline comun de recetas y evaluacion que permite comparar familias de detectores (YOLO, RF-DETR) bajo la misma particion de test. Con 33,7 M de parametros y evaluacion a 576 px, obtiene un mAP@50 de 67,1 % y un mAP@50-95 de 27,11 % en el split de test.

Es relevante ahora porque RF-DETR combina el paradigma de deteccion end-to-end de DETR con la eficiencia de los detectores en tiempo real, y este checkpoint ofrece una alternativa bajo licencia Apache 2.0 frente a los YOLO (AGPL en su version abierta) para aplicaciones de agricultura de precision y fenotipado vegetal. El repositorio ocupa 0,3 GB y se distribuye en formato PyTorch (`.pth`), con la libreria `rfdetr` como interfaz de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Medium (transformer de deteccion end-to-end, familia DETR) |
| Parametros totales | 33,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de inferencia 576 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch en `.pth`; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de vision sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`, archivo `checkpoint_best_total.pth`) |
| Tamano del repositorio | 0,3 GB |
| FLOPs | no disponible (la model card indica "N/A") |
| Libreria | `rfdetr` |
| Pipeline | object-detection |
| Modelo base | Roboflow/rf-detr-medium |
| Dataset de entrenamiento | Global Wheat Head Dataset (`dronefreak/GWHD`), licencia CC BY 4.0 |
| Clases | 1 (`wheat_head`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR Medium de Roboflow, un detector basado en transformers de la familia DETR que combina un backbone convolucional con un decoder transformer para producir predicciones de cajas y clases de forma end-to-end, sin necesidad de post-procesado NMS. El checkpoint se obtiene por fine-tuning del modelo base `Roboflow/rf-detr-medium` sobre el Global Wheat Head Dataset.

El entrenamiento se realizo con la receta de DetectionBench: 500 epocas configuradas con parada temprana en la epoca 109 (paciencia 100), batch size 5, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El dataset es de una sola clase y anotacion muy densa: alrededor de 45 espigas por imagen de media (hasta 129 en una sola imagen), con un 54 % de las cajas cubriendo menos del 0,5 % del area de la imagen, lo que implica solapamiento y oclusion frecuentes entre espigas adyacentes. Un 1,4 % de las imagenes del split de entrenamiento no contienen ninguna espiga y se incluyen con ground truth vacio, siguiendo la convencion de la publicacion oficial. No se documenta el uso de tecnicas de RLHF/DPO (no aplicables a un detector) ni innovaciones adicionales mas alla de la propia arquitectura RF-DETR.

## Capacidades

- Deteccion de objetos de una sola clase (`wheat_head`) en imagenes RGB de campo a 576 px de resolucion.
- Deteccion densa con solapamiento y oclusion: el modelo esta entrenado para separar espigas muy proximas entre si, con cajas que en muchos casos ocupan menos del 0,5 % del area de la imagen.
- Prediccion end-to-end con umbral de confianza configurable (`model.predict("image.jpg", threshold=0.25)`), sin NMS posterior.
- Integracion con la libreria `rfdetr` y descarga de pesos via `huggingface_hub`.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un modelo exclusivamente de vision por computador.
- No se documentan modos especiales (thinking, vision-language, audio) ni capacidades de segmentacion.

## Casos de uso

- Monitorizacion de cultivos con drones: el modelo se integra en un pipeline que procesa las imagenes capturadas por un dron y cuenta espigas por parcela, usando el umbral de confianza para filtrar detecciones debiles. La resolucion de 576 px y los 33,7 M de parametros permiten ejecutarlo a bordo o en un nodo de borde.
- Fenotipado vegetal en investigacion agronomica: conteo automatico de espigas en ensayos de variedades, sustituyendo el conteo manual y aportando un indicador objetivo de densidad de espigas por metro cuadrado.
- Estimacion de rendimiento en pre-cosecha: combinando el conteo de espigas con metadatos de la parcela (genotipo, fecha, condiciones) se pueden construir modelos de prediccion de produccion; el modelo actua como extractor de la variable de densidad.
- Agricultura de precision: generacion de mapas de densidad de espigas por zona del campo para dirigir tratamientos o decisiones de cosecha diferencial.
- Control de calidad en vuelos de inspeccion: deteccion automatica de imagenes con baja densidad de espigas o anomalias en la captura, usando el conteo por imagen como senal de alerta.
- Benchmarking de detectores en produccion: al compartir receta y evaluacion con el zoo de DetectionBench (YOLO11x, YOLO26m/s, YOLOv8m/s/n, RF-DETR Small/Nano), sirve como referencia reproducible para comparar coste computacional frente a precision en un caso real de deteccion densa.
- Analisis por pais o dominio: la evaluacion por pais del dataset (Australia, China, Japon, Mexico, Sudan, US) permite usar el modelo en estudios comparativos de robustez geografica, siempre que el dominio de aplicacion este representado en el dataset.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test del Global Wheat Head Dataset a 576 px (metrica Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5). Los valores no estan verificados (`verified: false` en el model-index).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 67,1 |
| mAP@50-95 (%) | 27,11 |
| Precision (%) | 78,6 |
| Recall (%) | 65,66 |

Resultados por pais (mismo modelo, misma particion):

| Pais | mAP@50 (%) | mAP@50-95 (%) | Imagenes de test |
|---|---:|---:|---:|
| Australia | 57,87 | 22,49 | 281 |
| China | 88,71 | 43,81 | 200 |
| Japon | 71,1 | 38,82 | 60 |
| Mexico | 68,54 | 27,99 | 205 |
| Sudan | 74,03 | 34,04 | 30 |
| US | 64,97 | 23,76 | 605 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 33,7 M de parametros y pesos de 0,3 GB, la huella deberia ser pequena, pero el autor no publica mediciones.
- GPU recomendadas: no disponible; por tamano de modelo es razonable esperar que funcione en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no confirmado por el autor; el modelo base RF-DETR Medium esta disenado para deteccion en tiempo real, pero no se documentan requisitos concretos.
- Opciones de despliegue: la model card solo documenta la libreria `rfdetr` con PyTorch (`rfdetr.RFDETRMedium(pretrain_weights=weights)`). No se mencionan vLLM, llama.cpp, Ollama, TGI ni exportaciones ONNX/TensorRT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Comparativa del zoo de DetectionBench sobre el mismo split de test del Global Wheat Head Dataset (mAP y precision/recall segun la convencion best-F1 de cada framework):

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Licencia |
|---|---:|---:|---:|---:|---|
| YOLO11x | 74,25 | 34,92 | 83,37 | 67,92 | no disponible en la ficha |
| YOLO26m | 71,58 | 33,48 | 79,94 | 62,74 | no disponible en la ficha |
| YOLO26s | 70,49 | 31,39 | 79,47 | 63,43 | no disponible en la ficha |
| YOLOv8m | 69,55 | 29,34 | 80,69 | 63,74 | no disponible en la ficha |
| YOLOv8s | 68,29 | 29,48 | 79,89 | 62,52 | no disponible en la ficha |
| **RF-DETR Medium (este modelo)** | **67,1** | **27,11** | **78,6** | **65,66** | Apache 2.0 |
| YOLOv8n | 66,19 | 28,21 | 78,69 | 60,3 | no disponible en la ficha |
| RF-DETR Small | 64,51 | 26,12 | 77,6 | 63,61 | Apache 2.0 (base Roboflow) |
| RF-DETR Nano | 53,82 | 19,65 | 72,52 | 53,64 | Apache 2.0 (base Roboflow) |

En mAP, RF-DETR Medium queda por debajo de YOLO11x, YOLO26m/s y YOLOv8m/s, y por encima de YOLOv8n y de las variantes Small y Nano de RF-DETR. Su recall (65,66 %) es superior al de YOLO26m, YOLO26s, YOLOv8m, YOLOv8s y YOLOv8n, mientras que su precision es inferior a la de todas las variantes YOLO listadas. La ventaja diferencial de este checkpoint frente a los YOLO es la licencia Apache 2.0, que evita las obligaciones copyleft de AGPL asociadas a las versiones abiertas de Ultralytics.

## Limitaciones y advertencias

- Sesgos y dominio: el dataset se compone de imagenes de campo de varios paises e instituciones con genotipos, estados de crecimiento y condiciones de captura variados; el rendimiento en variedades de trigo o condiciones no representadas en esa mezcla no esta probado. La diferencia por pais es notable (mAP@50 de 57,87 % en Australia frente a 88,71 % en China), lo que indica sensibilidad al dominio de captura.
- Alucinacion y falsos positivos: como detector, el riesgo se traduce en falsos positivos y falsos negativos; la precision del 78,6 % y el recall del 65,66 % implican que aproximadamente un tercio de las espigas pueden no detectarse en el umbral operativo, algo critico en conteos agronomicos.
- Limitacion de clase unica: el modelo solo detecta `wheat_head`; no discrimina variedades, estados fenologicos ni otras clases de vegetacion o plagas.
- Contexto y resolucion: la evaluacion se realiza a 576 px; no se documenta el comportamiento a otras resoluciones ni con imagenes de muy alta resolucion sin redimensionado.
- Restricciones de licencia: el modelo se distribuye bajo Apache 2.0 (uso comercial permitido con atribucion y avisos de licencia). El dataset GWHD se distribuye bajo CC BY 4.0, que exige atribucion y permite uso comercial; es necesario conservar la cita y los avisos correspondientes.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y marcados como no verificados; no hay datos de latencia, throughput ni requisitos de hardware publicados. El archivo de pesos referenciado en el ejemplo (`checkpoint_best_total.pth`) debe descargarse explicitamente desde el repositorio. La model card no documenta cuantizaciones ni exportaciones a formatos de despliegue alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gwhd-rfdetr-medium
- Dataset Global Wheat Head Dataset: https://huggingface.co/datasets/dronefreak/GWHD
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper RF-DETR (arXiv 2511.09554): https://arxiv.org/abs/2511.09554
- Paper DETR (arXiv 2304.07193): https://arxiv.org/abs/2304.07193
- Paper GWHD 2021 (Plant Phenomics, doi 10.34133/2021/9846158)
- Paper GWHD 2020 (Plant Phenomics, doi 10.34133/2020)
