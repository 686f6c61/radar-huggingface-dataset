# chhatramani/nyayalm-sentencepiece-bpe-64k-v6

## Resumen

NyayaLM SentencePiece-BPE 64K v6 es un tokenizador BPE de 64.000 entradas entrenado sobre un corpus trilíngüe de nepalí en escritura devanagari, inglés y nepalí romanizado, con especial atención a la escritura romanizada y a la preservación de ZWJ y ZWNJ. Lo publica Chhatramani Yadav como parte de un experimento controlado con otros dos tokenizadores de vocabulario idéntico (Byte-Level BPE estilo GPT-2 y Byte-Level BPE script-aware), de modo que las tres variantes se entrenan sobre el mismo corpus de 223,8 millones de caracteres y 327.587 líneas.

El problema que resuelve es la segmentación eficiente de texto nepalí en sus tres formas habituales de escritura, manteniendo una tasa de fertibilidad baja (entre 1,304 y 1,613 tokens por palabra según la categoría) y una tasa de palabras en un solo token del 63,4% al 81,1%. Se distingue de tokenizadores multilingües genéricos en que no aplica normalización destructiva (identidad, con NFKC hecho offline) y conserva los caracteres de control de unión de Devanagari.

Es relevante ahora porque permite comparar de forma aislada el efecto de la pre-tokenización BPE frente a la BPE a nivel de byte, y porque el propio autor reporta métricas intrínsecas de perplejidad en bits por byte sobre un LM pequeño idéntico (37,85 M de parámetros, 3,15 M de tokens), lo que facilita reproducir la evaluación antes de fijar el tokenizador de un modelo nepalí en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (es un tokenizador, no un modelo de lenguaje; familia sentencepiece-bpe) |
| Parametros totales | no disponible (vocabulario de 64.000 entradas: 63.991 aprendidas + 9 especiales + 0 reservadas) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el tokenizador no tiene ventana propia) |
| Tipos de cuantizacion | no aplica (artefacto de tokenización) |
| Idiomas soportados | ne (nepalí, devanagari), en (inglés), ne romanizado (romanized-nepali) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (repositorio de tokenizador compatible con la librería transformers; el tamaño del repo figura como 0.0 GB) |

## Arquitectura y entrenamiento

El tokenizador emplea BPE sobre SentencePiece con pre-tokenización vacía (`{}`) y normalización de identidad: la normalización NFKC se aplicó offline al corpus, de forma que el tokenizador preserva ZWJ y ZWNJ, relevantes en la escritura devanagari. Los tokens especiales son `<|im_end|>` como EOS (id 63993) y `<|endoftext|>` como PAD y BOS (id 63991). El entrenamiento se realizó en CPU y duró 0,5 minutos.

El corpus de entrenamiento suma 223,8 millones de caracteres (113,4 M de nepalí en devanagari, 76,4 M de inglés y 33,9 M de nepalí romanizado) distribuidos en 327.587 líneas, con huella SHA-256 de líneas `d6d9bb1f38c23a7d8f330d384a2f36231763d00b62fdb593759d2b1d9dfac984`. El texto del corpus no se redistribuye por variar las licencias de origen; el autor indica que predominan noticias de Nepal, Wikipedia y contenido factual, libros de texto y texto general, y que el texto legal solo representa el 3,5% de los caracteres de entrenamiento. La porción romanizada combina texto transliterado formal, comentarios y chat natural, más un subconjunto sintético limitado a menos del 10% del romanizado y sin revisar. La v6 se entrena sobre 3,6 veces más caracteres que la v5.

## Capacidades

- Segmentación BPE con vocabulario de 64.000 entradas para nepalí en devanagari, inglés y nepalí romanizado.
- Normalización de identidad con preservación explícita de ZWJ y ZWNJ, adecuada para escritura devanagari con controles de unión.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer.from_pretrained`.
- Integración con `endpoints_compatible` según los metadatos del repositorio.
- Tokens especiales definidos para EOS (`<|im_end|>`), PAD y BOS (`<|endoftext|>`).
- Diseñado para comparativas controladas de pre-tokenización: mismo corpus, mismo tamaño de vocabulario y misma evaluación que `chhatramani/nyayalm-byte-bpe-gpt2-64k-v6` y `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6`.
- No realiza generación de texto, razonamiento, código, matemáticas, visión, tool calling ni función de agente: es exclusivamente un tokenizador.

## Casos de uso

- Preprocesado de modelos de lenguaje nepalíes: fijar este tokenizador como pieza previa al entrenamiento de un LM en devanagari, inglés y romanizado, con un vocabulario de 64.000 entradas que cubre las tres variantes sin fragmentar en exceso.
- Comparativa de metodologías de tokenización antes de escalar un proyecto: entrenar el mismo LM de 37,85 M de parámetros con los tres tokenizadores propuestos y comparar BPB en validación, aprovechando que el autor ya publica las métricas base.
- Tokenización de texto mixto devanagari/inglés en corpus de noticias nepalíes: la fertibilidad de 1,412 en la categoría mixta y una tasa de palabras en un solo token del 76,7% reducen la longitud de secuencia respecto a tokenizadores multilingües generalistas.
- Anonimización y análisis de chat/comentarios romanizados: la preservación de ZWJ/ZWNJ y la normalización de identidad evitan pérdidas de información en texto informal y transliterado.
- Construcción de pipelines de evaluación intrínseca: reproducir los resultados en held-out de 5.000 frases por categoría (nepalí, romanizado, inglés, mixto) con fertibilidad, STRR y BPT como métricas de referencia.
- Indexación y búsqueda sobre corpus jurídicos y educativos nepalíes: aunque el texto legal es solo el 3,5% del corpus, el vocabulario de 64.000 entradas mantiene fragmentación moderada en ese dominio según las métricas por categoría.
- Investigación en tokenización de lenguas de baja disponibilidad: usar el tokenizador como baseline reproducible con licencia Apache 2.0 y artefactos de configuración publicados (`tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`).

## Benchmarks y rendimiento

Resultados intrínsecos en held-out (5.000 frases por categoría, en contexto; fertibilidad = tokens/palabra, STRR = tasa de palabras en un solo token, BPT = bytes/token):

| Categoria | Fertility | STRR | BPT |
|---|---:|---:|---:|
| nepalí (devanagari) | 1,304 | 0,790 | 13,34 |
| romanized nepali | 1,613 | 0,634 | 4,40 |
| inglés | 1,336 | 0,811 | 4,42 |
| mixto | 1,412 | 0,767 | 8,80 |

Resultado extrínseco con un LM idéntico de 37,85 M de parámetros y 3,15 M de tokens: BPB medio en held-out de 1,706 (nepalí 0,840, romanizado 2,201, inglés 2,078).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible: no aplican a un tokenizador.

## Requisitos de hardware

- Memoria en inferencia: no requiere aceleración; el artefacto de tokenización es de tamaño mínimo y el repositorio figura en 0.0 GB, con pesos cargados en RAM en cuestión de megabytes.
- GPU recomendadas: ninguna; el entrenamiento del tokenizador se completó en CPU en 0,5 minutos.
- Ejecución en GPU de consumo: innecesaria; el tokenizador es CPU-bound y no aporta ventaja en GPU.
- Opciones de despliegue: `transformers` (`AutoTokenizer`), servidores compatibles con la API de `endpoints_compatible`, y exportación a formatos propios de otros motores de inferencia (llama.cpp, vLLM), siempre que soporten el vocabulario SentencePiece generado.
- Latencia y throughput: no se han publicado medidas de latencia ni de throughput; las métricas equivalentes disponibles son fertibilidad, STRR y BPT.
- Nota: no hay requisitos de VRAM calculables porque el modelo no tiene parámetros de red neuronal.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Pre-tokenización | Licencia | Estado en el repositorio |
|---|---|---|---|---|---|
| NyayaLM SentencePiece-BPE 64K v6 | 64.000 | ne, en, ne romanizado | `{}` (vacía) | Apache 2.0 | publicado por el mismo autor |
| NyayaLM Byte-BPE (GPT-2) 64K v6 | 64.000 | ne, en, ne romanizado | byte-level estilo GPT-2 | Apache 2.0 | publicado por el mismo autor, mismo corpus y mismo tamaño de vocabulario |
| NyayaLM Byte-BPE script-aware 64K v6 | 64.000 | ne, en, ne romanizado | byte-level con conciencia de escritura | Apache 2.0 | publicado por el mismo autor, mismo corpus y mismo tamaño de vocabulario |

Los tres comparten corpus (223,8 M de caracteres, 327.587 líneas), vocabulario de 64.000 entradas y protocolo de evaluación, por lo que la comparación aísla el efecto de la pre-tokenización. No se dispone de los valores numéricos de los dos tokenizadores alternativos en la información proporcionada.

## Limitaciones y advertencias

- El corpus no cubre dominios de forma equilibrada: el texto legal es solo el 3,5% de los caracteres de entrenamiento, de modo que la tokenización de terminología jurídica específica puede ser menos eficiente de lo que sugieren las medias por categoría.
- Parte del texto romanizado (menos del 10%) procede de un subconjunto sintético no revisado, lo que puede introducir sesgos en la tokenización de esa variante.
- El texto del corpus no se redistribuye por variar las licencias de origen; no es posible auditar el corpus completo a partir del repositorio.
- La fertibilidad más alta se da en romanized nepali (1,613 tokens/palabra), con la STRR más baja (0,634): las secuencias romanizadas son más largas en tokens que las nepalíes y las inglesas.
- Los metadatos registran 0 descargas y 0 likes, y la fecha de creación es reciente; el ecosistema de usuarios y el soporte a largo plazo son desconocidos.
- No se han publicado resultados de benchmarks estándar ni métricas de latencia.
- El término "sudan" del nombre (nyayalm) alude a un proyecto de LM jurídico, pero el tokenizador se entrenó sobre un corpus predominantemente general, no sobre un dominio legal.
- Al ser un tokenizador no produce texto ni respuestas; cualquier expectativa de generación debe dirigirse a un modelo de lenguaje, no a este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v6
- Tokenizador compañero Byte-BPE GPT-2 64K v6: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v6
- Tokenizador compañero Byte-BPE script-aware 64K v6: https://huggingface.co/chhatramani/nyayalm-byte-bpe-scriptaware-64k-v6
- Artefactos de configuración y resultados citados en el repositorio: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
