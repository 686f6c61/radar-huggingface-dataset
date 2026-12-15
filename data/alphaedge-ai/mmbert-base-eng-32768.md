# alphaedge-ai/mmBERT-base-eng-32768

## Resumen

mmBERT-base-eng-32768 es una versión recortada del codificador multilingüe jhu-clsp/mmBERT-base, publicada por alphaedge-ai. El modelo aplica la técnica de trimming (reducción del vocabulario) para especializarlo en inglés: el vocabulario original de 256.000 tokens se reduce a 32.768, lo que elimina los tokens poco frecuentes en inglés y reduce el tamaño del modelo un 55,86 %, pasando de 306.939.648 a 135.497.472 parámetros.

El modelo resultante mantiene la arquitectura ModernBERT del original y está pensado para tareas de representación de texto (feature-extraction) y fill-mask en inglés, con una huella de memoria mucho menor (repo de 0,5 GB). Es relevante para despliegues en entornos con recursos limitados donde solo se necesita procesar inglés y se quiere evitar el coste de un vocabulario multilingüe de 256.000 tokens.

La reducción de vocabulario se realizó mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. El modelo se distribuye con licencia MIT y en formato safetensors compatible con transformers.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 135.497.472 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base jhu-clsp/mmBERT-base, un encoder transformer moderno orientado a representaciones de texto. La modificación respecto al original consiste exclusivamente en el recorte del vocabulario: de 256.000 a 32.768 tokens (reducción del 87,20 %), lo que reduce el número de parámetros en un 55,86 %.

El proceso de trimming se llevó a cabo mediante minería de tokens sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens más relevantes para inglés y eliminando el resto. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si hubo fases adicionales de ajuste tras el recorte. La model card indica que el modelo recortado debería comportarse de forma similar al original en inglés, pero puede degradarse en otros idiomas.

## Capacidades

- Generación de representaciones de texto (feature-extraction) para tareas de embeddings.
- Relleno de máscaras (fill-mask) en inglés.
- Procesamiento de texto en inglés exclusivamente; el vocabulario recortado elimina tokens de otros idiomas.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documenta modo de razonamiento (thinking) ni capacidades multilingües tras el recorte.

## Casos de uso

- Búsqueda semántica en inglés: el modelo genera embeddings para indexar y recuperar documentos en inglés con una huella de memoria reducida (0,5 GB de repo), adecuado para entornos con recursos limitados.
- Clasificación de texto en inglés: usar los embeddings del encoder como entrada para clasificadores de sentimiento, tópicos o spam en pipelines de producción.
- Relleno de máscaras para asistencia de escritura: la tarea fill-mask permite sugerir palabras en contextos de edición o autocompletado en inglés.
- Deduplicación y clustering de documentos: los embeddings permiten agrupar textos similares en corpus en inglés con menor coste de almacenamiento que el modelo multilingüe original.
- Sistemas de recuperación aumentada (RAG) en inglés: integrar el modelo como encoder de consultas y documentos cuando el corpus es exclusivamente anglófono.
- Filtrado y moderación de contenido en inglés: clasificar textos mediante embeddings en pipelines de moderación con requisitos de memoria ajustados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,54 GB solo para pesos (135,5 M de parámetros); en fp16/bf16 alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe en GPUs consumer como RTX 3060, RTX 4090 o incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers (librería indicada en los metadatos); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/mmBERT-base-eng-32768 | 135.497.472 | 32.768 | inglés | MIT | no disponible |
| jhu-clsp/mmBERT-base | 306.939.648 | 256.000 | multilingüe | no disponible en la información | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El recorte del vocabulario elimina tokens de otros idiomas; el modelo puede degradarse significativamente fuera del inglés.
- La model card advierte de que el rendimiento en otros idiomas puede ser deficiente tras el trimming.
- No se han publicado benchmarks que confirmen el rendimiento del modelo recortado frente al original.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial con atribución, según los términos estándar de la licencia.
- La longitud de contexto no está documentada en la información proporcionada.
- El modelo está orientado a feature-extraction y fill-mask, no a generación de texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mmBERT-base-eng-32768
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mmBERT (arXiv): https://arxiv.org/abs/2509.06888
