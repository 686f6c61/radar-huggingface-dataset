# alphaedge-ai/embeddinggemma-pan-16384

## Resumen

`embeddinggemma-pan-16384` es una version podada (trimmed) del modelo de embeddings `google/embeddinggemma-300m`, publicada por el usuario `alphaedge-ai` y especializada en el idioma punyabi (`pa`). El proceso de trimming reduce el vocabulario original de 262.144 tokens a 16.384, lo que recorta el numero de parametros de 307,6 M a 118,8 M (un 61,36 % menos) y el tamano del repositorio a unos 0,5 GB. La poda se realizo mediante mineria de vocabulario sobre 26.653 textos del dataset `lbourdois/fineweb-2-trimming`.

El modelo se distribuye en formato `safetensors` y se consume a traves de la libreria `sentence-transformers`, con pipeline `sentence-similarity`. Su proposito es generar representaciones vectoriales (embeddings) de textos en punyabi para tareas de busqueda semantica, recuperacion de informacion y similitud entre frases, con un coste de almacenamiento y computo mucho menor que el modelo base.

Es relevante porque demuestra una tecnica practica (trimming de vocabulario) para adaptar modelos de embeddings multilingues a un unico idioma, manteniendo la arquitectura `gemma3_text` del original pero reduciendo drasticamente el numero de tokens del vocabulario y, con ello, la matriz de embeddings y la cabeza de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer, derivado de `google/embeddinggemma-300m`) |
| Parametros totales | 118.838.016 (metadatos del Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `safetensors`; el modelo base esta etiquetado como `base_model:quantized`) |
| Idiomas soportados | punyabi (`pa`) |
| Licencia | Gemma Terms of Use (`license: gemma`) |
| Formato de pesos | `safetensors` |
| Vocabulario | 16.384 tokens (frente a 262.144 del original) |
| Tamano del repositorio | 0,5 GB |
| Libreria / pipeline | `sentence-transformers` / `sentence-similarity` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `gemma3_text` del `google/embeddinggemma-300m` original, un transformer disenado para producir embeddings de texto. La intervencion aplicada es un trimming de vocabulario: se seleccionan los 16.384 tokens mas relevantes para punyabi mediante mineria sobre 26.653 textos del dataset `lbourdois/fineweb-2-trimming`, y se recortan las filas correspondientes de la matriz de embeddings y de la cabeza de salida. Esto reduce el vocabulario un 93,75 % y los parametros totales un 61,36 %.

No se indica en la informacion disponible si hubo un reentrenamiento posterior al trimming, ni detalles sobre datos de entrenamiento adicionales, RLHF, DPO o tecnicas de decodificacion especulativa. Tampoco se especifica la longitud de contexto soportada ni la dimension de los embeddings generados.

## Capacidades

- Generacion de embeddings de texto en punyabi para tareas de similitud semantica.
- Soporte de codificacion separada de consultas y documentos (`encode_query` / `encode_document`).
- Calculo de similitudes entre embeddings (`model.similarity`) para ranking y recuperacion.
- Integracion con `sentence-transformers` y con `text-embeddings-inference` (etiqueta `text-embeddings-inference` y `endpoints_compatible`).
- Uso en pipelines de busqueda semantica y recuperacion de informacion.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes; el modelo es exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en punyabi: indexar documentos en punyabi y recuperar los mas relevantes para una consulta mediante similitud coseno entre `encode_query` y `encode_document`.
- Sistemas de preguntas y respuestas (RAG) en punyabi: generar embeddings de fragmentos de conocimiento y de la pregunta del usuario para seleccionar el contexto adecuado antes de pasarlo a un modelo generativo.
- Deduplicacion de contenidos: comparar embeddings de articulos o registros en punyabi para detectar duplicados o near-duplicates en bases de datos grandes.
- Clasificacion y agrupamiento de textos: usar los embeddings como caracteristicas para clustering o clasificacion de documentos en punyabi.
- Recomendacion de contenido: calcular similitud entre la consulta o el historial del usuario y un catalogo de documentos en punyabi.
- Moderacion o filtrado semantico: comparar mensajes con patrones conocidos mediante similitud de embeddings.
- Despliegue ligero en produccion: al ocupar 0,5 GB y 118,8 M de parametros, es adecuado para servir embeddings en entornos con recursos limitados o en el borde, usando `text-embeddings-inference` o `sentence-transformers`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 M de parametros en `safetensors` (aproximadamente 0,5 GB en el repositorio), la inferencia en precision completa requiere del orden de 0,5-1 GB de VRAM, y menos con cuantizacion, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: no disponible; por tamano, cabe en GPUs consumer (por ejemplo, RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: si, por el reducido numero de parametros.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (etiqueta `endpoints_compatible`); no se documentan otras (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-pan-16384` | 118,8 M | no disponible | punyabi | Gemma Terms of Use | Version trimmed del base, vocabulario 16.384 |
| `google/embeddinggemma-300m` | 307,6 M | no disponible | multilingue | Gemma Terms of Use | Modelo base original, vocabulario 262.144 |
| Otros modelos de embeddings para punyabi | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El trimming reduce el vocabulario a 16.384 tokens; textos en punyabi con caracteres o subpalabras fuera del vocabulario recortado pueden tokenizarse de forma menos eficiente o perder matices.
- El modelo esta especializado en punyabi; su rendimiento en otros idiomas no esta documentado y probablemente sea pobre.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del impacto del trimming en la calidad de los embeddings.
- Riesgo de sesgos y de alucinacion no evaluado en la informacion disponible; al ser un modelo de embeddings, el riesgo de alucinacion se traslada a los sistemas de recuperacion que lo usen.
- Restricciones de licencia: uso gobernado por los Gemma Terms of Use; es necesario revisar y aceptar dichos terminos para uso comercial.
- El modelo no esta afiliado ni respaldado por Google.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de pipelines con documentos largos.
- El numero de descargas (20) y likes (0) es bajo, lo que sugiere poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-pan-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
