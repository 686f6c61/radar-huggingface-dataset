# chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6

## Resumen

NyayaLM Byte-Level BPE (script-aware) 64K v6 es un tokenizador de 64.000 tokens entrenado por Chhatramani Yadav sobre un corpus trilingue de nepalí en escritura devanagari, inglés y nepalí romanizado. Forma parte de un experimento controlado de tres tokenizadores de 64.000 tokens entrenados sobre el mismo corpus, disenado para comparar SentencePiece-BPE frente a dos variantes de Byte-Level BPE (una con pre-tokenización estilo GPT-2 y esta, con pre-tokenización consciente de la escritura mediante Split con regex aislada).

El corpus de entrenamiento comprende 223,8 millones de caracteres (113,4M de nepalí, 76,4M de inglés y 33,9M de nepalí romanizado) distribuidos en 327.587 líneas, con un tiempo de entrenamiento en CPU de 2,1 minutos. El objetivo es servir de base para modelos de la familia NyayaLM orientados al dominio jurídico nepalí, aunque el texto legal solo representa el 3,5% de los caracteres del corpus.

Su relevancia radica en que cubre de forma explícita el nepalí romanizado, un registro habitualmente mal segmentado por tokenizadores entrenados solo en devanagari o en inglés, y en que publica métricas intrínsecas held-out por categoría (fertilidad, tasa de palabras de un solo token y bytes por token) que permiten evaluar de forma reproducible el compromiso entre las tres escrituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador Byte-Level BPE con pre-tokenización Split(Regex, isolated) + ByteLevel(use_regex=False) |
| Parametros totales | No aplica (tokenizador; vocabulario de 64.000 tokens: 63.983 aprendidos + 17 especiales + 0 reservados) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | ne (nepalí en devanagari), en (inglés), nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de la librería `transformers` (tokenizer.json y vocabulario asociado) |

## Arquitectura y entrenamiento

El tokenizador emplea Byte-Level BPE con una etapa de pre-tokenización compuesta: primero un `Split` mediante regex aislada (script-aware, que separa bloques por escritura) y después `ByteLevel` con `use_regex=False`. No aplica normalización en tiempo de tokenización; el corpus fue normalizado NFKC fuera de línea. Los tokens especiales son `<|im_end|>` (id 63985) como EOS y `<|endoftext|>` (id 63983) como PAD y BOS.

El entrenamiento se realizó sobre 223,8 millones de caracteres y 327.587 líneas, con un hash SHA-256 de líneas del corpus (`d6d9bb1f38c23a7d8f330d384a2f36231763d00b62fdb593759d2b1d9dfac984`) para trazabilidad. La composición del corpus está dominada por noticias nepalíes, Wikipedia y texto factual, libros de texto y educación, y texto general; el texto legal supone solo el 3,5% de los caracteres. La porción romanizada combina transliteración formal, comentarios y chat naturales, más un subconjunto sintético limitado (menos del 10% del romanizado, sin revisión). La versión v6 entrena sobre 3,6 veces más caracteres que la v5.

## Capacidades

- Segmentación de texto en nepalí devanagari, inglés y nepalí romanizado con un único vocabulario de 64.000 tokens.
- Pre-tokenización consciente de la escritura: separa bloques de distinta escritura antes de aplicar BPE, lo que evita fusiones indeseadas entre devanagari y latino.
- Manejo de texto mixto (código-switching nepalí/inglés) dentro de la misma frase.
- Soporte de tokens especiales de chat (`<|im_end|>`) y de relleno/fin de secuencia (`<|endoftext|>`).
- Compatibilidad con la API `AutoTokenizer` de `transformers` y con `endpoints_compatible`.
- No es un modelo generativo: no realiza razonamiento, generación, tool calling ni capacidades multimodales.

## Casos de uso

- Preprocesado de corpus jurídicos nepalíes: el tokenizador segmenta sentencias, artículos y citas en devanagari con una fertilidad de 1,335 tokens por palabra, adecuada para entrenar modelos de lenguaje sobre documentación legal nepalí.
- Normalización de consultas de usuarios en nepalí romanizado: permite tokenizar entradas informales tipo chat (fertilidad 1,607) sin degradar el rendimiento sobre devanagari, útil en sistemas de búsqueda o atención al ciudadano.
- Entrenamiento de modelos bilingües nepalí-inglés: al compartir vocabulario entre ambas escrituras, reduce el tamaño de la matriz de embeddings frente a tokenizadores separados y simplifica el pipeline de datos.
- Evaluación comparativa de tokenizadores: sirve como referencia reproducible (mismo corpus, mismo tamaño de vocabulario) para medir el efecto de la pre-tokenización script-aware frente a SentencePiece-BPE y Byte-Level BPE estilo GPT-2.
- Procesamiento de texto mixto en redes sociales y comentarios: la categoría mixta obtiene 1,424 tokens por palabra y una tasa de palabras de un solo token de 0,751, lo que reduce la fragmentación en publicaciones con mezcla de escrituras.
- Indexación y búsqueda léxica en aplicaciones nepalíes: un vocabulario de 64.000 tokens con 13,04 bytes por token en nepalí permite construir índices invertidos más compactos que con tokenizadores byte-level sin pre-tokenización.

## Benchmarks y rendimiento

Resultados intrínsecos held-out (5.000 frases por categoría, en contexto; fertilidad = tokens por palabra, STRR = tasa de palabras de un solo token, BPT = bytes por token):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| nepalí (devanagari) | 1,335 | 0,770 | 13,04 |
| nepalí romanizado | 1,607 | 0,622 | 4,42 |
| inglés | 1,328 | 0,805 | 4,45 |
| mixto | 1,424 | 0,751 | 8,73 |

No se han publicado resultados de benchmarks extrínsecos (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un tokenizador y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es una pieza de software que ocupa del orden de unos pocos megabytes en memoria (vocabulario de 64.000 entradas).
- GPU recomendadas: ninguna; el entrenamiento del tokenizador se completó en CPU en 2,1 minutos y la tokenización en producción es una operación de CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`), integración en pipelines de preprocesado en Python y uso como dependencia en servidores de inferencia que carguen el tokenizador junto al modelo.
- Latencia y throughput: no disponibles de forma explícita; al ser una operación de CPU sobre cadenas de texto, el coste es despreciable frente a la inferencia del modelo que lo utilice.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Familia | Pre-tokenización | Idiomas | Licencia |
|---|---:|---|---|---|---|
| nyayalm-byte-bpe-scriptaware-64k-v6 | 64.000 | Byte-Level BPE | Split(Regex, isolated) + ByteLevel | ne, en, romanizado | Apache 2.0 |
| nyayalm-sentencepiece-bpe-64k-v6 | 64.000 | SentencePiece BPE | SentencePiece | ne, en, romanizado | No disponible |
| nyayalm-byte-bpe-gpt2-64k-v6 | 64.000 | Byte-Level BPE | ByteLevel estilo GPT-2 | ne, en, romanizado | No disponible |

Los tres tokenizadores se entrenaron sobre el mismo corpus y con el mismo tamaño de vocabulario, por lo que la comparación aísla el efecto de la pre-tokenización. No se dispone de métricas de los dos tokenizadores comparables en la información proporcionada, por lo que no es posible establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no puede usarse para tareas de inferencia semántica por sí solo.
- El corpus legal representa solo el 3,5% de los caracteres de entrenamiento, pese al nombre NyayaLM; el dominio jurídico está poco representado.
- Menos del 10% del nepalí romanizado proviene de un subconjunto sintético sin revisión, lo que puede introducir artefactos en la segmentación de ese registro.
- El texto del corpus no se redistribuye (las licencias de origen varían), por lo que la reproducibilidad del entrenamiento depende del manifiesto y del hash de líneas, no de los datos en bruto.
- La normalización NFKC se aplica fuera de línea; el tokenizador no normaliza en tiempo de ejecución, de modo que entradas no normalizadas pueden segmentarse de forma distinta.
- No hay métricas publicadas de comparación frente a los otros dos tokenizadores del experimento ni evaluación extrínseca en tareas posteriores.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Tokenizador comparable (SentencePiece BPE): https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador comparable (Byte-Level BPE estilo GPT-2): https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Ficheros de configuración y resultados citados en la model card: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json` en el repositorio de Hugging Face.
