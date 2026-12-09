# dronefreak/bdd100k-weather-efficientvit_l1

## Resumen

EfficientViT-L1 finetuneado para clasificación meteorológica sobre BDD100K es un modelo de visión por computador desarrollado por el usuario dronefreak, orientado a la clasificación de condiciones climáticas en escenas de conducción. Se trata de un clasificador de imágenes de 49,5 millones de parámetros, derivado del modelo base EfficientViT-L1 preentrenado en ImageNet-1k (timm/efficientvit_l1.r224_in1k) y ajustado sobre un subconjunto del dataset BDD100K etiquetado con siete clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.

El modelo resuelve una tarea concreta y acotada: determinar la condición climática de una imagen de escena de tráfico. Es relevante en el contexto de los sistemas de conducción autónoma y de los pipelines de percepción, donde la información meteorológica condiciona la fiabilidad de otros módulos (detección de objetos, segmentación, planificación). La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre, derivado del campo attributes.weather de BDD100K.

El modelo se distribuye a través de Hugging Face Hub con integración nativa en la librería timm, pesos en safetensors y licencia Apache-2.0. El repositorio tiene un tamaño de 0,4 GB e incluye también el checkpoint de entrenamiento original (best.pt) con pesos EMA y metadatos de entrenamiento. El contexto de uso es la inferencia de clasificación de imagen a resolución 224x224.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente con atención lineal) |
| Parametros totales | 49.504.103 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificación de imagen, entrada 224x224) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (pesos principales) y best.pt (checkpoint de entrenamiento) |

## Arquitectura y entrenamiento

El modelo se basa en EfficientViT-L1, una arquitectura de visión de tipo transformer eficiente que emplea atención lineal y un diseño orientado a reducir el coste computacional manteniendo la capacidad representativa. El modelo base fue preentrenado en ImageNet-1k a resolución 224x224 y posteriormente ajustado (finetune) sobre el dataset BDD100K Weather Classification, que agrupa las imágenes de BDD100K según su atributo meteorológico en siete clases.

El ajuste se realizó en el marco del proyecto BDD100K-Toolkit, una herramienta que prepara BDD100K, entrena modelos y los evalúa con las mismas métricas sobre los mismos splits. El checkpoint publicado incluye pesos EMA (media móvil exponencial) y metadatos de entrenamiento. La evaluación se realizó sobre el split de test de 10.000 imágenes. No se dispone de información sobre el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de las siete clases, ni sobre el uso de RLHF/DPO (no aplica a clasificación de imagen). La innovación técnica principal es la propia arquitectura EfficientViT, que busca un equilibrio entre precisión y eficiencia computacional para despliegue en entornos con recursos limitados.

## Capacidades

- Clasificación de imágenes de escenas de conducción en siete categorías meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia de imagen a resolución 224x224 con normalización estándar (media y desviación típica definidas en la configuración del modelo).
- Integración nativa con timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-weather-efficientvit_l1", pretrained=True)`.
- Salida de probabilidades por clase mediante softmax, con etiquetas accesibles desde `pretrained_cfg["label_names"]`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un clasificador de imagen).
- No dispone de capacidades multilingües ni de generación de texto (modelo puramente visual).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso

- Clasificación meteorológica en pipelines de percepción para conducción autónoma: el modelo etiqueta cada fotograma o imagen de tráfico con su condición climática, lo que permite activar o desactivar módulos de percepción según el clima (por ejemplo, reforzar la detección en condiciones de lluvia o nieve).
- Enrutado condicional de datos en sistemas ADAS: dado que la precisión por clase es alta en clear (F1 91,77%) y snowy (F1 82,49%), el modelo puede usarse para segmentar lotes de datos y aplicar preprocesados específicos según la condición detectada.
- Análisis y curación de datasets de conducción: clasificar automáticamente grandes volúmenes de imágenes de BDD100K u otros datasets de tráfico para equilibrar la distribución de condiciones meteorológicas antes del entrenamiento de otros modelos.
- Monitorización de flotas y telemetría visual: procesar imágenes de cámaras de vehículos para registrar las condiciones meteorológicas encontradas a lo largo de una ruta, con fines de mantenimiento predictivo o análisis de seguridad.
- Preetiquetado en anotación de datos: generar etiquetas preliminares de clima para que los anotadores humanos las revisen, reduciendo el coste de etiquetado manual en proyectos de visión para automoción.
- Evaluación comparativa de arquitecturas eficientes: servir como referencia en el model zoo del BDD100K-Toolkit para comparar el rendimiento de distintas familias de modelos (TinyViT, EfficientViT, RepViT, ConvNeXt, EfficientFormerV2) sobre la misma tarea y split.
- Filtrado de imágenes en sistemas de registro de siniestros o seguros: clasificar automáticamente las condiciones meteorológicas de las imágenes aportadas para contextualizar un incidente.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de test (10.000 imágenes) del dataset BDD100K Weather Classification. Los valores no están verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 83,13% |
| Top-5 accuracy | 99,86% |
| Macro F1 | 65,70% |
| Balanced accuracy | 65,11% |
| Macro precision | 66,46% |
| Macro recall | 65,11% |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| clear | 91,25% | 92,29% | 91,77% | 5346 |
| foggy | 0,00% | 0,00% | 0,00% | 13 |
| overcast | 65,82% | 71,35% | 68,47% | 1239 |
| partly cloudy | 68,48% | 63,01% | 65,63% | 738 |
| rainy | 82,66% | 71,68% | 76,78% | 738 |
| snowy | 82,28% | 82,70% | 82,49% | 769 |
| unknown | 74,70% | 74,76% | 74,73% | 1157 |

Comparativa dentro del model zoo del BDD100K-Toolkit (mismo split de test, ordenado por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90% | 68,65% | 67,15% | 74,81% |
| EfficientViT-B3 | 83,51% | 68,17% | 66,34% | 81,75% |
| EfficientViT-B2 | 83,46% | 66,07% | 65,04% | 67,54% |
| EfficientFormerV2-L | 83,27% | 65,93% | 65,03% | 67,12% |
| RepViT-M1.5 | 83,19% | 67,78% | 65,71% | 81,56% |
| EfficientViT-L1 (este modelo) | 83,13% | 65,70% | 65,11% | 66,46% |
| RepViT-M2.3 | 83,02% | 65,46% | 64,33% | 67,02% |
| ConvNeXt-Atto | 83,00% | 67,44% | 65,25% | 81,38% |
| EfficientFormerV2-S2 | 82,90% | 65,50% | 64,68% | 66,98% |

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,2 GB para los pesos (49,5 M de parámetros) más el espacio de activaciones, que a resolución 224x224 es reducido; en la práctica cabe holgadamente en cualquier GPU consumer.
- VRAM estimada en FP16: aproximadamente 0,1 GB para los pesos, más activaciones.
- GPU recomendadas: cualquier GPU moderna, incluidas RTX 3060, RTX 4060, RTX 4090, A100, H100. El modelo es lo suficientemente pequeño para ejecutarse en CPU con latencias aceptables en lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en dispositivos de borde con suficiente memoria.
- Opciones de despliegue: timm (recomendado por el autor), PyTorch nativo, exportación a ONNX o TorchScript para servir con ONNX Runtime o TensorRT. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dada la arquitectura EfficientViT-L1, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo, todas evaluadas sobre el mismo split de test:

| Modelo | Parámetros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-L1 (este) | 49,5 M | 83,13% | 65,70% | Apache-2.0 | Hugging Face (timm) |
| TinyViT-21M | no disponible en la información | 83,90% | 68,65% | no disponible | model zoo del BDD100K-Toolkit |
| EfficientViT-B3 | no disponible en la información | 83,51% | 68,17% | no disponible | model zoo del BDD100K-Toolkit |
| ConvNeXt-Atto | no disponible en la información | 83,00% | 67,44% | no disponible | model zoo del BDD100K-Toolkit |
| RepViT-M1.5 | no disponible en la información | 83,19% | 67,78% | no disponible | model zoo del BDD100K-Toolkit |

En términos de top-1 accuracy, este modelo se sitúa en la zona media del model zoo, ligeramente por debajo de TinyViT-21M y EfficientViT-B3, y por encima de RepViT-M2.3, ConvNeXt-Atto y EfficientFormerV2-S2. En macro F1 queda por debajo de varios competidores, lo que refleja un peor equilibrio entre clases, especialmente por el fallo total en la clase foggy y el rendimiento moderado en partly cloudy y overcast.

## Limitaciones y advertencias

- La clase foggy no se clasifica correctamente: 0% de precisión y recall sobre las 13 imágenes de test de esa clase. El autor recomienda tratarla como no soportada.
- El macro F1 (65,70%) es notablemente inferior al top-1 accuracy (83,13%), lo que indica un desequilibrio entre clases y un rendimiento pobre en las clases minoritarias (partly cloudy, overcast).
- El modelo está entrenado exclusivamente sobre BDD100K, por lo que puede generalizar mal a dominios visuales distintos (otras cámaras, resoluciones, geografías o condiciones de iluminación no representadas).
- Riesgo de sesgo hacia la clase mayoritaria (clear, 5346 imágenes de test frente a 13 de foggy), lo que puede producir infrarepresentación de condiciones meteorológicas poco frecuentes.
- La tarea es no oficial y sigue el dataset de Kaggle del mismo nombre; los resultados no están verificados de forma independiente (verified: false en el model-index).
- Licencia Apache-2.0: permite uso comercial y modificación, pero se recomienda revisar las condiciones del dataset BDD100K original, que tiene sus propias restricciones de uso.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso. Cualquier expectativa en ese sentido es incorrecta.
- Los benchmarks publicados son declarados por el autor y no han sido replicados por terceros; úsense con cautela en decisiones de producción.
- No se documentan tipos de cuantización ni latencias medidas, lo que limita la planificación de despliegue en entornos con requisitos estrictos de rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientvit_l1
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación meteorológica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base EfficientViT-L1 en timm: https://huggingface.co/timm/efficientvit_l1.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
