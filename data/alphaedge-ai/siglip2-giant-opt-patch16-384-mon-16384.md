# alphaedge-ai/siglip2-giant-opt-patch16-384-mon-16384

## Resumen

`siglip2-giant-opt-patch16-384-mon-16384` es una versión recortada (trimmed) del codificador visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, publicada por `alphaedge-ai` y optimizada para el idioma mongol mediante reducción de vocabulario. El modelo conserva la arquitectura SigLIP 2 original (encoder de imágenes con parches de 16x16 a 384 píxeles y encoder de texto acoplado) pero reduce el vocabulario de 256.000 a 16.384 tokens, lo que elimina el 93,60% de las entradas del vocabulario y recorta el tamaño total del modelo en un 14,75%, pasando de 1.871.885.426 a 1.595.847.794 parámetros.

El modelo está pensado para tareas de clasificación de imágenes zero-shot y similitud texto-imagen en mongol, con una huella de memoria notablemente menor que el original. Es relevante porque demuestra una técnica práctica de destilación de vocabulario (trimming) aplicada a un modelo multimodal grande, permitiendo desplegar un codificador SigLIP 2 de gama alta en entornos con restricciones de memoria sin reentrenar desde cero. El repositorio ocupa 6,4 GB en formato safetensors y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (encoder visión-lenguaje dual, parches 16x16 a 384 px) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como `quantized` en metadatos) |
| Idiomas soportados | mongol (mn) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de `google/siglip2-giant-opt-patch16-384`, un codificador SigLIP 2 de la familia "giant" con parches de 16x16 y resolución de entrada de 384 píxeles. SigLIP 2 es una evolución de SigLIP que combina un encoder de visión y un encoder de texto entrenados con una función de pérdida sigmoide, orientada a representaciones semánticas y localización densa. El modelo original fue entrenado por Google con datos multilingües y publicado en el paper arXiv:2502.14786.

Sobre esa base, `alphaedge-ai` aplica la técnica de trimming descrita en el blog de Hugging Face: se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en mongol y se recorta el vocabulario de 256.000 a 16.384 entradas. El resultado reduce el número de parámetros en un 14,75% y el tamaño del repositorio a 6,4 GB. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases de RLHF o DPO.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas candidatas en mongol.
- Similitud texto-imagen mediante embeddings (integración con `sentence-transformers`).
- Generación de embeddings de imagen y de texto para búsqueda y recuperación multimodal.
- Capacidades multilingües limitadas al mongol tras el recorte de vocabulario.
- No dispone de generación de texto, razonamiento, código ni tool calling: es un encoder, no un modelo generativo.
- No se documentan capacidades de agentes ni de razonamiento multi-paso.

## Casos de uso

- Moderación de contenido visual en plataformas en mongol: el modelo puede clasificar imágenes contra etiquetas candidatas definidas por el operador (por ejemplo, categorías de contenido sensible) sin necesidad de entrenamiento adicional, gracias a su pipeline de zero-shot image classification.
- Búsqueda semántica de imágenes en catálogos: generando embeddings con `sentence-transformers`, se pueden indexar imágenes y consultarlas con descripciones en mongol para recuperación por similitud coseno.
- Etiquetado automático de activos digitales: clasificación de fotografías en categorías predefinidas para archivos, bibliotecas o medios de comunicación en mongol.
- Filtrado de imágenes en pipelines de datos: uso del encoder para descartar o priorizar imágenes según su similitud con descripciones textuales en mongol durante la curación de datasets.
- Sistemas de accesibilidad: descripción y clasificación de imágenes para usuarios mongolohablantes mediante similitud texto-imagen.
- Verificación de contenido en comercio electrónico: comparación de imágenes de producto con descripciones textuales en mongol para detectar discrepancias.
- Despliegue en entornos con memoria limitada: al ser un 14,75% más pequeño que el original, es adecuado para inferencia en GPU de gama media donde el modelo completo no cabría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.595.847.794 parámetros en fp32 se requerirían aproximadamente 6,4 GB solo de pesos, y en fp16/bf16 alrededor de 3,2 GB, más overhead de activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos en fp16 sería viable en GPUs con 8 GB o más, pero no hay datos oficiales de latencia ni de requisitos mínimos.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`) y `sentence-transformers`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-giant-opt-patch16-384-mon-16384 | 1.595.847.794 | 16.384 | mongol | apache-2.0 | Hugging Face (32 descargas) |
| google/siglip2-giant-opt-patch16-384 | 1.871.885.426 | 256.000 | multilingüe | apache-2.0 | Hugging Face |
| Otros SigLIP 2 trimmed | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo trimmed es un 14,75% más pequeño que el original de Google y está especializado en mongol; el original conserva el vocabulario completo de 256.000 tokens y soporte multilingüe amplio. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens no usados en mongol; el modelo puede degradarse notablemente en otros idiomas.
- No es un modelo generativo: no produce texto, código ni razonamiento; solo embeddings y clasificación.
- Riesgo de alucinación no aplica en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas si las etiquetas candidatas no están bien formuladas en mongol.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de Google.
- No hay información publicada sobre sesgos, benchmarks ni rendimiento en producción.
- El modelo aparece marcado como `quantized` respecto a su base en los metadatos del Hub; no se detalla el esquema de cuantización.
- La longitud de contexto no está documentada, lo que limita planificar usos con textos largos.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mon-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
