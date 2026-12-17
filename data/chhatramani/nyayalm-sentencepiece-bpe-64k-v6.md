# chhatramani/nyayalm-sentencepiece-bpe-64k-v6

## Resumen

NyayaLM SentencePiece-BPE 64K v6 es un tokenizador de tipo SentencePiece-BPE con un vocabulario de 64.000 tokens, desarrollado por Chhatramani Yadav como parte de una comparativa controlada de tres tokenizadores de 64K entrenados sobre el mismo corpus de nepalí (devanagari), inglés y nepalí romanizado. No es un modelo de lenguaje completo: es un componente de tokenización destinado a alimentar modelos de la familia NyayaLM orientados a nepalí y contextos jurídicos, aunque el texto legal representa solo el 3,5 % de los caracteres de entrenamiento.

El tokenizador se entrenó sobre 223,8 millones de caracteres (113,4 M de nepalí, 76,4 M de inglés y 33,9 M de nepalí romanizado) distribuidos en 327.587 líneas, con normalización de identidad y preservación de ZWJ/ZWNJ, lo que resulta relevante para la escritura devanagari. Su interés actual radica en que permite comparar de forma aislada el efecto de la pre-tokenización SentencePiece-BPE frente a Byte-Level BPE (variantes GPT-2 y script-aware) sobre métricas intrínsecas como fertility, STRR y bytes por token, con resultados publicados para cuatro categorías de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SentencePiece-BPE (no es un modelo neuronal) |
| Parametros totales | No aplica (tokenizador); vocabulario de 64.000 tokens (63.983 aprendidos + 17 especiales + 0 reservados) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (el tokenizador no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (devanagari), inglés y nepalí romanizado (`ne`, `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador compatibles con `transformers` (`AutoTokenizer`); el repo ocupa 0,0 GB |

Datos adicionales del tokenizador: familia `sentencepiece-bpe`, pre-tokenización `{}`, normalización de identidad (el corpus se normalizó con NFKC fuera de línea; ZWJ/ZWNJ preservados), EOS `<|im_end|>` (id 63985), PAD y BOS `<|endoftext|>` (id 63983). Tiempo de entrenamiento en CPU: 0,5 minutos. SHA-256 de las líneas del corpus: `d6d9bb1f38c23a7d8f330d384a2f36231763d00b62fdb593759d2b1d9dfac984`.

## Arquitectura y entrenamiento

Se trata de un tokenizador SentencePiece con algoritmo BPE y pre-tokenización vacía (`{}`), entrenado con normalización de identidad sobre un corpus ya normalizado con NFKC. El vocabulario final es de 64.000 tokens, de los cuales 63.983 son aprendidos y 17 son tokens especiales. El corpus de entrenamiento comprende 223,8 millones de caracteres y 327.587 líneas, con la siguiente composición: 113,4 M de caracteres en nepalí (devanagari), 76,4 M en inglés y 33,9 M en nepalí romanizado. El texto legal supone únicamente el 3,5 % de los caracteres, pese al nombre NyayaLM; dominan noticias de Nepal, Wikipedia y texto factual, libros de texto y educación, y texto general.

La parte romanizada procede mayoritariamente de texto transliterado formal, comentarios y chat natural, más un subconjunto sintético limitado (menos del 10 % de lo romanizado, sin revisión). La versión v6 se entrenó sobre 3,6 veces más caracteres que la v5. El texto del corpus no se redistribuye por variar las licencias de origen; el repositorio incluye `tokenizer_card.json`, `results_summary.json` y `corpus_manifest_summary.json` con la configuración y las fuentes. No se emplearon técnicas de RLHF ni DPO, al no ser un modelo generativo.

## Capacidades

- Tokenización y detokenización de texto en nepalí (devanagari), inglés y nepalí romanizado.
- Manejo de texto mixto nepalí-inglés dentro de la misma secuencia, con fertility de 1,412 en la categoría `mixed`.
- Preservación de ZWJ y ZWNJ, necesarios para la corrección ortográfica del devanagari.
- Vocabulario de 64.000 tokens con 17 tokens especiales, incluidos `<|im_end|>` como EOS y `<|endoftext|>` como PAD/BOS.
- Integración directa con la librería `transformers` mediante `AutoTokenizer.from_pretrained`.
- Compatibilidad con endpoints (`endpoints_compatible` según los tags del repositorio).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de pensamiento, por ser un tokenizador.

## Casos de uso

- Entrenamiento de modelos de lenguaje en nepalí: el tokenizador sirve como capa de entrada para modelos NyayaLM o propios, con fertility de 1,304 en nepalí y 1,336 en inglés, lo que reduce el número de tokens por palabra frente a tokenizadores multilingües genéricos.
- Procesamiento de texto mixto nepalí-inglés: en documentos administrativos o noticias donde se alternan devanagari e inglés, la fertility de 1,412 en la categoría `mixed` mantiene una segmentación razonable sin cambiar de tokenizador.
- Normalización de nepalí romanizado: chats, comentarios y transliteraciones formales se tokenizan con fertility de 1,613 y STRR de 0,634, adecuado para pipelines de moderación o análisis de redes sociales en nepalí escrito en alfabeto latino.
- Investigación comparativa de tokenizadores: al compartir corpus con las variantes Byte-Level BPE GPT-2 y script-aware, permite aislar el efecto de la pre-tokenización en métricas intrínsecas (fertility, STRR, BPT) con un corpus de SHA-256 verificable.
- Sistemas de búsqueda y recuperación en nepalí: la tasa de palabras de un solo token (STRR de 0,790 en nepalí y 0,811 en inglés) favorece índices invertidos y modelos de embeddings con vocabulario compacto.
- Preprocesado de corpus jurídicos en nepalí: aunque el texto legal es solo el 3,5 % del entrenamiento, el tokenizador cubre devanagari y términos ingleses frecuentes en documentos legales, útil como base para fine-tuning posterior en ese dominio.
- Evaluación de calidad de corpus: las métricas de bytes por token (13,34 en nepalí, 4,40 en romanizado, 4,42 en inglés, 8,80 en mixto) permiten detectar desviaciones de distribución al procesar nuevos conjuntos de datos.

## Benchmarks y rendimiento

Resultados intrínsecos en held-out (5.000 frases por categoría, en contexto; fertility = tokens por palabra, STRR = tasa de palabras de un solo token, BPT = bytes por token):

| Categoría | Fertility | STRR | BPT |
|---|---:|---:|---:|
| nepalí | 1,304 | 0,790 | 13,34 |
| nepalí romanizado | 1,613 | 0,634 | 4,40 |
| inglés | 1,336 | 0,811 | 4,42 |
| mixto | 1,412 | 0,767 | 8,80 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no ser un modelo generativo. Tampoco se proporcionan resultados comparativos frente a las variantes Byte-Level BPE en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el tokenizador es una pieza de software sin pesos neuronales y se ejecuta en CPU.
- GPU recomendadas: no aplica. El entrenamiento del tokenizador se completó en CPU en 0,5 minutos.
- Cabe en cualquier equipo, incluidos portátiles sin GPU y entornos contenedorizados de bajo consumo.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), y cualquier runtime que cargue tokenizadores SentencePiece o compatibles con `tokenizers`; no requiere vLLM, llama.cpp, Ollama ni TGI para su función de tokenización.
- Latencia y throughput: no disponibles de forma explícita; el coste es el propio de un tokenizador BPE de 64K en CPU, con tiempo de entrenamiento de 0,5 minutos como referencia de ligereza.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Pre-tokenización | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| NyayaLM SentencePiece-BPE 64K v6 | 64.000 | ne, en, nepalí romanizado | `{}` (vacía) | Apache 2.0 | Hugging Face (`chhatramani/nyayalm-sentencepiece-bpe-64k-v6`) |
| NyayaLM Byte-BPE GPT-2 64K v6 | 64.000 | ne, en, nepalí romanizado | Byte-Level BPE estilo GPT-2 | No disponible | Hugging Face (`chhatramani/nyayalm-byte-bpe-gpt2-64k-v6`) |
| NyayaLM Byte-BPE script-aware 64K v6 | 64.000 | ne, en, nepalí romanizado | Byte-Level BPE con reglas por escritura | No disponible | Hugging Face (`chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6`) |

Los tres tokenizadores comparten corpus de entrenamiento (223,8 M de caracteres, mismo SHA-256 de líneas) y tamaño de vocabulario, por lo que la comparativa es directamente controlada. No se dispone de métricas de las dos variantes Byte-Level BPE en la información proporcionada, ni de comparación con tokenizadores multilingües de terceros.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde preguntas; solo tokeniza y detokeniza.
- El texto legal representa solo el 3,5 % de los caracteres de entrenamiento, por lo que el rendimiento en jerga jurídica nepalí puede ser inferior al sugerido por el nombre NyayaLM.
- El subconjunto sintético de nepalí romanizado (menos del 10 % de esa categoría) no fue revisado, lo que puede introducir artefactos en la tokenización de texto romanizado.
- La normalización es de identidad: el texto de entrada debe llegar ya normalizado en NFKC si se quiere reproducir el comportamiento del entrenamiento.
- El corpus no se redistribuye por variar las licencias de origen; la reproducibilidad depende de los ficheros de manifiesto incluidos.
- La licencia Apache 2.0 permite uso comercial, pero no cubre los derechos sobre los datos de origen del corpus.
- El repositorio registra 0 descargas y 0 likes y ocupa 0,0 GB, lo que sugiere un proyecto reciente o de bajo uso; no hay validación externa publicada.
- No hay información sobre sesgos, alucinación o comportamiento en dominios distintos de los tres idiomas declarados (`ne`, `en` y nepalí romanizado).

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador comparativo (Byte-BPE GPT-2): https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Tokenizador comparativo (Byte-BPE script-aware): https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Ficheros de configuración y resultados citados en el repo: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
