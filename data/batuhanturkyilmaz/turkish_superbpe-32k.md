# batuhanturkyilmaz/turkish_superBPE-32k

## Resumen

El repositorio `batuhanturkyilmaz/turkish_superBPE-32k` no contiene un modelo de lenguaje, sino un tokenizador byte-level SuperBPE entrenado desde cero para turco, con un vocabulario de 32.768 tokens (8 de ellos especiales). Lo desarrolla el usuario batuhanturkyilmaz y está pensado como pieza fundacional para un modelo decoder-only en turco. SuperBPE (Liu et al., COLM 2025) es una variante del BPE clásico que, tras una primera fase de merges subword convencionales, aprende tokens que pueden abarcar varias palabras completas.

La relevancia del artefacto es doble. Por un lado, frente a un BPE byte-level del mismo tamaño y entrenado sobre el mismo texto, reduce el número de tokens necesarios en un 6,5 % sobre el corpus de evaluación del proyecto (fertility 1,510 frente a 1,616). Por otro, mantiene un round-trip del 100 % sobre texto NFC, algo que tokenizadores turcos ampliamente usados como `dbmdz/bert-base-turkish-cased` no consiguen (24,9 % en la misma evaluación). El tokenizador aplica normalización NFC, no pasa a minúsculas y preserva la distinción entre I/İ/ı/i, un punto crítico en turco.

No se trata de un modelo generativo: no produce texto ni razona. Es un componente de preprocesado que determina la eficiencia de contexto, la calidad de la tokenización morfológica y el coste computacional de cualquier LLM turco que lo adopte. Se publica bajo licencia Apache 2.0 con pesos en formato `tokenizer.json` de la librería `tokenizers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (BPE en dos fases con merges multi-palabra) |
| Parametros totales | no disponible (no es un modelo neuronal; 32.768 entradas de vocabulario) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (tokenizador sin ventana de contexto) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json`, `tokenizer_config.json` (librería `tokenizers`; compatible con `PreTrainedTokenizerFast`) |

## Arquitectura y entrenamiento

El tokenizador sigue el algoritmo SuperBPE con el entrenador oficial (`alisawuffles/tokenizers-superbpe`, commit `757f2a5`). La fase 1 aplica BPE byte-level con el pre-tokenizador `tr-pretok-v1`, que mantiene los sufijos tras apóstrofo como unidad y agrupa números en bloques de como máximo 3 dígitos; se detiene en 29.491 tokens (29.227 merges). La fase 2 reproduce esos merges sobre una muestra determinista de 198,2 MB del corpus, omite uno cuyo par no aparece en la muestra y aprende 3.278 tokens adicionales con el pre-tokenizador `tr-superbpe-s2-v1`, que no corta en límites de palabra ni en saltos de línea. El entrenador permite como máximo 4 palabras por token y prohíbe tokens con dos puntos seguidos de espacio.

Los datos de entrenamiento son 703.590 documentos (2,0 GB) en la fase 1, procedentes de un corpus turco limpiado, filtrado por idioma, con PII enmascarada, deduplicado y descontaminado. La fuente dominante es `AdaMLLab/TurMix` (76,1 % del texto), seguida de `turkish-nlp-suite/ForumSohbetleri` (23,0 %); el resto de fuentes aporta menos del 1 % cada una. Se excluyó `kmkarakaya/turkishReviews-ds` por carecer de licencia. Semilla 42. La innovación técnica clave es la tokenización multi-palabra (3,2 % de tokens abarcan más de una palabra), que reduce la longitud efectiva de las secuencias y, con ello, el coste de atención en modelos downstream.

## Capacidades

- Tokenización byte-level de texto turco con normalización NFC integrada.
- Preservación de la distinción I/İ/ı/i y de los sufijos tras apóstrofo como unidad léxica.
- Generación de tokens multi-palabra (hasta 4 palabras por token), lo que reduce el número de tokens por secuencia.
- Round-trip de decodificación del 100 % sobre texto NFC en el corpus de evaluación.
- Tokens especiales de chat: `<|pad|>`, `<|unk|>`, `<|bos|>`, `<|eos|>`, `<|system|>`, `<|user|>`, `<|assistant|>`, `<|endofturn|>`.
- Compatibilidad declarada con `PreTrainedTokenizerFast` de transformers (no probada por el autor).
- No soporta tool calling, agentes, visión ni audio: es un tokenizador, no un modelo.

## Casos de uso

- Entrenamiento de un LLM decoder-only en turco: el tokenizador sirve como capa de entrada del modelo, y su menor fertility (1,510 frente a 1,616 del BPE baseline) se traduce en secuencias más cortas y menor coste de atención por documento.
- Ampliación de contexto efectivo en modelos turcos: al necesitar un 6,5 % menos de tokens que un BPE equivalente, un modelo con ventana de 8.192 tokens procesa aproximadamente un 7 % más de texto real en turco.
- Preprocesado de corpus turcos para fine-tuning: la normalización NFC y el enmascarado de PII del pipeline de datos facilitan la preparación de datasets de instrucciones y diálogo.
- Tokenización de conversaciones multi-turno: los tokens especiales `<|system|>`, `<|user|>`, `<|assistant|>` y `<|endofturn|>` permiten formatear diálogos de forma nativa sin plantillas adicionales.
- Análisis de sentimiento y reseñas de producto: el corpus incluye `winvoker/turkish-sentiment-analysis-dataset` y `fthbrmnby/turkish_product_reviews`, por lo que la tokenización cubre el registro de opiniones de cliente.
- Procesado de foros y texto informal: la fuente `ForumSohbetleri` (23 % del texto) aporta registro coloquial, útil para tokenizar redes sociales y comunidades online.
- Evaluación comparativa de tokenizadores turcos: el benchmark de fertility del proyecto permite medir el coste de tokenización de cualquier pipeline frente a alternativas como TURNA o Turkcell-LLM.

## Benchmarks y rendimiento

Resultados del benchmark de fertility propio del proyecto (`tokenizer_eval_v1`: 29.722 documentos, 50,0 MB, 9 categorías). Fertility = tokens por palabra; tokens relativos = recuento respecto a este tokenizador.

| Tokenizador | Vocabulario | Fertility | Bytes/token | Tokens relativos | Multi-palabra | Round-trip |
|---|---:|---:|---:|---:|---:|---:|
| **este tokenizador** | 32.768 | 1,510 | 5,33 | 1,000 | 3,2 % | 100,0 % |
| BPE baseline, mismo texto y tamaño | 32.768 | 1,616 | 4,98 | 1,070 | 0,0 % | 100,0 % |
| `dbmdz/bert-base-turkish-128k-cased` | 128.000 | 1,413 | 5,70 | 0,936 | 0,0 % | 24,9 % |
| `dbmdz/bert-base-turkish-cased` | 32.000 | 1,645 | 4,90 | 1,089 | 0,0 % | 24,9 % |
| `ytu-ce-cosmos/turkish-gpt2-large` | 50.257 | 1,591 | 5,06 | 1,054 | 0,0 % | 100,0 % |
| `google/gemma-4-E2B-it` | 262.144 | 2,188 | 3,68 | 1,449 | 0,0 % | 100,0 % |
| `Qwen/Qwen3-0.6B` | 151.669 | 2,549 | 3,16 | 1,688 | 0,0 % | 100,0 % |
| `Qwen/Qwen3.5-2B` | 248.070 | 2,298 | 3,50 | 1,522 | 0,0 % | 100,0 % |
| `TURKCELL/Turkcell-LLM-7b-v1` | 48.353 | 1,954 | 4,12 | 1,294 | 0,0 % | 100,0 % |
| `boun-tabi-LMG/TURNA` | 32.100 | 1,611 | 5,00 | 1,066 | 0,0 % | 49,6 % |

Sin los 1.069 documentos de evaluación mayormente presentes en el corpus de entrenamiento: fertility 1,512, bytes/token 5,32. El corpus de evaluación no es público, por lo que estas cifras no son comparables con benchmarks externos.

## Requisitos de hardware

- VRAM para inferencia: despreciable. El tokenizador es una estructura de datos con 32.768 entradas y no requiere GPU; se ejecuta en CPU en milisegundos por documento.
- GPU recomendadas: no aplica. Cualquier CPU sirve; la latencia depende del tamaño del texto, no del hardware acelerador.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el coste de memoria es de unos pocos MB.
- Opciones de despliegue: librería `tokenizers` (Rust/Python), `transformers` vía `PreTrainedTokenizerFast` (declarado, no probado), y cualquier pipeline que cargue `tokenizer.json`.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica mediciones de velocidad, solo de fertility y round-trip.

## Comparativa con modelos similares

Comparación con tokenizadores de la misma categoría (turco, propósito general):

| Tokenizador | Vocabulario | Fertility (eval. del proyecto) | Round-trip | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **turkish_superBPE-32k** | 32.768 | 1,510 | 100,0 % | Apache 2.0 | Hugging Face |
| BPE baseline mismo texto | 32.768 | 1,616 | 100,0 % | no disponible | no disponible (interno del proyecto) |
| `dbmdz/bert-base-turkish-cased` | 32.000 | 1,645 | 24,9 % | no disponible | Hugging Face |
| `boun-tabi-LMG/TURNA` | 32.100 | 1,611 | 49,6 % | no disponible | Hugging Face |
| `TURKCELL/Turkcell-LLM-7b-v1` | 48.353 | 1,954 | 100,0 % | no disponible | Hugging Face |

Frente a TURNA y al BERT turco de dbmdz, este tokenizador logra menor fertility con vocabulario comparable y round-trip completo. Frente a tokenizadores multilingües grandes (Qwen3, Gemma), la fertility es claramente inferior en turco, a costa de un vocabulario mucho menor y, por tanto, de un embedding más pequeño en el modelo downstream.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no responde a prompts. Solo tokeniza y decodifica.
- El corpus de evaluación no es público y sus cifras no son comparables con benchmarks externos; el 6,5 % de mejora es respecto al baseline interno del proyecto.
- El 39,0 % del texto de TurMix también está atestiguado en `vngrs-web-corpus` (CC-BY-NC-SA-4.0), lo que introduce una dependencia de licencia no comercial en parte del corpus de entrenamiento, aunque el tokenizador se publique como Apache 2.0.
- La fuente `fthbrmnby/turkish_product_reviews` declara licencia ambigua (YAML "unknown" frente a CC-BY-SA-4.0 en el texto de la card).
- El soporte de `PreTrainedTokenizerFast` está declarado pero no probado por el autor; puede requerir ajustes en transformers.
- Solo cubre turco; no está pensado para código, matemáticas ni otros idiomas, y su vocabulario no incluye tokens específicos de esos dominios.
- El uso de tokens multi-palabra (3,2 %) puede complicar el alineamiento a nivel de palabra en tareas de etiquetado secuencial (NER, POS), donde se necesita mapear tokens a palabras.
- Sin datos de latencia ni throughput publicados; el rendimiento en producción debe medirse en el pipeline concreto.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanturkyilmaz/turkish_superBPE-32k
- Entrenador SuperBPE oficial: https://github.com/alisawuffles/tokenizers-superbpe
- Paper SuperBPE (Liu et al., COLM 2025): arXiv 2503.13423
- Dataset `AdaMLLab/TurMix`: https://huggingface.co/datasets/AdaMLLab/TurMix
- Dataset `turkish-nlp-suite/ForumSohbetleri`: https://huggingface.co/datasets/turkish-nlp-suite/ForumSohbetleri
- Dataset `turkish-nlp-suite/MusteriYorumlari`: https://huggingface.co/datasets/turkish-nlp-suite/MusteriYorumlari
- Dataset `winvoker/turkish-sentiment-analysis-dataset`: https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset
- Dataset `fthbrmnby/turkish_product_reviews`: https://huggingface.co/datasets/fthbrmnby/turkish_product_reviews
- Dataset `TFLai/Turkish-Dialog-Dataset`: https://huggingface.co/datasets/TFLai/Turkish-Dialog-Dataset
- Dataset `3nesdeniz/turkish-daily-dialogues-5k`: https://huggingface.co/datasets/3nesdeniz/turkish-daily-dialogues-5k
