# dronefreak/bdd100k-period-yolo26n-cls

## Resumen

El modelo `dronefreak/bdd100k-period-yolo26n-cls` es un clasificador de imágenes obtenido por ajuste fino (*fine-tuning*) de YOLO26n, la variante nano de la familia YOLO26 de Ultralytics. Lo desarrolla el usuario dronefreak en el contexto del proyecto BDD100K-Toolkit, un conjunto de herramientas para preparar, entrenar y evaluar modelos sobre el conjunto de datos BDD100K de conducción autónoma. Su tarea concreta es clasificar cada imagen de escena de conducción en una de cuatro categorías de momento del día: diurno, nocturno, amanecer o atardecer, y desconocido.

La relevancia del modelo es doble. Por un lado, resuelve una subtarea de preprocesado muy útil en pipelines de visión para conducción autónoma: conocer las condiciones de iluminación permite enrutar imágenes a detectores especializados, activar modos de mejora o filtrar datos de entrenamiento. Por otro, demuestra que una red de apenas 1,5 millones de parámetros puede alcanzar un 93,61 % de top-1 en el split de test, compitiendo con arquitecturas de clasificación mucho más pesadas como TinyViT o EfficientViT.

Se trata de un modelo pequeño, entrenado sobre un dataset derivado de BDD100K y publicado en Hugging Face con licencia AGPL-3.0. No es un modelo de lenguaje ni un modelo generativo: es un clasificador de imágenes puro basado en la librería Ultralytics, con pesos en safetensors y un checkpoint `best.pt` para su uso directo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLO26n (Ultralytics) adaptada a clasificación de imágenes |
| Parametros totales | 1.546.388 (aproximadamente 1,5 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, y se reutiliza como extractor de características para una cabeza de clasificación de cuatro clases. La arquitectura es una red convolucional, no un transformer, lo que explica su reducido tamaño (1,5 M de parámetros) y su idoneidad para despliegue en dispositivos con recursos limitados. El ajuste fino se realizó con el framework Ultralytics, que gestiona el entrenamiento de clasificación mediante su API habitual.

El entrenamiento se llevó a cabo sobre el dataset `dronefreak/BDD100K-Period-Classification`, derivado del campo `attributes.timeofday` de BDD100K, con hasta 50 épocas configuradas y 28 épocas efectivamente ejecutadas (el checkpoint elegido corresponde a la mejor época). No se documentan en la información disponible detalles sobre composición exacta del dataset, aumento de datos ni técnicas de regularización. La evaluación se realizó sobre el split de test de 10.000 imágenes, con métricas macro y por clase.

## Capacidades

- Clasificación de imágenes de escenas de conducción en cuatro clases: diurno, nocturno, amanecer o atardecer, y desconocido.
- Extracción de probabilidades por clase mediante `model(...)[0].probs`, con acceso a la clase predicha y su confianza.
- Integración nativa con la librería Ultralytics y con el ecosistema PyTorch.
- Carga directa desde Hugging Face mediante `hf_hub_download`.
- Inferencia sobre imágenes individuales o lotes, según la API de Ultralytics.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador visual puro.
- No dispone de modo de razonamiento (*thinking*) ni de procesamiento de audio o vídeo más allá del fotograma a fotograma.

## Casos de uso

- Preprocesado en pipelines de conducción autónoma: clasificar cada fotograma por momento del día antes de pasarlo a detectores o segmentadores, de modo que se puedan aplicar umbrales o modelos específicos según la iluminación. Su tamaño de 1,5 M de parámetros permite ejecutarlo en tiempo real como etapa previa.
- Filtrado y curado de datasets: etiquetar automáticamente grandes volúmenes de imágenes de cámaras de vehículo para equilibrar la proporción de escenas diurnas y nocturnas en conjuntos de entrenamiento.
- Enrutamiento condicional de modelos: en un sistema con varios detectores especializados, usar la salida del clasificador para seleccionar el detector adecuado (por ejemplo, un detector entrenado para noche frente a uno para día).
- Monitorización de flotas y análisis de exposición: procesar grabaciones de dashcams para estimar la proporción de conducción nocturna de una flota, con fines de seguridad o de tarificación de seguros.
- Activación de mejoras de imagen: decidir cuándo aplicar realce de contraste o reducción de ruido en cámaras de bajo coste según la clase predicha.
- Investigación en visión para conducción: servir como línea base ligera y reproducible en experimentos sobre BDD100K, dado que el autor publica métricas sobre el mismo split para comparar con otras arquitecturas del model zoo.
- Sistemas embebidos y de borde: al tener 1,5 M de parámetros, es viable en dispositivos con poca memoria, como cámaras inteligentes o unidades de a bordo modestas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index, evaluados sobre el split de test (10.000 imágenes) del dataset `dronefreak/BDD100K-Period-Classification`. No están verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,61 % |
| Macro F1 | 80,41 % |
| Balanced accuracy | 77,72 % |
| Macro precision | 83,88 % |
| Macro recall | 77,72 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 68,37 % | 53,34 % | 59,93 % | 778 |
| daytime | 93,39 % | 95,97 % | 94,66 % | 5.258 |
| night | 97,90 % | 98,70 % | 98,30 % | 3.929 |
| unknown | 75,86 % | 62,86 % | 68,75 % | 35 (pocas) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado el tamaño de 1,5 M de parámetros. No se dispone de cifras oficiales.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; el modelo está pensado para CPU y dispositivos de borde. Funciona sin problema en RTX 4090, A100 o H100, pero no las necesita.
- Cabe en cualquier GPU de consumo e incluso en CPU; es adecuado para Raspberry Pi y dispositivos similares, aunque no se documentan latencias concretas.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX u otros formatos soportados por Ultralytics, y ejecución en CPU con PyTorch. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

El autor publica un model zoo evaluado sobre el mismo split de test. Se recogen aquí las alternativas más cercanas en rendimiento y tamaño:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| YOLO26n (este modelo) | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| ResNet-18 | 93,32 % | 80,50 % | 76,72 % | 85,87 % |

Todas las alternativas se evalúan sobre el mismo split y con las mismas métricas. TinyViT-21M y EfficientViT-L1 superan ligeramente a YOLO26n en top-1 y macro F1, pero con mayor coste computacional. Frente a YOLO11n y YOLOv8n, el modelo presenta un top-1 ligeramente inferior pero una balanced accuracy superior, lo que sugiere un mejor compromiso entre clases en presencia de desbalanceo. La licencia AGPL-3.0 es común a los modelos de Ultralytics; las alternativas como TinyViT o EfficientViT pueden tener licencias distintas que no se detallan en la información disponible.

## Limitaciones y advertencias

- El modelo clasifica únicamente cuatro clases de momento del día; no detecta objetos, no segmenta y no genera texto.
- La clase "dawn or dusk" es claramente la más débil (F1 de 59,93 %), con recall de solo 53,34 %, por lo que es probable que muchas imágenes de amanecer o atardecer se confundan con diurno o nocturno.
- La clase "unknown" tiene muy pocas muestras (35 imágenes de test), por lo que sus métricas son poco fiables.
- Riesgo de degradación ante dominios distintos de BDD100K: cámaras, ciudades, sensores o condiciones meteorológicas no representadas pueden reducir la precisión.
- La licencia AGPL-3.0 impone obligaciones copyleft para uso en servicios en red; conviene revisar su compatibilidad con el producto antes de un despliegue comercial.
- Los resultados son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos específicos más allá del desbalanceo de clases del dataset de origen.
- No se dispone de información sobre cuantización, latencia ni rendimiento en hardware concreto, lo que limita la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-yolo26n-cls
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Paper referenciado en los tags (arxiv:2606.03748): https://arxiv.org/abs/2606.03748
