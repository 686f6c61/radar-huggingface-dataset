# cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-ct1

## Resumen

`cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-ct1` es un checkpoint especializado en extracción de entidades de financiación (funders, ayudas, identificadores de concesión, esquemas de financiación y títulos de proyectos) a partir de texto académico multilingüe. Lo publica la organizaciçon `cometadata` como un fine-tune del modelo `cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual`, que a su vez es un modelo basado en la arquitectura `inkling2_loop` (MoE recurrente con 128 expertos por capa).

La variante `-ct1` añade una destilación "two-pass compact-tuple" que reduce la profundidad recurrente de 3 pasadas (48 visitas de capa por token) a 2 pasadas (36 visitas), y el enrutamiento de expertos de `topk=8` a `topk=4` sobre 128 expertos. Además, sustituye el modo de razonamiento nativo con salida JSON por un formato de tuplas compacto sin pérdida (`ct1`) que reduce el número de tokens generados en un factor de 4,74 veces en 24 idiomas, manteniendo un esquema JSON idéntico de cara al consumidor.

Es relevante porque ofrece un equilibrio entre velocidad (más de 500 sentencias extraídas por segundo en una sola GPU H200 con cuantización FP8/SM90) y precisión (paridad estadística con el modelo base sin cuantizar en BF16 en las métricas F1 de funder y de propiedad de ayudas), con un coste estimado de 2,54 dólares por millón de sentencias deduplicadas. El contexto y el número exacto de parámetros no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`: transformer MoE recurrente con 128 expertos por capa y enrutamiento `topk=4` en esta variante (modelo base con `topk=8`) |
| Parametros totales | no disponible (alcance de parámetros sin verificar; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible (MoE; se conocen 4 de 128 expertos activos por capa, pero no el número de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (mxfp8), W8A8 SM90 con parches Hopper; checkpoint empaquetado también con safetensors FP8 |
| Idiomas soportados | 24: bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con FP8/mxfp8) |

## Arquitectura y entrenamiento

La arquitectura `inkling2_loop` es un transformer MoE recurrente (recurrent/looped) con 128 expertos por capa. En esta variante se aplican 2 pasadas recurrentes, lo que totaliza 36 visitas de capa por token (frente a 3 pasadas y 48 visitas del modelo padre), y se activan 4 de los 128 expertos por capa (frente a 8 en el padre). La destilación añade decodificación especulativa (tag `speculative-decoding`, motor `dspark`) y un formato de tuplas compacto `ct1` sin pérdida, que sustituye al modo thinking nativo (`reasoning_effort=0.5`) y al JSON verboso. La model card menciona etiquetas think en el modelo padre; esta variante las elimina y opera con `reasoning_effort=0.0` en prefiltro directo.

Los datos de entrenamiento se desprenden de los datasets referenciados: `funding-entity-extraction-dataset-mix-multi-format-multilingual`, `openalex-fulltext-funding-harvest`, `funding-extraction-artifact-data-mix-grpo-mixed-reward` y `arxiv-funding-statement-extractions`. El entrenamiento combina Pedagogical RL (v4) con una fase de destilación a tuplas compactas `ct1`, y se apoya en generación de recompensas mixtas con GRPO en la fase anterior (visible en la etiqueta `grpo-mixed-reward`). El número total de tokens de entrenamiento no está disponible.

## Capacidades

- Extracción de entidades de financiación: nombre del funder, ayudas, identificadores de concesión, esquemas de financiación y títulos de proyectos a partir de texto académico.
- Soporte multilingüe en 24 idiomas, incluyendo los principales europeos (es, fr, de, it, pt, nl, pl, ru, uk, sk, sr, cs, hu, bg, ca, gl), asiáticos (zh, ja, ko, vi, id, ms) y turco, con una salida JSON unificada.
- Manejo de múltiples formatos de entrada: preprints de ArXiv, JATS/XML, secciones de agradecimientos, metadatos estructurados y pasajes con OCR degradado.
- Extracción con contexto: la variante distingue entre texto sin contexto (`bare`), con contexto (`with_context`) y pasajes degradados (`degraded`).
- Propiedad de ayudas (`award ownership`): identifica a qué funder pertenece cada identificador de concesión cuando hay múltiples funders en el mismo documento.
- Formato de tuplas compacto `ct1` (31,2 tokens de media por sentencia) que se re-expande a JSON sin pérdida antes del consumidor.
- Integración con vLLM `0.34.1rc1.dev353+g94e09ea83` mediante el runner `funding-entity-extractor` y el códec `wire_codec.json`.
- No soporta (según la información disponible) tool calling, agentes o multimodalidad.

## Casos de uso

- Construcción de una base de datos de financiación científica a partir de OpenAlex: pasar el corpus completo por el runner `funding-entity-extractor` para extraer funders y ayudas, aprovechando el formato `ct1` y la paridad estadística con el modelo base en precisión.
- Procesamiento de preprints de ArXiv: la model card reporta 11.558 sentencias extraídas de 10.000 papers en 21,12 s de inferencia en una H200, con 99,94% de sentencias parseadas con éxito.
- Normalización de agradecimientos en JATS/XML: extraer la sección de acknowledgements y aplicar la variante con contexto (`with_context`) para responsabilizar correctamente las ayudas.
- Enriquecimiento de repositorios institucionales con OCR degradado: la model card reporta paridad en la métrica `degraded/test` Funder F1, lo cual permite procesar PDFs con calidad de reconocimiento irregular sin perder precisión.
- Auditoría de propiedad de ayudas: la variante `-ct1` supera en +26,17 puntos de tasa exacta de ownership a la versión anterior GRPO `-ct1`, adecuada para detectar asignaciones erróneas de IDs entre funders.
- Despliegue en producción con coste controlado: el coste estimado de 2,54 dólares por millón de sentencias en Hugging Face Jobs a 5 $/h con H200 lo hace viable para barridos periódicos de corpus completos, frente a 11,26 $/M del modelo padre.
- Ejecución en lote de benchmarking de corpus multilingüe: usar los 9 splits de la Pedagogical RL v4 (7.698 filas) para validar cambios de prompt o código en menos de 40 s en una H200.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Throughput con 1x H200 (10k papers ArXiv) | 21,12 s de inferencia, 547,32 sentencias dedup/s, 514,12 crudos/s, 17.760 tokens/s |
| Parseo JSON limpio en `shard-00000` | 11.551 de 11.558 (99,94%) |
| Throughput `prod_1000` (prefijo en caché caliente) | 682,88 sentencias/s (vs 475,20 crudas, 498,98 dedup en frío), 99,50% de validez de esquema |
| Coste estimado (HF Jobs H200 a 5 $/h) | 2,54 $/millón de sentencias dedup (4,44× menor que el padre) |
| Tiempo total en benchmark v4 (9 splits, 24 idiomas) | 37,40 s vs 113,33 s del padre (3,03× más rápido) |
| Validez JSON en benchmark (7.698 filas) | 7.698/7.698 (100,00%) |
| `frozen5` macro Funder F1 | 91,32% |
| `topup3` Unicode Funder F1 | 91,91% |
| Tasa exacta de `award ownership` | 74,68% |
| `link F1` | 79,37% |
| Mejora frente a GRPO `-ct1` anterior | +26,17 puntos en ownership exacta |
| Fugas de información privilegiada (`leaks`) | 0 |
| Tokens medios generados por sentencia | 31,2 (vs 147,9 del padre) |

El modelo reporta intervalos de confianza bootstrap del 95% (5.000 muestras pareadas) que no muestran degradación estadísticamente significativa frente a BF16 `tinker_prl_v4` en `bare/arxiv_test`, `bare/test`, `with_context/test`, `degraded/test`, `topup_multilingual/bare_test` y las tres slices de `award_ownership`. No se han publicado resultados en MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repo pesa 29,7 GB con empaquetado safetensors FP8, pero la model card recomienda usar cuantización FP8 (mxfp8/W8A8). Para una referencia conservadora, el modelo está pensado para GPU de datacenter.
- GPU recomendadas: NVIDIA H200 (probado en la model card); también compatible con Hopper SM90 con los parches W8A8 FP8 del contenedor vLLM `0.34.1rc1.dev353+g94e09ea83`.
- Consumer GPU: no hay datos de despliegue en RTX 4090 ni en GPUs de consumo; el tamaño del repo y la necesidad de FP8 SM90 sugieren que no es viable en GPU de consumo con los pesos nativos.
- Despliegue: vLLM con el runner `funding-entity-extractor` y decodificación especulativa (`dspark`); requiere un `wire_codec.json` con `wire_codec="ct1"` en el directorio del checkpoint.
- Latencia y throughput: 547,32 sentencias dedup/s y 17.760 tokens/s en 1x H200; en `prod_1000` con prefijo en caché caliente se alcanzan 682,88 sentencias/s a 99,50% de validez.

## Comparativa con modelos similares

| Variante | Pasadas / visitas / expertos | Salida | Throughput 1x H200 | Coste / 1M dedup | Encaje |
| --- | --- | --- | ---: | ---: | --- |
| `...-ct1` (este modelo) | 2 pasadas, 36 visitas, topk=4/128 | `ct1` compacto (31,2 tokens) | 514,1 crudas / 547,3 dedup stmts/s | 2,54 $ | Corpus mixto: limpio, contextual, multilingüe y OCR moderado |
| `...-fast` | 1 pasada, 24 visitas, topk=4/128 | `ct1` compacto (31,2 tokens) | 844,2 crudas / 898,7 dedup stmts/s | 1,55 $ | Corpus limpio (preprints, JATS/XML, agradecimientos estructurados) |
| `...-pedagogical-rl-multiformat-multilingual` (padre) | 3 pasadas, 48 visitas, topk=8/128 | Thinking nativo `effort=0.5` + JSON (147,9 tokens) | 115,9 crudas / 123,4 dedup stmts/s (SM90 FP8) | 11,26 $ | OCR muy degradado, trazas de razonamiento y JSON directo |

## Limitaciones y advertencias

- La tarea es especializada: el modelo solo produce el esquema de extracción de financiación y el códec `ct1`; no se ha validado para tareas generales de generación, código o matemáticas.
- El códec `ct1` requiere el runner `funding-entity-extractor` y el `wire_codec.json`; sin ese soporte, la salida no es JSON parseable directamente.
- Riesgo de alucinación: aunque la model card reporta 0 fugas de información privilegiada y 100% de validez JSON, el modelo puede inventar identificadores de concesión en pasajes sin evidencia explícita; no hay métricas de precisión sobre `award_ids` más allá de `link F1` (79,37%).
- La tasa exacta de `award ownership` es 74,68%, lo que implica que en uno de cada cuatro casos la asignación de una ayuda a su funder no es exacta cuando hay varios financiadores.
- Idiomas: no se reportan métricas por idioma individual, solo agregadas (macro y Unicode); el rendimiento puede ser desigual en los 24 idiomas soportados.
- Licencia Apache 2.0 permite uso comercial con las obligaciones de atribución y aviso; no hay restricciones adicionales declaradas en la información disponible.
- Los datos de benchmarks son de la model card del autor; no se han replicado de forma independiente.
- La cuantización FP8 con parches SM90 Hopper es específica del contenedor vLLM citado; otros backends pueden no reproducir los resultados.

## Enlaces

- https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-ct1
- https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual
- https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-fast
- https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1
