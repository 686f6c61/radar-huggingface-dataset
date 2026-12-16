# chhatramani/nyayalm-sentencepiece-bpe-64k-v5

## Resumen

NyayaLM SentencePiece-BPE 64K v5 es un tokenizador de 64.000 tokens desarrollado por Chhatramani Yadav, entrenado con SentencePiece-BPE sobre un corpus trilingüe de nepalí en devanagari, inglés y nepalí romanizado. Forma parte de una serie de tres tokenizadores (junto a dos variantes basadas en Byte-Level BPE con pre-tokenización distinta) entrenados sobre el mismo corpus para permitir una comparación controlada entre estrategias de tokenización.

El problema que resuelve es la fragmentación excesiva de texto nepalí y nepalí romanizado en tokenizadores genéricos orientados a inglés, lo que infla el número de tokens por palabra y degrada la eficiencia y el rendimiento de modelos entrenados sobre esos datos. Con una fertilidad de 1,267 tokens por palabra en nepalí y 1,532 en nepalí romanizado, el tokenizador busca reducir la longitud efectiva de las secuencias en un dominio jurídico y multilingüe.

Es relevante porque los tokenizadores específicos de idioma de bajos recursos son una pieza crítica, y a menudo descuidada, en el entrenamiento de LLM para lenguas como el nepalí; además, el repositorio publica métricas intrínsecas y manifiestos de corpus verificables con SHA-256, lo que facilita la reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador SentencePiece-BPE |
| Parametros totales | No aplica (no es un modelo neuronal; vocabulario de 64.000 tokens) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (es un tokenizador, no define ventana de contexto) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (devanagari), inglés, nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de tokenizador de SentencePiece cargables con `transformers` (`AutoTokenizer`) |

Datos adicionales del tokenizador:

| Item | Valor |
|---|---|
| Vocabulario total | 64.000 (63.983 aprendidos + 17 especiales + 0 reservados) |
| Familia | sentencepiece-bpe |
| Pre-tokenización | `{}` (sin pre-tokenización adicional) |
| Normalización | Identidad (corpus normalizado offline con NFKC; ZWJ/ZWNJ preservados) |
| EOS / PAD / BOS | `<|im_end|>` (63985) / `<|endoftext|>` (63983) / `<|endoftext|>` (63983) |
| Corpus de entrenamiento | 61,9 M de caracteres (31,4 M nepalí, 21,5 M inglés, 9,0 M nepalí romanizado), 141.178 líneas |
| SHA-256 de líneas del corpus | `11e2e4e7e9199654e434c56b0483f9d427c40703687bbe2c44d7f3ecde91e11f` |
| Tiempo de entrenamiento (CPU) | 0,2 min |

## Arquitectura y entrenamiento

El tokenizador emplea SentencePiece-BPE, un algoritmo de BPE entrenado con SentencePiece sobre texto sin pre-tokenización explícita (`{}`), con normalización identidad aplicada en línea y NFKC aplicado offline al corpus. Se preservan ZWJ y ZWNJ, lo que es relevante para la escritura devanagari. El vocabulario final es de 64.000 tokens, con 17 tokens especiales y sin tokens reservados.

El corpus de entrenamiento comprende 61,9 millones de caracteres repartidos en nepalí en devanagari (31,4 M), inglés (21,5 M) y nepalí romanizado (9,0 M), con 141.178 líneas. El entrenamiento se realizó en CPU en aproximadamente 0,2 minutos. El autor advierte que parte de la porción de nepalí romanizado es sintética o generada mediante plantillas y no ha sido revisada; el manifiesto del corpus incluye notas por fuente. El texto del corpus no se redistribuye por variar las licencias de origen.

## Capacidades

- Tokenización de texto en nepalí (devanagari), inglés y nepalí romanizado, además de mezclas de los tres.
- Segmentación con fertilidad baja: 1,267 tokens/palabra en nepalí, 1,326 en inglés, 1,532 en nepalí romanizado y 1,370 en texto mixto.
- Alta tasa de palabras en un solo token (STRR): 0,816 en nepalí, 0,823 en inglés, 0,663 en nepalí romanizado y 0,790 en texto mixto.
- Preservación de ZWJ y ZWNJ, necesaria para la correcta manipulación de texto devanagari.
- Compatibilidad con la librería `transformers` mediante `AutoTokenizer`, con `endpoints_compatible` según las etiquetas del repositorio.
- No dispone de capacidades de generación, razonamiento, visión, tool calling ni agentes, al no ser un modelo de lenguaje.

## Casos de uso

- Preprocesado de corpus jurídicos nepalíes: el tokenizador está orientado al dominio de NyayaLM (texto legal en nepalí) y reduce la longitud de secuencia de documentos legales en devanagari, lo que abarata el entrenamiento y la inferencia de modelos posteriores sobre esos datos.
- Entrenamiento de LLM desde cero para nepalí: sirve como capa de tokenización base para modelos que necesiten cubrir nepalí, inglés y nepalí romanizado con un único vocabulario de 64.000 tokens, evitando el uso de tokenizadores multilingües genéricos con peor fertilidad.
- Normalización y análisis de texto romanizado: con 1,532 tokens por palabra y un STRR de 0,663, es adecuado para procesar transcripciones y publicaciones en nepalí romanizado, un registro habitual en redes sociales y foros.
- Comparación experimental de estrategias de tokenización: al compartir corpus y tamaño de vocabulario con las variantes Byte-Level BPE del mismo autor, permite medir el efecto de la pre-tokenización en métricas intrínsecas (fertilidad, STRR, BPT) de forma controlada.
- Sistemas de búsqueda y recuperación sobre documentos bilingües nepalí-inglés: la tokenización consistente de ambos idiomas facilita la construcción de índices y el cálculo de longitudes de documento en tokens.
- Investigación en lenguas de bajos recursos: el repositorio incluye `tokenizer_card.json`, `results_summary.json` y `corpus_manifest_summary.json` con hashes verificables, lo que lo hace útil como referencia reproducible en estudios de tokenización para nepalí.

## Benchmarks y rendimiento

Resultados intrínsecos sobre 3.000 frases por categoría en held-out (contexto interno; fertilidad = tokens/palabra, STRR = tasa de palabras en un solo token, BPT = bytes/token):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| nepalí | 1,267 | 0,816 | 13,41 |
| nepalí romanizado | 1,532 | 0,663 | 4,30 |
| inglés | 1,326 | 0,823 | 4,38 |
| mixto | 1,370 | 0,790 | 8,71 |

No se han publicado resultados de benchmarks extrínsecos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el artefacto es un tokenizador y no un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el tokenizador es un componente de software sin pesos neuronales y se ejecuta en CPU.
- GPU recomendadas: no aplica; el entrenamiento documentado se realizó en CPU en 0,2 minutos.
- Cabe en cualquier equipo, incluidos portátiles sin GPU.
- Opciones de despliegue: carga directa con `transformers` (`AutoTokenizer.from_pretrained`); el uso en servidores de inferencia (vLLM, TGI, llama.cpp, Ollama) depende del modelo de lenguaje al que se asocie el tokenizador, no del tokenizador en sí.
- Latencia y throughput: no disponibles de forma explícita; el coste es el de una tokenización BPE estándar en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Idiomas | Estrategia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NyayaLM SentencePiece-BPE 64K v5 | 64.000 | nepalí, inglés, nepalí romanizado | SentencePiece-BPE, sin pre-tokenización | Apache 2.0 | Hugging Face (`chhatramani`) |
| NyayaLM Byte-BPE GPT-2 64K v5 | 64.000 | nepalí, inglés, nepalí romanizado | Byte-Level BPE con pre-tokenización GPT-2 | No disponible en la información | Hugging Face (`chhatramani`) |
| NyayaLM Byte-BPE Script-Aware 64K v5 | 64.000 | nepalí, inglés, nepalí romanizado | Byte-Level BPE con pre-tokenización consciente de escritura | No disponible en la información | Hugging Face (`chhatramani`) |

Las tres variantes comparten corpus, tamaño de vocabulario y número de tokens especiales, por lo que la comparación entre ellas es directamente controlada. No se dispone de datos de otros tokenizadores nepalíes en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no tiene capacidades de tool calling ni de agentes.
- Parte del corpus de nepalí romanizado es sintético o generado por plantillas y no ha sido revisado, lo que puede sesgar la cobertura de ese registro.
- El texto del corpus no se redistribuye por variar las licencias de origen; solo se publican manifiestos y resúmenes.
- La normalización identidad en línea implica que el texto de entrada no se normaliza automáticamente; si el usuario no aplica NFKC, pueden aparecer variantes de caracteres no cubiertas de forma óptima.
- La fertilidad en nepalí romanizado (1,532) y el STRR (0,663) son peores que en nepalí e inglés, lo que indica menor eficiencia en ese registro.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni de validación externa.
- La licencia Apache 2.0 permite uso comercial, pero las licencias de las fuentes del corpus deben verificarse por separado si se reutiliza el texto original.
- El campo de pre-tokenización aparece como `{}` en la model card; conviene confirmar en `tokenizer_card.json` la configuración exacta antes de reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-sentencepiece-bpe-64k-v5
- Repositorio companion (Byte-BPE GPT-2): `chhatramani/nyayalm-byte-bpe-gpt2-64k-v5`
- Repositorio companion (Byte-BPE script-aware): `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v5`
- Ficheros de configuración y resultados en el propio repositorio: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
