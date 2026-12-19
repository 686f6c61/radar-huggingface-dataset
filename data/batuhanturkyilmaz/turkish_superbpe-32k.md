# batuhanturkyilmaz/turkish_superBPE-32k

## Resumen

`turkish_superBPE-32k` es un tokenizador byte-level SuperBPE para turco con un vocabulario de 32.768 tokens (8 de ellos especiales), desarrollado por batuhanturkyilmaz y entrenado desde cero para un modelo de lenguaje decoder-only en turco. SuperBPE (Liu et al., COLM 2025) aprende primero tokens subword convencionales hasta t = 29.491 y después tokens que pueden abarcar varias palabras, lo que reduce el número de tokens necesarios frente a un BPE byte-level del mismo tamaño entrenado sobre el mismo texto.

Según la evaluación del autor sobre su corpus propio, el tokenizador necesita un 6,5 % menos de tokens que un BPE byte-level equivalente. El tokenizador aplica normalización NFC, no pasa a minúsculas y mantiene distintos I, İ, ı e i, lo que es relevante para el turco. Incluye un pre-tokenizador específico para turco que conserva los sufijos tras apóstrofo y agrupa los números en bloques de como máximo tres dígitos.

Es relevante porque la tokenización es una de las principales fuentes de ineficiencia en modelos turcos: un tokenizador mal adaptado fragmenta aglutinaciones y sufijos. Este proyecto publica el algoritmo, los datos de entrenamiento con sus licencias y una evaluación de fertilidad reproducible, aunque el corpus de evaluación no es público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tokenizador byte-level SuperBPE (no es un modelo de lenguaje) |
| Parametros totales | No aplica (tokenizador) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que lo use) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | `tokenizer.json` (librería `tokenizers`); `tokenizer_config.json` para `PreTrainedTokenizerFast` |
| Vocabulario | 32.768 tokens (8 especiales incluidos) |
| Normalización | NFC aplicada por el propio tokenizador |
| Descargas / likes | 0 descargas, 5 likes |
| Fecha de creación | 2026-12-12 |

Tokens especiales reservados:

| id | token | rol |
|---:|---|---|
| 0 | `<\|pad\|>` | pad_token |
| 1 | `<\|unk\|>` | unk_token |
| 2 | `<\|bos\|>` | bos_token |
| 3 | `<\|eos\|>` | eos_token |
| 4 | `<\|system\|>` | adicional |
| 5 | `<\|user\|>` | adicional |
| 6 | `<\|assistant\|>` | adicional |
| 7 | `<\|endofturn\|>` | adicional |

## Arquitectura y entrenamiento

El tokenizador sigue el algoritmo SuperBPE con el entrenador oficial (`alisawuffles/tokenizers-superbpe`, commit `757f2a5`). La etapa 1 es un BPE byte-level con el pre-tokenizador `tr-pretok-v1`, que mantiene enteros los sufijos tras apóstrofo y agrupa los números en bloques de hasta tres dígitos; se corta en 29.491 tokens (29.227 merges). La etapa 2 reproduce esos merges sobre la muestra de la segunda etapa, omite uno cuyo par no aparece en ella y aprende 3.278 tokens adicionales con el pre-tokenizador `tr-superbpe-s2-v1`, que no divide en fronteras de palabra ni en saltos de línea. El entrenador limita a 4 palabras por token y prohíbe tokens con dos puntos seguidos de espacio.

El texto de entrenamiento procede de un corpus turco limpiado, filtrado por idioma, con PII enmascarada, deduplicado y descontaminado. La etapa 1 usa 703.590 documentos (2,0 GB) y la etapa 2 una muestra determinista de 198,2 MB, con semilla 42. Se excluye la fuente sin licencia `kmkarakaya/turkishReviews-ds`.

| Fuente | Licencia declarada | Docs etapa 1 | Texto etapa 1 | Peso etapa 1 |
|---|---|---:|---:|---:|
| `AdaMLLab/TurMix` | other (ver licencias por fuente) | 489.088 | 1,5 GB | 76,1 % |
| `turkish-nlp-suite/ForumSohbetleri` | CC-BY-SA-4.0 | 129.372 | 453,4 MB | 23,0 % |
| `winvoker/turkish-sentiment-analysis-dataset` | CC-BY-SA-4.0 | 26.375 | 6,0 MB | 0,3 % |
| `fthbrmnby/turkish_product_reviews` | YAML 'unknown'; texto CC-BY-SA-4.0 | 35.100 | 6,0 MB | 0,3 % |
| `TFLai/Turkish-Dialog-Dataset` | MIT | 8.560 | 5,2 MB | 0,3 % |
| `turkish-nlp-suite/MusteriYorumlari` | CC-BY-SA-4.0 | 14.290 | 1,4 MB | 0,1 % |
| `3nesdeniz/turkish-daily-dialogues-5k` | CC-BY-4.0 | 805 | 252,4 KB | 0,0 % |

Sobre la procedencia de TurMix: el 39,0 % del texto de TurMix en el corpus proviene de clústeres que incluyen `vngrs-web-corpus` (CC-BY-NC-SA-4.0), por lo que ese texto podría ser la copia de vngrs; el 0,00 % proviene de clústeres sin otra fuente.

## Capacidades

- Tokenización byte-level de texto turco con vocabulario de 32.768 tokens.
- Normalización NFC integrada y preservación de la distinción I/İ/ı/i.
- Pre-tokenizador específico para turco: sufijos tras apóstrofo intactos y números agrupados de tres en tres.
- Tokens multi-palabra de hasta 4 palabras, lo que reduce el número de tokens frente a BPE convencional.
- Round-trip del 100 % sobre el corpus de evaluación (texto NFC).
- Tokens especiales de rol reservados (`<|system|>`, `<|user|>`, `<|assistant|>`, `<|endofturn|>`) para futuros formatos de chat.
- No añade BOS ni EOS automáticamente: no tiene post-procesador.
- No dispone todavía de plantilla de chat: `apply_chat_template` no funciona en esta versión.
- Compatibilidad declarada con `PreTrainedTokenizerFast` de `transformers` (no probada por el autor).

## Casos de uso

- Preentrenamiento de modelos decoder-only en turco: el tokenizador está diseñado para alimentar un LLM turco desde cero, con menor número de tokens por documento y, por tanto, menor coste de entrenamiento y de inferencia.
- Reducción de longitud de contexto efectiva: al usar tokens multi-palabra, un mismo límite de contexto en tokens cubre más texto turco, lo que ayuda en tareas de resumen o recuperación sobre documentos largos.
- Tokenización de diálogos y foros: el vocabulario se entrenó mayoritariamente con TurMix y `ForumSohbetleri`, por lo que encaja en corpus conversacionales informales.
- Análisis de reseñas de productos: los datasets de reseñas incluidos en el entrenamiento hacen que el tokenizador sea adecuado para clasificación de sentimiento y extracción de opiniones en turco.
- Normalización y limpieza de pipelines turcos: la normalización NFC y la preservación de caracteres con diacríticos evitan pérdidas de información en preprocesado.
- Tokenización segura de texto no confiable: el autor documenta cómo evitar que cadenas como `<|user|>` en texto bruto se conviertan en tokens especiales (`encode_special_tokens = True` en `tokenizers`, `split_special_tokens=True` en `transformers`).
- Evaluación comparativa de fertilidad: sirve como referencia para medir tokens por palabra en turco frente a otros tokenizadores.

## Benchmarks y rendimiento

Evaluación de fertilidad sobre el corpus propio `tokenizer_eval_v1` (29.722 documentos, 50,0 MB, 9 categorías), no publicado. Fertility = tokens por palabra según la regex `tr-word-regex-v1`; relative tokens = recuento de tokens dividido por el de este tokenizador.

| Tokenizador | Vocabulario | Fertility | Bytes / token | Relative tokens | Tokens multi-palabra | Round-trip |
|---|---:|---:|---:|---:|---:|---:|
| **este tokenizador** | 32.768 | 1,510 | no disponible | 1,000 | no disponible | 100 % |

El autor indica que, en su corpus de evaluación, este tokenizador necesita un 6,5 % menos de tokens que un BPE byte-level del mismo tamaño entrenado sobre el mismo texto. El resto de filas de la tabla comparativa no está disponible en la información proporcionada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no es un modelo de lenguaje.

## Requisitos de hardware

- No requiere GPU: es un tokenizador y se ejecuta en CPU.
- Memoria: el fichero `tokenizer.json` con 32.768 tokens ocupa del orden de unos pocos MB; la RAM necesaria es mínima.
- Despliegue: librería `tokenizers` (Rust/Python) o `transformers` mediante `PreTrainedTokenizerFast`.
- No aplica cuantización, VRAM ni throughput de inferencia de modelo.
- Latencia: no se han publicado mediciones; en la práctica la tokenización byte-level con 32.768 tokens es del orden de microsegundos por frase en CPU.

## Comparativa con modelos similares

| Tokenizador | Vocabulario | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|
| `turkish_superBPE-32k` | 32.768 | SuperBPE byte-level, tokens multi-palabra | Apache 2.0 | Hugging Face, 0 descargas |
| BPE byte-level de 32k entrenado sobre el mismo texto | 32.768 | BPE byte-level estándar | no disponible | referencia usada por el autor (6,5 % más de tokens) |
| Otros tokenizadores turcos | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con tokenizadores turcos publicados (por ejemplo, los de modelos turcos existentes) en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni tiene capacidades de razonamiento, código o visión.
- Sin plantilla de chat: `apply_chat_template` no funciona; los tokens de rol están reservados pero el formato no está definido ni probado.
- No añade BOS ni EOS automáticamente; el pipeline de datos debe añadir `<|eos|>` tras cada documento.
- Las cadenas de tokens especiales en texto bruto se convierten en tokens especiales (riesgo de inyección en texto no confiable); hay que activar `encode_special_tokens` o `split_special_tokens`.
- Los espacios iniciales forman parte del token siguiente: ` bir şey` es un token y `bir şey` al inicio de un texto son dos, lo que afecta a la reproducibilidad de recuentos.
- La evaluación de fertilidad usa un corpus propio no publicado, por lo que los números no son comparables con otros benchmarks.
- Procedencia de datos: el 39,0 % del texto de TurMix proviene de clústeres que incluyen `vngrs-web-corpus` (CC-BY-NC-SA-4.0), lo que puede afectar al uso comercial del tokenizador entrenado con esos datos pese a la licencia Apache 2.0 del artefacto.
- Una fuente de datos tiene licencia declarada como 'unknown' en el YAML de su model card (`fthbrmnby/turkish_product_reviews`), aunque el texto de la card indica CC-BY-SA-4.0.
- El soporte con `transformers` está declarado pero no probado por el autor.
- Solo cubre turco; no hay evaluación multilingüe.
- Proyecto con 0 descargas y 5 likes: sin validación externa ni mantenimiento demostrado.

## Enlaces

- Hugging Face: https://huggingface.co/batuhanturkyilmaz/turkish_superBPE-32k
- Entrenador SuperBPE oficial: https://github.com/alisawuffles/tokenizers-superbpe (commit `757f2a5`)
- Referencias arXiv citadas en la model card: 2502.12404, 2503.13423, 2512.18834, 2403.01308, 2506.20920, 2506.13487
- Datasets de entrenamiento: `3nesdeniz/turkish-daily-dialogues-5k`, `AdaMLLab/TurMix`, `TFLai/Turkish-Dialog-Dataset`, `fthbrmnby/turkish_product_reviews`, `turkish-nlp-suite/ForumSohbetleri`, `turkish-nlp-suite/MusteriYorumlari`, `winvoker/turkish-sentiment-analysis-dataset`
