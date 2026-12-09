# dronefreak/bdd100k-weather-efficientformerv2_l

## Resumen

EfficientFormerV2-L ajustado para clasificación meteorológica sobre el conjunto de datos BDD100K. Lo desarrolla el usuario dronefreak como parte de BDD100K-Toolkit, un conjunto de herramientas para preparar BDD100K, entrenar modelos sobre él y evaluarlos con las mismas métricas y particiones. El modelo resuelve una tarea concreta de visión por computador: asignar a cada imagen de escena de conducción una de siete categorías meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy, unknown) derivadas del campo de atributos `weather` de BDD100K.

Se trata de un clasificador de imágenes puro, no de un modelo generativo: no procesa texto ni mantiene conversaciones. Parte del checkpoint `timm/efficientformerv2_l.snap_dist_in1k`, preentrenado en ImageNet-1k, y se ajusta fino sobre la partición de entrenamiento del dataset meteorológico. Con 25,75 millones de parámetros y un repositorio de 0,2 GB, es un modelo ligero pensado para integrarse en pipelines de percepción de vehículos autónomos o en sistemas de análisis de flotas.

Su relevancia actual radica en la licencia Apache-2.0, su reducido coste computacional y su integración nativa con `timm`, lo que facilita el despliegue en entornos de producción con restricciones de latencia. No obstante, el rendimiento es desigual entre clases: la clase mayoritaria (clear) alcanza un F1 de 91,88 %, mientras que foggy no se predice correctamente en ningún caso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientFormerV2-L (transformer híbrido con atención local y bloques convolucionales) |
| Parametros totales | 25.754.102 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen según `pretrained_cfg`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (pesos principales) y `best.pt` (checkpoint de entrenamiento con EMA) |

## Arquitectura y entrenamiento

EfficientFormerV2-L es una arquitectura de visión híbrida que combina bloques convolucionales con mecanismos de atención, diseñada para ofrecer un compromiso entre precisión y eficiencia en dispositivos con recursos limitados. El checkpoint base `timm/efficientformerv2_l.snap_dist_in1k` fue preentrenado en ImageNet-1k con destilación (snap_dist) y posteriormente ajustado fino sobre el dataset `dronefreak/BDD100K-Weather-Classification`.

El ajuste se realizó como parte de BDD100K-Toolkit, con evaluación sobre la partición `test` de 10.000 imágenes. La model card no detalla el número de épocas, la composición exacta del dataset de ajuste, la resolución de entrada ni si se aplicaron técnicas de aumento de datos o balanceo de clases. El checkpoint de entrenamiento conserva pesos EMA y metadatos de entrenamiento en `best.pt`. No se documenta el uso de RLHF, DPO ni decodificación especulativa, ya que no es un modelo generativo.

## Capacidades

- Clasificación de imágenes en siete clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Inferencia directa con `timm.create_model` y pesos cargados desde Hugging Face Hub.
- Integración con `torchvision.transforms` para preprocesado (redimensionado, normalización) según la configuración del modelo.
- Etiquetas de clase accesibles desde `pretrained_cfg["label_names"]`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No dispone de modo thinking, visión general, audio ni capacidades multilingües más allá de las etiquetas en inglés.
- Diseñado para inferencia de baja latencia en entornos de producción con recursos moderados.

## Casos de uso

- Clasificación meteorológica en pipelines de conducción autónoma: el modelo etiqueta cada fotograma de una secuencia de cámara con la condición meteorológica dominante, lo que permite a un sistema de percepción adaptar parámetros de detección o alertar sobre condiciones adversas.
- Análisis de flotas y telemetría: procesamiento por lotes de imágenes de vehículos para generar informes agregados de exposición a lluvia, nieve o niebla por ruta y franja horaria.
- Filtrado y curación de datasets: clasificación automática de grandes volúmenes de imágenes de conducción para separar escenas por clima antes de entrenar otros modelos.
- Sistemas de alerta temprana en vehículos conectados: inferencia en el vehículo o en el borde para detectar condiciones de baja visibilidad y activar avisos.
- Monitorización de infraestructuras viarias: análisis de cámaras de tráfico para caracterizar el estado meteorológico de tramos concretos.
- Preetiquetado en anotación humana: generación de etiquetas preliminares que reducen el esfuerzo de revisión manual en proyectos de visión para automoción.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre la partición `test` (10.000 imágenes) del dataset `dronefreak/BDD100K-Weather-Classification`. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 83,27 % |
| Top-5 accuracy | 99,78 % |
| Macro F1 | 65,93 % |
| Balanced accuracy | 65,03 % |
| Macro precision | 67,12 % |
| Macro recall | 65,03 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| clear | 91,15 % | 92,63 % | 91,88 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 66,38 % | 69,49 % | 67,90 % | 1239 |
| partly cloudy | 69,10 % | 65,45 % | 67,22 % | 738 |
| rainy | 84,83 % | 70,46 % | 76,98 % | 738 |
| snowy | 86,28 % | 79,32 % | 82,66 % | 769 |
| unknown | 72,08 % | 77,87 % | 74,86 % | 1157 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un único lote de imagen; el modelo tiene 25,75 M de parámetros y un repositorio de 0,2 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090, RTX 3060 y GPUs integradas de portátiles.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `timm` con PyTorch, exportación a ONNX, TorchScript o TensorRT para producción; también es viable con `transformers` si se envuelve el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por imagen en GPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

Comparativa con alternativas del mismo zoo de modelos, evaluadas sobre la misma partición `test` según la model card:

| Modelo | Top-1 | Macro F1 | Balanced acc | Macro precision |
|---|---|---|---|---|
| TinyViT-21M | 83,90 % | 68,65 % | 67,15 % | 74,81 % |
| EfficientViT-B3 | 83,51 % | 68,17 % | 66,34 % | 81,75 % |
| EfficientViT-B2 | 83,46 % | 66,07 % | 65,04 % | 67,54 % |
| **EfficientFormerV2-L** | **83,27 %** | **65,93 %** | **65,03 %** | **67,12 %** |
| RepViT-M1.5 | 83,19 % | 67,78 % | 65,71 % | 81,56 % |
| EfficientViT-L1 | 83,13 % | 65,70 % | 65,11 % | 66,46 % |
| RepViT-M2.3 | 83,02 % | 65,46 % | 64,33 % | 67,02 % |
| ConvNeXt-Atto | 83,00 % | 67,44 % | 65,25 % | 81,38 % |

En parámetros, EfficientFormerV2-L (25,75 M) es comparable a TinyViT-21M y EfficientViT-B3, y superior a ConvNeXt-Atto. La comparativa de licencias y disponibilidad de los modelos alternativos no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La clase foggy no se clasifica correctamente en ningún caso (0 % de precisión y recall sobre 13 imágenes de test); debe considerarse no soportada.
- Fuerte desbalance de clases: clear concentra 5346 de las 10.000 imágenes de test, lo que explica la diferencia entre la alta accuracy top-1 (83,27 %) y el macro F1 mucho más bajo (65,93 %).
- Riesgo de sesgo hacia condiciones meteorológicas mayoritarias y de infrarrepresentación de condiciones adversas poco frecuentes.
- No es un modelo generativo: no produce texto, no razona y no admite instrucciones en lenguaje natural.
- La resolución de entrada y el preprocesado deben obtenerse de `pretrained_cfg`; un preprocesado incorrecto degrada la precisión.
- Licencia Apache-2.0, que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos de BDD100K.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No se documentan sesgos geográficos ni demográficos, pero al derivarse de BDD100K pueden heredarse sesgos del dataset original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientformerv2_l
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación meteorológica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientformerv2_l.snap_dist_in1k
- Paper de EfficientFormerV2: https://arxiv.org/abs/2212.08059
- Paper de BDD100K: https://arxiv.org/abs/1805.04687
