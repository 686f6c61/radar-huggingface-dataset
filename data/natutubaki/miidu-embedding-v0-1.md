# natutubaki/Miidu-Embedding-v0.1

## Resumen

Miidu-Embedding-v0.1 es un modelo de embeddings de texto en japonés desarrollado por Natutubaki que prescinde por completo de tokenizador de vocabulario fijo y de tabla de embeddings léxicos. Genera directamente vectores de 768 dimensiones normalizados en L2 a partir de cualquier secuencia de bytes UTF-8, lo que permite tratar de forma unificada desde textos cortos de menos de 1.024 bytes hasta documentos de longitud arbitraria dentro de un único espacio de embeddings. Es, por tanto, una prueba de concepto de arquitectura tokenizer-free aplicada a recuperación de información en japonés.

El modelo se compone de tres piezas: un codificador jerárquico de bytes llamado Kaname (15,3 M de parámetros), un adaptador LoRA por rol llamado Saguru (1,4 M, diferenciando consultas y documentos) y un envoltorio para textos largos llamado Tabanu (9,6 M, con fragmentación fija en bloques de 1.024 bytes y agregación residual mediante 3 capas Transformer). En total almacena 26.385.921 parámetros, sin ninguna capa `nn.Embedding`, y se distribuye en tres ficheros safetensors que suman aproximadamente 0,1 GB.

Su relevancia actual reside en que demuestra que un modelo de 26,4 M de parámetros puede alcanzar el 94,1 % del rendimiento de su profesor de destilación, `google/embeddinggemma-2` (271 M), en la media de 26 tareas estándar de JMTEB v1, con entrada de longitud ilimitada y sin vocabulario. Es una versión de investigación v0.1, con licencia Apache 2.0 sobre los pesos, aunque condicionada por los términos de uso del modelo profesor Gemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador jerárquico de bytes tokenizer-free (Kaname) + LoRA por rol (Saguru) + envoltorio de agregación de 3 capas Transformer (Tabanu) |
| Parametros totales | 26.385.921 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ilimitada en modo `unbounded` (por defecto); perfiles `deploy_8k`, `extrap_16k`, `stress_32k` |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 (pesos); sujeto además a Gemma Terms of Use y Gemma Prohibited Use Policy por el modelo profesor |
| Formato de pesos | safetensors (`Miidu-Kaname-v0.1.safetensors` 61,2 MB; `Miidu-Saguru-v0.1.safetensors` 5,8 MB; `Miidu-Tabanu-v0.1.safetensors` 38,6 MB) + `manifest.json` con SHA-256 + `config.json` |

## Arquitectura y entrenamiento

El modelo elimina dos componentes habituales en los embeddings densos: el tokenizador de subpalabras y la tabla de embeddings de vocabulario. La entrada es la secuencia de bytes UTF-8 en bruto. Para entradas de hasta 1.024 bytes se usa Kaname directamente en modo simétrico (`sym`) o, para consultas y documentos, Kaname con el LoRA Saguru fusionado estáticamente en carga. Para entradas superiores a 1.024 bytes, el texto se fragmenta en bloques fijos de 1.024 bytes, cada bloque pasa por Kaname y Tabanu agrega los resultados con una pila de 3 capas Transformer con conexiones residuales. La salida es siempre un vector de 768 dimensiones normalizado en L2. El cargador verifica la integridad SHA-256 de cada peso contra `manifest.json` antes de fusionar Saguru en Kaname.

El entrenamiento se basa en destilación de conocimiento desde `google/embeddinggemma-2` como modelo profesor. Los datos proceden de corpus públicos: principalmente Wikipedia en japonés (CC BY-SA 4.0), FineWeb2 (ODC-By 1.0) y Aozora Bunko (dominio público). El autor declara que los pesos no contienen texto original de esos corpus. La model card indica que el diseño, la implementación, los experimentos y la propia model card se elaboraron con asistencia de IA, y que se trata de una versión de validación inicial de la arquitectura tokenizer-free.

## Capacidades

- Generación de embeddings de texto japonés de 768 dimensiones normalizados en L2, aptos para similitud coseno.
- Tres modos de entrada: `sym` (comparación semántica simétrica), `query` (consulta de búsqueda) y `doc` (documento de búsqueda), con adaptadores LoRA diferenciados.
- Manejo unificado de entradas cortas y largas en un mismo espacio de embeddings, sin truncamiento en modo `unbounded`.
- Perfiles de longitud configurables (`deploy_8k`, `extrap_16k`, `stress_32k`) para controlar el compromiso entre longitud de entrada y consumo de memoria.
- Extracción de características (`feature-extraction`) y similitud de frases (`sentence-similarity`) como tareas de pipeline declaradas.
- Capacidad multilingüe: no disponible; el modelo está declarado únicamente para japonés.
- Soporte de tool calling, agentes, visión, audio o modo de razonamiento: no disponible; es un modelo puramente de embeddings.

## Casos de uso

- Búsqueda semántica en corpus japoneses de longitud variable: el modo `query`/`doc` con perfil `unbounded` permite indexar documentos de cualquier longitud sin truncar y consultarlos con el mismo espacio vectorial de 768 dimensiones.
- Recuperación aumentada por generación (RAG) sobre documentación técnica en japonés: el modelo produce vectores de 768 dimensiones que se pueden almacenar en bases vectoriales convencionales y usar para recuperar fragmentos relevantes antes de pasarlos a un LLM generador.
- Deduplicación y agrupamiento de textos: el modo `sym` y la normalización L2 facilitan el cálculo de similitud coseno para detectar duplicados o agrupar documentos por temática en pipelines de limpieza de datos.
- Clasificación de textos japoneses por similitud con prototipos: los embeddings pueden alimentar clasificadores ligeros o técnicas de few-shot basadas en vecinos más cercanos sin reentrenar el modelo.
- Reranking de resultados de búsqueda: con un coste de 26,4 M de parámetros, el modelo puede reordenar candidatos recuperados por un buscador léxico previo en aplicaciones de búsqueda interna.
- Despliegue en entornos con recursos limitados: al no tener tabla de vocabulario y ocupar 0,1 GB en disco, es viable en CPU o en GPUs de consumo para indexación por lotes de corpus medianos.
- Investigación sobre arquitecturas tokenizer-free: sirve como referencia reproducible (con código de entrenamiento y evaluación en GitHub) para estudiar el impacto de eliminar el tokenizador en tareas de recuperación en japonés.

## Benchmarks y rendimiento

Evaluación sobre JMTEB v1 (28 tareas) en Google Colab con NVIDIA L4, `bf16`, `profile="unbounded"` y `long_query_rule="w_long"`, usando `sbintuitions/JMTEB` (revision `6064d6d00e3eccca0f9673621022b409f79d1a18`).

| Metrica | Puntuacion | Tareas |
|---|---:|---:|
| Media macro 28 tareas | 0,6445 | 28 |
| Media macro 5 categorías | 0,6597 | 28 |
| Media macro 26 tareas estándar (referencia) | 0,6752 | 26 |
| STS | 0,8070 | 2 |
| Clustering | 0,4668 | 3 |
| Classification | 0,6754 | 7 |
| Retrieval | 0,5928 | 11 |
| Reranking | 0,7565 | 5 |

Desglose por procedencia de datos:

| Capa | Media | Tareas | Nota |
|---|---:|---:|---|
| No Wiki (`non_wiki_17`) | 0,7453 | 17 | Datos de entrenamiento no Wiki auditados por solapamiento |
| Relacionadas con Wiki (`wiki_related_9`) | 0,5428 | 9 | Solapamiento con recursos Wiki heredados no verificado |
| Recuperación Wiki a gran escala (`large_scale_wiki_2`) | 0,2450 | 2 | `mrtydi` 0,1789; `miracl_retrieval` 0,3111 |

Comparación de referencia (escala 0-100):

| Modelo | Ámbito | Media total | STS | Clustering | Classification | Retrieval | Reranking |
|---|---|---:|---:|---:|---:|---:|---:|
| Miidu-Embedding-v0.1 | 28 tareas (`unbounded`) | 64,45 (5cat: 65,97) | 80,70 | 46,68 | 67,54 | 59,28 | 75,65 |
| Miidu-Embedding-v0.1 | 26 tareas estándar (`unbounded`) | 67,52 | 80,70 | 46,68 | 67,54 | 67,01 | 75,65 |
| cl-nagoya/ruri-v3-30m | Valor oficial (JMTEB v1) | 74,51 | 82,48 | 52,12 | 74,80 | 78,08 | 93,00 |
| google/embeddinggemma-2 | 26 tareas estándar (`2.048 tok`) | 71,73 (5cat: 71,20) | — | — | — | — | — |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 26,4 M de parámetros en `bf16` los pesos ocupan aproximadamente 53 MB, por lo que la huella base es mínima. La model card advierte que Tabanu funciona sin OOM incluso con entradas de más de 32 KiB, pero que en el rango de 4 KiB a 8 KiB el pico de VRAM es superior al de la codificación directa de textos largos.
- GPU recomendadas: no se especifican modelos concretos; la evaluación oficial se ejecutó en una NVIDIA L4. Dado el tamaño, cualquier GPU con soporte de `bf16` es suficiente.
- GPU de consumo: sí cabe con holgura; los 26,4 M de parámetros permiten inferencia en GPUs de consumo e incluso en CPU para lotes moderados.
- Opciones de despliegue: el modelo requiere el cargador propio del repositorio GitHub (`miidu_embedding.load_model`), que valida SHA-256 y fusiona Saguru en Kaname. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tokenizador | Dimensión de salida | Longitud máxima | JMTEB v1 (26 tareas) | Licencia |
|---|---|---:|---:|---:|---:|---|
| Miidu-Embedding-v0.1 | 26,4 M (0 en tabla de vocabulario) | No (bytes UTF-8) | 768 | Ilimitada (`unbounded`) | 67,52 | Apache 2.0 + términos Gemma |
| cl-nagoya/ruri-v3-30m | ~37 M (~10 M sin capa de embeddings) | SentencePiece, 100 K | 256 | 8.192 tokens | 74,51 (valor oficial) | No disponible en la información proporcionada |
| google/embeddinggemma-2 | 271,0 M | SentencePiece, 262.144 | 768 | 2.048 tokens (configuración medida) | 71,73 (medición propia) | Términos Gemma |

Miidu se sitúa por debajo de ruri-v3-30m en todas las categorías, con una brecha especialmente amplia en Retrieval (59,28 frente a 78,08) y Reranking (75,65 frente a 93,00), y por debajo de su profesor en la media de 26 tareas, aunque con una décima parte de los parámetros y sin tabla de vocabulario.

## Limitaciones y advertencias

- Es una versión de investigación v0.1; el autor la presenta como validación inicial de la arquitectura tokenizer-free, no como un modelo listo para producción.
- Rendimiento bajo en tareas de recuperación a gran escala: 0,1789 en `mrtydi` y 0,3111 en `miracl_retrieval`, muy por debajo de la media general.
- El solapamiento de los datos de entrenamiento con los conjuntos de evaluación relacionados con Wikipedia (`wiki_related_9` y `large_scale_wiki_2`) no está verificado, lo que puede inflar los resultados en esas tareas.
- El pico de VRAM en el rango de entrada de 4 KiB a 8 KiB es superior al de la codificación directa de textos largos, según advierte la model card.
- Solo soporta japonés; no hay capacidades multilingües declaradas.
- La licencia Apache 2.0 de los pesos convive con los Gemma Terms of Use y la Gemma Prohibited Use Policy del modelo profesor, que deben respetarse en uso comercial.
- Los corpus de entrenamiento incluyen Wikipedia (CC BY-SA 4.0), FineWeb2 (ODC-By 1.0) y Aozora Bunko; aunque los pesos no contienen texto original, las condiciones de cada dataset aplican.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de embeddings, el riesgo relevante es de representaciones sesgadas hacia el dominio de los corpus de entrenamiento.
- El despliegue exige el cargador propio del repositorio GitHub; no hay integración documentada con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/natutubaki/Miidu-Embedding-v0.1
- Repositorio GitHub (código de inferencia, evaluación y entrenamiento): https://github.com/Natutubaki/Miidu-Embedding-v0.1
- Modelo profesor: https://huggingface.co/google/embeddinggemma-2
- Modelo comparable: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Benchmark JMTEB: https://github.com/sbintuitions/JMTEB
- Resultados completos de evaluación: `evaluation/jmteb_v1_28_summary.json` y `evaluation/jmteb_v1_28_results.csv` en el repositorio GitHub
