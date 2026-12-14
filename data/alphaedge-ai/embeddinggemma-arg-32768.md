# alphaedge-ai/embeddinggemma-arg-32768

## Resumen

`alphaedge-ai/embeddinggemma-arg-32768` es un modelo de embeddings de frases derivado de `google/embeddinggemma-300m`, especializado en la lengua aragonesa mediante la técnica de *trimming* de vocabulario. El autor, `alphaedge-ai`, reduce el vocabulario original de 262.144 tokens a 32.768 tokens (una reducción del 87,50 %) y el número total de parámetros de 307.581.696 a 131.420.928 (un 57,27 % menos), lo que da como resultado un checkpoint de unos 0,5 GB en el repositorio.

El modelo se publica con la librería `sentence-transformers` y el pipeline `sentence-similarity`, por lo que su uso previsto es la generación de representaciones vectoriales para búsqueda semántica, recuperación de información y agrupamiento de textos en aragonés. La minería del vocabulario se realizó sobre 21.977 textos del conjunto `lbourdois/fineweb-2-trimming`.

Su relevancia radica en que ofrece una alternativa compacta y ligera para una lengua de bajos recursos como el aragonés, manteniendo la arquitectura Gemma 3 de texto del modelo base pero con una huella de memoria notablemente menor, lo que facilita su despliegue en infraestructura modesta o en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 text (transformer), modelo de embeddings de frases |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo base aparece como `base_model:quantized` en los tags) |
| Idiomas soportados | aragonés (`an`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de frases basado en la arquitectura Gemma 3 de texto. Sobre ese checkpoint se aplica la técnica de *trimming* descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 262.144 a 32.768 tokens y se recortan las filas correspondientes de la matriz de embeddings, lo que elimina el 87,50 % de las entradas del vocabulario y reduce el total de parámetros en un 57,27 %.

La selección del vocabulario se realizó mediante minería sobre 21.977 textos del conjunto `lbourdois/fineweb-2-trimming`, orientada al aragonés. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni sobre si hubo etapas de ajuste con RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio proceso de trimming.

## Capacidades

- Generación de embeddings de frases para similitud semántica y recuperación de información.
- Codificación diferenciada de consultas y documentos (`encode_query` / `encode_document`).
- Cálculo de similitudes y ranking entre consultas y documentos.
- Soporte multilingüe limitado al aragonés (`an`) según los metadatos del modelo.
- Integración con `sentence-transformers` y con `text-embeddings-inference`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en corpus en aragonés: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno, aprovechando su vocabulario reducido y especializado en la lengua.
- Motor de recuperación para asistentes de preguntas y respuestas (RAG): se usa como codificador de documentos y consultas en pipelines de recuperación aumentada por generación sobre documentación en aragonés.
- Deduplicación y agrupamiento de textos: los embeddings permiten agrupar noticias, artículos o entradas de corpus en aragonés por similitud semántica para tareas de clustering y eliminación de duplicados.
- Clasificación de textos por similitud con prototipos: se codifican etiquetas o ejemplos representativos y se asigna la clase más cercana a cada documento, útil para moderación o categorización de contenido.
- Sistemas de recomendación de contenido: se calculan similitudes entre ítems textuales para sugerir artículos o documentos relacionados dentro de un portal en aragonés.
- Despliegue en entornos con recursos limitados: al ocupar unos 0,5 GB y contar con 131 millones de parámetros, el modelo puede servirse en infraestructura modesta mediante `text-embeddings-inference` o `sentence-transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131.420.928 parámetros en precisión completa (fp32) el checkpoint ronda los 0,5 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, el modelo es apto para GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, así como para GPU de数据中心 como A100 o H100.
- Cabe en GPU de consumo: sí, dado el tamaño del repositorio (0,5 GB) y el número de parámetros.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (tag `text-embeddings-inference`), endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Idiomas |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-arg-32768 | 131.420.928 | 32.768 | no disponible | Gemma Terms of Use | aragonés |
| google/embeddinggemma-300m | 307.581.696 | 262.144 | no disponible | Gemma Terms of Use | multilingüe |
| Otros modelos de embeddings para lenguas de bajos recursos | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo principal es su propio modelo base `google/embeddinggemma-300m`, del que hereda la arquitectura y la licencia pero con un vocabulario y un número de parámetros sustancialmente menores. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al derivar de un modelo base multilingüe y aplicar trimming sobre un corpus concreto, pueden persistir sesgos del modelo original.
- Riesgo de alucinación: el modelo es un codificador de embeddings, no un generador de texto, por lo que el riesgo de alucinación se manifiesta en la calidad de las representaciones y no en la generación.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; el modelo está orientado exclusivamente al aragonés (`an`), por lo que su rendimiento en otras lenguas no está garantizado.
- Restricciones de licencia: el uso se rige por los Gemma Terms of Use; es necesario revisar las condiciones de uso comercial y de redistribución antes de desplegarlo en producción. El modelo no está afiliado ni respaldado por Google.
- Caveats para producción: el modelo tiene muy pocas descargas (28) y ningún like en el momento de la consulta, lo que sugiere una validación limitada por parte de la comunidad; no se han publicado benchmarks que respalden su calidad frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-arg-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
