# alphaedge-ai/multilingual-e5-small-tur-32768

## Resumen

multilingual-e5-small-tur-32768 es un modelo de embeddings de frases (sentence-similarity) derivado de intfloat/multilingual-e5-small mediante la técnica de *trimming* de vocabulario, especializado en turco. Lo publica el usuario alphaedge-ai y reduce el vocabulario original de 250.037 tokens a 32.768, lo que se traduce en una bajada del 86,89% en el tamaño del vocabulario y del 70,91% en el número total de parámetros (de 117.653.760 a 34.222.464). El resultado es un encoder BERT mucho más ligero y con menor huella de memoria, pensado para desplegar búsqueda semántica y recuperación de información en turco.

El modelo mantiene la arquitectura y el pipeline de sentence-transformers del original, por lo que se usa con `encode_query` y `encode_document` para generar embeddings normalizados y calcular similitudes. Su utilidad principal es abaratar la indexación y la inferencia en pipelines RAG o de búsqueda vectorial cuando el corpus es exclusivamente turco, a costa de perder cobertura en el resto de idiomas del modelo base.

Es relevante ahora porque el *trimming* permite adaptar modelos multilingües grandes a un solo idioma sin reentrenar desde cero, reduciendo costes de almacenamiento y latencia en producción. Con solo 37 descargas y 0 likes, es un modelo muy reciente y de nicho, sin benchmarks publicados en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), derivado de intfloat/multilingual-e5-small |
| Parámetros totales | 34.222.464 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos safetensors; compatible con cuantización estándar de sentence-transformers) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,1 GB |
| Vocabulario | 32.768 tokens (frente a 250.037 del original) |
| Dimensión de embedding | no disponible |
| Modelo base | intfloat/multilingual-e5-small (relación: quantized/trimmed) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT heredado de multilingual-e5-small, que a su vez sigue la familia E5 de embeddings de texto (Wang et al., 2024, arXiv:2402.05672). No se ha reentrenado la red: la modificación consiste en recortar el vocabulario del tokenizador a los 32.768 tokens más relevantes para turco y eliminar las filas correspondientes de la matriz de embeddings, reduciendo así el número de parámetros de 117,6 M a 34,2 M.

La selección de tokens se hizo mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming, según indica la model card. No se documentan datos sobre número de tokens de entrenamiento, composición del corpus, ni fases de RLHF/DPO, porque el modelo no se reentrena. La innovación técnica es precisamente el *trimming* de vocabulario descrito en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026), que permite conservar el comportamiento del modelo original en el idioma objetivo con una fracción del tamaño.

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda vectorial.
- Codificación separada de consultas y documentos (`encode_query` / `encode_document`), siguiendo el protocolo E5.
- Cálculo de similitudes coseno entre consultas y pasajes.
- Recuperación de información (retrieval) y *reranking* ligero en turco.
- Agrupamiento (clustering) y deduplicación semántica de textos turcos.
- Clasificación de texto por similitud con prototipos.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un encoder, no un modelo generativo.

## Casos de uso

- Búsqueda semántica en turco: indexar un corpus de documentos turcos con `encode_document` y recuperar los pasajes más relevantes con `encode_query`; el tamaño reducido (0,1 GB) permite mantener el índice y el modelo en memoria en servidores modestos.
- RAG sobre documentación interna en turco: generar embeddings de chunks y consultas para alimentar un LLM generativo, reduciendo el coste de almacenamiento vectorial frente al modelo multilingüe original.
- Deduplicación de contenidos: calcular similitudes entre artículos o registros turcos para detectar duplicados o near-duplicates en pipelines de datos.
- Clasificación y enrutado de tickets: comparar el embedding de un ticket entrante con prototipos de categorías para asignarlo automáticamente.
- Moderación y filtrado semántico: detectar textos similares a patrones conocidos (spam, contenido repetido) mediante umbrales de similitud coseno.
- Búsqueda en aplicaciones móviles o edge: al ser un modelo de 34 M de parámetros, puede ejecutarse en CPU o en dispositivos con poca memoria, algo inviable con el modelo multilingüe completo.
- Sistemas de recomendación de contenido: representar ítems y preferencias de usuario como vectores para recuperar candidatos por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (34,2 M de parámetros, ~137 MB de pesos); menos de 0,5 GB en fp16.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso una T4 son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference`), endpoints compatibles del Hub, y exportación a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera un throughput alto en CPU y muy alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Idiomas | Licencia | Contexto |
|---|---|---|---|---|---|
| alphaedge-ai/multilingual-e5-small-tur-32768 | 34,2 M | 32.768 | turco | MIT | no disponible |
| intfloat/multilingual-e5-small (base) | 117,6 M | 250.037 | multilingüe | MIT | 512 tokens (estándar E5) |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingüe | MIT | 512 tokens (estándar E5) |

La comparación directa se limita al modelo base, ya que no se dispone de datos de rendimiento del modelo recortado ni de alternativas específicas para turco en la información proporcionada. Frente al original, la ventaja es un 70,91% menos de parámetros y un 86,89% menos de vocabulario; la desventaja es la pérdida de cobertura multilingüe.

## Limitaciones y advertencias

- Solo está optimizado para turco; el rendimiento en otros idiomas se degrada porque se eliminaron tokens no turcos del vocabulario.
- No se han publicado benchmarks que confirmen que el rendimiento en turco iguala al del modelo original; la model card afirma que "debería" comportarse de forma similar, sin evidencia numérica.
- Al ser un encoder de similitud, no genera texto ni razona; no debe usarse como LLM.
- Riesgo de sesgos heredados del corpus fineweb-2 y del modelo base, no evaluados en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset de minería.
- Modelo de nicho con muy poca adopción (37 descargas, 0 likes) y sin validación comunitaria; para producción conviene evaluarlo contra el original en el corpus concreto.
- No se documenta la longitud máxima de secuencia ni la dimensión de embedding en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/multilingual-e5-small-tur-32768
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Multilingual E5: https://arxiv.org/abs/2402.05672
