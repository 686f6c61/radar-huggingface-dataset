# dronefreak/bdd100k-weather-yolo26n-cls

## Resumen

YOLO26n finetuneado para clasificación meteorológica sobre BDD100K es un modelo de clasificación de imágenes desarrollado por el usuario dronefreak, derivado del backbone YOLO26n de Ultralytics. Su tarea concreta es asignar a cada fotograma de conducción una de siete categorías meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy, unknown) a partir del campo `attributes.weather` del dataset BDD100K. Con 1.550.231 parámetros, es un modelo extremadamente ligero pensado para inferencia en tiempo real en entornos con recursos limitados.

El modelo forma parte del proyecto BDD100K-Toolkit, una herramienta de código abierto que cubre la preparación del dataset, el entrenamiento y la evaluación con métricas homogéneas sobre los mismos splits. La tarea de clasificación meteorológica es no oficial y sigue la convención del dataset homónimo de Kaggle. Su relevancia radica en que permite etiquetar condiciones ambientales como paso previo a pipelines de conducción autónoma, selección de datos o aumento de dataset.

La arquitectura subyacente es una CNN de la familia YOLO26 en configuración nano, adaptada de detección a clasificación. El checkpoint se distribuye en formato PyTorch (`best.pt`) y safetensors, con licencia AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN YOLO26n (Ultralytics), cabeza de clasificación |
| Parametros totales | 1.550.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors, PyTorch (`best.pt`) |

## Arquitectura y entrenamiento

El modelo parte de YOLO26n, la variante nano de la familia YOLO26 de Ultralytics, una arquitectura convolucional optimizada para eficiencia computacional. Sobre ese backbone se ha sustituido la cabeza de detección por una cabeza de clasificación de 7 clases, entrenada mediante finetuning supervisado sobre el dataset BDD100K Weather Classification. No se documenta en la información disponible el número de tokens o épocas de entrenamiento, la composición exacta del dataset más allá de las etiquetas meteorológicas, ni si se aplicaron técnicas de aumento de datos específicas.

La innovación principal no reside en la arquitectura sino en el ecosistema: el entrenamiento y la evaluación se realizan dentro de BDD100K-Toolkit, que garantiza métricas reproducibles sobre el mismo split de test (10.000 imágenes) para todos los modelos del zoo. El modelo base YOLO26 aparece referenciado con el paper arXiv:2606.03748, y el dataset BDD100K original con arXiv:1805.04687.

## Capacidades

- Clasificación de imágenes en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy, unknown.
- Inferencia de baja latencia gracias a su tamaño reducido (1,55 M de parámetros).
- Integración nativa con la librería Ultralytics (`YOLO(...)`), incluyendo acceso a probabilidades por clase (`probs.top1`, `probs.top1conf`).
- Salida de probabilidades Top-1 y Top-5.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta generación de texto, código ni matemáticas.
- No dispone de capacidades multilingües ni de audio.
- No incorpora modo thinking ni visión más allá de la clasificación de imagen completa.

## Casos de uso

- Etiquetado automático de condiciones meteorológicas en datasets de conducción: el modelo clasifica fotogramas de BDD100K o de cámaras de vehículo para enriquecer metadatos sin anotación manual, aprovechando su bajo coste computacional.
- Filtrado y selección de datos para entrenamiento: en pipelines de datos a gran escala, se usa para separar escenas lluviosas, nevadas o despejadas y equilibrar la distribución del dataset antes de entrenar modelos de detección o segmentación.
- Preprocesado en sistemas ADAS: clasificar la meteorología en tiempo real permite activar o desactivar módulos de percepción específicos (por ejemplo, ajustar umbrales de detección en lluvia o nieve).
- Aumento de dataset condicionado: identificar imágenes clear para aplicar transformaciones sintéticas de lluvia o niebla y generar variantes etiquetadas de forma coherente.
- Monitorización de flotas y telemetría: clasificar condiciones ambientales a partir de imágenes de cámaras de vehículos para análisis logístico o de seguridad vial.
- Prototipado rápido en dispositivos embebidos: con 1,55 M de parámetros, cabe en GPUs de consumo e incluso en hardware de borde, lo que permite desplegarlo en Jetson o Raspberry Pi con acelerador para demos y pruebas de concepto.
- Baseline en investigación: sirve como referencia ligera para comparar arquitecturas de clasificación meteorológica dentro del zoo de BDD100K-Toolkit.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split `test` (10.000 imágenes), no verificados de forma independiente:

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 82,04 % |
| Top-5 accuracy | 99,77 % |
| Macro F1 | 64,09 % |
| Balanced accuracy | 62,46 % |
| Macro precision | 66,57 % |
| Macro recall | 62,46 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes test |
|---|---|---|---|---|
| clear | 89,75 % | 92,85 % | 91,28 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 63,66 % | 71,83 % | 67,50 % | 1239 |
| partly cloudy | 68,77 % | 63,55 % | 66,06 % | 738 |
| rainy | 88,68 % | 64,77 % | 74,86 % | 738 |
| snowy | 83,12 % | 68,53 % | 75,12 % | 769 |
| unknown | 72,04 % | 75,71 % | 73,83 % | 1157 |

Comparativa dentro del zoo del autor (mismo split de test, ordenado por Top-1):

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| EfficientFormerV2-L | 83,27 % | 65,93 % | 65,03 % | 67,12 % |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |
| EfficientFormerV2-S2 | 82,90 % | 65,50 % | 64,68 % | 66,98 % |
| EfficientViT-B0 | 82,79 % | 65,10 % | 63,62 % | 67,11 % |
| EfficientViT-B1 | 82,67 % | 64,95 % | 63,59 % | 66,83 % |
| MobileNetV4-Conv-Large | 82,20 % | 66,62 % | 64,68 % | 80,26 % |
| ResNet-18 | 82,19 % | 64,30 % | 62,97 % | 66,08 % |
| MobileNetV4-Conv-Small | 82,16 % | 66,51 % | 64,37 % | 80,44 % |
| **YOLO26n** | **82,04 %** | **64,09 %** | **62,46 %** | **66,57 %** |
| YOLO11s | 81,91 % | 63,81 % | 62,05 % | 66,35 % |
| YOLO26s | 81,46 % | 65,14 % | 62,61 % | 69,75 % |
| YOLOv8s | 81,40 % | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia, dado el tamaño de 1,55 M de parámetros; en la práctica el modelo ocupa pocos cientos de MB incluyendo overhead de PyTorch.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en tiempo real se recomienda RTX 4090, A100 o H100 si se procesan muchos flujos simultáneos. Para despliegue de borde, Jetson Orin Nano o similares.
- Cabe holgadamente en GPUs de consumo: GTX 1650, RTX 3050, RTX 4060, etc.
- Opciones de despliegue: Ultralytics (nativo), exportación a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics. No se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26n (este) | 1,55 M | 82,04 % | 64,09 % | AGPL-3.0 | Hugging Face |
| TinyViT-21M | no disponible | 83,90 % | 68,65 % | no disponible | zoo del autor |
| EfficientViT-B3 | no disponible | 83,51 % | 68,17 % | no disponible | zoo del autor |
| ResNet-18 | no disponible | 82,19 % | 64,30 % | no disponible | zoo del autor |
| MobileNetV4-Conv-Small | no disponible | 82,16 % | 66,51 % | no disponible | zoo del autor |

En la comparativa del propio autor, YOLO26n queda por debajo de TinyViT-21M y EfficientViT-B3 en Top-1 y Macro F1, y ligeramente por encima de YOLO11s y YOLO26s en Top-1. La ventaja principal es su tamaño reducido y su integración con el ecosistema Ultralytics; la desventaja es un Macro F1 inferior al de alternativas como ConvNeXt-Atto o RepViT-M1.5.

## Limitaciones y advertencias

- La clase `foggy` no se clasifica correctamente en ningún caso del test (13 imágenes), por lo que debe considerarse no soportada.
- El rendimiento es muy desigual por clase: `clear` alcanza F1 91,28 % mientras que `partly cloudy` baja a 66,06 % y `overcast` a 67,50 %.
- El desbalance del dataset (5346 imágenes clear frente a 13 foggy) condiciona el entrenamiento y las métricas macro.
- Riesgo de confusión entre clases visualmente próximas (overcast, partly cloudy, unknown), reflejado en el Macro F1 de 64,09 %.
- Las métricas son declaradas por el autor y no están verificadas de forma independiente (`verified: false`).
- Licencia AGPL-3.0: el uso en productos o servicios propietarios exige liberar el código derivado o adquirir una licencia comercial de Ultralytics; revisar compatibilidad antes de producción.
- No es un modelo de lenguaje: no admite prompts textuales, tool calling ni razonamiento; su única salida es una distribución de probabilidad sobre 7 clases.
- No se documentan sesgos geográficos o demográficos del dataset BDD100K que puedan afectar a la generalización fuera de las condiciones de captura originales.
- El modelo está entrenado sobre imágenes de conducción; su uso en dominios distintos (drones, interiores, cámaras fijas) no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-yolo26n-cls
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación meteorológica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper YOLO26 (referenciado en la model card): https://arxiv.org/abs/2606.03748
- Paper BDD100K: https://arxiv.org/abs/1805.04687
