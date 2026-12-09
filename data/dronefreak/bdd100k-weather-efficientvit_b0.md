# dronefreak/bdd100k-weather-efficientvit_b0

## Resumen

EfficientViT-B0 finetuneado para clasificación meteorológica sobre BDD100K es un modelo de visión por computador desarrollado por el usuario dronefreak (repo `dronefreak/bdd100k-weather-efficientvit_b0`). Resuelve una tarea concreta: clasificar escenas de conducción en siete categorías meteorológicas (clear, partly cloudy, overcast, rainy, snowy, foggy y unknown) a partir de los atributos por imagen del dataset BDD100K. Se trata de una tarea no oficial, alineada con el dataset de Kaggle del mismo nombre, integrada en el toolkit BDD100K-Toolkit.

El modelo parte de `timm/efficientvit_b0.r224_in1k` y se ha afinado con resolución de entrada de 224x224. Con solo 2.143.335 parámetros, es un clasificador extremadamente ligero pensado para escenarios de automoción donde el coste computacional y la latencia importan, como preprocesado de pipelines de percepción o etiquetado automático de clips de vídeo.

Su relevancia actual radica en la combinación de tamaño mínimo, licencia Apache 2.0 y métricas publicadas sobre un split de test de 10 000 imágenes. No es un modelo generativo ni multimodal: es un clasificador de imagen puro, por lo que su utilidad está acotada a esa tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (variante B0), transformer de visión eficiente con atención lineal, backbone de timm |
| Parametros totales | 2.143.335 (2,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de entrenamiento adicional `best.pt` en PyTorch) |

## Arquitectura y entrenamiento

EfficientViT-B0 es una arquitectura de visión tipo transformer eficiente que sustituye la atención softmax clásica por atención lineal, reduciendo el coste cuadrático y permitiendo un diseño compacto con pocos parámetros. El modelo base `timm/efficientvit_b0.r224_in1k` está preentrenado en ImageNet-1k a resolución 224x224; sobre él se ha realizado un finetune supervisado para clasificación de 7 clases meteorológicas.

El entrenamiento se llevó a cabo dentro de BDD100K-Toolkit, un conjunto de herramientas sin dependencias pesadas para preparar BDD100K, entrenar y evaluar con las mismas métricas y splits. La model card menciona el uso de pesos EMA (media móvil exponencial) en el checkpoint `best.pt`, pero no detalla el número de épocas, la composición exacta del dataset de entrenamiento, el uso de RLHF/DPO (no aplicable a clasificación) ni técnicas de aumento de datos. Las etiquetas provienen del campo `attributes.weather` por imagen de BDD100K, con una clase `unknown` para los casos sin etiqueta fiable.

## Capacidades

- Clasificación de imágenes de escenas de conducción en 7 clases meteorológicas: clear, partly cloudy, overcast, rainy, snowy, foggy y unknown.
- Salida de probabilidades por clase mediante softmax, con etiquetas accesibles desde `pretrained_cfg["label_names"]`.
- Integración nativa con `timm` vía `timm.create_model("hf-hub:...", pretrained=True)`.
- Preprocesado estandarizado (resize a 224x224, normalización con media y desviación de ImageNet) definido en `config.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio; es exclusivamente visión.
- No dispone de modo thinking ni de salidas estructuradas más allá de la distribución de probabilidad sobre clases.

## Casos de uso

- Etiquetado automático de clips de conducción: el modelo clasifica cada frame de un vídeo de dashcam en una de las 7 categorías meteorológicas, permitiendo filtrar o agrupar secuencias por condiciones climáticas antes de un análisis posterior.
- Preprocesado en pipelines de percepción autónoma: al ser un clasificador de 2,1 M de parámetros, puede ejecutarse en tiempo real en GPUs de gama baja o incluso CPU para activar subsistemas específicos (por ejemplo, detección de nieve o lluvia) antes de modelos más pesados.
- Selección de datos para entrenamiento: dado un gran corpus de imágenes de BDD100K, el modelo permite estratificar por clima y equilibrar datasets de entrenamiento de otros modelos de conducción autónoma.
- Monitorización de condiciones en flotas: integrado en un servicio de telemetría, clasifica imágenes periódicas de cámaras de vehículos para generar alertas meteorológicas agregadas por zona.
- Validación de datasets: sirve como baseline reproducible para comprobar la calidad de etiquetas meteorológicas en BDD100K, ya que el toolkit evalúa con las mismas métricas y splits.
- Investigación en clasificación eficiente: por su tamaño mínimo y licencia permisiva, es un punto de partida para experimentos de destilación, cuantización o comparación de arquitecturas eficientes (EfficientViT, TinyViT, RepViT, EfficientFormerV2) sobre la misma tarea.
- Demo interactiva o educativa: la model card incluye un vídeo de demostración con predicciones sobre dos clips de test, útil para mostrar el comportamiento del modelo en escenarios reales.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (10 000 imágenes) del dataset `dronefreak/BDD100K-Weather-Classification`. No verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Top-1 accuracy | 82,79 % |
| Top-5 accuracy | 99,79 % |
| Macro F1 | 65,10 % |
| Balanced accuracy | 63,62 % |
| Macro precision | 67,11 % |
| Macro recall | 63,62 % |

Rendimiento por clase:

| Clase | Precision | Recall | F1 | Imagenes de test |
|---|---|---|---|---|
| clear | 89,67 % | 93,49 % | 91,54 % | 5346 |
| foggy | 0,00 % | 0,00 % | 0,00 % | 13 |
| overcast | 69,24 % | 65,78 % | 67,47 % | 1239 |
| partly cloudy | 68,19 % | 64,50 % | 66,30 % | 738 |
| rainy | 86,10 % | 69,65 % | 77,00 % | 738 |
| snowy | 86,24 % | 72,56 % | 78,81 % | 769 |
| unknown | 70,34 % | 79,34 % | 74,57 % | 1157 |

Comparativa dentro del model zoo del mismo autor (mismo split de test, ordenado por top-1):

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

## Requisitos de hardware

- VRAM para inferencia: inferior a 100 MB en fp32 para los 2,1 M de parámetros, más el espacio de activaciones de una imagen de 224x224; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna sirve; para lotes grandes se recomiendan RTX 3060/4090, A100 o H100, aunque el modelo está sobredimensionado para ellas.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en CPU con latencias aceptables para clasificación individual.
- Opciones de despliegue: `timm` con PyTorch (vía `hf-hub`), exportación a TorchScript u ONNX no documentada pero viable por la arquitectura estándar; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Top-1 (BDD100K Weather) | Macro F1 | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientViT-B0 (este) | 2,1 M | 82,79 % | 65,10 % | Apache 2.0 | Hugging Face (timm) |
| TinyViT-21M | no disponible | 83,90 % | 68,65 % | no disponible | mismo model zoo |
| EfficientViT-B3 | no disponible | 83,51 % | 68,17 % | no disponible | mismo model zoo |
| RepViT-M1.5 | no disponible | 83,19 % | 67,78 % | no disponible | mismo model zoo |
| ConvNeXt-Atto | no disponible | 83,00 % | 67,44 % | no disponible | mismo model zoo |

La comparación se limita al model zoo del mismo autor, ya que no se dispone de datos de otros clasificadores meteorológicos sobre BDD100K en la información proporcionada. EfficientViT-B0 es el de menor top-1 del conjunto, aunque también el de menor tamaño; la diferencia con TinyViT-21M es de 1,1 puntos de top-1 y 3,5 puntos de macro F1.

## Limitaciones y advertencias

- La clase `foggy` no se clasifica correctamente en ningún caso del test (13 imágenes, F1 = 0); debe considerarse no soportada.
- El desequilibrio de clases es severo: `clear` concentra 5346 de las 10 000 imágenes de test, lo que infla la top-1 accuracy frente a la macro F1 (65,10 %).
- Riesgo de sesgo hacia condiciones mayoritarias (clear, overcast) y de confusión entre clases visualmente próximas como partly cloudy y overcast.
- El modelo solo ha sido entrenado y evaluado sobre BDD100K; su generalización a otras cámaras, países o dominios no está documentada.
- No es un modelo generativo: no produce texto ni razonamiento, por lo que no debe emplearse en tareas de VQA o captioning.
- Las métricas son declaradas por el autor y no han sido verificadas de forma independiente (`verified: false` en el model-index).
- La licencia Apache 2.0 permite uso comercial, pero el dataset BDD100K tiene sus propias condiciones que deben respetarse al reutilizar datos.
- No se documentan sesgos demográficos ni geográficos, ni procesos de mitigación; para producción en conducción autónoma se recomienda validación adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/bdd100k-weather-efficientvit_b0
- Repositorio BDD100K-Toolkit: https://github.com/dronefreak/bdd100k-toolkit
- Dataset de clasificación meteorológica: https://huggingface.co/datasets/dronefreak/BDD100K-Weather-Classification
- Modelo base en timm: https://huggingface.co/timm/efficientvit_b0.r224_in1k
- Paper de EfficientViT (arXiv:2205.14756): https://arxiv.org/abs/2205.14756
- Paper de BDD100K (arXiv:1805.04687): https://arxiv.org/abs/1805.04687
