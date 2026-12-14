# alphaedge-ai/embeddinggemma-hat-32768

## Resumen

`alphaedge-ai/embeddinggemma-hat-32768` es una version recortada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, especializada en criollo haitiano (codigo de idioma `ht`). El autor, `alphaedge-ai`, ha aplicado la tecnica de trimming de vocabulario para reducir el vocabulario original de 262.144 tokens a 32.768 tokens, lo que supone una reduccion del 87,50% en el vocabulario y del 57,27% en el numero total de parametros (de 307.581.696 a 131.420.928).

El modelo resuelve el problema de eficiencia en tareas de similitud semantica y recuperacion de informacion (retrieval) para un idioma de bajos recursos como el criollo haitiano, reduciendo el tamano del modelo a la mitad sin perder la funcionalidad de embeddings de frases. Es relevante porque permite desplegar un modelo de embeddings multilingue derivado de Gemma en entornos con recursos limitados, usando la libreria `sentence-transformers` y compatible con Text Embeddings Inference (TEI).

La arquitectura subyacente es `gemma3_text` (transformer) y el modelo se distribuye en formato safetensors con un tamano de repositorio de 0,5 GB. La licencia es Gemma Terms of Use.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer) |
| Parametros totales | 131.420.928 (126.702.336 segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | criollo haitiano (ht) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version trimmed de `google/embeddinggemma-300m`, que a su vez es un modelo de embeddings de frases basado en la arquitectura `gemma3_text`. La tecnica de trimming consiste en reducir el vocabulario del tokenizador y recortar las filas correspondientes de la matriz de embeddings, eliminando tokens poco relevantes para el idioma objetivo. En este caso, el vocabulario se reduce de 262.144 a 32.768 tokens (87,50% de reduccion), lo que reduce el numero de parametros de 307.581.696 a 131.420.928 (57,27% de reduccion).

El proceso de minado (mining) para seleccionar el vocabulario se realizo sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de preentrenamiento original ni si hubo tecnicas de RLHF o DPO. La model card no detalla innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de frases para tareas de similitud semantica (`sentence-similarity`).
- Codificacion de consultas y documentos mediante `encode_query` y `encode_document`.
- Calculo de similitudes y ranking entre consultas y documentos.
- Soporte para recuperacion de informacion (retrieval) y busqueda semantica.
- Capacidad multilingue limitada al criollo haitiano (ht) como idioma principal.
- Compatible con la libreria `sentence-transformers`.
- Compatible con Text Embeddings Inference (TEI) y endpoints.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Busqueda semantica en criollo haitiano: el modelo permite indexar documentos y consultas en criollo haitiano y recuperar los fragmentos mas relevantes mediante similitud coseno, gracias a su vocabulario especializado y su reducido tamano.
- Sistemas de preguntas y respuestas (RAG) para contenido en criollo haitiano: se puede integrar como modelo de embeddings en un pipeline de recuperacion aumentada por generacion para localizar pasajes relevantes antes de pasar la respuesta a un LLM generativo.
- Clasificacion y agrupamiento de textos: los embeddings generados permiten agrupar documentos similares o entrenar clasificadores ligeros sobre representaciones vectoriales para contenidos en criollo haitiano.
- Deduplicacion de documentos: al comparar embeddings de documentos, se pueden detectar duplicados o contenidos casi identicos en corpus en criollo haitiano.
- Despliegue en entornos con recursos limitados: al tener aproximadamente la mitad de parametros que el modelo original (131,4M frente a 307,6M), es adecuado para servidores con poca memoria o para inferencia en CPU.
- Sistemas de recomendacion de contenido: se pueden calcular similitudes entre items y perfiles de usuario expresados en criollo haitiano para generar recomendaciones.
- Moderacion o filtrado de contenido: mediante la comparacion de embeddings con prototipos de contenido no deseado, se puede filtrar contenido en criollo haitiano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 131,4M de parametros en precision completa (fp32) serian aproximadamente 0,5 GB, y en fp16 aproximadamente 0,26 GB, aunque estos calculos no estan confirmados en la model card.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, por el reducido numero de parametros (131,4M) es previsible que quepa en GPU de consumo, aunque no se especifican modelos concretos.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI) y endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-hat-32768 | 131.420.928 | no disponible | ht | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue (no detallado) | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para criollo haitiano | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparativo principal es su base `google/embeddinggemma-300m`, del que hereda la arquitectura y la licencia, pero con un vocabulario y numero de parametros reducidos para el criollo haitiano. No se dispone de informacion sobre otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: al ser un modelo de embeddings (no generativo), el riesgo de alucinacion se limita a la calidad de las representaciones vectoriales; no se dispone de evaluaciones especificas.
- Limitaciones de contexto o idioma: el modelo esta especializado en criollo haitiano (ht) y el vocabulario reducido puede degradar el rendimiento en otros idiomas.
- Restricciones de licencia: el uso esta gobernado por Gemma Terms of Use; es necesario revisar las condiciones para uso comercial. El modelo no esta afiliado ni respaldado por Google.
- Caveats para produccion: la reduccion de vocabulario puede afectar a la calidad de los embeddings en dominios o vocabulario no cubiertos por el minado; no se han publicado benchmarks que validen el rendimiento tras el trimming.
- El modelo tiene muy pocas descargas (32) y 0 likes, lo que indica una validacion limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-hat-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
