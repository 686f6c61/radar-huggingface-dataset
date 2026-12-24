# chhatramani/nyayalm-byte-bpe-gpt2-64k-v6

## Resumen

NyayaLM Byte-Level BPE (GPT-2 regex) 64K v6 es un tokenizador BPE a nivel de byte con vocabulario de 64.000 tokens, desarrollado por Chhatramani Yadav para el proyecto NyayaLM. Forma parte de una comparativa controlada de tres tokenizadores de 64.000 tokens entrenados sobre el mismo corpus de nepalí (devanagari), inglés y nepalí romanizado, pensada para medir el efecto de la pre-tokenización (SentencePiece-BPE frente a Byte-Level BPE).

No es un modelo generativo: el repositorio contiene únicamente el tokenizador (librería `transformers`, familia `byte-level-bpe`, `ByteLevel(use_regex=True)`), con nueve tokens especiales y sin normalización interna (el corpus se normalizó a NFKC fuera de línea). Es relevante para quien construya modelos de lenguaje o pipelines de NLP para nepalí y nepalí romanizado, porque publica métricas intrínsecas reproducibles (fertilidad, STRR, BPT y BPB de un LM de control de 37,85M de parámetros) sobre un corpus de 223,8M de caracteres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenización `ByteLevel(use_regex=True)` (patrón GPT-2) |
| Parametros totales | No aplica (tokenizador); LM de control asociado de 37,85M de parámetros |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | nepalí (devanagari), inglés y nepalí romanizado |
| Licencia | apache-2.0 |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y merges), no safetensors ni GGUF |

Datos adicionales del tokenizador:

| Parametro | Valor |
|---|---|
| Vocabulario total | 64.000 (63.991 aprendidos + 9 especiales + 0 reservados) |
| Normalizacion | Ninguna (corpus normalizado a NFKC fuera de línea) |
| EOS | `<|im_end|>` (id 63993) |
| PAD / BOS | `<|endoftext|>` (id 63991) |
| Corpus de entrenamiento | 223,8M de caracteres (113,4M nepalí, 76,4M inglés, 33,9M nepalí romanizado), 327.587 líneas |
| SHA-256 de líneas del corpus | `d6d9bb1f38c23a7d8f330d384a2f36231763d00b62fdb593759d2b1d9dfac984` |
| Tiempo de entrenamiento (CPU) | 1,8 minutos |
| Repositorios hermanos | `chhatramani/nyayalm-sentencepiece-bpe-64k-v6`, `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6` |

## Arquitectura y entrenamiento

El tokenizador emplea BPE a nivel de byte con la expresión regular de pre-tokenización de GPT-2 (`ByteLevel(use_regex=True)`), sin normalizador integrado. El vocabulario final combina 63.991 tokens aprendidos con 9 tokens especiales; los identificadores de EOS, PAD y BOS son `<|im_end|>` (63993) y `<|endoftext|>` (63991) para PAD y BOS. El entrenamiento se realizó sobre un corpus de 223,8M de caracteres y 327.587 líneas, con predominio de nepalí en devanagari (113,4M), seguido de inglés (76,4M) y nepalí romanizado (33,9M).

El corpus es de propósito general: noticias de Nepal, Wikipedia y texto factual, libros de texto y material educativo, además de texto general. El texto legal supone solo el 3,5% de los caracteres de entrenamiento, pese al nombre del proyecto. La parte romanizada combina transliteración formal, comentarios y chat naturales, y un subconjunto sintético limitado a menos del 10% del total romanizado y sin revisión. La versión v6 entrena sobre 3,6 veces más caracteres que v5. El texto del corpus no se redistribuye por variar las licencias de origen; los detalles están en `corpus_manifest_summary.json`.

## Capacidades

- Segmentación de texto nepalí (devanagari), inglés y nepalí romanizado en tokens subpalabra.
- Codificación y decodificación sin pérdida a nivel de byte (cobertura de cualquier cadena UTF-8).
- Manejo de texto mixto nepalí-inglés en la misma secuencia, con métricas publicadas para la categoría `mixed`.
- Tokens especiales definidos para EOS, PAD y BOS, compatibles con pipelines de `transformers`.
- Integración directa con `AutoTokenizer` y con el ecosistema de entrenamiento de modelos de lenguaje.
- No dispone de capacidades de generación, razonamiento, código, visión, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos de lenguaje para nepalí: el tokenizador sirve como componente de tokenización en la construcción de un LM desde cero, con un vocabulario de 64.000 tokens que reduce la fertilidad frente a tokenizadores multilingües genéricos (4,452 tokens por palabra en nepalí).
- Procesamiento de texto legal nepalí: aunque el texto legal es solo el 3,5% del corpus, el tokenizador cubre devanagari con BPE a nivel de byte y puede usarse en pipelines de análisis de documentos jurídicos en nepalí.
- Normalización y análisis de nepalí romanizado: con una fertilidad de 1,443 y una tasa de palabras de un solo token del 69,2%, es adecuado para clasificación, etiquetado y búsqueda sobre texto romanizado informal (comentarios, chat).
- Sistemas de búsqueda y recuperación de información multilingüe nepalí-inglés: la cobertura de la categoría `mixed` (fertilidad 3,116) permite indexar documentos que mezclan ambos idiomas en un único espacio de tokens.
- Evaluación comparativa de tokenizadores: al compartir corpus con los repositorios hermanos (SentencePiece-BPE y Byte-Level BPE script-aware), permite reproducir experimentos controlados de pre-tokenización con las métricas publicadas.
- Preprocesamiento en pipelines de NLP educativos: el tokenizador funciona con `AutoTokenizer` y no requiere dependencias pesadas, lo que facilita su uso en entornos de CPU para tokenizar libros de texto y material educativo en nepalí.

## Benchmarks y rendimiento

Resultados intrínsecos sobre conjunto reservado (5.000 frases por categoría, en contexto; fertilidad = tokens por palabra, STRR = tasa de palabras de un solo token, BPT = bytes por token):

| Categoria | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| nepalí | 4,452 | 0,127 | 3,91 |
| nepalí romanizado | 1,443 | 0,692 | 4,92 |
| inglés | 1,237 | 0,841 | 4,77 |
| mixto | 3,116 | 0,429 | 3,99 |

Evaluación extrínseca con un LM idéntico de 37,85M de parámetros entrenado con 3,15M de tokens: BPB medio en conjunto reservado de 1,787 (nepalí 0,958, romanizado 2,286, inglés 2,116).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador se ejecuta en CPU y ocupa unos pocos megabytes en memoria.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: el entrenamiento del tokenizador se completó en 1,8 minutos en CPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), con compatibilidad declarada con endpoints (`endpoints_compatible`) en el Hub.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un tokenizador BPE en CPU, la latencia es del orden de microsegundos por frase en hardware convencional, aunque no se publican medidas.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Familia | Pre-tokenización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLM Byte-Level BPE GPT-2 64K v6 | 64.000 | byte-level-bpe | `ByteLevel(use_regex=True)` | apache-2.0 | Hugging Face (`chhatramani/nyayalm-byte-bpe-gpt2-64k-v6`) |
| NyayaLM SentencePiece-BPE 64K v6 | 64.000 | sentencepiece-bpe | SentencePiece | no disponible | Hugging Face (`chhatramani/nyayalm-sentencepiece-bpe-64k-v6`) |
| NyayaLM Byte-Level BPE script-aware 64K v6 | 64.000 | byte-level-bpe | script-aware | no disponible | Hugging Face (`chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6`) |

Los tres tokenizadores se entrenaron sobre el mismo corpus y con el mismo tamaño de vocabulario, por lo que la comparación entre ellos es directa en términos de fertilidad, STRR, BPT y BPB. No se dispone de datos de benchmarks de los repositorios hermanos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes; solo tokeniza y detokeniza.
- El texto legal representa solo el 3,5% de los caracteres de entrenamiento, por lo que el dominio jurídico está poco representado pese al nombre NyayaLM.
- El subconjunto sintético de nepalí romanizado (menos del 10% del total romanizado) no está revisado, lo que puede introducir artefactos en la tokenización de ese registro.
- La fertilidad en nepalí (4,452 tokens por palabra) es notablemente alta en comparación con inglés (1,237), lo que implica secuencias más largas y mayor coste computacional al procesar devanagari.
- El corpus no se redistribuye por variar las licencias de origen; la reproducibilidad exacta del entrenamiento depende de los manifiestos publicados, no del texto original.
- La licencia apache-2.0 permite uso comercial del tokenizador, pero no cubre las licencias de los datos de origen del corpus.
- No hay normalización integrada en el tokenizador: el texto de entrada debe normalizarse a NFKC por separado si se quiere replicar el preprocesamiento del entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Repositorio hermano (SentencePiece-BPE): https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Repositorio hermano (Byte-Level BPE script-aware): https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Ficheros de configuración y resultados citados en el repositorio: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
