# alberto467/embeddinggemma-2-patents

## Resumen

EmbeddingGemma 2 Patents es un modelo de embeddings de texto especializado en similitud entre patentes, desarrollado por el usuario alberto467 como fine-tuning del modelo base google/embeddinggemma-2 (solo su parte de texto, 271 millones de parámetros). Transforma el título y el resumen de una patente estadounidense en un vector de 768 dimensiones, de forma que patentes con tecnología similar quedan próximas en el espacio vectorial.

El modelo parte del método de Ascione y Sterzi (2024) para construir pares de entrenamiento sin etiquetado manual a partir de códigos CPC, pero lo aplica sobre un modelo base más grande y moderno, usa título y resumen en lugar de solo el resumen, y emplea pérdida contrastiva con ejemplos negativos difíciles en lugar de triplet loss. Sobre patentes estadounidenses reservadas, mejora el nDCG@10 del modelo base de 0,507 a 0,594.

Es relevante porque ofrece una alternativa open source (licencia Apache 2.0) para tareas de búsqueda, clasificación y agrupación de patentes, con vectores reducibles a 256 o 128 dimensiones con pérdida mínima de rendimiento, lo que facilita su despliegue en sistemas de recuperación a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tipo encoder para embeddings (parte de texto de EmbeddingGemma 2) |
| Parametros totales | 271.002.648 (271 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens usados en entrenamiento; textos más largos aceptados pero no probados |
| Tipos de cuantizacion | No disponible (se recomienda float32 o bfloat16; float16 puede dar resultados erróneos sin error) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder de texto derivado de google/embeddinggemma-2 que produce embeddings normalizables de 768 dimensiones, con soporte de truncado a 256 y 128 dimensiones (las tallas 768 y 256 se entrenaron directamente). El fine-tuning es completo (full fine-tuning) sobre la parte de texto del modelo base, con 390 pasos, batch de 128, optimizador AdamW con weight decay 0,01, learning rate de 1e-5 en la capa superior multiplicado por 0,95 por cada capa inferior, warmup del 10% y decaimiento coseno, temperatura 0,05 y pesos de pérdida de 1,0 para 768 dimensiones y 0,5 para 256. El entrenamiento se ejecutó en Google Cloud TPU con pesos en float32 y autocast en bfloat16.

Los datos provienen de PatentsView (USPTO, CC BY 4.0, release final del 31 de diciembre de 2024), con años de presentación desde 2005. Se eliminaron resúmenes de menos de 150 caracteres, duplicados y pares con inicios de resumen casi idénticos. Los códigos CPC se asignaron a train, validación o test antes de construir pares, de modo que ningún código aparece en más de un split. Se usaron 50.000 pares de un pool de 371.706 patentes: dos patentes con el mismo código CPC y el mismo año de presentación forman un par similar, y los ejemplos disímiles son cuatro por par (tres difíciles, seleccionados como patentes que el modelo base consideraba similares pese a tener código CPC distinto, y uno aleatorio). La pérdida es contrastiva sobre el batch de 128 en ambas direcciones. El modelo se entrenó con un único prompt para todos los textos, `task: sentence similarity | query: `, que se aplica automáticamente.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información (pipeline sentence-similarity).
- Especialización en patentes: comparación de patentes por título y resumen, orientada a similitud tecnológica según códigos CPC.
- Extracción de características (feature-extraction) y búsqueda vectorial.
- Vectores de 768 dimensiones, con truncado entrenado a 256 y 128 dimensiones para reducir coste de almacenamiento y búsqueda.
- Normalización de embeddings integrada para usar similitud coseno o producto escalar.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- No dispone de tool calling, modo de razonamiento, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda de patentes similares: indexar un corpus de patentes con sus vectores de 768 dimensiones y recuperar las más cercanas a una consulta mediante búsqueda vectorial (FAISS, Milvus, pgvector); el modelo está entrenado para que patentes del mismo código CPC queden próximas.
- Agrupación y exploración de carteras de patentes: generar embeddings de un conjunto de patentes y aplicar clustering para identificar familias tecnológicas o áreas de solapamiento dentro de una cartera.
- Clasificación asistida por código CPC: usar la similitud entre una patente nueva y patentes ya etiquetadas con CPC para sugerir códigos candidatos, útil como paso previo a la revisión humana.
- Sistemas de alerta de prior art aproximado: comparar solicitudes entrantes con un corpus histórico y priorizar las más próximas para revisión, teniendo en cuenta que el modelo no fue evaluado en benchmarks legales de interferencias.
- Deduplicación y control de calidad de datos de patentes: detectar resúmenes o solicitudes casi duplicadas mediante umbrales de similitud coseno sobre los embeddings.
- Análisis de tendencias tecnológicas: calcular la evolución temporal de la densidad de embeddings por área CPC para medir convergencia o divergencia entre tecnologías a lo largo de los años.
- Despliegue con vectores reducidos: en entornos con restricciones de memoria, usar truncate_dim=256 con normalize_embeddings=True, que mantiene nDCG@10 de 0,588 frente a 0,594 con 768 dimensiones, reduciendo el almacenamiento a un tercio.

## Benchmarks y rendimiento

Evaluación sobre patentes estadounidenses reservadas. Cada patente de consulta se compara con un pool; un resultado es relevante si comparte el código CPC completo con la consulta (por ejemplo, G06T7/11). Todos los modelos ordenaron los mismos ficheros.

**Split de test** (5.000 consultas, 19.502 patentes; no usado para entrenamiento ni selección de checkpoints):

| Modelo | Tamano de vector | nDCG@10 | Primer resultado relevante | Recall@10 |
|---|---:|---:|---:|---:|
| sbert-adapt-ub (Ascione y Sterzi) | 384 | 0,409 | 48,5% | 17,8% |
| EmbeddingGemma 2 sin fine-tuning | 768 | 0,507 | 58,8% | 23,0% |
| Este modelo | 768 | 0,594 | 65,0% | 28,8% |
| Este modelo, truncado | 256 | 0,588 | 64,7% | 28,4% |
| Este modelo, truncado | 128 | 0,572 | 63,7% | 27,3% |

**Split de validación** (5.000 consultas, 19.204 patentes): este modelo obtiene 0,566 nDCG@10 frente a 0,474 del modelo base.

Advertencias del autor sobre estas cifras: la métrica de similitud coincide con la del entrenamiento (código CPC compartido) y no mide búsqueda de prior art ni solapamiento legal; la comparación con sbert-adapt-ub no es del todo equitativa (ese modelo tiene unos 23 M de parámetros, se entrenó solo con resúmenes y sus entradas se cortaron a 512 tokens sin prompt); y el modelo no se ha evaluado en el benchmark de interferencias de patentes del paper de Ascione y Sterzi, por lo que sus resultados no son comparables con los de dicho artículo.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,1 GB en float32 (tamaño del repo) y aproximadamente 0,55 GB en bfloat16, más el overhead de activaciones y del batch; el modelo es pequeño (271 M de parámetros).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; funciona en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, y también en CPU para volúmenes moderados.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo.
- Opciones de despliegue: sentence-transformers (librería nativa, requiere sentence-transformers >= 6.1.0 y transformers >= 5.22), endpoints de Hugging Face (tag endpoints_compatible), y servidores de embeddings compatibles con sentence-transformers; no se mencionan soportes específicos para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor no publica cifras de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vector | nDCG@10 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alberto467/embeddinggemma-2-patents | 271 M | 1.024 tokens en entrenamiento | 768 (256 y 128 truncados) | 0,594 | Apache 2.0 | Hugging Face |
| google/embeddinggemma-2 (base) | 271 M (parte de texto) | No disponible en la información | 768 | 0,507 | No disponible en la información | Hugging Face |
| sbert-adapt-ub (Ascione y Sterzi) | ~23 M | 512 tokens en su evaluación | 384 | 0,409 | No disponible en la información | Hugging Face |

La comparación con sbert-adapt-ub no es completamente homogénea: es aproximadamente 12 veces más pequeño, se entrenó solo con resúmenes y su evaluación usó entradas de 512 tokens sin prompt. El modelo base de EmbeddingGemma 2 es el punto de partida del fine-tuning y la referencia directa de mejora.

## Limitaciones y advertencias

- Sesgos: entrenado únicamente con patentes estadounidenses (USPTO, PatentsView) con años de presentación desde 2005; su comportamiento fuera de ese dominio y jurisdicción no está validado.
- Riesgo de alucinación: no aplica en el sentido generativo (es un modelo de embeddings), pero la similitud vectorial no equivale a similitud legal ni a prior art; el autor advierte explícitamente que la métrica de evaluación (código CPC compartido) no mide solapamiento legal.
- Limitaciones de contexto e idioma: solo inglés; el entrenamiento usó como máximo 1.024 tokens y los textos más largos se aceptan pero no se probaron (se recomienda fijar model.max_seq_length = 1024).
- Precisión numérica: en float16 el modelo base puede dar resultados erróneos sin lanzar error; usar float32 o bfloat16.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero los datos de entrenamiento provienen de PatentsView (USPTO, CC BY 4.0), cuyas condiciones de atribución conviene revisar.
- Prompt obligatorio: el modelo se entrenó con el prompt `task: sentence similarity | query: `, que se aplica automáticamente; pasar texto plano sin modificarlo.
- No evaluado en el benchmark de interferencias de patentes del paper de referencia, por lo que no se puede comparar con las cifras publicadas de Ascione y Sterzi.
- Trabajo independiente: los autores del paper no participaron ni respaldan el modelo, y no se usaron sus pesos ni código para el entrenamiento.
- Metadatos del Hub: 0 descargas y 0 likes en el momento de la consulta; el modelo es reciente y no tiene validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alberto467/embeddinggemma-2-patents
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Paper de referencia (Ascione y Sterzi, 2024): https://arxiv.org/abs/2403.16630
- Dataset PatentsView (USPTO, release 31 de diciembre de 2024): https://doi.org/10.5281/zenodo.15783125
- Modelo comparado sbert-adapt-ub: https://huggingface.co/graziasveva93/sbert-adapt-ub
