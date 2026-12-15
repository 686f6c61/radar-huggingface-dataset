# alphaedge-ai/siglip2-base-patch16-512-eng-16384

## Resumen

siglip2-base-patch16-512-eng-16384 es una versión podada (trimmed) del modelo de visión-lenguaje google/siglip2-base-patch16-512, publicada por alphaedge-ai. La poda consiste en reducir el vocabulario del tokenizador de texto de 256.000 a 16.384 tokens, lo que disminuye el número de parámetros del modelo de 375.823.874 a 191.798.786 (un 48,97% menos) y reduce el tamaño del repositorio a 0,8 GB. El objetivo es mantener un rendimiento similar al original en inglés con una huella de memoria mucho menor.

El modelo se distribuye en formato safetensors y se usa a través de sentence-transformers o de la pipeline zero-shot-image-classification de Transformers. Es relevante para desarrolladores que necesitan un encoder imagen-texto ligero para clasificación zero-shot o búsqueda multimodal en inglés, donde el ahorro de memoria y de almacenamiento es prioritario.

La reducción de vocabulario se realizó mediante la técnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes del inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, base, patch 16, resolución 512) |
| Parametros totales | 191.798.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base aparece como quantized) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de google/siglip2-base-patch16-512: un encoder de visión con parches de 16x16 a resolución 512 y un encoder de texto acoplado mediante una función de pérdida sigmoide, orientado a representaciones conjuntas imagen-texto. La innovación de esta versión concreta es la poda del vocabulario del tokenizador de texto: se pasa de 256.000 a 16.384 tokens (una reducción del 93,60%), lo que elimina las filas correspondientes de la matriz de embeddings y reduce los parámetros totales en un 48,97%.

La selección de tokens se hizo con 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al inglés. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de preentrenamiento de SigLIP 2 ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Clasificación zero-shot de imágenes en inglés mediante etiquetas candidatas en texto.
- Similitud texto-imagen y generación de embeddings conjuntos para búsqueda multimodal.
- Extracción de características de imagen y texto con sentence-transformers.
- Integración con la pipeline zero-shot-image-classification de Transformers.
- Soporte multilingüe limitado al inglés: los tokens de otros idiomas se eliminaron durante la poda.
- No dispone de generación de texto, tool calling, agentes ni modo de razonamiento; es un encoder, no un modelo generativo.

## Casos de uso

- Clasificación automática de imágenes en catálogos: el modelo permite asignar etiquetas en inglés a imágenes sin entrenamiento específico, usando la pipeline zero-shot-image-classification con listas de etiquetas candidatas.
- Búsqueda multimodal en inglés: generar embeddings de imágenes y consultas textuales con sentence-transformers y ordenar por similitud coseno para recuperar imágenes relevantes.
- Moderación de contenido visual: clasificar imágenes en categorías predefinidas en inglés con un modelo de 0,8 GB que cabe en memoria de GPU consumer.
- Organización de archivos multimedia: etiquetar automáticamente imágenes de un repositorio con vocabulario controlado en inglés y reducir el coste de almacenamiento frente al modelo original.
- Filtrado de datasets de visión: puntuar pares imagen-texto en inglés por similitud para descartar muestras mal emparejadas antes de entrenar otros modelos.
- Sistemas de recomendación visual: calcular embeddings de imágenes de producto y de descripciones en inglés para recuperación y ranking en tiempo casi real.
- Prototipado en entornos con poca VRAM: al reducirse los parámetros un 48,97%, permite experimentar con clasificación zero-shot en GPUs de gama media donde el modelo original de 375 millones de parámetros resultaría más ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 191,8 millones de parámetros en fp32 serían aproximadamente 0,77 GB de pesos, y en fp16 unos 0,38 GB, más el coste de activaciones del encoder de visión a resolución 512.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPUs consumer con al menos 4 GB de VRAM.
- Cabe en GPU consumer: sí, por el tamaño de pesos indicado (0,8 GB de repositorio), aunque no se detallan modelos concretos probados.
- Opciones de despliegue: sentence-transformers y Transformers (pipeline zero-shot-image-classification). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Relacion |
|---|---|---|---|---|---|
| alphaedge-ai/siglip2-base-patch16-512-eng-16384 | 191.798.786 | 16.384 | en | apache-2.0 | Modelo analizado |
| google/siglip2-base-patch16-512 | 375.823.874 | 256.000 | multilingüe (segun modelo base) | no disponible en la informacion | Modelo base original |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en inglés; el rendimiento en otros idiomas puede degradarse notablemente.
- El modelo está optimizado exclusivamente para inglés según la model card.
- Es un encoder de visión-lenguaje: no genera texto ni admite tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero la clasificación zero-shot puede asignar etiquetas incorrectas cuando ninguna candidata describe bien la imagen.
- No se han publicado benchmarks que confirmen que el rendimiento se mantiene respecto al modelo original; la model card afirma que "debería" comportarse de forma similar, sin datos cuantitativos.
- Licencia apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base google/siglip2-base-patch16-512, cuya licencia no se detalla en la información proporcionada.
- El modelo aparece etiquetado como quantized respecto al base; no se especifica el esquema de cuantización aplicado.
- Uso en producción: al no haber métricas publicadas de latencia ni de precisión, se recomienda evaluar en el dominio concreto antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-eng-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Blog de introducción a trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
