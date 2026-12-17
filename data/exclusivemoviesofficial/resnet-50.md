# ExclusiveMoviesOfficial/resnet-50

## Resumen
ResNet-50 v1.5 es una red neuronal convolucional (CNN) de 25,6 millones de parámetros, publicada originalmente por Kaiming He et al. (Microsoft Research) en el artículo "Deep Residual Learning for Image Recognition" (2015) y distribuida en Hugging Face por el equipo de Microsoft. Está preentrenada sobre ImageNet-1k a resolución 224x224 y su pipeline es `image-classification` sobre 1.000 clases.

Este repositorio concreto (`ExclusiveMoviesOfficial/resnet-50`) es una copia byte a byte de `microsoft/resnet-50` (revisión `34c2154c194f829b11125337b98c8f5f9965ff19`) republicada por EXCLUSIVE MOVIES LTD. Según la model card, no se ha entrenado, ajustado, evaluado ni modificado nada: los ficheros de pesos y auxiliares son idénticos por sha256 y por LFS object id. La licencia declarada es Apache-2.0, heredada del publicador original.

Su relevancia actual es la de un backbone clásico de visión por computador: sirve como extractor de características, línea base de comparación y punto de partida para fine-tuning en tareas de clasificación de imágenes, con soporte en PyTorch, TensorFlow y JAX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet-50 v1.5), bloques bottleneck con skip connections |
| Parametros totales | 25.610.152 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | no disponible (no se documentan en la información proporcionada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB; tags PyTorch, TF y JAX) |

## Arquitectura y entrenamiento
ResNet-50 es una CNN de 50 capas con conexiones residuales (skip connections) que permiten entrenar redes profundas sin degradación del gradiente. La variante v1.5 mueve el stride = 2 de la primera convolución 1x1 al bloque 3x3 en los bloques bottleneck que hacen downsampling; según NVIDIA, esto mejora el top-1 en torno a un 0,5 % respecto a v1 a costa de una ligera pérdida de rendimiento (~5 % imgs/sec).

El modelo está preentrenado sobre ImageNet-1k a 224x224. La información disponible no detalla el número de tokens/epochs, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplica a un modelo de clasificación). No se documentan innovaciones adicionales como decodificación especulativa o attention linear, por no tratarse de un transformer.

## Capacidades
- Clasificación de imágenes en 1.000 clases de ImageNet-1k.
- Extracción de características visuales como backbone para tareas downstream (detección, segmentación, fine-tuning).
- Inferencia en tres frameworks: PyTorch, TensorFlow y JAX (tags del repositorio).
- Uso con `AutoImageProcessor` y `ResNetForImageClassification` de la librería `transformers`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales más allá de la clasificación de imagen.

## Casos de uso
- Clasificación de imágenes en producción: el modelo predice una de las 1.000 clases de ImageNet sobre imágenes de 224x224; es adecuado como clasificador genérico o como punto de partida antes de fine-tuning en un dominio concreto.
- Extracción de embeddings visuales: usar la salida de la penúltima capa como vector de características para búsqueda por similitud, clustering o sistemas de recomendación visual.
- Backbone para fine-tuning: sustituir la cabeza de clasificación por una capa adaptada a un dataset propio (por ejemplo, control de calidad industrial o clasificación médica) y reentrenar con menos datos gracias al preentrenamiento en ImageNet.
- Filtrado y moderación de contenido: clasificación automática de imágenes en pipelines de subida para detectar categorías no permitidas, combinada con umbrales de confianza.
- Etiquetado automático de catálogos: generación de etiquetas preliminares para grandes volúmenes de imágenes (e-commerce, archivos fotográficos) que luego se revisan manualmente.
- Línea base de evaluación: comparar el rendimiento de modelos más recientes (ViT, ConvNeXt) frente a un backbone clásico bien conocido y ampliamente soportado.
- Prototipado rápido en investigación: al estar disponible en PyTorch, TF y JAX y ser un modelo pequeño (0,4 GB), permite experimentar en entornos con recursos limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas (top-1/top-5) para este repositorio; únicamente menciona la mejora de ~0,5 % top-1 de v1.5 frente a v1 según NVIDIA, sin cifras absolutas.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo tiene 25,6 M de parámetros (~100 MB en fp32); en la práctica cabe holgadamente en cualquier GPU consumer, con un consumo de VRAM típico de 1-2 GB incluyendo buffers de activación para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna; funciona en RTX 4090, RTX 3090, A100, H100 y también en GPUs de gama baja o incluso CPU para inferencia puntual.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer con al menos 2 GB de VRAM.
- Opciones de despliegue: `transformers` (PyTorch/TF/JAX), exportación a ONNX, TensorRT y TorchScript; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| ResNet-50 v1.5 (este repo) | 25,6 M | imagen 224x224 | Apache-2.0 | Hugging Face (copia de microsoft/resnet-50) |
| ResNet-101 | ~44,5 M | imagen 224x224 | Apache-2.0 (según repo original) | Hugging Face (microsoft/resnet-101) |
| ResNet-18 | ~11,7 M | imagen 224x224 | Apache-2.0 (según repo original) | Hugging Face (microsoft/resnet-18) |
| ViT-Base/16 | ~86 M | imagen 224x224 (parches 16x16) | Apache-2.0 (según repo original) | Hugging Face (google/vit-base-patch16-224) |

Nota: los datos de parámetros de los modelos comparables son aproximados y no se han verificado en la información proporcionada; el rendimiento comparativo no está disponible.

## Limitaciones y advertencias
- Este repositorio es una copia no modificada de `microsoft/resnet-50`; no añade mejoras ni garantías sobre el modelo original.
- Sesgos conocidos: al estar entrenado en ImageNet-1k, hereda los sesgos de ese dataset (desequilibrio de clases, sesgos culturales y de representación); no se documentan análisis específicos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de clasificaciones erróneas con alta confianza en imágenes fuera de dominio.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión con entrada fija de 224x224 y 1.000 clases predefinidas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia; el repositorio incluye `LICENSE-APACHE-2.0.txt`.
- Caveat para producción: al ser una copia de terceros, conviene verificar la integridad frente al repositorio original (`microsoft/resnet-50`) antes de desplegar; la model card indica que los ficheros son idénticos por sha256 y LFS object id a fecha 2026-12-15.
- El modelo solo clasifica en las 1.000 clases de ImageNet; para cualquier otra taxonomía es necesario fine-tuning.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/resnet-50
- Repositorio original: https://huggingface.co/microsoft/resnet-50
- Paper: https://arxiv.org/abs/1512.03385
- Documentación de ResNet en transformers: https://huggingface.co/docs/transformers/main/en/model_doc/resnet
- Referencia NVIDIA ResNet-50 v1.5: https://catalog.ngc.nvidia.com/orgs/nvidia/resources/resnet_50_v1_5_for_pytorch
