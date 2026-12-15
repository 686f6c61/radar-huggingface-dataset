# BTX24/BTX24-Bilge-Embedding-1B-INT4-G128

## Resumen

BTX24-Bilge-Embedding-1B-INT4-G128 es una versión cuantizada a 4 bits del modelo de embeddings en turco Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por BTX24. Convierte texto en turco en vectores densos de 2048 dimensiones normalizados en L2, pensados para tareas de búsqueda semántica, recuperación de información y similitud entre documentos. La cuantización reduce el peso en disco de 2418,64 MiB (BF16) a 623,67 MiB, un 74,21 % menos, manteniendo una calidad de recuperación muy cercana a la del modelo original.

El modelo emplea cuantización de pesos INT4 con grupos de 128 valores (G128): cada fila de una matriz lineal comparte una escala FP16 por cada 128 pesos consecutivos. En la práctica, esto permite desplegar un encoder de 1B de parámetros en entornos con recursos limitados sin sacrificar demasiado rendimiento. En la evaluación sobre TQuAD, el modelo obtiene un nDCG@10 de 86,4782 en BF16 y una caída de solo 0,2057 puntos en la versión INT4-G128, con un Hit@1 competitivo dentro de las variantes cuantizadas.

Es relevante ahora porque los modelos de embeddings son la base de sistemas RAG y motores de búsqueda semántica, y esta variante ofrece una alternativa compacta y de bajo coste para aplicaciones en turco, un idioma con menos recursos que el inglés. La licencia bilge-community-1.0 y el requisito de cumplir las condiciones de Bilge son factores clave a evaluar antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (encoder de embeddings, basado en Llama) |
| Parámetros totales | 1B (modelo base Bilge-embedding-1B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (evaluado con límite de 512 tokens en TQuAD) |
| Tipos de cuantización | INT4 con grupos de 128 (G128); también existen variantes G32, G64 y G256 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (custom_code, con módulo `bilge_lowbit`) |

## Arquitectura y entrenamiento

El modelo deriva de BILGEM-AI/Bilge-embedding-1B, un encoder basado en la arquitectura Llama orientado a generar embeddings de texto en turco. La cuantización aplicada por BTX24 convierte los pesos de las capas lineales y de la tabla de embeddings a INT4 con 15 niveles con signo (de −7 a +7), calculando la escala de cada grupo de 128 pesos a partir del valor absoluto máximo de ese grupo. Los tensores restantes se mantienen en la precisión original. En tiempo de inferencia, el runtime de PyTorch descomprime cada matriz lineal a punto flotante cuando es necesario y, en la tabla de embeddings, solo materializa las filas utilizadas.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica principal de esta ficha es la propia cuantización INT4-G128, que reduce el tamaño en disco un 74,21 % respecto a BF16 con una pérdida media de similitud coseno de 0,979425 a 0,976153 en los vectores de documento.

## Capacidades

- Generación de embeddings de texto en turco con vectores de 2048 dimensiones normalizados en L2.
- Codificación diferenciada por tarea: soporta los roles `query` y `document` para búsqueda semántica.
- Recuperación de información y ranking de documentos por similitud coseno.
- Búsqueda semántica multilingüe limitada al turco (no se declaran otros idiomas).
- Integración con pipelines de feature-extraction de Hugging Face.
- Ejecución en CPU y GPU mediante el módulo `bilge_lowbit` incluido en el repositorio.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en atención al cliente: el modelo puede indexar preguntas frecuentes y respuestas en turco y recuperar el documento más relevante para cada consulta. En la prueba del autor, las cuatro consultas de ejemplo devolvieron el documento correcto en primera posición.
- Sistemas RAG sobre documentación interna: al generar embeddings de 2048 dimensiones, se puede construir un índice vectorial (FAISS, Qdrant, Milvus) para recuperar fragmentos relevantes antes de pasarlos a un LLM generador.
- Clasificación y agrupamiento de textos: los vectores permiten clustering de tickets, correos o reseñas en turco mediante k-means o similitud coseno.
- Detección de duplicados y near-duplicates: comparar embeddings de documentos para identificar contenido repetido en corpus turcos.
- Motor de búsqueda de productos o catálogos: indexar descripciones de productos y recuperar los más similares a una consulta del usuario.
- Filtrado de contenido y moderación: usar la similitud con textos de referencia para detectar mensajes que se acercan a categorías prohibidas.
- Evaluación de calidad de traducciones o paráfrasis: medir la similitud semántica entre un texto original y su versión reescrita en turco.

## Benchmarks y rendimiento

Evaluación sobre TQuAD con 892 consultas y 275 documentos, medida en Tesla T4 con límite de 512 tokens. Las métricas están en escala 0–100.

| Modelo | Peso (MiB) | nDCG@10 | Diferencia vs BF16 | Recall@10 | MRR@10 | Hit@1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 fuente | 2418,64 | 86,4782 | 0,0000 | 97,7578 | 82,8293 | 74,8879 |
| INT8 | 1211,39 | 86,3481 | -0,1301 | 97,7578 | 82,6620 | 74,6637 |
| INT3-G32 | 529,20 | 86,3459 | -0,1323 | 98,2063 | no disponible | no disponible |
| INT4-G128 | 623,67 | no disponible en el extracto | -0,2057 | 97,9821 | no disponible | no disponible |

En la prueba reducida de cuatro consultas, INT4-G128 obtuvo 4/4 aciertos en primera posición, MRR@5 de 1,000000 y similitud coseno media de 0,973203 en consultas y 0,976153 en documentos respecto a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,7 GB para los pesos en disco (623,67 MiB); en ejecución, el runtime descomprime matrices lineales a punto flotante, por lo que el pico de memoria puede ser mayor, del orden de 1–2 GB según el lote.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en Tesla T4. También es viable en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más de VRAM.
- Opciones de despliegue: el repositorio incluye el módulo `bilge_lowbit` para PyTorch; no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 (TQuAD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-embedding-1B BF16 | 1B | no disponible | 86,4782 | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B INT8 | 1B | no disponible | 86,3481 | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B INT4-G128 (este) | 1B | no disponible | no disponible en extracto | bilge-community-1.0 | Hugging Face |
| Bilge-embedding-1B INT3-G32 | 1B | no disponible | 86,3459 | bilge-community-1.0 | Hugging Face |

No se han identificado en la información proporcionada modelos comparables de otros autores para embeddings en turco.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en turco; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La cuantización INT4 introduce una pérdida de calidad medible: 0,2057 puntos de nDCG@10 respecto a BF16 en TQuAD, y una caída de similitud coseno media de aproximadamente 0,003 en documentos.
- La evaluación se realizó con un límite de 512 tokens; no se documenta el comportamiento con textos más largos.
- La licencia bilge-community-1.0 impone condiciones de uso y atribución que deben revisarse antes de un despliegue comercial; el repositorio incluye LICENSE, NOTICE y TRADEMARK.md.
- El modelo requiere código personalizado (`bilge_lowbit`) y no es compatible directamente con runtimes estándar de inferencia como llama.cpp o vLLM.
- Al ser un modelo de embeddings, no genera texto ni razona; su uso está limitado a representación vectorial y recuperación.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base, no documentado en la información disponible.
- No se han publicado datos sobre latencia, throughput ni comportamiento en producción.

## Enlaces

- Hugging Face: https://huggingface.co/BTX24/BTX24-Bilge-Embedding-1B-INT4-G128
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Revisión del modelo base utilizada: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B/tree/fe3d333f21dca7dc28d62bffc9d9a8660f2efd16
- Licencia Bilge: https://bilge.gov.tr/license/
- Resultados de recuperación (JSON): ./retrieval_results.json
