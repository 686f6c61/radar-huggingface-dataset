# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1

## Resumen

`cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1` es un checkpoint especializado en extracción de entidades de financiación (funders, award IDs, esquemas y títulos de proyectos) a partir de texto académico multilingüe. Lo publica el usuario cometadata sobre su propio modelo base `funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant`, del que es un fine-tuning orientado a un formato de salida compacto denominado `ct1`.

El modelo emplea una arquitectura recurrente con capas "looped" propias de la familia Inkling 2 Mini: realiza dos pasadas (2-pass) sobre el núcleo recurrente, con 36 visitas de capa por token y un MoE de 128 expertos con `topk=4`. La innovación principal es el wire format `ct1`, que sustituye los objetos JSON con claves repetidas por tuplas posicionales, reduciendo la longitud media de salida a 31,6 tokens y acelerando la generación aproximadamente 3,35x respecto al formato JSON del modelo base.

Es relevante porque demuestra que un modelo pequeño y especializado puede alcanzar más de 500 declaraciones de financiación por segundo en una sola H200 a un coste estimado de 2,75 USD por millón de declaraciones deduplicadas, manteniendo paridad de F1 con la variante de mayor profundidad en splits limpios y mejorando en pasajes con OCR degradado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con capas looped (Inkling 2 Mini), MoE con 128 expertos |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (MoE con `topk=4` de 128 expertos; 2 pasadas, 36 visitas de capa por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mxfp8, fp8 (tags); W8A8 FP8 en SM90 para la variante JSON hermana |
| Idiomas soportados | 24: bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant` y conserva su núcleo recurrente de dos pasadas sobre capas looped, con 36 visitas de capa por token. El componente MoE enruta cada token hacia 4 de 128 expertos, lo que reduce el coste computacional por token frente a un modelo denso equivalente. La adaptación a `ct1` mantiene íntegra esa profundidad recurrente mientras comprime la generación de salida mediante un formato de tuplas posicionales sin pérdida, declarado en `wire_codec.json` y con un template de prompt `ct1_b64`.

El entrenamiento parte de los datasets publicados por el autor: `funding-entity-extraction-dataset-mix-multi-format-multilingual`, `openalex-fulltext-funding-harvest`, `funding-extraction-artifact-data-mix-grpo-mixed-reward` y `arxiv-funding-statement-extractions`. El sufijo `grpo-mixed-reward` del modelo base indica optimización con GRPO y recompensa mixta, aunque la model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni la configuración de RL. Tampoco se especifica si hubo fases adicionales de DPO o RLHF.

## Capacidades

- Extracción estructurada de entidades de financiación: funders, award IDs, funding schemes y award titles a partir de pasajes de agradecimientos y secciones de financiación.
- Generación de texto conversacional con pipeline `text-generation`.
- Salida en formato `ct1` (tuplas posicionales) decodificable de forma biyectiva a JSON canónico mediante `wire_codec.json`.
- Soporte multilingüe en 24 idiomas, con paridad de F1 en splits no degradados frente a la variante de referencia.
- Integración con `vllm-funding-entity-parsing`, que emite columnas JSON y PyArrow struct idénticas independientemente del checkpoint.
- Compatibilidad con decodificación especulativa (`speculative-decoding`, `dspark`) y despliegue en vLLM.
- Manejo de pasajes con OCR degradado (mejora de +6,46 puntos de Award ID F1 en `degraded_openalex/test` frente a la variante `-fast`).
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Indexación masiva de agradecimientos en repositorios académicos: procesar corpus de OpenAlex o arXiv completos para poblar bases de datos de financiación, aprovechando el rendimiento de 504,63 declaraciones deduplicadas por segundo en una H200.
- Enriquecimiento de metadatos en pipelines de publicación científica: extraer funders y award IDs de PDFs y JATS/XML para alimentar catálogos institucionales, con la ventaja de que el formato `ct1` reduce el coste por declaración a 2,75 USD por millón.
- Análisis de retorno de inversión en financiación pública: agregar declaraciones extraídas por funder y esquema para medir producción científica asociada a programas como Horizon Europe.
- Monitorización de cumplimiento de agradecimientos: detectar artículos que omiten o declaran incorrectamente financiación, usando la salida estructurada como entrada de reglas de validación.
- Procesamiento multilingüe de literatura no inglesa: cubrir corpus en 24 idiomas (incluidos es, ca, gl, pt, ru, zh, ja, ko) con un único modelo y esquema de salida.
- Extracción sobre corpus con OCR de calidad variable: la profundidad recurrente de 2 pasadas y 36 visitas mejora la recuperación de Award IDs en pasajes degradados frente a la variante de una pasada.
- Integración en servicios compatibles con OpenAI: desplegar en vLLM con `vllm-funding-entity-parsing` y decodificar `ct1` en el cliente para obtener JSON estándar.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Throughput en 1x H200 (shard `arxiv-funding-statement-extractions`, 10.000 papers) | 11.558 declaraciones en 22,90 s; 504,63 dedup/s; 474,02 raw/s; 16.555 tokens/s de completion |
| Tasa de parseo correcto | 99,94% (11.551 de 11.558) |
| Throughput en `prod_1000` con prefix caching | 623,22 stmts/s (420,52 cold raw, 460,10 cold dedup, 99,90% parse ok) |
| Coste por millón de declaraciones deduplicadas | 2,75 USD (frente a 10,63 USD del baseline JSON pre-SM90; 4,55x raw / 3,86x dedup) |
| Benchmark v5 (9 splits, 24 idiomas, 7.698 pasajes held-out) | 37,68 s de wall time frente a 140,2 s (3,72x más rápido) |
| Macro F1 frente a variante `-fast` | +1,35 a +1,84 puntos |
| Award ID F1 en `degraded_openalex/test` frente a `-fast` | +6,46 puntos |
| Funder F1 en `bare/arxiv_test` | 93,24% (frente a 93,13% de `tinker_v5`) |
| Longitud media de salida | 31,6 tokens (`ct1`) frente a 106 tokens (JSON) |

Los intervalos de confianza bootstrap al 95% de Funder F1 en los splits no degradados (`bare/arxiv_test`, `bare/test`, `with_context/test`, `topup_multilingual/bare_test`, `topup_multilingual/with_context_test`) coinciden con la variante 2-pass `k=8` `tinker_v5` dentro de -0,0015.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 29,7 GB y los pesos se distribuyen en safetensors con cuantización mxfp8/fp8, por lo que el despliegue en precisión completa requiere GPUs de centro de datos.
- GPU recomendadas: NVIDIA H200 (mediciones oficiales); el contenedor fijado es `vllm-funding-entity-parsing` sobre vLLM `0.34.1rc1.dev353+g94e09ea83`. Para la variante JSON hermana se menciona SM90 W8A8 FP8.
- Cabe en GPU consumer: no disponible; no hay mediciones publicadas en RTX 4090 ni GPUs de gama consumer.
- Opciones de despliegue: vLLM (con `vllm-funding-entity-parsing`), decodificación especulativa con `dspark`; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16.555 tokens/s de completion y 504,63 declaraciones deduplicadas/s en una H200; 623,22 stmts/s con prefix caching en `prod_1000`.

## Comparativa con modelos similares

| Modelo | Pasadas / visitas | Expertos activos | Wire output | Throughput 1x H200 | Coste / 1M dedup | Licencia |
|---|---|---|---|---|---|---|
| `...-ct1` (este modelo) | 2 pasadas, 36 visitas | topk=4 de 128 | `ct1`, 31,6 tokens | 474,0 raw / 504,6 dedup stmts/s | 2,75 USD | apache-2.0 |
| `...-fast` | 1 pasada, 24 visitas | topk=4 de 128 | `ct1`, 30,9 tokens | 858,3 raw / 913,7 dedup stmts/s | 1,52 USD | apache-2.0 |
| `...-variant` | 2 pasadas, 36 visitas | topk=8 de 128 | JSON, 106 tokens | 164,7 raw / 210,5 dedup stmts/s (SM90 W8A8 FP8) | 6,60 USD | apache-2.0 |

La variante `-fast` maximiza rendimiento sobre preprints limpios y JATS/XML; la variante `-variant` prioriza precisión en Award ID con OCR degradado y salida JSON directa sin decodificación en cliente. Este `-ct1` ocupa el punto intermedio: mantiene la profundidad recurrente de 2 pasadas con aproximadamente 4x más throughput que el modelo JSON.

## Limitaciones y advertencias

- Modelo altamente especializado en extracción de financiación; no está pensado como asistente generalista ni se han evaluado capacidades fuera de ese dominio.
- La salida en formato `ct1` requiere decodificación en cliente mediante `wire_codec.json`; sin ese paso, la salida no es JSON estándar.
- El tamaño de parámetros no está publicado; el alcance del recuento de parámetros en Hugging Face aparece sin verificar y no debe inferirse de él el tamaño de pesos ni la VRAM.
- No hay datos publicados sobre sesgos, tasas de alucinación fuera del benchmark v5 ni comportamiento en dominios distintos al académico.
- La cobertura de 24 idiomas es la declarada por el autor; no se detallan métricas por idioma individual más allá de los splits agregados.
- La licencia Apache 2.0 permite uso comercial, pero el autor no documenta garantías ni soporte.
- El despliegue medido depende de una versión concreta de vLLM (`0.34.1rc1.dev353+g94e09ea83`) y de un contenedor específico; otras versiones pueden alterar el rendimiento.
- La ventana de contexto no está publicada, lo que limita planificar el truncado de pasajes largos.

## Enlaces

- Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1
- Modelo base: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant
- Variante `-fast`: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast
- Dataset: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Dataset: https://huggingface.co/datasets/cometadata/openalex-fulltext-funding-harvest
- Dataset: https://huggingface.co/datasets/cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward
- Dataset: https://huggingface.co/datasets/cometadata/arxiv-funding-statement-extractions
