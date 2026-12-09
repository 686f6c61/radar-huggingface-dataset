# dronefreak/bdd100k-period-mobilenetv4_conv_small

## Resumen

El modelo `dronefreak/bdd100k-period-mobilenetv4_conv_small` es un clasificador de imágenes especializado en determinar el momento del día (period) de escenas de conducción, desarrollado por el usuario dronefreak como parte del proyecto BDD100K-Toolkit. Se trata de un fine-tuning de MobileNetV4-Conv-Small, una arquitectura convolucional ligera de la familia MobileNetV4 publicada por Google Research, sobre el dataset BDD100K-Period-Classification, que deriva de los atributos `attributes.timeofday` del conocido benchmark de conducción autónoma BDD100K de Berkeley.

El modelo resuelve una tarea de clasificación de cuatro clases: daytime (día), night (noche), dawn or dusk (amanecer o atardecer) y unknown (desconocido). Con solo 2,52 millones de parámetros, está diseñado para ser extremadamente eficiente en cómputo, lo que lo hace adecuado para despliegue en entornos con recursos limitados, como sistemas embebidos a bordo de vehículos o pipelines de preprocesado a gran escala. Su relevancia radica en que permite etiquetar automáticamente condiciones de iluminación en datasets de conducción, un paso previo habitual para el entrenamiento de detectores y segmentadores que deben funcionar en condiciones variables.

La tarea es no oficial y sigue la formulación del dataset de Kaggle del mismo nombre. El modelo se distribuye con licencia Apache 2.0 y pesos en formato safetensors, integrable directamente mediante la librería timm. A pesar de su reducido tamaño, alcanza un 93,57 % de top-1 accuracy y un 80,22 % de macro F1 en el split de test de 10 000 imágenes, con un rendimiento especialmente sólido en las clases daytime y night.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MobileNetV4-Conv-Small (CNN, familia MobileNetV4) |
| Parámetros totales | 2 523 236 (2,52 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible (pesos safetensors en precisión original; cuantización INT8 posible vía herramientas externas) |
| Idiomas soportados | no disponible (modelo de clasificación visual, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de entrenamiento `best.pt` también disponible) |

## Arquitectura y entrenamiento

La arquitectura base es MobileNetV4-Conv-Small, una red neuronal convolucional de la familia MobileNetV4 presentada por Google Research en 2024 (paper arXiv:2404.10518). Esta familia introduce bloques Universal Inverted Bottleneck (UIB) y mejoras en la búsqueda de arquitecturas neuronales (NAS), optimizando la relación precisión/eficiencia en dispositivos móviles. El checkpoint base utilizado es `timm/mobilenetv4_conv_small.e2400_r224_in1k`, preentrenado en ImageNet-1k a resolución 224×224 durante 2400 épocas.

El fine-tuning se realizó sobre el dataset BDD100K-Period-Classification, derivado del campo `attributes.timeofday` de BDD100K (paper arXiv:1805.04687). El split de test contiene 10 000 imágenes con la siguiente distribución: 5258 de daytime, 3929 de night, 778 de dawn or dusk y solo 35 de unknown. El autor indica que el checkpoint `best.pt` incluye pesos EMA (exponential moving average) y metadatos de entrenamiento, lo que sugiere el uso de esta técnica para estabilizar el ajuste fino. No se especifican en la información disponible el número de épocas, la composición exacta del split de entrenamiento ni si se aplicaron técnicas de aumento de datos más allá del preprocesado estándar (resize, normalización con media y desviación típica de ImageNet). Tampoco se documenta el uso de RLHF/DPO, algo esperable al tratarse de un clasificador y no de un modelo generativo.

## Capacidades

- Clasificación de imágenes en cuatro categorías de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia rápida y de bajo coste computacional gracias a sus 2,52 M de parámetros y arquitectura convolucional optimizada para dispositivos móviles.
- Integración directa con la librería timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-mobilenetv4_conv_small", pretrained=True)`.
- Preprocesado autocontenido: la configuración `pretrained_cfg` expone tamaño de entrada, media, desviación típica y nombres de etiquetas desde `config.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual puro.
- No dispone de modo de razonamiento (thinking mode), visión generativa, audio ni generación de texto.

## Casos de uso

- Etiquetado automático de datasets de conducción: el modelo clasifica cada imagen de un corpus BDD100K o similar según su condición de iluminación, permitiendo filtrar o estratificar datasets por momento del día antes de entrenar detectores o segmentadores. Su reducido tamaño permite procesar millones de imágenes con coste mínimo.
- Preprocesado en pipelines de percepción a bordo: integrado como etapa previa en un sistema de asistencia a la conducción, permite activar o desactivar módulos específicos (por ejemplo, realzar el contraste en night) según la condición de luz detectada, con una latencia compatible con sistemas embebidos.
- Validación de robustez de modelos de visión: al disponer de métricas por clase, se puede usar para medir el sesgo de un detector hacia condiciones diurnas y cuantificar la brecha de rendimiento en night o dawn or dusk.
- Aumento de datos condicionado: en pipelines de data augmentation, la etiqueta de period permite aplicar transformaciones específicas (simulación de baja luminosidad, cambios de balance de blancos) solo a las imágenes correspondientes.
- Investigación en clasificación de escenas de conducción: sirve como baseline ligero y reproducible para comparar con arquitecturas más pesadas (TinyViT, EfficientViT, ConvNeXt-Atto) dentro del mismo split y métricas del BDD100K-Toolkit.
- Sistemas de monitorización de flotas o análisis retrospectivo: clasificar grabaciones de dashcam por momento del día para generar informes de siniestralidad o condiciones de operación, sin necesidad de GPU dedicada.
- Filtrado de datasets para otras tareas: descartar imágenes con etiqueta unknown o agrupar por period antes de entrenar modelos de detección de peatones, señales o carriles, reduciendo el ruido en las etiquetas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card, evaluados sobre el split de test (10 000 imágenes) del dataset BDD100K-Period-Classification. No están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,57 % |
| Macro F1 | 80,22 % |
| Balanced accuracy | 76,22 % |
| Macro precision | 86,06 % |
| Macro recall | 76,22 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 69,35 % | 49,74 % | 57,93 % | 778 |
| daytime | 92,90 % | 96,50 % | 94,66 % | 5258 |
| night | 97,98 % | 98,63 % | 98,30 % | 3929 |
| unknown | 84,00 % | 60,00 % | 70,00 % | 35 (pocas) |

Comparativa dentro del model zoo del propio autor (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| EfficientViT-B3 | 93,77 % | 81,04 % | 76,29 % | 88,43 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientViT-B0 | 93,71 % | 80,98 % | 77,14 % | 86,44 % |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| **MobileNetV4-Conv-Small** | **93,57 %** | **80,22 %** | **76,22 %** | **86,06 %** |
| YOLOv8n | 93,5 % (dato truncado en la información disponible) | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP32 (2,52 M de parámetros equivalen a unos 10 MB de pesos); en FP16, aproximadamente 5 MB de pesos más activaciones. Cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna es suficiente; para lotes grandes se recomienda NVIDIA T4, RTX 3060 o superiores. En A100/H100 el cuello de botella será el preprocesado de imágenes, no la red.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1650, RTX 3050, RTX 4090, etc.) e incluso en dispositivos de borde como Raspberry Pi o Jetson Nano mediante exportación a ONNX o TensorRT.
- Opciones de despliegue: timm + PyTorch directamente, exportación a ONNX Runtime o TensorRT para producción, TorchScript, o inclusión en pipelines de preprocesado con DataLoader de PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput de miles de imágenes por segundo en GPU moderna con lotes grandes, pero es una estimación no verificada.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo del autor (misma tarea, mismo split, mismas métricas). Los datos de parámetros de los modelos comparados no están disponibles en la información proporcionada.

| Modelo | Parámetros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileNetV4-Conv-Small (este) | 2,52 M | 93,57 % | 80,22 % | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M | no disponible | 94,01 % | 83,19 % | no disponible | model zoo del autor |
| EfficientViT-L1 | no disponible | 93,98 % | 82,68 % | no disponible | model zoo del autor |
| ConvNeXt-Atto | no disponible | 93,95 % | 80,75 % | no disponible | model zoo del autor |
| YOLO11n | no disponible | 93,79 % | 80,13 % | no disponible | model zoo del autor |

En términos de macro F1, TinyViT-21M y EfficientViT-L1 superan a este modelo en 2,97 y 2,46 puntos respectivamente, a costa de un mayor tamaño. MobileNetV4-Conv-Small se sitúa en la parte media-baja de la tabla, con la ventaja de ser el modelo más pequeño de la comparativa y el único con licencia Apache 2.0 explícitamente declarada en la información disponible.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en la clase dawn or dusk: F1 de 57,93 % y recall de 49,74 %, lo que implica que aproximadamente la mitad de las imágenes de amanecer/atardecer se clasifican erróneamente. Es la principal debilidad del modelo.
- La clase unknown tiene solo 35 imágenes de test, por lo que sus métricas (F1 70,00 %) tienen alta varianza y no son fiables estadísticamente.
- Sesgo hacia las clases mayoritarias (daytime y night), que concentran el 91,87 % de las imágenes de test; el modelo puede infrarepresentar condiciones minoritarias en producción.
- Tarea no oficial: la formulación de cuatro clases deriva de una interpretación del campo `attributes.timeofday` de BDD100K y sigue un dataset de Kaggle, no una especificación oficial del benchmark original.
- Riesgo de degradación fuera del dominio BDD100K: imágenes de otras cámaras, resoluciones, países o condiciones meteorológicas extremas pueden reducir la precisión; no se documentan evaluaciones de generalización.
- No apto para decisiones de seguridad crítica por sí solo: es un clasificador auxiliar, no un sistema de percepción completo; errores en la clasificación de period podrían propagarse a módulos posteriores.
- Licencia Apache 2.0 permite uso comercial, pero el dataset subyacente BDD100K tiene sus propias condiciones de uso que deben respetarse al redistribuir o reentrenar.
- No se documentan sesgos geográficos o demográficos específicos, aunque BDD100K está recogido principalmente en entornos urbanos de EE. UU.; la información disponible no permite cuantificarlos.
- El modelo no procesa texto ni mantiene conversaciones: cualquier caso de uso que requiera razonamiento lingüístico queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-mobilenetv4_conv_small
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Paper de MobileNetV4: https://arxiv.org/abs/2404.10518
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Modelo base en timm: https://huggingface.co/timm/mobilenetv4_conv_small.e2400_r224_in1k
- Demo (banner de vídeo referenciado en la model card): https://huggingface.co/dronefreak/bdd100k-period-mobilenetv4_conv_small/resolve/main/assets/demo_banner.mp4
