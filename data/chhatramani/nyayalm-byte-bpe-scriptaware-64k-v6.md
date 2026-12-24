# chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6

## Resumen

NyayaLM Byte-Level BPE (script-aware) 64K v6 es un tokenizador BPE a nivel de byte con vocabulario de 64.000 tokens, desarrollado por Chhatramani Yadav como parte de una comparativa controlada de tres tokenizadores de 64K entrenados sobre el mismo corpus de nepalí (devanagari), inglés y nepalí romanizado. No es un modelo de lenguaje completo, sino el componente de tokenización destinado a la familia NyayaLM, orientada a texto jurídico y general en nepalí.

Su relevancia radica en el enfoque "script-aware": la pre-tokenización combina una división por regex aislada con ByteLevel sin regex, lo que permite tratar de forma diferenciada los alfabetos devanagari y latino dentro de un mismo vocabulario. El corpus de entrenamiento abarca 223,8 millones de caracteres (113,4M nepalí, 76,4M inglés, 33,9M nepalí romanizado) en 327.587 líneas, con normalización NFKC aplicada offline.

El repositorio incluye resultados intrínsecos en held-out (fertilidad, tasa de palabras en un solo token y bytes por token) y un experimento de modelo de lenguaje de 37,85M de parámetros entrenado con 3,15M de tokens para comparar el rendimiento entre tokenizadores. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador); el LM de evaluación asociado tiene 37,85M |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que use el tokenizador) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (devanagari), inglés, nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de Hugging Face `transformers` (tokenizer.json, vocabulario) |
| Vocabulario total | 64.000 (63.991 aprendidos + 9 especiales + 0 reservados) |
| Pre-tokenizacion | `Split(Regex, isolated) + ByteLevel(use_regex=False)` |
| Normalizacion | Ninguna (corpus normalizado NFKC offline) |
| Tokens especiales | EOS `<|im_end|>` (63993); PAD y BOS `<|endoftext|>` (63991) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con una etapa de pre-tokenización "script-aware": primero se aplica una división mediante expresión regular aislada y después ByteLevel con `use_regex=False`. Este diseño busca separar de forma más limpia las secuencias en devanagari de las latinas, evitando fusiones indeseadas entre escrituras en textos mixtos (por ejemplo, nepalí con términos en inglés o transliteraciones).

El entrenamiento se realizó sobre 223,8 millones de caracteres con la siguiente composición: 113,4M de nepalí en devanagari, 76,4M de inglés y 33,9M de nepalí romanizado, distribuidos en 327.587 líneas. El corpus es de propósito general (noticias de Nepal, Wikipedia, libros de texto y texto general); el texto jurídico representa solo el 3,5% de los caracteres. La parte romanizada incluye principalmente transliteración formal, comentarios y chat natural, más un subconjunto sintético limitado (menos del 10% del romanizado, sin revisión). El tiempo de entrenamiento en CPU fue de 2,0 minutos. La versión v6 entrena sobre 3,6 veces más caracteres que la v5.

Como validación extrínseca, el autor entrenó un modelo de lenguaje idéntico de 37,85M de parámetros con 3,15M de tokens, obteniendo un BPB medio en held-out de 1,713 (nepalí 0,848; romanizado 2,207; inglés 2,084).

## Capacidades

- Tokenización de texto en nepalí (devanagari), inglés y nepalí romanizado con un único vocabulario de 64.000 tokens.
- Manejo de texto mixto entre escrituras gracias a la pre-tokenización script-aware.
- Tokenización a nivel de byte: no produce tokens desconocidos (OOV) para ningún byte de entrada.
- Definición de tokens especiales para EOS, PAD y BOS.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer`.
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, visión, tool calling ni razonamiento multi-paso por sí mismo.

## Casos de uso

- Entrenamiento de modelos de lenguaje en nepalí e inglés: el tokenizador sirve como base para preentrenar o ajustar modelos NyayaLM u otros LM que necesiten cobertura de nepalí en devanagari y romanizado con un vocabulario compacto de 64K.
- Procesamiento de texto jurídico nepalí: aunque el texto legal es solo el 3,5% del corpus, el vocabulario cubre terminología en devanagari y permite tokenizar documentos legales y sentencias con fertilidad baja (1,335 tokens/palabra en nepalí).
- Normalización y análisis de texto mixto nepalí-inglés: la pre-tokenización script-aware separa escrituras, lo que resulta útil en pipelines de NLP que procesan noticias o publicaciones con mezcla de idiomas.
- Tokenización de nepalí romanizado en redes sociales y chat: el corpus incluye comentarios y chat natural romanizado, adecuado para clasificación o análisis de sentimiento en texto informal transliterado.
- Evaluación comparativa de tokenizadores: el repositorio forma parte de una comparativa controlada (SentencePiece-BPE frente a Byte-Level BPE) que permite reproducir experimentos de fertilidad, STRR y BPT sobre el mismo corpus.
- Sistemas de búsqueda y recuperación en nepalí: un vocabulario de 64K con BPT de 13,04 en nepalí y 4,42 en romanizado facilita la indexación y el cálculo de longitudes de secuencia en motores de búsqueda o sistemas RAG.

## Benchmarks y rendimiento

Resultados intrínsecos en held-out (5.000 frases por categoría, en contexto; fertilidad = tokens/palabra, STRR = tasa de palabras en un solo token, BPT = bytes/token):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| Nepalí | 1,335 | 0,770 | 13,04 |
| Nepalí romanizado | 1,607 | 0,622 | 4,42 |
| Inglés | 1,328 | 0,805 | 4,45 |
| Mixto | 1,424 | 0,751 | 8,73 |

Resultado extrínseco con un LM idéntico de 37,85M de parámetros y 3,15M de tokens:

| Métrica | Valor |
|---|---:|
| BPB medio en held-out | 1,713 |
| BPB nepalí | 0,848 |
| BPB romanizado | 2,207 |
| BPB inglés | 2,084 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un tokenizador y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; un tokenizador no requiere GPU ni memoria de vídeo significativa.
- GPU recomendadas: ninguna; el entrenamiento del tokenizador se completó en CPU en 2,0 minutos.
- Cabe en cualquier equipo: el uso en inferencia es en CPU y el consumo de memoria es mínimo (vocabulario de 64.000 entradas).
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`); puede integrarse en pipelines de vLLM, TGI o llama.cpp como componente de tokenización del modelo que lo use.
- Latencia y throughput: no se han publicado mediciones específicas; al ser un tokenizador BPE a nivel de byte, la latencia por secuencia es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Familia | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| nyayalm-byte-bpe-scriptaware-64k-v6 | 64.000 | Byte-level BPE script-aware | ne, en, romanizado | Apache 2.0 | Hugging Face |
| nyayalm-sentencepiece-bpe-64k-v6 | 64.000 | SentencePiece BPE | ne, en, romanizado | Apache 2.0 | Hugging Face (mismo autor) |
| nyayalm-byte-bpe-gpt2-64k-v6 | 64.000 | Byte-level BPE estilo GPT-2 | ne, en, romanizado | Apache 2.0 | Hugging Face (mismo autor) |

Los tres tokenizadores se entrenaron sobre el mismo corpus de 223,8M de caracteres para una comparativa controlada; la diferencia principal es la estrategia de pre-tokenización (script-aware frente a GPT-2 frente a SentencePiece). No se dispone de datos comparativos frente a tokenizadores de terceros en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas de razonamiento, código o matemáticas por sí mismo.
- El corpus es de propósito general; el texto jurídico representa solo el 3,5% de los caracteres, por lo que la cobertura de terminología legal puede ser limitada pese al nombre NyayaLM.
- El nepalí romanizado incluye un subconjunto sintético (menos del 10% del romanizado) sin revisión, lo que puede introducir artefactos en la tokenización de esa variante.
- La fertilidad en nepalí romanizado (1,607) es notablemente peor que en nepalí (1,335) e inglés (1,328), lo que implica secuencias más largas para ese tipo de texto.
- No se redistribuye el texto del corpus por variaciones en las licencias de las fuentes; solo se incluye el manifiesto resumen.
- La longitud de contexto no está definida en el tokenizador y dependerá del modelo que lo utilice.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de las fuentes del corpus si reproduce el entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Tokenizador comparativo SentencePiece-BPE: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador comparativo Byte-Level BPE GPT-2: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Ficheros de configuración y resultados en el repositorio: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
