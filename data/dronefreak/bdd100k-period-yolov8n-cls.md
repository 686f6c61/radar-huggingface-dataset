# dronefreak/bdd100k-period-yolov8n-cls

## Resumen

El modelo `dronefreak/bdd100k-period-yolov8n-cls` es un clasificador de imágenes derivado de YOLOv8n (la variante nano de la familia YOLOv8 de Ultralytics) y ajustado por el desarrollador dronefreak para una tarea muy concreta: clasificar el momento del día en escenas de conducción. Distingue cuatro clases (daytime, night, dawn or dusk y unknown) a partir del campo `attributes.timeofday` del conjunto de datos BDD100K. Con 1.450.228 parámetros, es un modelo extremadamente ligero pensado para integrarse en pipelines de visión por computador de vehículos autónomos o sistemas de asistencia a la conducción.

La relevancia del modelo reside en su nicho: aunque la exactitud top-1 global alcanza el 93,56 %, las métricas macro (F1 del 80,85 %, recall balanceado del 76,26 %) revelan un fuerte desequilibrio entre clases. La clase "dawn or dusk" es la más difícil, con un F1 del 58,10 %, mientras que "night" alcanza el 98,24 %. El modelo forma parte del ecosistema BDD100K-Toolkit, un conjunto de herramientas que permite preparar el dataset, entrenar y evaluar con las mismas particiones y métricas.

Se trata de un modelo de clasificación de imágenes, no de un modelo de lenguaje, por lo que las secciones habituales sobre contexto, cuantización o tool calling no aplican y se indican como no disponibles. Su valor práctico está en la inferencia rápida en dispositivos con recursos limitados, no en tareas generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), adaptada a clasificación de imágenes |
| Parametros totales | 1.450.228 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y best.pt; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no aplica (clasificación visual; etiquetas en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv8n en su configuración de clasificación, una red convolucional ligera de la familia Ultralytics. El modelo parte de los pesos preentrenados de `Ultralytics/YOLOv8` y se ajusta finamente sobre el dataset `dronefreak/BDD100K-Period-Classification`, derivado de BDD100K. La tarea es una clasificación de 4 clases: daytime, night, dawn or dusk y unknown. El entrenamiento se realizó con un máximo de 50 épocas, de las cuales se completaron 28, seleccionando la mejor época según la métrica de validación (el detalle de la configuración de entrenamiento aparece truncado en la model card).

No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, ya que no aplican a este tipo de modelo. Tampoco se especifica el número de tokens de entrenamiento (concepto de NLP) ni la composición exacta del dataset más allá de su origen en BDD100K. El conjunto de test consta de 10.000 imágenes, con un fuerte desbalance: 5.258 de daytime, 3.929 de night, 778 de dawn or dusk y solo 35 de unknown.

## Capacidades

- Clasificación de imágenes en 4 clases de momento del día: daytime, night, dawn or dusk y unknown.
- Inferencia sobre imágenes individuales de escenas de conducción (street-level).
- Integración con la librería Ultralytics mediante `YOLO(...)` y acceso a `probs.top1` y `probs.top1conf`.
- Modelo extremadamente ligero (1,4 M de parámetros), apto para despliegue en dispositivos con recursos limitados.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación previa en pipelines de conducción autónoma: etiquetar cada frame como day/night/dawn-dusk antes de aplicar modelos de detección o segmentación, de modo que se activen umbrales o preprocesados específicos según la iluminación.
- Filtrado y organización de datasets de vídeo: procesar grandes volúmenes de imágenes de cámaras de tráfico para separar escenas nocturnas o de crepúsculo y facilitar el muestreo estratificado en entrenamiento.
- Control de calidad de anotaciones: detectar discrepancias entre la etiqueta `attributes.timeofday` original y la predicción del modelo, señalando imágenes candidatas a revisión manual.
- Sistemas de asistencia a la conducción (ADAS) de bajo coste: activar automáticamente el modo nocturno de la cámara o ajustar la exposición y el contraste según la clase predicha, con latencia mínima gracias al reducido tamaño del modelo.
- Análisis de flotas y telemetría visual: agregar estadísticas de conducción por franja horaria (por ejemplo, porcentaje de trayectos nocturnos) a partir de capturas de vehículos.
- Prototipado rápido en el borde (edge computing): desplegar el clasificador en dispositivos embebidos o Raspberry Pi para experimentos de visión en tiempo real, dado que 1,4 M de parámetros caben holgadamente en memoria.
- Investigación reproducible: usar el modelo como baseline en el ecosistema BDD100K-Toolkit para comparar arquitecturas de clasificación bajo las mismas particiones y métricas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10.000 imágenes). No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 93,56 % |
| Macro F1 | 80,85 % |
| Balanced accuracy | 76,26 % |
| Macro precision | 87,87 % |
| Macro recall | 76,26 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| dawn or dusk | 69,34 % | 50,00 % | 58,10 % | 778 |
| daytime | 92,85 % | 96,56 % | 94,67 % | 5.258 |
| night | 98,00 % | 98,47 % | 98,24 % | 3.929 |
| unknown | 91,30 % | 60,00 % | 72,41 % | 35 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 1,4 M de parámetros los pesos ocupan unos pocos megabytes, por lo que cualquier GPU con al menos 1-2 GB es suficiente.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable. En GPU, cualquier modelo consumer (GTX 1650, RTX 3050, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer e incluso en dispositivos embebidos (Raspberry Pi, Jetson Nano).
- Opciones de despliegue: librería Ultralytics (PyTorch), exportación a ONNX, TensorRT o TorchScript según la documentación de Ultralytics; no se documentan variantes GGUF ni integración con Ollama/vLLM (no aplica).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo de modelos, evaluadas sobre el mismo split de test según la model card:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| EfficientViT-L1 | 93,98 % | 82,68 % | 78,45 % | 88,75 % |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| **YOLOv8n (este modelo)** | **93,56 %** | **80,85 %** | **76,26 %** | **87,87 %** |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| ResNet-18 | 93,32 % | 80,50 % | 76,72 % | 85,87 % |

En términos de top-1, TinyViT-21M y EfficientViT-L1 superan ligeramente a YOLOv8n, aunque con mayor coste computacional. YOLOv8n se sitúa en la zona media del zoo, con un equilibrio razonable entre precisión y tamaño. La licencia AGPL-3.0 es común a los modelos derivados de Ultralytics y puede ser restrictiva para uso comercial cerrado.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: la clase "dawn or dusk" obtiene un F1 del 58,10 % y un recall del 50 %, por lo que el modelo falla en la mitad de los casos de crepúsculo.
- La clase "unknown" solo tiene 35 imágenes de test, por lo que sus métricas (F1 del 72,41 %) son poco fiables estadísticamente.
- Riesgo de sesgo hacia las clases mayoritarias (daytime y night), que dominan el dataset.
- El modelo está especializado exclusivamente en escenas de conducción de BDD100K; su generalización a otras cámaras, países o condiciones es incierta.
- Licencia AGPL-3.0: el uso comercial en productos propietarios requiere revisión legal; no es una licencia permisiva.
- No se documentan sesgos demográficos ni geográficos específicos, pero BDD100K tiene una distribución geográfica concreta que puede no representar otros entornos.
- Las métricas son declaradas por el autor y no han sido verificadas de forma independiente.
- No apto para tareas generativas, de razonamiento o de lenguaje; cualquier uso fuera de la clasificación visual de momento del día no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-yolov8n-cls
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Paper de YOLOv8 (referencia de la familia): https://arxiv.org/abs/2304.00501
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
