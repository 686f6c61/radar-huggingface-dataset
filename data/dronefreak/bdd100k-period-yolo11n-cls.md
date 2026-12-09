# dronefreak/bdd100k-period-yolo11n-cls

## Resumen

El modelo `dronefreak/bdd100k-period-yolo11n-cls` es un clasificador de imágenes obtenido por ajuste fino (*fine-tuning*) de YOLO11n, la variante nano de la familia YOLO11 de Ultralytics, sobre la tarea de clasificación del momento del día (*period*) en el dataset de conducción autónoma BDD100K. Lo desarrolla el usuario `dronefreak` como parte de BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre, derivada del campo `attributes.timeofday` de cada imagen.

El modelo resuelve un problema concreto y acotado: asignar cada fotograma de una escena de conducción a una de cuatro clases (día, noche, amanecer o atardecer, desconocido). Con 1.546.388 parámetros, es deliberadamente minúsculo, pensado para inferencia de baja latencia en dispositivos con recursos limitados dentro de un pipeline de percepción. Su relevancia radica en que sirve como componente auxiliar de *routing* o preprocesado: saber si es de noche permite activar detectores, ajustes de exposición o umbrales distintos.

La arquitectura subyacente es una CNN de la familia YOLO11 reconfigurada para clasificación (cabeza de clasificación en lugar de detección), entrenada desde pesos preentrenados de Ultralytics/YOLO11. La ventana de contexto no aplica al tratarse de un modelo de visión por imagen única, y no se dispone de información sobre idiomas ni sobre el número de tokens de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN YOLO11n adaptada a clasificación de imágenes (Ultralytics) |
| Parámetros totales | 1.546.388 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen única) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch, librería Ultralytics) |

## Arquitectura y entrenamiento

El modelo parte de YOLO11n, la variante más pequeña de YOLO11, y se reentrena como clasificador de cuatro clases. La librería declarada es Ultralytics, con pesos distribuidos en formato `best.pt` y safetensors. El ajuste fino se realizó sobre el dataset `dronefreak/BDD100K-Period-Classification`, derivado de BDD100K, con un máximo de 50 épocas configuradas y 30 épocas efectivamente entrenadas, seleccionando el mejor checkpoint según la métrica de validación. La evaluación se realiza sobre la partición `test` de 10.000 imágenes.

No se dispone de información detallada sobre la composición exacta del dataset de entrenamiento, el número de tokens (no aplica), ni sobre el uso de RLHF o DPO (no aplica a un clasificador visual). La innovación destacable es de índole práctica: reutilizar un backbone de detección YOLO11 como clasificador ligero y compararlo sistemáticamente contra una batería de alternativas (TinyViT, EfficientViT, ConvNeXt, RepViT, MobileNetV4, YOLOv8, YOLO26, ResNet-18, EfficientFormerV2) bajo idénticas particiones y métricas.

## Capacidades

- Clasificación de imágenes en cuatro clases de momento del día: `daytime`, `night`, `dawn or dusk` y `unknown`.
- Salida de probabilidades por clase mediante `model(...)[0].probs`, con acceso a `top1` y `top1conf`.
- Inferencia sobre imagen única con latencia muy baja gracias a sus 1,5 millones de parámetros.
- Integración nativa con la API de Ultralytics (`YOLO(...)`), lo que permite cargar el modelo desde `hf_hub_download`.
- No soporta *tool calling*, agentes ni razonamiento multi-paso: es un clasificador visual puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo *thinking*, visión general, audio ni otras modalidades más allá de la clasificación de imagen RGB.

## Casos de uso

- Preprocesado en pipelines de conducción autónoma: clasificar cada fotograma como día, noche o crepúsculo para activar detectores especializados, ajustar umbrales de confianza o conmutar modelos de visión nocturna.
- Control de exposición y balance de blancos en cámaras de vehículo: usar la predicción de `period` para seleccionar perfiles de procesado de imagen distintos según la iluminación estimada.
- Filtrado y curación de datasets: etiquetar automáticamente grandes volúmenes de imágenes de conducción con la franja horaria para estratificar entrenamiento y evaluación de otros modelos.
- Monitorización de flotas y análisis de siniestralidad: clasificar grabaciones de dashcam por momento del día para agregar estadísticas de incidentes nocturnos frente a diurnos.
- Componente de *routing* en sistemas embebidos: al ser un modelo de 1,5 M de parámetros, cabe en dispositivos de borde y puede decidir qué modelo pesado ejecutar a continuación.
- Investigación comparativa de arquitecturas: servir como línea base ligera en experimentos que comparen backbones de clasificación sobre BDD100K con métricas homogéneas.
- Etiquetado previo en anotación semiautomática: predecir la clase de momento del día para que los anotadores humanos solo revisen los casos de baja confianza.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición `test` (10.000 imágenes) del dataset BDD100K Period (Time-of-Day) Classification. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,79 % |
| Macro F1 | 80,13 % |
| Balanced accuracy | 75,19 % |
| Macro precision | 88,20 % |
| Macro recall | 75,19 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 71,40 % | 51,03 % | 59,52 % | 778 |
| daytime | 93,23 % | 96,60 % | 94,88 % | 5.258 |
| night | 97,71 % | 98,85 % | 98,28 % | 3.929 |
| unknown | 90,48 % | 54,29 % | 67,86 % | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32; el modelo pesa unos pocos megabytes y la activación de una imagen es mínima.
- GPU recomendadas: cualquier GPU moderna sirve; para máximo throughput, A100, H100, L4 o RTX 4090. Para despliegue en borde, Jetson Orin, Jetson Nano o incluso CPU.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, GTX 1650) y en CPU con latencias aceptables para clasificación por fotograma.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante las utilidades de Ultralytics. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador visual.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa con alternativas evaluadas por el autor sobre la misma partición `test` y con las mismas métricas:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| **YOLO11n (este modelo)** | **93,79 %** | **80,13 %** | **75,19 %** | **88,20 %** |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| ResNet-18 | 93,32 % | 80,50 % | 76,72 % | 85,87 % |

En términos de Top-1, YOLO11n queda ligeramente por debajo de TinyViT-21M y EfficientViT-L1, pero con un orden de magnitud menos de parámetros que TinyViT-21M. Su macro F1 y balanced accuracy son inferiores a los de EfficientViT-B2 y RepViT-M2.3, lo que sugiere que el modelo es fuerte en las clases mayoritarias (día y noche) y más débil en la clase minoritaria `dawn or dusk`.

## Limitaciones y advertencias

- La clase `dawn or dusk` presenta un recall bajo (51,03 %) y un F1 de 59,52 %, por lo que el modelo confunde con frecuencia crepúsculo con día o noche.
- La clase `unknown` tiene solo 35 imágenes de test y un recall del 54,29 %; sus métricas son poco fiables estadísticamente.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red puede requerir liberar el código derivado. Verificar con asesoría legal antes de producción.
- Es un modelo de visión sin capacidades de lenguaje, razonamiento ni tool calling; no debe presentarse como un LLM.
- No hay información sobre sesgos geográficos, demográficos o de condiciones meteorológicas del dataset BDD100K; BDD100K está sesgado hacia escenas de conducción en EE. UU. y condiciones específicas.
- Riesgo de degradación ante condiciones de iluminación no representadas (niebla densa, túneles, iluminación artificial mixta).
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan cuantizaciones oficiales ni formatos exportados más allá de `best.pt` y safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-yolo11n-cls
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Modelo base YOLO11: https://huggingface.co/Ultralytics/YOLO11
- Paper de YOLO11 (referencia arXiv 2410.17725): https://arxiv.org/abs/2410.17725
- Paper de BDD100K (referencia arXiv 1805.04687): https://arxiv.org/abs/1805.04687
