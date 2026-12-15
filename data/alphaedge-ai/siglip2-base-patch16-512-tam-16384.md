# alphaedge-ai/siglip2-base-patch16-512-tam-16384

## Resumen

`alphaedge-ai/siglip2-base-patch16-512-tam-16384` es una versión recortada (*trimmed*) del codificador visión-lenguaje `google/siglip2-base-patch16-512`, especializada en tamil mediante reducción del vocabulario. El autor, `alphaedge-ai`, parte del modelo base de Google y aplica la técnica de *trimming* descrita por Hugging Face para eliminar los tokens menos relevantes para el idioma tamil, pasando de un vocabulario de 256.000 tokens a 16.384.

El resultado es un modelo un 48,97% más pequeño en número de parámetros (de 375.823.874 a 191.798.786), con un tamaño de repositorio de 0,8 GB, manteniendo la arquitectura SigLIP 2 y la tarea de clasificación de imágenes *zero-shot*. El modelo se publica bajo licencia Apache 2.0 y se distribuye en formato safetensors para su uso con `sentence-transformers` y `transformers`.

Su relevancia radica en que permite desplegar un codificador visión-lenguaje capaz de emparejar imágenes con etiquetas en tamil en entornos con recursos limitados, reduciendo drásticamente la huella de memoria sin necesidad de reentrenar desde cero.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (codificador visión-lenguaje, transformer) |
| Parámetros totales | 191.798.786 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings imagen-texto; parches de 16x16 a resolución 512) |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base es cuantizado por reducción de vocabulario) |
| Idiomas soportados | Tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de `google/siglip2-base-patch16-512`, un codificador visión-lenguaje con parches de 16x16 y resolución de entrada de 512 píxeles. SigLIP 2 introduce mejoras sobre SigLIP original en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

El proceso de *trimming* consiste en reducir el vocabulario del tokenizador de 256.000 a 16.384 tokens, eliminando aquellos poco frecuentes en tamil. Para ello se minaron 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se especifica en la información disponible si hubo reentrenamiento adicional, ajuste fino o RLHF/DPO tras el recorte; el autor indica que el modelo recortado "debería comportarse de forma similar al original" con solo 16.384 tokens.

## Capacidades

- Clasificación de imágenes *zero-shot*: emparejamiento de imágenes con etiquetas candidatas en tamil.
- Similitud texto-imagen: generación de embeddings de imagen y de texto para calcular similitudes coseno.
- Codificación de imágenes y textos en un espacio compartido mediante `sentence-transformers`.
- Soporte multilingüe limitado al tamil; el autor advierte que puede no funcionar bien en otros idiomas.
- No se dispone de información sobre tool calling, agentes, razonamiento multi-paso ni modos *thinking*.

## Casos de uso

- Clasificación automática de imágenes con etiquetas en tamil: usar el pipeline `zero-shot-image-classification` para asignar categorías definidas por el usuario sin entrenamiento adicional, aprovechando el vocabulario reducido para menor consumo de memoria.
- Búsqueda visual en catálogos en tamil: generar embeddings de imágenes de productos y de descripciones textuales en tamil para recuperar coincidencias por similitud coseno.
- Moderación de contenido con etiquetas en tamil: clasificar imágenes entrantes frente a un conjunto de etiquetas candidatas predefinidas en tamil en un pipeline de moderación.
- Organización de archivos multimedia: etiquetar automáticamente imágenes en repositorios con descripciones en tamil para facilitar la indexación y recuperación.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en tamil para sugerir contenido relacionado.
- Prototipado en entornos con recursos limitados: desplegar el modelo en GPU de consumo o CPU gracias a su tamaño reducido (0,8 GB en disco, ~192M parámetros) para experimentación con visión-lenguaje en tamil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~192M parámetros en fp32 serían ~0,77 GB de pesos, y en fp16 ~0,38 GB, más overhead de activaciones para imágenes de 512x512.
- GPU recomendadas: no especificadas por el autor; por tamaño, cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `sentence-transformers`, `transformers` (pipeline `zero-shot-image-classification`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Tamaño repo |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-base-patch16-512-tam-16384` | 191.798.786 | 16.384 | Tamil | Apache 2.0 | 0,8 GB |
| `google/siglip2-base-patch16-512` | 375.823.874 | 256.000 | Multilingüe | Apache 2.0 | No disponible |
| Otros modelos SigLIP 2 recortados | No disponible | No disponible | Según recorte | Apache 2.0 | No disponible |

La comparativa principal es frente al modelo base de Google: el recorte reduce parámetros un 48,97% y vocabulario un 93,60%, a costa de perder cobertura multilingüe fuera del tamil.

## Limitaciones y advertencias

- El modelo está especializado únicamente en tamil; el autor advierte que puede no funcionar bien en otros idiomas porque se eliminaron tokens no usados en tamil.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos en la información disponible; al derivar de SigLIP 2 hereda los sesgos del modelo base, no detallados aquí.
- Limitación de contexto: no se especifica longitud de contexto; es un modelo de embeddings imagen-texto, no un modelo generativo.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías.
- Caveat para producción: el autor indica que "debería" comportarse de forma similar al original, pero no aporta benchmarks que lo confirmen; conviene validar el rendimiento en tamil antes de desplegar.
- Solo 20 descargas y 0 likes en el Hub en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-base-patch16-512-tam-16384
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
