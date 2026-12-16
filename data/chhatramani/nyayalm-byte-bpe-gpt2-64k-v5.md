# chhatramani/nyayalm-byte-bpe-gpt2-64k-v5

## Resumen

NyayaLM Byte-Level BPE (GPT-2 regex) 64K v5 es un tokenizador de 64.000 tokens desarrollado por Chhatramani Yadav como parte de una comparativa controlada sobre pre-tokenización en modelos NyayaLM orientados a nepalí (devanagari), inglés y nepalí romanizado. No es un modelo de lenguaje completo, sino el componente de tokenización que se usaría como base para entrenar o adaptar modelos posteriores en el dominio jurídico y multilingüe nepalí.

El tokenizador emplea BPE a nivel de byte con pre-tokenización ByteLevel(use_regex=True) al estilo GPT-2, sin normalización adicional (el corpus se normalizó offline con NFKC). Se entrenó sobre un corpus de 61,9 millones de caracteres (31,4M nepalí, 21,5M inglés, 9,0M nepalí romanizado) durante 0,7 minutos en CPU, y forma parte de una familia de tres tokenizadores de 64.000 tokens con idéntico corpus para comparar SentencePiece-BPE frente a variantes de Byte-Level BPE.

Su relevancia radica en que cubre las tres variantes de escritura del nepalí (devanagari, inglés y romanizado) con un vocabulario compartido, lo que facilita entrenar modelos que manejen mezclas de idioma y transliteraciones habituales en contextos legales y administrativos de Nepal. La ficha se centra en sus propiedades como tokenizador, ya que no se distribuyen pesos de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador BPE a nivel de byte (byte-level BPE) con pre-tokenización GPT-2 regex |
| Parametros totales | No aplica (tokenizador; no es un modelo de lenguaje) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Nepalí (devanagari), inglés y nepalí romanizado |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros del tokenizador de `transformers` (vocabulario y merges BPE); no hay pesos de modelo |

Otros datos técnicos del tokenizador:

| Parametro | Valor |
|---|---|
| Vocabulario total | 64.000 (63.983 aprendidos + 17 especiales + 0 reservados) |
| Pre-tokenización | ByteLevel(use_regex=True) |
| Normalización | Ninguna (corpus normalizado offline con NFKC) |
| Tokens especiales | EOS `<\|im_end\|>` (id 63985); PAD y BOS `<\|endoftext\|>` (id 63983) |
| Corpus de entrenamiento | 61,9M caracteres (31,4M nepalí, 21,5M inglés, 9,0M nepalí romanizado), 141.178 líneas |
| SHA-256 de líneas del corpus | `11e2e4e7e9199654e434c56b0483f9d427c40703687bbe2c44d7f3ecde91e11f` |
| Tiempo de entrenamiento | 0,7 minutos en CPU |
| Librería | `transformers` (`AutoTokenizer`) |

## Arquitectura y entrenamiento

El tokenizador es un byte-level BPE con pre-tokenización basada en la expresión regular de GPT-2 (`ByteLevel(use_regex=True)`). Al operar sobre bytes, garantiza cobertura completa de cualquier secuencia UTF-8 sin tokens de fallback desconocidos, lo que resulta útil en un contexto con tres sistemas de escritura (devanagari, latino para inglés y latino para nepalí romanizado). No aplica normalización en tiempo de tokenización porque el corpus se normalizó previamente con NFKC.

El entrenamiento se realizó sobre un corpus de 61,9 millones de caracteres y 141.178 líneas, con una distribución aproximada de 50,7% nepalí en devanagari, 34,7% inglés y 14,5% nepalí romanizado. El autor advierte que parte de la porción de nepalí romanizado es sintética o generada por plantillas y no ha sido revisada; el desglose por fuente está en `corpus_manifest_summary.json`. El texto del corpus no se redistribuye por variaciones en las licencias de origen. La comparativa controlada con los otros dos tokenizadores de 64.000 tokens (SentencePiece-BPE y Byte-Level BPE script-aware) permite aislar el efecto de la pre-tokenización sobre las métricas intrínsecas.

## Capacidades

- Tokenización y detokenización de texto en nepalí (devanagari), inglés y nepalí romanizado con un único vocabulario de 64.000 tokens.
- Cobertura byte-level sin tokens desconocidos para caracteres fuera del corpus.
- Pre-tokenización GPT-2 regex, compatible con pipelines estándar de `transformers`.
- Uso directo mediante `AutoTokenizer.from_pretrained("chhatramani/nyayalm-byte-bpe-gpt2-64k-v5")`.
- Soporte de tokens especiales de chat/control: `<|im_end|>` como EOS y `<|endoftext|>` como PAD/BOS.
- No ofrece generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente por sí mismo: esas capacidades dependerían del modelo que se entrene con este tokenizador.
- No dispone de modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Entrenamiento de modelos NyayaLM en nepalí y multilingüe: usar este tokenizador como base para preentrenar o afinar modelos de lenguaje en el dominio jurídico y administrativo nepalí, aprovechando que cubre devanagari, inglés y romanizado con un único vocabulario.
- Procesamiento de documentos legales mixtos: tokenizar textos que alternan nepalí en devanagari con citas en inglés o transliteraciones en romanizado, frecuentes en contratos, sentencias y formularios, sin fragmentaciones excesivas.
- Sistemas de búsqueda y recuperación (RAG) sobre normativa nepalí: indexar y trocear documentos con un vocabulario que mantiene alta tasa de palabras de un solo token en inglés (0,859 STRR) y romanizado (0,705 STRR), reduciendo el número de fragmentos.
- Análisis de redes sociales y texto informal nepalí: el nepalí romanizado, muy presente en redes, alcanza una fertilidad de 1,407 tokens/palabra, lo que abarata el procesamiento de mensajes cortos y conversaciones.
- Evaluación comparativa de tokenizadores: usar este repositorio junto a los otros dos de 64.000 tokens para medir el impacto de la pre-tokenización en modelos downstream, con métricas intrínsecas reproducibles (fertilidad, STRR, BPT).
- Clasificación y etiquetado de corpus multilingües: tokenizar lotes de documentos en las tres variantes para alimentar clasificadores o modelos de embeddings entrenados sobre el mismo vocabulario.
- Construcción de datasets y pipelines de limpieza: emplear el tokenizador para calcular estadísticas de longitud, fertilidad y cobertura antes de entrenar modelos propios.

## Benchmarks y rendimiento

Resultados intrínsecos en held-out (3.000 frases por categoría, en contexto; fertilidad = tokens/palabra, STRR = tasa de palabras de un solo token, BPT = bytes/token):

| Categoría | Fertilidad | STRR | BPT |
|---|---:|---:|---:|
| Nepalí (devanagari) | 4,351 | 0,141 | 3,91 |
| Nepalí romanizado | 1,407 | 0,705 | 4,69 |
| Inglés | 1,214 | 0,859 | 4,78 |
| Mixto | 2,979 | 0,462 | 4,01 |

No se han publicado resultados de benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el repositorio contiene únicamente un tokenizador.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un tokenizador no requiere GPU y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo, incluido portátil o contenedor sin GPU; el entrenamiento del tokenizador tardó 0,7 minutos en CPU.
- Opciones de despliegue: carga mediante `transformers.AutoTokenizer` en Python; puede integrarse en pipelines de inferencia (vLLM, TGI, llama.cpp) solo como componente de tokenización del modelo que lo utilice.
- Latencia y throughput: no disponibles de forma específica; el coste es el habitual de un tokenizador BPE byte-level (microsegundos a milisegundos por frase en CPU).

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Familia | Idiomas | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| nyayalm-byte-bpe-gpt2-64k-v5 | 64.000 | Byte-level BPE (GPT-2 regex) | ne, en, romanizado | Apache 2.0 | Hugging Face |
| nyayalm-sentencepiece-bpe-64k-v5 | 64.000 | SentencePiece-BPE | ne, en, romanizado | Apache 2.0 (según repo) | Hugging Face |
| nyayalm-byte-bpe-scriptaware-64k-v5 | 64.000 | Byte-level BPE script-aware | ne, en, romanizado | Apache 2.0 (según repo) | Hugging Face |

Los tres se entrenaron sobre el mismo corpus de 61,9M de caracteres, por lo que la comparación aísla el efecto de la pre-tokenización. Los resultados intrínsecos detallados de los otros dos no se incluyen en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas por sí mismo; solo tokeniza y detokeniza.
- Fertilidad alta en nepalí en devanagari (4,351 tokens/palabra) y STRR bajo (0,141): los textos en devanagari consumen bastantes más tokens que el inglés o el romanizado, lo que encarece el entrenamiento y la inferencia en ese idioma.
- Parte del corpus de nepalí romanizado es sintético o generado por plantillas y no ha sido revisado, lo que puede introducir sesgos en la distribución de tokens para esa variante.
- El corpus no se redistribuye por variaciones en las licencias de origen; la reproducibilidad del entrenamiento depende de los manifiestos incluidos.
- Solo cubre nepalí, inglés y nepalí romanizado; otros idiomas quedan fuera del diseño del vocabulario.
- Aunque la licencia es Apache 2.0, conviene revisar las licencias de los corpus de origen antes de reutilizar derivados para uso comercial.
- No hay información sobre sesgos específicos ni sobre el impacto del tokenizador en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/chhatramani/nyayalm-byte-bpe-gpt2-64k-v5
- Repositorios hermanos citados en la model card:
  - `chhatramani/nyayalm-sentencepiece-bpe-64k-v5`
  - `chhatramani/nyayalm-byte-bpe-scriptaware-64k-v5`
- Ficheros de configuración y resultados en el propio repo: `tokenizer_card.json`, `results_summary.json`, `corpus_manifest_summary.json`
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.
