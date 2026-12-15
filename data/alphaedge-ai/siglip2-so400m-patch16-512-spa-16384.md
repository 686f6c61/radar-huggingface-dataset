# alphaedge-ai/siglip2-so400m-patch16-512-spa-16384

## Resumen

`siglip2-so400m-patch16-512-spa-16384` es una versión podada (trimmed) del codificador visión-lenguaje `google/siglip2-so400m-patch16-512` de Google, publicada por `alphaedge-ai`. El modelo reduce el vocabulario original de 256.000 tokens a 16.384 tokens seleccionados específicamente para español, lo que disminuye el número de parámetros un 24,29% (de 1.136.555.698 a 860.518.066) y reduce el tamaño del repositorio a 3,4 GB.

La poda se realizó con el método de trimming documentado por Hugging Face, usando 200.000 textos en español del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens más relevantes del idioma. El resultado es un modelo de clasificación de imágenes zero-shot y de similitud texto-imagen con una huella de memoria notablemente menor, orientado a despliegues en español.

Es relevante porque permite usar la arquitectura SigLIP 2 (SO400M, patch 16, resolución 512) en entornos con restricciones de memoria sin renunciar a la calidad del modelo base para tareas en español, aunque a costa de perder cobertura multilingüe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (vision-language encoder, transformer de doble torre) |
| Parametros totales | 860.518.066 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantizacion posterior segun el runtime) |
| Idiomas soportados | Español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 de Google: un codificador de doble torre (imagen y texto) entrenado con pérdida sigmoide, con parcheo de 16x16 y resolución de entrada de 512 píxeles. El modelo base `google/siglip2-so400m-patch16-512` fue entrenado por Google con datos multilingües y mejoras en comprensión semántica, localización y características densas, según el paper arXiv:2502.14786.

Sobre ese base, `alphaedge-ai` aplicó trimming de vocabulario: se analizaron 200.000 textos en español del dataset `lbourdois/fineweb-2-trimming` para seleccionar los 16.384 tokens más frecuentes/relevantes, eliminando el 93,60% del vocabulario original. Esto reduce el tamaño del modelo un 24,29% y la huella de memoria, manteniendo el resto de la arquitectura intacta. No se indica si hubo reentrenamiento adicional tras la poda; la model card afirma que el modelo podado "debería comportarse de forma similar al original" en español.

## Capacidades

- Clasificación de imágenes zero-shot con etiquetas en español.
- Generación de embeddings de imagen y de texto para similitud texto-imagen (vía `sentence-transformers`).
- Recuperación multimodal (búsqueda imagen-texto y texto-imagen) mediante similitud coseno.
- Comprensión semántica de imágenes orientada a etiquetas en español.
- Uso como pipeline de `transformers` (`zero-shot-image-classification`) y con `SentenceTransformer`.
- Capacidades multilingües limitadas: el vocabulario podado está optimizado para español, por lo que el rendimiento en otros idiomas puede degradarse.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificación automática de imágenes en catálogos: usar el pipeline `zero-shot-image-classification` con etiquetas en español para etiquetar productos sin entrenamiento específico, aprovechando la reducción de memoria del vocabulario podado.
- Moderación de contenido visual: clasificar imágenes en categorías definidas en español (por ejemplo, contenido sensible) en tiempo de inferencia con etiquetas dinámicas.
- Búsqueda semántica multimodal: indexar embeddings de imágenes y consultar con texto en español mediante `SentenceTransformer`, usando la similitud coseno para recuperar resultados relevantes.
- Organización de archivos fotográficos: generar embeddings de imágenes y agruparlas por similitud con descripciones textuales en español para etiquetado automático.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones de producto en español para sugerir artículos relacionados en un catálogo.
- Accesibilidad y descripción de imágenes: emparejar imágenes con frases candidatas en español para seleccionar la descripción más adecuada en un pipeline de generación de texto alternativo.
- Despliegue en entornos con recursos limitados: al tener 860M parámetros y un vocabulario reducido, es adecuado para servidores con menos VRAM que el modelo base original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 860.518.066 parámetros en fp16 se estiman aproximadamente 1,7-2 GB de pesos, más overhead de activaciones y del codificador de imagen a 512x512.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer de gama media-alta (por ejemplo, RTX 3060 12 GB o superiores) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 4 GB o más de VRAM en fp16, aunque no se confirma en la model card.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (el modelo no es generativo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-so400m-patch16-512-spa-16384` | 860.518.066 | 16.384 | es | Apache 2.0 | Hugging Face |
| `google/siglip2-so400m-patch16-512` (base) | 1.136.555.698 | 256.000 | multilingüe | Apache 2.0 | Hugging Face |
| Otros modelos SigLIP 2 podados para otros idiomas | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo podado reduce un 24,29% los parámetros y un 93,60% el vocabulario respecto al base de Google, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario podado está optimizado para español; el rendimiento en otros idiomas puede degradarse notablemente.
- No es un modelo generativo: no sirve para generación de texto, código, razonamiento ni agentes.
- Riesgo de alucinación en clasificación: las etiquetas zero-shot pueden asignarse con confianza aunque la imagen no corresponda, especialmente con etiquetas ambiguas.
- No se han publicado benchmarks que confirmen el rendimiento tras la poda; la afirmación de "comportamiento similar al original" es del autor y no está verificada con métricas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Google.
- El modelo tiene pocas descargas (39) y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Al ser un modelo de embeddings, no tiene ventana de contexto en el sentido de modelos generativos; la longitud de entrada de texto está limitada por el tokenizador de SigLIP 2.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-so400m-patch16-512-spa-16384
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
