# barryallen16/tamil-tokenizer-wiki

## Resumen

Partha Tamil Tokenizer es un tokenizador BPE (Byte Pair Encoding) especializado en tamil, desarrollado por el usuario barryallen16 bajo el paraguas del proyecto Partha. No es un modelo generativo: es un componente de tokenizacion disenado para sustituir los tokenizadores genericos de los LLM actuales, que tratan el tamil como bytes de reserva y disparan el coste computacional y economico del idioma. Se distribuye en dos variantes, una de 30.000 tokens entrenada sobre Wikipedia en tamil y otra de 120.000 tokens entrenada sobre una mezcla de Wikipedia, IndicCorpV2 y transcripciones conversacionales de YouTube.

La innovacion principal es que el vocabulario base contiene 1.135 clusters ortograficos tamil en lugar de bytes crudos, de modo que las silabas y conjuntos Grantha cuestan un token cada uno en vez de reconstruirse mediante merges. Segun las mediciones del autor, la variante de 120K alcanza 1,62 tokens por palabra en corpus reales, frente a 3,25 de `o200k_base` de OpenAI o 11,78 de `cl100k_base`, lo que supone un ahorro del 50,2% en tokens respecto a los modelos de OpenAI.

Es relevante ahora porque la mayoria de los LLM fundacionales dedican una fraccion minima de su vocabulario a lenguas indias, y el tamil es uno de los casos mas penalizados. Un tokenizador especializado reduce directamente el coste de API, el consumo de ventana de contexto y la latencia en cualquier pipeline que procese tamil, sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE (Byte Pair Encoding) con vocabulario base de clusters ortograficos tamil |
| Parametros totales | No aplica (no es un modelo neuronal) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no impone limite; el contexto lo fija el modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Tamil (ta) |
| Licencia | MIT |
| Formato de pesos | `tokenizer.json` (formato Hugging Face `tokenizers`), `tokenizer_config.json`, `special_tokens_map.json`, y formato propio del trainer `{vocab, merges, metadata}` cargable solo con el encoder en Rust |

## Arquitectura y entrenamiento

El tokenizador es un BPE implementado en Rust con un vocabulario base predefinido de 1.135 clusters ortograficos tamil, en lugar del esquema habitual de byte-fallback. Esto permite que silabas Grantha y conjuntos complejos se representen con un unico token desde el inicio, sin depender de merges aprendidos. Se ofrecen dos vocabularios: 30.000 tokens (variante wiki) y 120.000 tokens (variante mixta). Ambos incorporan prefijos de espacio inicial al estilo SentencePiece en las lineas de entrenamiento.

Los datos de entrenamiento son: Wikipedia en tamil limpia para la variante de 30K, y una mezcla de Wikipedia, IndicCorpV2 y transcripciones conversacionales de YouTube del corpus `sivabharani-comments` para la variante de 120K. No se documenta el numero exacto de tokens de entrenamiento ni la composicion porcentual del dataset mixto. El tokenizador no anade BOS ni EOS por defecto; expone `bos_token_id` y `eos_token_id` para que un bucle de entrenamiento pueda usarlos si lo desea. Los ficheros `.json` de nivel superior usan el formato propio del trainer y requieren el encoder en Rust; la exportacion a formato Hugging Face se realiza con `cargo run --release -- export`.

## Capacidades

- Tokenizacion de texto tamil con ratios de compresion significativamente mejores que los tokenizadores genericos.
- Representacion de silabas y conjuntos Grantha como tokens unicos, sin reconstruccion por merges.
- Carga directa desde Python mediante `transformers.AutoTokenizer` o `tokenizers.Tokenizer`.
- Carga alternativa sin `transformers` usando `Tokenizer.from_file` sobre el `tokenizer.json`.
- Exportacion desde el formato del trainer al formato Hugging Face mediante el binario en Rust.
- Compatibilidad con `AutoTokenizer.from_pretrained` en el nivel raiz del repositorio (variante 120K) y en subcarpeta (variante 30K).
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un componente de preprocesado.

## Casos de uso

- Reduccion de coste en APIs de LLM para tamil: al pasar de 3,25 a 1,62 tokens por palabra, el coste por token de entrada se reduce aproximadamente a la mitad en cualquier proveedor que permita inyectar un tokenizador propio o que entrene sobre este vocabulario.
- Entrenamiento de modelos tamil desde cero o con adaptacion continua: usar el vocabulario de 120K como base reduce la longitud efectiva de las secuencias y permite cubrir mas texto dentro de la misma ventana de contexto durante el preentrenamiento.
- Ampliacion del vocabulario de un LLM existente: los 1.135 clusters ortograficos y los merges del BPE pueden integrarse como tokens adicionales en un modelo como Llama o Qwen para mejorar la eficiencia en tamil sin reentrenar desde cero.
- Procesamiento de corpus y analisis linguistico: la tokenizacion consistente de silabas Grantha facilita tareas de conteo, indexacion y busqueda en corpus tamiles de gran volumen.
- Sistemas de recuperacion de informacion (RAG) en tamil: al reducir el numero de tokens por documento, se pueden indexar mas fragmentos en el mismo espacio de embeddings y reducir el coste de los rerankers.
- Transcripcion y analisis de conversaciones: la variante de 120K mixta esta entrenada especificamente sobre transcripciones de YouTube, lo que la hace adecuada para procesar habla coloquial y no solo texto formal de Wikipedia.
- Preprocesado en pipelines de traduccion automatica tamil-castellano: un tokenizador eficiente en el lado fuente reduce la longitud de las secuencias y acelera la inferencia del modelo de traduccion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre splits held-out no vistos en entrenamiento:

| Modelo | wiki B/tok | IndicCorp B/tok | transcripts B/tok | wiki tok/w | IndicCorp tok/w | transcripts tok/w |
|---|---:|---:|---:|---:|---:|---:|
| tamil_tokenizer_wiki (30K) | 13,115 | 13,053 | 9,049 | 1,807 | 1,895 | 2,768 |
| tamil_tokenizer_wiki_120k_mixed | 14,720 | 16,251 | 14,050 | 1,610 | 1,522 | 1,413 |

Evaluacion bits-per-byte bajo Qwen2.5-0.5B:

| Tokenizador | tok/word | bits/byte |
|---|---:|---:|
| Partha Tamil (120K) | 1,57 | 1,00 |
| bert-base-multilingual-cased | 3,74 | 2,16 |
| Llama 3 | 11,96 | 3,60 |
| cl100k_base | 11,88 | 3,60 |

Comparativa sobre 21,0 MB de texto real (4.000 documentos, 875.413 palabras, 20.990.118 bytes UTF-8) de `ai4bharat/sangraha` y `mozhi-ai/tamil-corpus`:

| Puesto | Modelo | Categoria | Tokens | Bytes/token | Tokens/palabra | Ahorro vs OpenAI |
|:---:|:---|:---|---:|---:|---:|---:|
| 1 | Partha Tamil (120K) | Partha | 1.417.440 | 14,81 | 1,62 | +50,2% |
| 2 | AI4Bharat IndicBERTv2 (256K) | LLM indicos | 1.562.846 | 13,43 | 1,79 | +45,1% |
| 3 | Partha Tamil (30K) | Partha | 1.646.352 | 12,75 | 1,88 | +42,2% |
| 4 | Sarvam-1 (68K) | LLM indicos | 2.016.655 | 10,41 | 2,30 | +29,2% |
| 5 | Google Gemma 4 (262K) | LLM abiertos | 2.243.822 | 9,35 | 2,56 | +21,2% |
| 6 | Sarvam AI 105B (262K) | LLM indicos | 2.248.024 | 9,34 | 2,57 | +21,0% |
| 7 | OpenAI GPT-5.x y o1/3 (o200k_base) | OpenAI | 2.846.929 | 7,37 | 3,25 | baseline |
| 8 | mBERT (119K) | Baselines | 3.124.699 | 6,72 | 3,57 | -9,8% |
| 9 | Alibaba Qwen 3.8 (248K) | LLM abiertos | 3.818.285 | 5,50 | 4,36 | -34,1% |
| 10 | Meta Llama 4 (201K) | LLM abiertos | 5.223.528 | 4,02 | 5,97 | -83,5% |
| 11 | Meta Muse Glimmer (202K) | LLM abiertos | 5.223.528 | 4,02 | 5,97 | -83,5% |
| 12 | OpenAI GPT-4 y 3.5 (cl100k_base legacy) | OpenAI | 10.308.009 | 2,04 | 11,78 | -262,1% |

El autor senala que las mediciones de la comparativa real se tomaron sobre la exportacion de 120K antes del cambio de prefijo dummy, y que los modelos publicados son ligeramente mejores en bytes/token; la diferencia es inferior al 1% en cualquier caso.

## Requisitos de hardware

- VRAM para inferencia: no aplica, el tokenizador no ejecuta operaciones en GPU. Consume memoria de CPU del orden de decenas de MB segun el vocabulario.
- GPU recomendadas: no aplica. El cuello de botella es CPU y memoria RAM; el encoder en Rust esta pensado para alto rendimiento en CPU.
- Cabe en cualquier consumer GPU y en cualquier maquina: el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: `transformers.AutoTokenizer`, `tokenizers.Tokenizer.from_file`, el binario en Rust del proyecto Partha (comandos `train` y `export`), y cualquier runtime que acepte el formato `tokenizer.json` de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al ser un BPE en Rust, se espera un rendimiento alto en CPU, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Tokens/palabra (tamil real) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Partha Tamil 120K | 120.000 | 1,62 | MIT | Hugging Face |
| Partha Tamil 30K | 30.000 | 1,88 | MIT | Hugging Face |
| AI4Bharat IndicBERTv2 | 256.000 | 1,79 | No disponible en la informacion | Hugging Face |
| Sarvam-1 | 68.000 | 2,30 | No disponible en la informacion | Hugging Face |
| Sarvam AI 105B | 262.000 | 2,57 | No disponible en la informacion | No disponible |
| OpenAI o200k_base | 200.000 | 3,25 | Propietaria | Solo via API |
| cl100k_base | 100.000 | 11,78 | Propietaria | Solo via API |

La ventaja de Partha frente a IndicBERTv2 y Sarvam-1 es un menor numero de tokens por palabra con un vocabulario mas pequeno que IndicBERTv2, lo que implica menor memoria de embedding. Frente a los tokenizadores de OpenAI, la diferencia es de un orden de magnitud en el caso de `cl100k_base`.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en tamil; no se documenta soporte para sánscrito, otros idiomas indicos ni texto mixto tamil-ingles, habitual en contextos reales.
- El autor no publica el numero de tokens de entrenamiento ni la composicion exacta del corpus mixto, lo que limita la reproducibilidad.
- Los benchmarks son autoinformados por el autor; no hay evaluacion independiente disponible.
- La comparativa real se midio sobre una version anterior del tokenizador (antes del cambio de prefijo dummy), aunque el autor indica que la diferencia es inferior al 1%.
- No anade BOS ni EOS por defecto; un pipeline que los espere debe gestionarlos explicitamente.
- Los ficheros `.json` de nivel superior no cargan con `transformers`; requieren el encoder en Rust o una exportacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- Licencia MIT: permite uso comercial, pero al ser un componente de tokenizacion, las condiciones de los modelos que lo integren dependen de sus propias licencias.
- Riesgo de alucinacion: no aplica directamente al ser un tokenizador, pero un modelo entrenado con este vocabulario puede heredar los sesgos y limitaciones de los corpus de Wikipedia, IndicCorpV2 y YouTube utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/barryallen16/tamil-tokenizer-wiki
- Playground interactivo de comparacion: https://partha.isroot.in/
- Repositorio referenciado en la model card (variante 120K): https://huggingface.co/barryallen16/partha-tamil-tokenizer
- Corpus IndicCorpV2: no disponible enlace directo en la informacion proporcionada
- Corpus `ai4bharat/sangraha`: no disponible enlace directo en la informacion proporcionada
- Corpus `mozhi-ai/tamil-corpus`: no disponible enlace directo en la informacion proporcionada
