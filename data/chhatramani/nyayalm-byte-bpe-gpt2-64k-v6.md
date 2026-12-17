# chhatramani/nyayalm-byte-bpe-gpt2-64k-v6

## Resumen

NyayaLM Byte-Level BPE (GPT-2 regex) 64K v6 es un tokenizador BPE a nivel de byte con pre-tokenización GPT-2 (ByteLevel con regex) y un vocabulario de 64.000 tokens, desarrollado por Chhatramani Yadav. Forma parte de una familia de tres tokenizadores de 64.000 tokens entrenados sobre el mismo corpus (nepalí en devanagari, inglés y nepalí romanizado) para comparar de forma controlada SentencePiece-BPE frente a Byte-Level BPE.

No es un modelo generativo, sino un componente de tokenización: no tiene parámetros de red ni capacidades de razonamiento, generación o tool calling. Su relevancia radica en que sirve como pieza base para entrenar o adaptar modelos de lenguaje orientados al nepalí y al nepalí romanizado, un dominio con escasa cobertura en los tokenizadores multilingües habituales, y permite medir el impacto de la estrategia de pre-tokenización con métricas intrínsecas reproducibles (fertilidad, STRR, BPT).

El repositorio se publica bajo licencia Apache 2.0, con el corpus de entrenamiento no redistribuido (solo manifiestos y resúmenes de resultados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level BPE con pre-tokenización ByteLevel(use_regex=True) (patrón GPT-2); no es un modelo neuronal |
| Parametros totales | No aplica (tokenizador sin pesos de red) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (no aplica a un tokenizador) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | ne (nepalí en devanagari), en (inglés), nepalí romanizado |
| Licencia | apache-2.0 |
| Formato de pesos | Ficheros de tokenizador de `transformers` (vocabulario y merges BPE); no hay safetensors ni GGUF |
| Vocabulario total | 64.000 (63.983 aprendidos + 17 especiales + 0 reservados) |
| Familia | byte-level-bpe |
| Normalizacion | Ninguna (el corpus se normalizó NFKC fuera de línea) |
| Tokens especiales | EOS `<|im_end|>` (63985); PAD y BOS `<|endoftext|>` (63983) |
| Corpus de entrenamiento | 223,8 M de caracteres (113,4 M nepalí, 76,4 M inglés, 33,9 M nepalí romanizado), 327.587 líneas |
| Tiempo de entrenamiento | 1,8 min en CPU |
| SHA-256 de líneas del corpus | `d6d9bb1f38c23a7d8f330d384a2f36231763d00b62fdb593759d2b1d9dfac984` |

## Arquitectura y entrenamiento

El tokenizador aplica BPE a nivel de byte con pre-tokenización mediante el regex de GPT-2 (`ByteLevel(use_regex=True)`), sin normalización adicional en tiempo de tokenización. Se entrenó sobre 223,8 millones de caracteres (327.587 líneas) repartidos entre nepalí en devanagari (113,4 M), inglés (76,4 M) y nepalí romanizado (33,9 M). El corpus es de propósito general: predominan noticias de Nepal, Wikipedia y textos factuales, libros de texto y educación, y texto general; el texto legal representa solo el 3,5 % de los caracteres de entrenamiento. La porción romanizada combina texto transliterado formal, comentarios y chat naturales, y un subconjunto sintético limitado (menos del 10 % de lo romanizado, sin revisión).

La versión v6 se entrenó con 3,6 veces más caracteres que v5. El entrenamiento completo tardó 1,8 minutos en CPU. El corpus original no se redistribuye por variar las licencias de las fuentes; el repositorio incluye `tokenizer_card.json`, `results_summary.json` y `corpus_manifest_summary.json` con la configuración completa, las fuentes y los resultados.

Resultados intrínsecos en held-out (5.000 frases por categoría, en contexto; fertilidad = tokens/palabra, STRR = tasa de palabras de un solo token, BPT = bytes/token):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| nepali | 4,452 | 0,127 | 3,91 |
| roman_nepali | 1,443 | 0,692 | 4,92 |
| english | 1,237 | 0,841 | 4,77 |
| mixed | 3,116 | 0,429 | 3,99 |

## Capacidades

- Tokenización y detokenización de texto en nepalí (devanagari), inglés y nepalí romanizado.
- Segmentación byte-level, lo que evita tokens fuera de vocabulario para cualquier cadena UTF-8.
- Manejo de texto mixto (código-switching nepalí/inglés/romanizado) con una fertilidad medida de 3,116 en la categoría mixta.
- Definición de tokens especiales para control de secuencia (EOS, PAD, BOS).
- Integración directa con `transformers` mediante `AutoTokenizer`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de pensamiento: es exclusivamente un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje para nepalí: el tokenizador sirve como capa de entrada de un LLM entrenado desde cero o adaptado, con un vocabulario de 64.000 tokens que reduce la fertilidad en devanagari frente a tokenizadores multilingües genéricos (4,452 tokens/palabra medidos en held-out).
- Normalización de pipelines de PLN nepalí: tokenizar corpus de noticias, Wikipedia o textos educativos para tareas de clasificación, NER o análisis de sentimiento, aprovechando la pre-tokenización GPT-2 que separa puntuación y espacios de forma consistente.
- Procesamiento de nepalí romanizado: chats, comentarios y transliteraciones se tokenizan con fertilidad 1,443 y STRR 0,692, lo que resulta adecuado para modelos de moderación o análisis de redes sociales en registro informal.
- Investigación comparativa de tokenizadores: al compartir corpus y tamaño de vocabulario con `nyayalm-sentencepiece-bpe-64k-v6` y `nyayalm-byte-bpe-scriptaware-64k-v6`, permite aislar el efecto de la pre-tokenización en experimentos controlados.
- Evaluación de coste de contexto: las métricas BPT (3,91 en nepalí, 4,77 en inglés) permiten estimar el número de tokens por documento antes de fijar presupuestos de ventana en modelos downstream.
- Integración en servicios de inferencia: al ser compatible con `transformers` y con el ecosistema de tokenizadores, puede cargarse en servidores de modelos (por ejemplo, TGI o vLLM) como componente de preprocesado sin dependencias pesadas.
- Construcción de datasets tokenizados: preprocesado masivo de corpus nepalíes para entrenamiento, con un coste de entrenamiento del tokenizador de 1,8 minutos en CPU que facilita reentrenamientos sobre dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto es un tokenizador y no un modelo de lenguaje. Los únicos resultados publicados son métricas intrínsecas de tokenización en held-out (5.000 frases por categoría):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| nepali | 4,452 | 0,127 | 3,91 |
| roman_nepali | 1,443 | 0,692 | 4,92 |
| english | 1,237 | 0,841 | 4,77 |
| mixed | 3,116 | 0,429 | 3,99 |

No se proporcionan resultados comparativos frente a los otros dos tokenizadores de la familia ni frente a tokenizadores de referencia.

## Requisitos de hardware

- VRAM para inferencia: prácticamente nula; el tokenizador es un conjunto de tablas de vocabulario y merges de 64.000 entradas, del orden de unos pocos megabytes en memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU.
- Cabe en cualquier equipo, incluidos portátiles y entornos sin acelerador.
- Despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained("chhatramani/nyayalm-byte-bpe-gpt2-64k-v6")`); puede usarse como componente de preprocesado en servidores de inferencia como TGI o vLLM, aunque no se documenta una integración específica.
- Latencia y throughput: no disponibles de forma explícita; el único dato de rendimiento publicado es el tiempo de entrenamiento (1,8 minutos en CPU).

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Estrategia | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| nyayalm-byte-bpe-gpt2-64k-v6 | 64.000 | Byte-level BPE, regex GPT-2 | ne, en, romanizado | apache-2.0 | Hugging Face |
| nyayalm-sentencepiece-bpe-64k-v6 | 64.000 | SentencePiece BPE | ne, en, romanizado | no disponible | Hugging Face (repo citado en la model card) |
| nyayalm-byte-bpe-scriptaware-64k-v6 | 64.000 | Byte-level BPE con pre-tokenización consciente de escritura | ne, en, romanizado | no disponible | Hugging Face (repo citado en la model card) |

Los tres comparten corpus de entrenamiento y tamaño de vocabulario, por lo que la comparación se centra en la pre-tokenización. No se dispone de métricas de los otros dos tokenizadores en la información proporcionada, ni de comparación con tokenizadores multilingües de referencia como los de XLM-R o mT5.

## Limitaciones y advertencias

- Es un tokenizador, no un modelo: no genera texto ni resuelve tareas de razonamiento, código o matemáticas.
- La fertilidad en nepalí en devanagari es alta (4,452 tokens/palabra, STRR 0,127), lo que implica secuencias más largas y mayor coste de contexto para textos en esa escritura.
- El corpus es de propósito general y solo un 3,5 % corresponde a texto legal, pese al nombre "NyayaLM"; el rendimiento en dominio jurídico no está validado.
- El subconjunto sintético de nepalí romanizado (menos del 10 % de esa porción) no fue revisado, lo que puede introducir artefactos en la distribución de tokens de ese registro.
- El corpus original no se redistribuye y las licencias de las fuentes varían; la licencia Apache 2.0 del repositorio cubre el artefacto del tokenizador, no el corpus subyacente.
- No se documentan sesgos específicos ni tasas de alucinación, al no tratarse de un modelo generativo.
- El repositorio registra 0 descargas y 0 likes, sin pipeline declarado, por lo que no hay evidencia de uso en producción ni validación externa.
- No hay integración documentada con llama.cpp, Ollama u otros formatos GGUF, al no ser un modelo de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Tokenizador comparativo SentencePiece-BPE: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador comparativo byte-level script-aware: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Ficheros de configuración y resultados en el repo: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
