# ExclusiveMoviesOfficial/resnet-50

## Resumen

ResNet-50 es una red neuronal convolucional (CNN) de 50 capas publicada originalmente por Kaiming He y colaboradores en el paper "Deep Residual Learning for Image Recognition" (arXiv:1512.03385). Este repositorio concreto, alojado por el usuario ExclusiveMoviesOfficial, redistribuye los pesos del modelo clásico en formato PyTorch, TensorFlow, JAX y safetensors para tareas de clasificación de imágenes sobre ImageNet-1k. No es un modelo de lenguaje ni un transformer: es una CNN pura de visión por computador.

El modelo resuelve el problema de la degradación del entrenamiento en redes profundas mediante conexiones residuales (skip connections), que permiten entrenar arquitecturas de 50 capas sin que la precisión se sature o empeore. Con 25,6 millones de parámetros, es un referente histórico y un baseline habitual en tareas de clasificación de imagen, detección y segmentación.

La relevancia de este repositorio concreto es limitada: se trata de una redistribución de un modelo de 2015 por parte de un usuario no oficial, con acceso restringido (gated) y sin model card sustantiva. Para uso en producción conviene acudir a los repositorios canónicos de torchvision, TensorFlow Hub o timm, que ofrecen los mismos pesos con garantías de procedencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-50 (CNN con conexiones residuales, 50 capas) |
| Parámetros totales | 25.610.152 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | no disponible en la información proporcionada |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | pytorch, tf, jax, safetensors |
| Tarea | image-classification (ImageNet-1k, 1000 clases) |
| Tamaño del repo | 0,4 GB |
| Acceso | restringido (gated) |
| Descargas | 46 |
| Likes | 0 |

## Arquitectura y entrenamiento

ResNet-50 es una red convolucional residual compuesta por un stem convolucional inicial seguido de cuatro etapas con bloques bottleneck (1x1, 3x3, 1x1) y conexiones identidad. La innovación central del paper original es la conexión residual, que suma la entrada del bloque a su salida y permite que el gradiente fluya sin degradarse en redes profundas. El modelo original se entrenó sobre ImageNet-1k (1,28 millones de imágenes de entrenamiento, 1000 clases) con aumentación de datos estándar de la época (recorte aleatorio, volteo horizontal, normalización por media y desviación estándar de ImageNet) y optimización SGD con momentum.

No se dispone de información sobre el proceso de entrenamiento específico de esta redistribución: no hay model card, no hay detalle de hiperparámetros, ni consta que se haya reentrenado o afinado respecto al original. Se asume que los pesos son los del ResNet-50 canónico, pero esto no está verificado en la información proporcionada.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet-1k.
- Extracción de características visuales: la penúltima capa (pooling global, 2048 dimensiones) se usa habitualmente como embedding para tareas downstream.
- Base para fine-tuning en clasificación de dominios específicos (medicina, industria, satélite).
- Backbone para detección de objetos (Faster R-CNN, RetinaNet) y segmentación.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni multimodalidad.

## Casos de uso

- Clasificación de imágenes en producción: desplegar el modelo como servicio de inferencia para etiquetar imágenes en 1000 clases con una latencia baja en GPU consumer, gracias a sus 25,6 M de parámetros.
- Extracción de embeddings visuales: usar la salida del pooling global (2048 dimensiones) como representación para búsqueda por similitud, clustering o sistemas de recomendación visual.
- Fine-tuning en dominios verticales: reentrenar la cabeza de clasificación sobre datasets propios (por ejemplo, defectos de fabricación o imágenes médicas) partiendo de los pesos preentrenados en ImageNet.
- Backbone en pipelines de detección: integrar el modelo como extractor de características en arquitecturas como Faster R-CNN para detección de objetos en tiempo real.
- Baseline académico: emplear el modelo como referencia en experimentos de visión por computador para comparar nuevas arquitecturas contra un estándar conocido.
- Prototipado rápido: validar pipelines de preprocesado, aumentación y evaluación de clasificación de imagen con un modelo pequeño (0,4 GB) que cabe en cualquier GPU consumer.
- Docencia: ilustrar conceptos de conexiones residuales y entrenamiento profundo con un modelo ampliamente documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper original (arXiv:1512.03385) reporta para ResNet-50 una top-1 accuracy de 75,3 % y top-5 de 92,2 % en ImageNet-1k con recorte central de 224x224, pero estos datos corresponden al modelo canónico y no consta que esta redistribución los reproduzca.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 100 MB de pesos más activaciones; en la práctica cabe holgadamente en GPUs con 2 GB o más.
- VRAM estimada en FP16: aproximadamente 50 MB de pesos.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060, T4 o incluso iGPU recientes.
- Cabe en cualquier GPU consumer e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch nativo, TorchServe, ONNX Runtime, TensorFlow Serving, Triton Inference Server, torchvision (repositorio canónico recomendado).
- Latencia y throughput: no disponibles en la información proporcionada; en una RTX 4090 se espera un throughput del orden de miles de imágenes por segundo en FP16, pero es una estimación no verificada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ResNet-50 (este repo) | 25,6 M | no aplica | no verificado | apache-2.0 | gated, no oficial |
| ResNet-50 (torchvision) | 25,6 M | no aplica | 76,1 % (pesos V2) | BSD-3 | pública, oficial |
| EfficientNet-B0 | 5,3 M | no aplica | 77,1 % | apache-2.0 | pública, oficial |
| ViT-B/16 | 86 M | no aplica | 77,9 % (ImageNet-21k) | apache-2.0 | pública, oficial |

## Limitaciones y advertencias

- Repositorio no oficial: el usuario ExclusiveMoviesOfficial no es el autor original del modelo ni está afiliado a los autores del paper; la procedencia de los pesos no está verificada.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que añade fricción para uso automatizado o en CI/CD.
- Sin model card: no hay documentación sobre entrenamiento, evaluación ni limitaciones específicas de esta copia.
- Sesgos de ImageNet: el modelo hereda los sesgos del dataset original (predominantemente occidental, con clases desequilibradas y anotaciones ruidosas).
- Riesgo de clasificación errónea fuera de distribución: al ser un clasificador cerrado de 1000 clases, asignará una etiqueta incluso a imágenes que no pertenecen a ninguna categoría.
- Sin capacidades de texto, agentes ni tool calling: no es adecuado para tareas lingüísticas.
- Licencia apache-2.0 permite uso comercial, pero al tratarse de una redistribución conviene verificar la procedencia antes de desplegar en producción.
- Recomendación: para producción, usar los pesos canónicos de torchvision, timm o TensorFlow Hub, que ofrecen las mismas prestaciones con garantías de origen y mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Paper original: https://arxiv.org/abs/1512.03385
- Repositorio canónico en torchvision: https://pytorch.org/vision/stable/models/resnet.html
- Repositorio canónico en timm: https://github.com/huggingface/pytorch-image-models
- TensorFlow Hub: https://tfhub.dev/google/imagenet/resnet_v1_50/classification/5
