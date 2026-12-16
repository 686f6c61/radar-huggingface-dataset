# ggufvault/all-MiniLM-L6-v2-GGUF

## Resumen

`ggufvault/all-MiniLM-L6-v2-GGUF` es una recopilación de ficheros GGUF cuantizados del modelo de embeddings `sentence-transformers/all-MiniLM-L6-v2`, generados con llama.cpp y publicados por el usuario ggufvault. El modelo subyacente es un transformer tipo BERT (BertModel) de aproximadamente 22,5 millones de parámetros, diseñado para extraer representaciones vectoriales de frases y párrafos y calcular similitud semántica. Su linaje se remonta a `nreimers/MiniLM-L6-H384-uncased`.

El interés de esta variante GGUF es que traslada un modelo de embeddings ampliamente usado en pipelines RAG a entornos de inferencia local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, sin necesidad de infraestructura Python. Al tratarse de un modelo de 23 M de parámetros, cabe en cualquier GPU de consumo e incluso en CPU, con un consumo de memoria mínimo (del orden de 0,6 GB incluyendo overhead según la model card).

La relevancia actual reside en la proliferación de aplicaciones RAG y búsqueda semántica que quieren ejecutarse íntegramente en local: esta versión ofrece cuantizaciones F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base, manteniendo la licencia Apache 2.0 y un contexto máximo de 512 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BertModel (transformer encoder, MiniLM-L6-H384) |
| Parametros totales | 22.565.376 (~23 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en PyTorch, TF, Rust, ONNX y OpenVINO segun los tags del repo) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer BERT de 6 capas y dimensión oculta 384, destilado mediante MiniLM a partir de un modelo mayor y entrenado con objetivos de similitud de frases (sentence-transformers). Genera embeddings de 384 dimensiones mediante pooling (la model card indica `--pooling mean` en el servidor de embeddings de llama.cpp). No es un modelo generativo: su salida es un vector por secuencia, orientado a similitud semántica y recuperación.

Los datos de entrenamiento del modelo base, según los metadatos del repositorio, incluyen conjuntos como s2orc, `flax-sentence-embeddings/stackexchange_xml`, ms_marco, gooaq, yahoo_answers_topics y code_search_net, habituales en el entrenamiento de modelos de similitud de frases. No se dispone de información sobre el número exacto de tokens, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de modelo). La cuantización se realizó con llama.cpp mediante cuantización directa de precisión (F16/Q8_0/Q6_K) y K-quants (Q5_K_M, Q4_K_M), ajustadas para similitud coseno en RAG según la model card.

## Capacidades

- Extracción de características y generación de embeddings de frases y párrafos (pipeline `feature-extraction`).
- Cálculo de similitud semántica entre textos (`sentence-similarity`).
- Recuperación semántica para pipelines RAG y búsqueda vectorial.
- Soporte de pooling configurable en llama.cpp (la model card usa mean pooling).
- Capacidades multilingües: no disponibles; el modelo está etiquetado únicamente para inglés.
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling y agentes: no disponibles (no es un modelo generativo).
- Ejecución en múltiples runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.

## Casos de uso

- Búsqueda semántica en base de conocimiento interna: indexar documentos como embeddings de 384 dimensiones y recuperar los fragmentos más similares a una consulta; el modelo cabe en CPU y ofrece latencia baja para corpus de tamaño medio.
- Pipeline RAG local: usar el servidor de embeddings de llama.cpp (`llama-server --embeddings --pooling mean`) para vectorizar chunks y consultas sin salir del entorno local, integrándolo con una base vectorial como Qdrant o Chroma.
- Deduplicación y clustering de textos: agrupar tickets, correos o artículos por similitud coseno de sus embeddings para detectar duplicados o temas recurrentes.
- Clasificación zero-shot por similitud: comparar el embedding de un texto con embeddings de etiquetas o prototipos para asignar categorías sin entrenamiento adicional.
- Recomendación de contenido: calcular similitud entre descripciones de productos, artículos o publicaciones para sugerir elementos relacionados.
- Filtrado de código y documentación: el modelo base se entrenó con code_search_net, por lo que puede usarse para búsqueda semántica sobre fragmentos de código y documentación técnica en inglés.
- Despliegue en dispositivos con recursos limitados: al ocupar ~0,02-0,04 GB en pesos y ~0,6 GB de memoria total, es viable en portátiles, Raspberry Pi o contenedores pequeños con Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~0,6 GB mínimos según la model card para todas las cuantizaciones; pesos de 0,02 GB (Q4_K_M, Q5_K_M, Q6_K), 0,03 GB (Q8_0) y 0,04 GB (F16).
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM; no requiere A100, H100 ni RTX 4090. Funciona igualmente en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, integradas con suficiente memoria compartida) y en CPU con AVX2/AVX512.
- Opciones de despliegue: llama.cpp (`llama-server --embeddings --pooling mean -ngl 99`), Ollama (`ollama run hf.co/ggufvault/all-MiniLM-L6-v2-GGUF:Q4_K_M`), LM Studio, Jan, Open WebUI. El modelo base también está disponible en PyTorch, TensorFlow, Rust, ONNX y OpenVINO.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (23 M de parámetros) se espera latencia de milisegundos por secuencia en GPU y decenas de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| ggufvault/all-MiniLM-L6-v2-GGUF | ~23 M | 512 | en | apache-2.0 | GGUF |
| sentence-transformers/all-MiniLM-L6-v2 | ~23 M | 512 | en | apache-2.0 | PyTorch/TF/ONNX |
| sentence-transformers/all-MiniLM-L12-v2 | ~33 M | 512 | en | apache-2.0 | PyTorch/TF/ONNX |
| sentence-transformers/paraphrase-MiniLM-L6-v2 | ~23 M | 512 | en | apache-2.0 | PyTorch/TF/ONNX |

La comparativa se limita a modelos de la misma familia MiniLM; no se dispone de datos de rendimiento comparativo en la información proporcionada. La ventaja diferencial de esta ficha es la disponibilidad en GGUF para runtimes locales, ausente en las versiones originales de sentence-transformers.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto máximo de 512 tokens: los documentos más largos deben trocearse antes de vectorizar.
- No es un modelo generativo: no produce texto, razonamiento ni respuestas; solo embeddings.
- Riesgo de alucinación no aplicable en sentido estricto, pero la similitud semántica puede devolver recuperaciones irrelevantes si los chunks están mal segmentados.
- La cuantización Q4_K_M introduce pérdida de precisión frente a F16; para aplicaciones sensibles a la calidad de recuperación se recomienda Q8_0 o F16.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de los términos de la licencia.
- El repositorio tiene 0 likes y 683 descargas en el momento de la consulta; es una cuantización de terceros, no oficial de sentence-transformers, por lo que conviene validar la calidad de los embeddings frente al modelo original antes de usarla en producción.
- Los metadatos indican fecha de creación 2026-12-13, posterior a la fecha habitual de consulta; verificar la integridad de los ficheros descargados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/all-MiniLM-L6-v2-GGUF
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Linaje upstream: https://huggingface.co/nreimers/MiniLM-L6-H384-uncased
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
