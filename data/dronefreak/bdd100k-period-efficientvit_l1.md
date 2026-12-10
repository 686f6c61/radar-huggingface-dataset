# dronefreak/bdd100k-period-efficientvit_l1

## Resumen

EfficientViT-L1 finetuneado para clasificación de momento del día (time-of-day) en escenas de conducción sobre el dataset BDD100K. Lo desarrolla el usuario dronefreak como parte del proyecto BDD100K-Toolkit, un conjunto de herramientas para preparar, entrenar y evaluar modelos sobre BDD100K con splits y métricas consistentes. El modelo parte del checkpoint preentrenado `timm/efficientvit_l1.r224_in1k` y se ajusta para una tarea de cuatro clases: daytime, night, dawn or dusk y unknown.

La relevancia práctica está en que el momento del día es una variable crítica en sistemas de conducción autónoma y ADAS: condiciona la exposición, el contraste y el rendimiento de detectores y segmentadores. Disponer de un clasificador ligero (49,5 M de parámetros) que etiquete la escena permite activar pipelines específicos por condición de iluminación, filtrar datasets o enrutar modelos especializados.

La arquitectura es EfficientViT, un transformer de visión eficiente con atención lineal, disponible en la librería timm. El modelo se distribuye en safetensors con licencia Apache 2.0 y está pensado para inferencia sobre imágenes individuales a 224x224 píxeles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer con atención lineal) |
| Parámetros totales | 49.494.500 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (clasificación visual, sin componente textual) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB); también `best.pt` con pesos EMA y metadatos de entrenamiento |

## Arquitectura y entrenamiento

El modelo base es EfficientViT-L1, una familia de vision transformers diseñada para eficiencia computacional mediante atención lineal en lugar de la atención cuadrática estándar, lo que reduce el coste a medida que crece la resolución. El checkpoint de partida es `timm/efficientvit_l1.r224_in1k`, preentrenado en ImageNet-1k a 224x224. Sobre esa base se realiza un finetune supervisado para clasificación de cuatro clases.

Los datos de entrenamiento proceden del dataset `dronefreak/BDD100K-Period-Classification`, derivado del campo `attributes.timeofday` de BDD100K. La evaluación se realiza sobre el split de test de 10.000 imágenes. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de aumento, RLHF/DPO (no aplicables aquí) u otras innovaciones. Sí se menciona que el checkpoint `best.pt` conserva pesos EMA y metadatos de entrenamiento.

## Capacidades

- Clasificación de imágenes en cuatro clases de momento del día: daytime, night, dawn or dusk y unknown.
- Salida de probabilidades por clase vía softmax, adecuada para umbrales de confianza y enrutamiento condicional.
- Integración nativa con timm mediante `timm.create_model("hf-hub:dronefreak/bdd100k-period-efficientvit_l1", pretrained=True)`.
- Preprocesado autocontenido: la configuración de tamaño de entrada, media/desviación y nombres de etiquetas se lee desde `config.json` (`pretrained_cfg`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un clasificador de visión puro.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Enrutamiento condicional en pipelines ADAS: clasificar cada frame o clip como día, noche o crepúsculo para activar detectores o ajustes de exposición específicos por condición de iluminación, aprovechando la ligereza del modelo (49,5 M de parámetros).
- Curado y filtrado de datasets de conducción: etiquetar automáticamente grandes colecciones de imágenes de dashcam por momento del día antes de entrenar modelos downstream, reduciendo el etiquetado manual.
- Preprocesado en sistemas de percepción embarcados: al ser un modelo pequeño y con atención lineal, puede ejecutarse en hardware de borde para decidir qué rama de un pipeline de percepción conviene usar.
- Análisis de robustez de modelos de visión: segmentar un conjunto de evaluación por condición de iluminación y medir la degradación de detectores o segmentadores en noche y crepúsculo.
- Monitorización de flotas y telemetría visual: clasificar imágenes de cámaras de vehículos para generar estadísticas de operación por franja horaria o detectar condiciones adversas.
- Etiquetado auxiliar en anotación semiautomática: predecir el momento del día como atributo preliminar que los anotadores revisan, acelerando la construcción de datasets tipo BDD100K.
- Filtrado de contenido en aplicaciones de vídeo de tráfico: separar clips nocturnos y diurnos para análisis o para seleccionar modelos de realce de imagen adecuados.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10.000 imágenes) del dataset `dronefreak/BDD100K-Period-Classification`. No verificados de forma independiente.

| Métrica | Valor |
|---|---|
| Top-1 accuracy | 93,98 % |
| Macro F1 | 82,68 % |
| Balanced accuracy | 78,45 % |
| Macro precision | 88,75 % |
| Macro recall | 78,45 % |

Desglose por clase:

| Clase | Precision | Recall | F1 | Imágenes de test |
|---|---|---|---|---|
| dawn or dusk | 71,63 % | 52,57 % | 60,64 % | 778 |
| daytime | 93,45 % | 96,67 % | 95,04 % | 5.258 |
| night | 97,93 % | 98,83 % | 98,38 % | 3.929 |
| unknown | 92,00 % | 65,71 % | 76,67 % | 35 (pocas) |

Comparativa del model zoo del autor (mismo split de test, ordenada por top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 94,01 % | 83,19 % | 79,63 % | 87,95 % |
| **EfficientViT-L1** | **93,98 %** | **82,68 %** | **78,45 %** | **88,75 %** |
| ConvNeXt-Atto | 93,95 % | 80,75 % | 76,82 % | 86,39 % |
| EfficientViT-B2 | 93,92 % | 82,53 % | 78,88 % | 87,49 % |
| RepViT-M2.3 | 93,89 % | 82,35 % | 78,49 % | 87,72 % |
| YOLO11n | 93,79 % | 80,13 % | 75,19 % | 88,20 % |
| EfficientViT-B1 | 93,77 % | 82,63 % | 78,93 % | 88,38 % |
| EfficientViT-B3 | 93,77 % | 81,04 % | 76,29 % | 88,43 % |
| YOLO11s | 93,73 % | 81,22 % | 77,49 % | 86,42 % |
| EfficientViT-B0 | 93,71 % | 80,98 % | 77,14 % | 86,44 % |
| YOLO26n | 93,61 % | 80,41 % | 77,72 % | 83,88 % |
| MobileNetV4-Conv-Small | 93,57 % | 80,22 % | 76,22 % | 86,06 % |
| YOLOv8n | 93,56 % | 80,85 % | 76,26 % | 87,87 % |
| MobileNetV4-Conv-Large | 93,46 % | 80,21 % | 74,88 % | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 200 MB para los pesos (49,5 M de parámetros). En fp16 o bf16, aproximadamente 100 MB. Con un batch pequeño el consumo total se mantiene por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna sirve; para producción de alto throughput, A100 o H100; para desarrollo y despliegue en borde, RTX 4090, RTX 3090 o GPUs de gama media.
- Cabe holgadamente en GPU de consumo, incluida una GTX 1660 o una RTX 3060, e incluso en hardware de borde tipo Jetson.
- Opciones de despliegue: timm + PyTorch (ruta oficial documentada), exportación a ONNX/TensorRT o a formatos ligeros para inferencia en borde. No hay soporte documentado específico para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con alternativas del mismo model zoo del autor, todas evaluadas sobre el mismo split de test:

| Modelo | Parámetros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientViT-L1 (este) | 49,5 M | 93,98 % | 82,68 % | apache-2.0 | Hugging Face (timm) |
| TinyViT-21M | no disponible | 94,01 % | 83,19 % | no disponible | Hugging Face (timm) |
| EfficientViT-B2 | no disponible | 93,92 % | 82,53 % | no disponible | Hugging Face (timm) |
| YOLO11n | no disponible | 93,79 % | 80,13 % | no disponible | Ultralytics / Hugging Face |

TinyViT-21M obtiene ligeramente mejor top-1 y macro F1, mientras que EfficientViT-L1 destaca en macro precision (88,75 %). Las diferencias entre los modelos punteros son de décimas de punto, por lo que la elección debe considerar además el coste computacional y la facilidad de despliegue.

## Limitaciones y advertencias

- La clase "dawn or dusk" es claramente la más débil: recall de 52,57 % y F1 de 60,64 %, lo que implica confusión frecuente con daytime o night en condiciones de baja luz.
- La clase "unknown" tiene solo 35 imágenes de test, por lo que sus métricas son poco fiables y no representativas.
- El desequilibrio de clases (5.258 daytime frente a 778 dawn or dusk) condiciona el rendimiento; la accuracy global de 93,98 % oculta un rendimiento sensiblemente inferior en la clase minoritaria relevante.
- Es una tarea no oficial derivada de BDD100K; las etiquetas provienen del campo `attributes.timeofday` y pueden contener ruido o ambigüedad.
- Los resultados son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- Riesgo de degradación ante dominios distintos al de BDD100K (otras cámaras, países, condiciones meteorológicas), dado que el finetune se realiza sobre un único dataset.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling; no debe presentarse como tal.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones de BDD100K para el uso de los datos originales.
- No se documentan sesgos demográficos o geográficos específicos, pero al derivar de BDD100K (mayoritariamente escenas de conducción en EE. UU.) puede no generalizar a otras regiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-period-efficientvit_l1
- Dataset de la tarea: https://huggingface.co/datasets/dronefreak/BDD100K-Period-Classification
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Modelo base en timm: https://huggingface.co/timm/efficientvit_l1.r224_in1k
- Paper de EfficientViT: https://arxiv.org/abs/2205.14756
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
