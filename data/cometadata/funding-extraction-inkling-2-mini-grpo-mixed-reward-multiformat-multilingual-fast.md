# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast

## Resumen
El modelo `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast` es un checkpoint especializado en extracción de información de financiación científica (funder, award IDs, funding scheme y award title) a partir de declaraciones de agradecimiento y secciones de financiación en texto académico. Lo desarrolla cometadata y deriva por fine-tuning del checkpoint `...-variant` de la misma familia, entrenado con GRPO y una mezcla de recompensas sobre datos multiformato y multilingüe.

Su rasgo diferencial es el formato de salida `ct1`: tuplas compactas posicionales que reducen el número medio de tokens generados de 106 (JSON canónico) a 31, un 3,42x menos, sin pérdida de expresividad del esquema. Se distribuye con un codec declarado en `wire_codec.json` que permite expandir sin pérdida a JSON canónico mediante la herramienta `funding-entity-extractor`.

Está pensado para extracción a escala de corpus sobre GPUs Hopper. Según la model card, en una NVIDIA H200 procesa 10.000 papers del shard `shard-00000.parquet` en 12,65 s de inferencia GPU, con 913,70 statements deduplicados por segundo y un 99,95% de parseo limpio. Tiene 26.388.641.280 parámetros totales y cubre 24 idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucle recurrente (tag `inkling2_loop`); no disponible el detalle de capas |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (MoE con 128 expertos y topk=4 en este checkpoint, sin cifra de parámetros activos publicada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8, fp8; SM90 W8A8 FP8 mencionado para la variante `-variant` |
| Idiomas soportados | bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh (24) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 29,7 GB); compatible con vLLM |

## Arquitectura y entrenamiento
La familia Inkling 2 Mini emplea un bucle recurrente con mezcla de expertos: este checkpoint `-fast` realiza 1 pase con 24 visitas y topk=4 sobre 128 expertos, frente a los 2 pases y 36 visitas del checkpoint padre `-variant` (topk=8). Esa reducción de cómputo en el bucle central es la base del incremento de throughput, a costa de una pérdida declarada de 2,45 puntos de F1 macro en Funder y 5,35 puntos de F1 macro en Award ID sobre las 5 suites congeladas, según la model card.

El entrenamiento parte del checkpoint `...-variant` y aplica GRPO con una mezcla de recompensas sobre datasets propios de cometadata: `funding-entity-extraction-dataset-mix-multi-format-multilingual`, `openalex-fulltext-funding-harvest`, `funding-extraction-artifact-data-mix-grpo-mixed-reward` y `arxiv-funding-statement-extractions`. La innovación técnica principal es el codec `ct1`, que elimina el 71% de tokens de sintaxis repetida del JSON (claves `funder_name`, `awards`, `award_ids`, `funding_scheme`, `award_title`) mediante arrays posicionales con mapeo biyectivo al JSON canónico. El checkpoint está etiquetado además con `speculative-decoding` y `dspark`.

## Capacidades
- Extracción estructurada de entidades de financiación: funder, award IDs, funding scheme y award title.
- Salida en formato compacto `ct1` (tuplas posicionales) con expansión sin pérdida a JSON canónico.
- Procesamiento multilingüe en 24 idiomas, incluidos es, ca, gl, en, de, fr, it, pt, ru, zh, ja, ko y vi.
- Manejo de múltiples formatos de entrada: declaraciones bare, statements con contexto, secciones JATS/XML y full-text.
- Generación conversacional y text-generation genérica según el pipeline declarado.
- Integración con `funding-entity-extractor`, que lee `wire_codec.json` y emite columnas JSON y struct de PyArrow.
- Inferencia de alto throughput con vLLM 0.34.1rc1.dev353+g94e09ea83 en contenedor fijado.

## Casos de uso
- Extracción de financiación a escala de corpus: procesar millones de preprints y artículos de OpenAlex para poblar bases de datos de metadatos de financiación, aprovechando los 913,70 statements deduplicados por segundo en H200 y el coste de 1,52 USD por millón de statements.
- Enriquecimiento de repositorios institucionales: recorrer secciones de agradecimiento en JATS/XML y extraer funders y award IDs normalizados para cumplir requisitos de reporte de financiación.
- Monitorización de producción científica por financiador: agregar qué agencias y programas aparecen en la literatura de un dominio, usando el formato `ct1` para reducir el coste de decodificación.
- Pipeline de metadatos para editoriales y agregadores: integrar el modelo en un servicio vLLM que reciba pasajes y devuelva structs de PyArrow listos para indexar.
- Análisis multilingüe de agradecimientos: cubrir publicaciones en 24 idiomas con un único checkpoint, sin pipelines separados por lengua.
- Extracción sobre texto limpio de preprints y secciones estructuradas: es el escenario recomendado por el autor para este checkpoint, frente a `-ct1` o `-variant` cuando hay OCR corrupto o columnas concatenadas.
- Deduplicación y normalización de award IDs: usar la salida posicional para consolidar identificadores repetidos entre funders y publicaciones.

## Benchmarks y rendimiento
Datos publicados en la model card para este checkpoint `-fast`:

| Metrica | Valor |
|---|---|
| Throughput en 1x H200 (shard arxiv) | 913,70 statements dedup/s; 858,28 raw/s |
| Tokens de completion por segundo | 29.228 |
| Tiempo de inferencia GPU | 12,65 s para 10.000 papers |
| Statements extraidos | 11.558, de los cuales 11.552 parsean limpio (99,95%) |
| Coste por millón de statements deduplicados | 1,52 USD (a 5,00 USD/h en HF Jobs H200) |
| Speedup frente al baseline 2-pass k=8 JSON | 8,23x raw / 6,99x deduplicado |
| Benchmark v5 (7.698 pasajes, 9 splits, 24 idiomas) | 22,57 s de wall time frente a 140,2 s del baseline; 99,91% arrays válidos de esquema |
| Tokens medios de salida | 31 (`ct1`) frente a 106 (JSON) |
| Delta de F1 frente al padre en 4 suites | intervalos bootstrap 95% dentro de -0,0015 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 26.388.641.280 parámetros, en mxfp8/fp8 el peso ronda los 26-27 GB, por lo que se necesita al menos una GPU de 40 GB en la práctica.
- GPU recomendadas: NVIDIA H200 (referencia del autor); arquitectura Hopper (SM90) para las rutas FP8 y mxfp8.
- Consumer GPU: no cabe con holgura en GPUs de 24 GB (RTX 4090) con los pesos completos en FP8; requeriría cuantización adicional no documentada.
- Despliegue: vLLM, versión fijada 0.34.1rc1.dev353+g94e09ea83 en contenedor; soporte de speculative decoding.
- Throughput medido: 29.228 tokens de completion por segundo y 913,70 statements deduplicados por segundo en una H200.
- Latencia: 12,65 s de inferencia GPU para 10.000 papers en el shard de referencia.

## Comparativa con modelos similares

| Modelo | Pases / expertos | Salida | Throughput 1x H200 | Coste / 1M dedup | Mejor uso |
|---|---|---|---|---|---|
| `...-fast` (este) | 1 pase, 24 visitas, topk=4 de 128 | `ct1`, 31 tokens medios | 858,3 raw / 913,7 dedup stmts/s | 1,52 USD | Corpus limpios a escala |
| `...-ct1` | 2 pases, 36 visitas | `ct1`, ~31 tokens medios | 3,5x a 4,5x vs baseline | ~2,40 a 3,10 USD | OCR corrupto o ruido multi-columna |
| `...-variant` (padre) | 2 pases, 36 visitas, topk=8 de 128 | JSON compacto, 106 tokens medios | 164,7 raw / 210,5 dedup stmts/s (SM90 W8A8 FP8) | 6,60 USD | JSON directo compatible con OpenAI sin decodificar `ct1` |

Los tres comparten esquema objetivo de 24 idiomas e integración con `funding-entity-extractor`.

## Limitaciones y advertencias
- Pérdida de calidad frente al padre en entradas ruidosas: -2,45 puntos de F1 macro en Funder y -5,35 en Award ID sobre las 5 suites congeladas.
- No recomendado para PDF/OCR corrupto o texto multi-columna concatenado; para esos casos el autor indica `-ct1` o `-variant`.
- La salida `ct1` requiere decodificación en cliente; sin `wire_codec.json` y la herramienta asociada, la salida no es JSON estándar.
- Riesgo de alucinación de award IDs o nombres de funders no presentes en el pasaje; no se documentan tasas de error específicas.
- Sesgos conocidos: no documentados en la información disponible.
- Longitud de contexto no publicada; puede limitar pasajes de full-text largos.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni condiciones adicionales más allá de la licencia.
- Fecha de creación del repo (2026-12-12) y 0 descargas en el momento de la consulta: modelo muy reciente y poco validado por la comunidad.
- Dependencia de una versión concreta de vLLM y de GPUs Hopper para las rutas de cuantización declaradas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast
- Checkpoint padre `-variant`: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant
- Checkpoint `-ct1`: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1
- Dataset de extracción multiformato multilingüe: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Dataset OpenAlex full-text funding harvest: https://huggingface.co/datasets/cometadata/openalex-fulltext-funding-harvest
- Dataset de artefactos GRPO: https://huggingface.co/datasets/cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward
- Dataset de extracciones arXiv: https://huggingface.co/datasets/cometadata/arxiv-funding-statement-extractions
