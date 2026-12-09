# ExclusiveMoviesOfficial/resnet-50

## Resumen

ResNet-50 v1.5 es una red neuronal convolucional (CNN) de tipo residual preentrenada en ImageNet-1k a resolución 224x224, introducida en el artículo "Deep Residual Learning for Image Recognition" de He et al. (2015). Este repositorio concreto (`ExclusiveMoviesOfficial/resnet-50`) es una recopia byte a byte de los pesos de `microsoft/resnet-50` en la revisión `34c2154c194f829b11125337b98c8f5f9965ff19`, publicada por EXCLUSIVE MOVIES LTD sin ningún tipo de entrenamiento, ajuste fino, evaluación o modificación por su parte. Los seis archivos compartidos con el origen, salvo la model card, son idénticos según comparación sha256.

El modelo resuelve clasificación de imágenes en 1.000 clases de ImageNet. Su relevancia no está en la novedad (la arquitectura data de 2015) sino en ser un estándar de referencia ampliamente utilizado como backbone de extracción de características, baseline de comparación y punto de partida para fine-tuning en tareas de visión por computador.

La variante v1.5 se diferencia de la v1 original en que, en los bloques bottleneck que requieren downsampling, el stride = 2 se aplica en la convolución 3x3 en lugar de en la primera convolución 1x1. Según Nvidia, esto mejora la precisión top-1 en aproximadamente un 0,5% a costa de una pérdida de rendimiento de en torno al 5% en imágenes por segundo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet v1.5), bloques bottleneck con conexiones skip |
| Parametros totales | 25.610.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización no documentada en la model card) |
| Idiomas soportados | no disponible (modelo de clasificación de imágenes, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (también disponible en pytorch, tf y jax según tags) |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional de 50 capas con conexiones residuales (skip connections) que permiten entrenar redes profundas mitigando el problema del desvanecimiento del gradiente. La variante v1.5 coloca el stride de downsampling en la convolución 3x3 de los bloques bottleneck. El modelo fue preentrenado en ImageNet-1k a 224x224, según declara la model card de origen.

No se dispone de información sobre el número exacto de tokens o imágenes de entrenamiento, la composición detallada del dataset más allá de ImageNet-1k, ni sobre si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de clasificación de imágenes). Tampoco se documenta en la información proporcionada ninguna innovación técnica adicional más allá de las conexiones residuales originales. El repositorio en cuestión no aporta ningún entrenamiento propio: replica los pesos del modelo de Microsoft.

## Capacidades

- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales (backbone) para tareas downstream.
- Punto de partida para fine-tuning en clasificación, detección u otras tareas de visión.
- Inferencia en PyTorch, TensorFlow y JAX (según tags del repositorio).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Clasificación automática de imágenes en pipelines de catalogación: el modelo asigna una de las 1.000 etiquetas ImageNet a una imagen de entrada a 224x224, útil para etiquetado rápido de grandes volúmenes de imágenes en sistemas de gestión de activos digitales.
- Backbone para extracción de embeddings visuales: se pueden usar las activaciones de las capas intermedias como representación vectorial para búsqueda por similitud o clustering de imágenes.
- Baseline de comparación en investigación: sirve como referencia estándar frente a la que medir arquitecturas de visión más recientes en tareas de clasificación.
- Fine-tuning para dominios específicos: partiendo de los pesos preentrenados, se puede ajustar el modelo en datasets propios (por ejemplo, clasificación de defectos industriales o tipos de cultivo) con un coste de entrenamiento reducido.
- Filtrado y moderación de contenido visual: clasificación preliminar de imágenes en categorías genéricas para triaje antes de modelos más especializados.
- Prototipado rápido de sistemas de visión: al ser un modelo pequeño (25,6 M de parámetros, repo de 0,4 GB) y con licencia Apache 2.0, es adecuado para pruebas de concepto y despliegues en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de origen no incluye tablas de métricas (top-1, top-5) ni comparaciones numéricas con otros modelos; únicamente menciona la mejora aproximada del 0,5% en top-1 de la variante v1.5 frente a v1 según Nvidia, sin cifras absolutas.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 100-200 MB en FP32 para los 25,6 M de parámetros (más overhead de activaciones), muy por debajo de 1 GB.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 2080 o incluso GPUs de gama baja.
- Cabe holgadamente en GPU de consumo, incluidas GTX 1650, RTX 3050 y similares; también puede ejecutarse en CPU con latencia aceptable para lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TensorFlow, JAX, ONNX Runtime, TensorRT (conversión desde los pesos safetensors). No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ResNet-50 v1.5 (este repo) | 25,6 M | 224x224 | Apache 2.0 | Hugging Face |
| ResNet-50 v1 (original) | ~25,6 M | 224x224 | Apache 2.0 (según origen) | Hugging Face / torchvision |
| ResNet-101 | ~44,5 M | 224x224 | Apache 2.0 (según origen) | Hugging Face / torchvision |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache 2.0 (según origen) | Hugging Face / torchvision |

No se dispone de datos de rendimiento comparativo en la información proporcionada para cuantificar diferencias de precisión entre estos modelos. La comparativa se limita a parámetros, entrada y licencia.

## Limitaciones y advertencias

- Este repositorio es una copia sin modificaciones de `microsoft/resnet-50`; no aporta ninguna mejora ni evaluación propia.
- Sesgos conocidos: los derivados del dataset ImageNet-1k (posibles sesgos de representación de clases, geográficos y culturales), no documentados explícitamente en la model card.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar etiquetas erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- Limitación de dominio: solo reconoce las 1.000 clases de ImageNet-1k; para otras categorías requiere fine-tuning.
- No procesa texto ni idiomas; las etiquetas de idioma no están disponibles porque no aplica.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia y atribución al modelo original de Microsoft y al artículo de He et al.
- Para producción, validar el rendimiento en el dominio concreto antes de desplegar, dado que no hay métricas publicadas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Modelo de origen: https://huggingface.co/microsoft/resnet-50
- Artículo original (arXiv): https://arxiv.org/abs/1512.03385
- Documentación de Transformers para ResNet: https://huggingface.co/docs/transformers/main/en/model_doc/resnet
- Referencia de Nvidia sobre ResNet-50 v1.5: https://catalog.ngc.nvidia.com/orgs/nvidia/resources/resnet_50_v1_5_for_pytorch
