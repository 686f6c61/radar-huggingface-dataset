# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast

## Resumen

El modelo `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast` es un checkpoint especializado en extracción de información de financiación científica (funder, award IDs, funding scheme y award title) a partir de textos académicos en 24 idiomas. Lo desarrolla el usuario `cometadata` y deriva mediante fine-tuning del modelo base `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant`.

Se trata de una adaptación de alta velocidad con una sola pasada recurrente (`k=4`, 24 visitas, top-k de 4 sobre 128 expertos) orientada a la extracción masiva de declaraciones de financiación en GPUs NVIDIA Hopper. Su innovación principal es el formato de salida `ct1` (tuplas compactas posicionales), que reduce la media de tokens generados de 106 en JSON a 31 en `ct1`, lo que se traduce en una mejora de throughput y una reducción de coste por millón de declaraciones procesadas.

El modelo está pensado para integrarse con `vllm-funding-entity-parsing` dentro de contenedores vLLM específicos, y compite con otras dos variantes del mismo autor (`-ct1` y `-variant`) que priorizan precisión frente a velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con loop recurrente (`inkling2_loop`), MoE con 128 expertos, top-k=4, 24 visitas en 1 pasada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-k=4 sobre 128 expertos en cada visita) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8, MXFP8 (mxfp8) |
| Idiomas soportados | bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura recurrente de tipo `inkling2_loop` con mezcla de expertos (MoE): 128 expertos, top-k=4 por visita y 24 visitas en una única pasada. Frente a la variante `-ct1` (2 pasadas, 36 visitas) y a la variante `-variant` (2 pasadas, 36 visitas, top-k=8), este checkpoint reduce el número de visitas del bucle principal para maximizar el throughput en GPUs Hopper (SM90).

El entrenamiento parte del modelo base `funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant`, que a su vez fue ajustado con GRPO (Group Relative Policy Optimization) y recompensa mixta. Los datasets citados en la model card son `cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual`, `cometadata/openalex-fulltext-funding-harvest`, `cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward` y `cometadata/arxiv-funding-statement-extractions`. La innovación técnica destacable es el formato de cableado `ct1` declarado en `wire_codec.json`, que codifica cada declaración de financiación como una tupla posicional sin claves repetidas, eliminando el 71 % de tokens de sintaxis que consume el JSON estándar. El modelo se distribuye con soporte para decodificación especulativa (`speculative-decoding`) y `dspark`.

## Capacidades

- Extracción estructurada de entidades de financiación: funder, award IDs, funding scheme y award title.
- Generación de salida en formato `ct1` (tuplas compactas posicionales) o JSON canónico tras expansión por `vllm-funding-entity-parsing`.
- Procesamiento multilingüe en 24 idiomas, incluyendo declaraciones bare y contextuales.
- Manejo de texto limpio de preprints, secciones de financiación en JATS/XML y declaraciones de agradecimiento.
- Integración con pipeline vLLM (`vllm-funding-entity-parsing`) y compatibilidad con decodificación especulativa.
- Soporte de cuantización MXFP8 y FP8 para despliegue en Hopper.
- No se documentan capacidades de tool calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Extracción masiva de declaraciones de financiación en corpus de preprints: el modelo procesa 10 000 papers de `arxiv-funding-statement-extractions` en 12,65 s de inferencia GPU en una H200, lo que permite barrer corpus completos de OpenAlex o arXiv con coste bajo por millón de declaraciones.
- Construcción de bases de datos de metadatos académicos: la salida `ct1` se expande a JSON canónico con campos `funder_name`, `awards`, `award_ids`, `funding_scheme` y `award_title`, directamente ingerible en pipelines de indexación tipo OpenAlex.
- Análisis de financiación multilingüe: con 24 idiomas soportados, permite agregar declaraciones de agradecimiento en publicaciones no anglófonas (español, alemán, japonés, chino, etc.) sin modelos separados por idioma.
- Monitorización de retorno de inversión en I+D: al extraer award IDs y funders de forma estructurada, se pueden cruzar con registros de agencias (NSF, Horizon Europe) para medir producción científica financiada.
- Integración en pipelines de procesamiento de PDF/XML científico: combinado con `vllm-funding-entity-parsing` dentro de contenedores vLLM fijados, encaja en flujos de ingesta de repositorios institucionales.
- Detección de financiación no declarada o incompleta: la salida estructurada permite auditar secciones de acknowledgements y señalar papers sin funder identificado.
- Enriquecimiento de catálogos bibliográficos: añadir campos de financiación a registros existentes de forma masiva y a coste reducido (1,52 USD por millón de declaraciones deduplicadas en H200 según la model card).

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (una NVIDIA H200, contenedor vLLM `0.34.1rc1.dev353+g94e09ea83`):

| Metrica | Valor |
|---|---|
| Papers procesados (shard-00000) | 10 000 |
| Declaraciones extraidas | 11 558 |
| Tiempo de inferencia GPU | 12,65 s |
| Throughput deduplicado | 913,70 stmts/s |
| Throughput raw | 858,28 stmts/s |
| Tokens de completion por segundo | 29 228 |
| Parseo limpio | 11 552 / 11 558 (99,95 %) |
| Coste por 1M declaraciones deduplicadas | 1,52 USD (H200 a 5 USD/h) |
| Speedup vs baseline JSON 2-pass k=8 | 8,23x raw / 6,99x deduplicado |
| Wall time en benchmark v5 (7 698 pasajes, 9 splits, 24 idiomas) | 22,57 s (vs 140,2 s del baseline) |
| Arrays schema-valid standalone | 99,91 % |

Comparativa de variantes del mismo autor:

| Variante | Pasadas / visitas / top-k | Tokens medios | Throughput H200 (dedup) | Coste / 1M dedup |
|---|---|---:|---:|---:|
| `-fast` (este modelo) | 1 / 24 / 4 de 128 | 31 | 913,7 stmts/s | 1,52 USD |
| `-ct1` | 2 / 36 / 4 de 128 | 31,6 | 504,6 stmts/s | 2,75 USD |
| `-variant` | 2 / 36 / 8 de 128 | 106 (JSON) | 210,5 stmts/s | 6,60 USD |

En `bare/arxiv_test`, `award_ownership`, `topup_multilingual/bare_test` Award ID y `topup_multilingual/with_context_test` Award ID, los intervalos de confianza bootstrap del 95 % (5 000 muestras emparejadas) coinciden con el padre 2-pass k=8 dentro de -0,0015. Frente a `-ct1`, este modelo pierde 2,45 puntos de macro Funder F1 y 5,35 puntos de macro Award ID F1 en las 5 suites congeladas.

## Requisitos de hardware

- GPU objetivo: NVIDIA Hopper (H200 en los benchmarks publicados; SM90 requerido para el rendimiento FP8/MXFP8 declarado).
- VRAM estimada: no disponible en la información proporcionada. El tamaño del repositorio es de 29,7 GB en safetensors, lo que da una cota inferior orientativa del espacio de pesos, pero no se especifica el desglose por cuantización.
- Despliegue recomendado: contenedor vLLM `0.34.1rc1.dev353+g94e09ea83` con `vllm-funding-entity-parsing`.
- Compatibilidad con GPU de consumo: no disponible; el checkpoint está orientado a Hopper y no se documenta soporte en RTX 4090 ni en GPUs pre-SM90 para esta variante.
- Decodificación especulativa soportada (`speculative-decoding`, `dspark`), lo que reduce la latencia de decodificación autoregresiva.
- Throughput observado: 29 228 tokens de completion por segundo en una H200; 913,7 declaraciones deduplicadas por segundo.

## Comparativa con modelos similares

| Modelo | Pasadas / visitas / top-k | Formato salida | Throughput H200 (dedup) | Coste / 1M dedup | Licencia |
|---|---|---|---:|---:|---|
| `...-fast` (este) | 1 / 24 / 4 de 128 | `ct1` (31 tokens) | 913,7 stmts/s | 1,52 USD | Apache 2.0 |
| `...-ct1` | 2 / 36 / 4 de 128 | `ct1` (31,6 tokens) | 504,6 stmts/s | 2,75 USD | Apache 2.0 |
| `...-variant` | 2 / 36 / 8 de 128 | JSON (106 tokens) | 210,5 stmts/s | 6,60 USD | Apache 2.0 |

Las tres variantes comparten esquema objetivo de 24 idiomas y se integran automáticamente con `vllm-funding-entity-parsing`. No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Precisión reducida frente a `-ct1` en entradas ruidosas: el modelo pierde 2,45 puntos de macro Funder F1 y 5,35 puntos de macro Award ID F1 en las 5 suites congeladas. La model card recomienda usar `-ct1` o `-variant` cuando el texto proviene de OCR corrupto o PDFs mal extraídos.
- El formato de salida `ct1` requiere decodificación en cliente (o mediante `vllm-funding-entity-parsing`) para obtener JSON canónico; no es directamente consumible como JSON estándar.
- Dependencia de un contenedor vLLM fijado (`0.34.1rc1.dev353+g94e09ea83`): cambios de versión pueden alterar el comportamiento de parseo.
- Orientado a GPUs Hopper; no se documenta rendimiento ni compatibilidad en GPUs de consumo o pre-SM90.
- Riesgo de alucinación en award IDs no presentes en el texto fuente no cuantificado en la información disponible.
- Sesgos por idioma y dominio: el entrenamiento se centra en literatura científica y declaraciones de financiación; el rendimiento fuera de ese dominio no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datasets de entrenamiento citados.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast
- Variante `-ct1`: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1
- Variante `-variant` (modelo base): https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant
- Dataset: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Dataset: https://huggingface.co/datasets/cometadata/openalex-fulltext-funding-harvest
- Dataset: https://huggingface.co/datasets/cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward
- Dataset: https://huggingface.co/datasets/cometadata/arxiv-funding-statement-extractions
