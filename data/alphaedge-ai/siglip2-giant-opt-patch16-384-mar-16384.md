# alphaedge-ai/siglip2-giant-opt-patch16-384-mar-16384

## Resumen

`alphaedge-ai/siglip2-giant-opt-patch16-384-mar-16384` es una versión podada (trimmed) del encoder visión-lenguaje `google/siglip2-giant-opt-patch16-384` de Google, especializada para el idioma maratí (código `mr`). El autor, `alphaedge-ai`, ha reducido el vocabulario original de 256.000 tokens a 16.384, lo que elimina el 93,60 % de las entradas léxicas y reduce el número de parámetros de 1.871.885.426 a 1.595.847.794 (un 14,75 % menos), con el objetivo de disminuir la huella de memoria y acelerar la inferencia en tareas de clasificación de imágenes zero-shot y similitud texto-imagen.

El modelo mantiene la arquitectura SigLIP 2 (ViT con encoder de texto acoplado y pérdida sigmoide) y se distribuye en formato `safetensors` bajo licencia Apache 2.0, con un tamaño de repositorio de 6,4 GB. Al estar podado para maratí, su rendimiento fuera de ese idioma se degrada notablemente, por lo que debe considerarse una herramienta específica para pipelines de visión-lenguaje en maratí y no un modelo multilingüe general.

La relevancia actual radica en que SigLIP 2 es uno de los encoders visión-lenguaje de referencia para recuperación multimodal y clasificación abierta, y las técnicas de trimming permiten desplegar variantes más ligeras en entornos con recursos limitados sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP 2 (ViT con encoder de texto, patch 16, resolución 384) |
| Parametros totales | 1.595.847.794 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización posterior) |
| Idiomas soportados | Maratí (`mr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura SigLIP 2 del checkpoint base `google/siglip2-giant-opt-patch16-384`: un encoder de visión tipo ViT con parches de 16×16 a resolución 384 y un encoder de texto acoplado, entrenados con una función de pérdida sigmoide en lugar de softmax contrastivo. SigLIP 2 incorpora mejoras de comprensión semántica, localización y características densas respecto a SigLIP original, según el paper arXiv:2502.14786.

El proceso de poda (trimming) se aplicó sobre el vocabulario del tokenizador y las matrices de embedding correspondientes, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en maratí. No se realizó un reentrenamiento completo del modelo; la reducción afecta únicamente a la capa de embedding y a la cabeza de proyección de texto, manteniendo intacto el resto de los pesos. No se dispone de información sobre el número total de tokens de entrenamiento original, la composición del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas candidatas en maratí.
- Similitud texto-imagen y generación de embeddings multimodales (compatible con `sentence-transformers`).
- Recuperación multimodal (image-text retrieval) en maratí.
- Codificación de imágenes y textos en un espacio compartido para búsqueda semántica.
- Integración con el pipeline `zero-shot-image-classification` de Transformers.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- Capacidad multilingüe muy limitada: el vocabulario podado está orientado a maratí, por lo que otros idiomas pierden cobertura léxica.

## Casos de uso

- Clasificación automática de imágenes en maratí: usar el pipeline `zero-shot-image-classification` con etiquetas candidatas en maratí para etiquetar catálogos de productos, archivos fotográficos o contenido editorial sin necesidad de entrenar un clasificador específico.
- Búsqueda semántica de imágenes por consultas en maratí: generar embeddings de imágenes y de textos con `sentence-transformers` y construir un índice vectorial para recuperación texto-imagen en aplicaciones de búsqueda interna.
- Moderación de contenido visual con etiquetas en maratí: definir categorías candidatas (por ejemplo, contenido sensible) y aplicar clasificación zero-shot sobre flujos de imágenes entrantes.
- Organización de archivos multimedia en organizaciones que operan en maratí: agrupar imágenes por similitud semántica usando los embeddings generados, reduciendo el etiquetado manual.
- Sistemas de recomendación visual: calcular similitud entre imágenes y descripciones textuales en maratí para sugerir productos o contenidos relacionados.
- Accesibilidad y descripción de imágenes: usar la similitud texto-imagen para emparejar descripciones en maratí con imágenes en bases de datos de contenido accesible.
- Pipelines de anotación asistida: preetiquetar grandes volúmenes de imágenes con categorías abiertas en maratí antes de una revisión humana, aprovechando el menor tamaño del modelo respecto al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,2 GB solo para pesos (1.595.847.794 parámetros × 2 bytes), más overhead de activaciones y del encoder de visión; en la práctica, entre 4 y 6 GB según el tamaño del lote y la resolución de entrada.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, aproximadamente 0,8 GB, aunque no se han publicado recetas oficiales de cuantización para esta variante.
- GPU recomendadas: A100, H100 o L40S para despliegues de alto rendimiento; RTX 4090, RTX 3090 o RTX A6000 para entornos de desarrollo y producción moderada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16 (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti); en cuantización de 8 bits podría caber en GPUs de 4-6 GB.
- Opciones de despliegue: `transformers` (pipeline `zero-shot-image-classification`), `sentence-transformers`, y servidores de embeddings compatibles con la API de sentence-transformers; no se ha confirmado soporte específico en vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| `alphaedge-ai/siglip2-giant-opt-patch16-384-mar-16384` | 1.595.847.794 | 16.384 | Maratí | Apache 2.0 | No disponible |
| `google/siglip2-giant-opt-patch16-384` | 1.871.885.426 | 256.000 | Multilingüe | Apache 2.0 | No disponible |
| `google/siglip2-so400m-patch14-384` | No disponible en la información proporcionada | No disponible | Multilingüe | Apache 2.0 | No disponible |
| `google/siglip-base-patch16-384` | No disponible en la información proporcionada | No disponible | Inglés | Apache 2.0 | No disponible |

La ventaja principal de la variante podada es su menor tamaño (14,75 % menos de parámetros) y su vocabulario reducido, que abarata la memoria de la capa de embedding y acelera la tokenización de textos en maratí. La contrapartida es la pérdida de cobertura para cualquier idioma distinto del maratí, lo que la hace inadecuada como sustituto general del checkpoint original de Google.

## Limitaciones y advertencias

- El vocabulario podado a 16.384 tokens está orientado a maratí; el rendimiento en otros idiomas, incluido el inglés, puede degradarse de forma significativa.
- Al derivar de un modelo base sin reentrenamiento completo, puede heredar sesgos presentes en los datos de entrenamiento originales de SigLIP 2.
- Riesgo de alucinación en la clasificación zero-shot cuando las etiquetas candidatas no se corresponden con el contenido real de la imagen; conviene validar umbrales de confianza.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se han publicado benchmarks específicos de esta variante podada, por lo que el impacto exacto del trimming en precisión es desconocido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base de Google y el dataset de trimming tienen sus propias condiciones que deben revisarse.
- El tamaño del repositorio (6,4 GB) y el número de descargas (32) indican un modelo poco validado por la comunidad; se recomienda evaluar en el caso de uso concreto antes de llevarlo a producción.
- No se dispone de información sobre la longitud de contexto del encoder de texto ni sobre el preprocesamiento exacto de imágenes más allá de la resolución 384 y el patch 16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/siglip2-giant-opt-patch16-384-mar-16384
- Modelo base: https://huggingface.co/google/siglip2-giant-opt-patch16-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
