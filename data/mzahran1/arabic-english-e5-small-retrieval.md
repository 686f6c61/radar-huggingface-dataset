# mzahran1/arabic-english-e5-small-retrieval

## Resumen

`arabic-english-e5-small-retrieval` es un modelo de embeddings de frases (sentence transformer) desarrollado por mzahran1, afinado a partir de `intfloat/multilingual-e5-small`, para recuperación de información (retrieval) sobre texto mixto árabe-inglés. Resuelve un problema concreto y difícil: que una consulta en árabe recupere pasajes relevantes escritos en inglés, un escenario habitual en corpus empresariales bilingües y en bases de conocimiento donde el árabe es la lengua de consulta pero la documentación está mayoritariamente en inglés.

El modelo mantiene el tamaño compacto de su base (117,6 millones de parámetros, arquitectura BERT) pero mejora de forma sustancial la calidad de recuperación en árabe y en el par cruzado árabe-inglés, a costa de una pérdida mínima en inglés. Según la model card, supera a `bge-m3` (568M parámetros) en la media macro de su benchmark bilingüe con una quinta parte del tamaño, aunque `bge-m3` sigue siendo mejor en la dirección árabe a inglés por sí sola.

Es relevante ahora porque los pipelines RAG en entornos bilingües necesitan embedders ligeros que quepan en hardware modesto y funcionen bien en recuperación cruzada; este modelo se publica con licencia MIT, código de evaluación abierto y un reranker complementario del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), sentence transformer para embeddings |
| Parametros totales | 117.653.760 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens posicionales del encoder; entrenado con máximo 256 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors en fp32/bf16; admite cuantización estándar vía GGUF/ONNX no documentada por el autor) |
| Idiomas soportados | ar, en |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la información proporcionada |
| Funcion de similitud | coseno (vía `SentenceTransformer.similarity`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 117,6 millones de parámetros derivado de `intfloat/multilingual-e5-small`, utilizado como embedder denso con similitud coseno. Requiere los prefijos obligatorios de la familia E5: `query: ` para consultas y `passage: ` para documentos; sin ellos el rendimiento se degrada.

El entrenamiento se realizó con 16.419 consultas monolingües (TyDi-QA en árabe e inglés, ARCD y SQuAD) más consultas cruzadas generadas por traducción automática (ar→en y en→ar), sumando 20.918 en total. XQuAD se reservó exclusivamente para test. Se usó un negativo duro por consulta, minado con el modelo base a partir de los rangos 1-30 y filtrado con un margen de coseno de 0,02 para evitar falsos negativos (una auditoría con LLM detectó que el 8,8% de los tres mejores negativos minados contenían realmente la respuesta). La receta: `MultipleNegativesRankingLoss`, batch 64 con sampler sin duplicados, learning rate 3e-5, 10% de warm-up y decaimiento lineal, escala 20, una época, máximo 256 tokens, bf16, sobre una única NVIDIA GB10.

## Capacidades

- Generación de embeddings de frases para búsqueda semántica y recuperación densa (retrieval).
- Recuperación monolingüe en árabe (ar→ar) y en inglés (en→en).
- Recuperación cruzada árabe→inglés y inglés→árabe, el caso de uso central del modelo.
- Soporte de similitud coseno entre consultas y pasajes mediante `SentenceTransformer`.
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`) y con endpoints compatibles.
- Integración con pipelines RAG y bases vectoriales al producir vectores densos.
- No soporta tool calling, agentes, generación de texto ni visión: es exclusivamente un encoder de embeddings.

## Casos de uso

- Búsqueda bilingüe en bases de conocimiento: un usuario formula la consulta en árabe y el sistema recupera pasajes de documentación en inglés, gracias a la mejora de +12,6 puntos en en→ar y +13,3 en ar→en respecto al modelo base.
- RAG sobre corpus mixtos árabe-inglés: indexar documentos en ambos idiomas y usar el modelo para recuperar los fragmentos relevantes antes de pasarlos a un LLM generador.
- Atención al cliente en mercados del Golfo: recuperar artículos de ayuda escritos en inglés a partir de preguntas de usuarios en árabe, con un embedder de 118M que cabe en GPU de consumo.
- Búsqueda documental interna en empresas con documentación mayoritariamente inglesa y plantilla arabófona.
- Deduplicación y agrupación semántica de contenidos bilingües: calcular similitudes entre pares de textos en árabe e inglés para detectar duplicados o alinear traducciones.
- Recuperación en dos etapas: usar este embedder como primera fase (top-50) y el reranker complementario `mzahran1/arabic-english-reranker-mminilm` como segunda fase, alcanzando un macro de 83,3 en el benchmark del autor.
- Filtrado y enrutamiento de consultas: clasificar consultas por similitud contra un conjunto de intenciones o categorías definidas en árabe o inglés.

## Benchmarks y rendimiento

Resultados de la model card: MRR@10 × 100 sobre un benchmark bilingüe construido a partir de TyDi-QA, ARCD y XQuAD (6.823 consultas de test, artículos disjuntos entre train/dev/test, auditoría de fuga de datos). Media ± desviación típica sobre 3 semillas de entrenamiento (este checkpoint es la semilla 13, macro 75,7).

| Modelo | Params | ar→ar | en→en | ar→en | en→ar | macro |
|---|---:|---:|---:|---:|---:|---:|
| multilingual-e5-small (base) | 118M | 76,8 | 87,8 | 41,4 | 61,7 | 66,9 |
| bge-m3 | 568M | 80,2 | 87,8 | 63,3 | 67,8 | 74,8 |
| este modelo | 118M | 80,3 ± 0,2 | 87,3 ± 0,2 | 54,7 ± 0,6 | 80,4 ± 0,4 | 75,7 ± 0,1 |
| este modelo + reranker (top-50) | 118M + 118M | 86,7 | 90,6 | 72,3 | 83,7 | 83,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB de pesos; en bf16, unos 0,25 GB. Con overhead de activaciones y batch pequeño, cabe holgadamente en 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100, etc. El autor entrenó en una NVIDIA GB10.
- Cabe en GPU de consumo y en CPU para cargas moderadas; es un modelo de 118M parámetros.
- Opciones de despliegue: `sentence-transformers`, Text Embeddings Inference (TEI), ONNX Runtime y cualquier servidor compatible con endpoints de embeddings. No se documentan opciones GGUF/llama.cpp para este checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Macro (benchmark del autor) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| este modelo | 118M | 512 (entrenado a 256) | 75,7 | MIT | Hugging Face |
| multilingual-e5-small (base) | 118M | 512 | 66,9 | MIT | Hugging Face |
| bge-m3 | 568M | 8192 | 74,8 | MIT | Hugging Face |

Frente a su modelo base, la mejora es de +8,8 puntos en la media macro, concentrada en árabe (ar→ar +3,5) y en el par cruzado en→ar (+18,7) y ar→en (+13,3), con una pérdida de 0,5 en en→en. Frente a `bge-m3`, gana en la media macro (75,7 vs 74,8) con una quinta parte de parámetros, pero pierde en ar→en (54,7 vs 63,3); el reranker complementario cierra esa brecha (72,3).

## Limitaciones y advertencias

- Evaluado solo en QA factoid de estilo Wikipedia con un pasaje dorado por consulta; las ganancias en documentos empresariales no están medidas.
- Las consultas cruzadas de entrenamiento son traducciones automáticas, más limpias que el árabe con code-mixing real.
- El inglés empeora ligeramente (87,8 → 87,3 en en→en): el modelo sacrifica un poco de calidad en inglés por árabe y recuperación cruzada.
- No se entrenó con texto de más de 256 tokens; los pasajes más largos quedan truncados o fuera de distribución.
- `bge-m3` sigue siendo mejor en la dirección ar→en por sí solo; para ese caso concreto conviene valorar el reranker o `bge-m3`.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden recuperar pasajes semánticamente próximos pero incorrectos; se recomienda reranking en dos fases.
- Sesgos: no documentados por el autor; al derivar de un modelo multilingüe entrenado con datos web, puede heredar sesgos de representación.
- Licencia MIT para el modelo; los datos de entrenamiento conservan sus propias licencias (TyDi-QA Apache-2.0, ARCD MIT, SQuAD CC BY-SA 4.0), lo que conviene revisar para uso comercial.
- Requiere los prefijos `query: ` y `passage: `; omitirlos degrada el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mzahran1/arabic-english-e5-small-retrieval
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Reranker complementario: https://huggingface.co/mzahran1/arabic-english-reranker-mminilm
- Código, benchmark y resultados completos: https://github.com/mahmoudzahran01/arabic-english-retrieval-eval
- Dataset TyDi-QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset ARCD: https://huggingface.co/datasets/hsseinmz/arcd
- Dataset SQuAD: https://huggingface.co/datasets/rajpurkar/squad
- Dataset XQuAD: https://huggingface.co/datasets/google/xquad
