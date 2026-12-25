# cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-fast

## Resumen

`funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-fast` es un checkpoint de la familia Inkling 2 Mini de cometadata, especializado en extraccion de entidades de financiacion (funder, identificadores de proyecto, enlaces) a partir de texto cientifico en 24 idiomas. Se construye como un finetune de destilacion en una sola pasada (`k=4`, sin modo thinking) sobre el modelo padre `...-multiformat-multilingual`.

El modelo resuelve un problema acotado pero masivo: extraer metadatos de financiacion de corpus de articulos cientificos (arXiv, JATS/XML, agradecimientos estructurados) a escala de corpus, con la relacion coste/rendimiento como criterio principal. Frente al padre de 3 pasadas y modo thinking, este checkpoint reduce la profundidad recurrente de 3 pasadas/48 visitas de capa a 1 pasada/24 visitas y sustituye el JSON verboso por un formato de tuplas compacto (`ct1`) que reduce un 4,73x los tokens generados.

La relevancia actual es operativa: segun su model card, sobre una NVIDIA H200 alcanza 898,66 declaraciones deduplicadas por segundo (844,15 en bruto) y 28.908 tokens de salida por segundo, con un coste de 1,55 dolares por millon de declaraciones frente a 11,26 dolares del padre, manteniendo 90,44% de F1 macro de Funder y 99,99% de arrays validos en el benchmark Pedagogical RL v4 de 7.698 filas y 9 splits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con capas recurrentes por pasadas ("inkling2_loop"); 1 pasada, 24 visitas de capa |
| Parametros totales | no disponible (el tamano del recuento de parametros no esta verificado) |
| Parametros activos | 4 expertos activos de 128 por capa MoE (`topk=4`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8; FP8 (W8A8 para SM90/Hopper); BF16 (referencia no cuantizada) |
| Idiomas soportados | 24: bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors; acompanado de `wire_codec.json` (wire_codec="ct1") |

## Arquitectura y entrenamiento

Arquitectura MoE con conexiones recurrentes ("loop"): el modelo ejecuta una unica pasada con 24 visitas de capa y enruta 4 de 128 expertos por capa, en lugar de las 3 pasadas y 48 visitas con `topk=8` del padre. El checkpoint es una destilacion de una pasada sobre el modelo Pedagogical RL v4 y sustituye la traza nativa de thinking (`reasoning_effort=0.5`) mas salida JSON por el formato de tuplas compacto `ct1` (media de 31,2 tokens por salida frente a 147,9 del padre).

El entrenamiento combina datos de varios repositorios de cometadata: `funding-entity-extraction-dataset-mix-multi-format-multilingual`, `openalex-fulltext-funding-harvest`, `funding-extraction-artifact-data-mix-grpo-mixed-reward` y `arxiv-funding-statement-extractions`. La senal de entrenamiento proviene de RL pedagogico (GRPO con recompensa mixta) heredado del padre, mas la destilacion de formato y profundidad. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset. El checkpoint incluye soporte de decodificacion especulativa (`speculative-decoding`, tag `dspark`) y se ejecuta con vLLM dentro de un contenedor especifico con parches FP8 para SM90.

## Capacidades

- Extraccion de entidades de financiacion en texto cientifico: nombre de financiador (Funder), identificador de proyecto/award, enlaces y titularidad del award.
- Cumplimiento de esquema JSON de 24 idiomas con seis columnas de salida PyArrow (incluye arrays validados al 99,99%).
- Salida en formato de cable compacto `ct1` (tuplas), con el mismo esquema JSON final tras decodificacion.
- Procesamiento multilingue de 24 idiomas, incluyendo espanol, catalan, gallego, portugues, frances, aleman, italiano, japones, coreano y chino.
- Ejecucion en modo no-thinking (`reasoning_effort=0.0`) con prefill directo.
- Compatible con el runner `funding-entity-extractor` sobre vLLM; selecciona automaticamente el codec `ct1` si el directorio contiene `wire_codec.json`.
- Generacion de texto conversacional basica (`pipeline_tag: text-generation`, tag `conversational`), aunque el modelo esta orientado a extraccion.
- No se declara soporte de vision, audio ni tool calling/function calling en la informacion disponible.

## Casos de uso

- **Extraccion masiva de financiacion en corpus de arXiv**: procesar lotes completos de articulos (10.000 papers en 12,86 s de inferencia GPU sobre H200) para poblar bases de datos de metadatos de financiacion; el modelo esta optimizado para este escenario concreto.
- **Enriquecimiento de repositorios bibliograficos**: normalizar agradecimientos en JATS/XML y full text de OpenAlex para identificar financiadores y award IDs, aprovechando el esquema multilingue de 24 idiomas.
- **Control de cumplimiento de agencias de financiacion**: verificar si un conjunto de publicaciones declara correctamente una subvencion concreta, usando el reconocimiento de titularidad del award (71,91% de exactitud reportada).
- **Construccion de grafos de financiacion**: extraer pares financiador-award-enlace de forma automatizada para analisis bibliometrico a escala de millares de documentos por minuto.
- **Pipelines de produccion en vLLM**: desplegar el checkpoint en el contenedor vLLM fijado (0.34.1rc1.dev353+g94e09ea83) con parches FP8 SM90 para extraccion continua con prefix caching (956,96 declaraciones/s en caliente en el conjunto `prod_1000`).
- **Procesamiento de agradecimientos de tesis y premios**: documentos con secciones de agradecimiento estructuradas en cualquiera de los 24 idiomas soportados, con salida JSON limpia lista para ingesta.
- **Auditoria de bajo coste**: cuando el coste por millon de declaraciones es critico (1,55 USD/1M frente a 11,26 USD/1M del padre), este checkpoint permite pasar un corpus completo sin reescribir el pipeline existente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Funder F1 (`frozen5`, macro) | 90,44% |
| Unicode Funder F1 (`topup3`) | 90,57% |
| Exactitud de titularidad de award | 71,91% |
| Link F1 | 77,01% |
| Arrays validos de esquema | 99,99% |
| Fugas de informacion privilegiada | 0 |
| Throughput en 1x H200 | 844,15 stmts/s en bruto / 898,66 dedup; 956,96 dedup/s en caliente con prefix caching |
| Tokens de salida por segundo | 28.908 |
| Tiempo de inferencia GPU (10.000 papers) | 12,86 s |
| Coste por 1M declaraciones dedup | 1,55 USD |
| Mejora frente a la variante GRPO `-fast` | +1,76 puntos Funder F1 `frozen5`, +22,55 puntos exactitud de titularidad |

| Metrica de comparacion | Este modelo (1p/k4) | Padre (3p/k8) | Variante ct1 (2p/k4) |
|---|---:|---:|---:|
| Pasadas / visitas | 1 pasada / 24 | 3 pasadas / 48 | 2 pasadas / 36 |
| Tokens medios de salida | 31,2 (`ct1`) | 147,9 (thinking + JSON) | 31,2 (`ct1`) |
| Throughput dedup (1x H200) | 898,7 stmts/s | 123,4 stmts/s | 547,3 stmts/s |
| Coste / 1M declaraciones | 1,55 USD | 11,26 USD | 2,54 USD |

En los splits `bare/arxiv_test`, `bare/test`, `degraded/test`, `topup_multilingual/bare_test`, `topup_multilingual/with_context_test` y `award_ownership` de un solo titular, este checkpoint iguala al modelo BF16 sin cuantizar `tinker_prl_v4` dentro del intervalo de confianza bootstrap emparejado del 95%.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el tamano del repo es de 29,7 GB; no se indica el recuento real de parametros).
- GPU recomendadas: la model card solo menciona NVIDIA Hopper (H200, SM90) con parches W8A8 FP8; no se documentan requisitos para otras GPU.
- Encaje en GPU consumer: no disponible; no hay estimaciones de VRAM por cuantizacion.
- Opciones de despliegue: vLLM en contenedor `0.34.1rc1.dev353+g94e09ea83` con parches FP8 SM90; runner `funding-entity-extractor`; decodificacion especulativa (`dspark`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 12,86 s de inferencia GPU para 10.000 papers (898,66 stmts/s dedup; 844,15 stmts/s en bruto; 28.908 tokens/s) en 1x H200; 956,96 stmts/s en caliente con prefix caching en la porcion `prod_1000`.

## Comparativa con modelos similares

| Modelo | Pasadas / expertos | Salida | Throughput dedup | Coste / 1M stmts | Licencia |
|---|---|---:|---:|---:|---|
| Este modelo (`-fast`) | 1 / `topk=4` de 128 | `ct1`, 31,2 tokens | 898,7 stmts/s | 1,55 USD | Apache 2.0 |
| `funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-ct1` | 2 / `topk=4` de 128 | `ct1`, 31,2 tokens | 547,3 stmts/s | 2,54 USD | Apache 2.0 |
| `funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual` (padre) | 3 / `topk=8` de 128 | Thinking + JSON, 147,9 tokens | 123,4 stmts/s | 11,26 USD | Apache 2.0 |
| `funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast` | 1 | no detallado | no disponible | no disponible | no disponible |

Frente a la variante `-fast` de GRPO, este checkpoint supera en +1,76 puntos de F1 macro de Funder (`frozen5`) y +22,55 puntos de exactitud de titularidad del award. Frente a alternativas de extraccion de financiacion fuera de la familia Inkling, no se aportan datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Esta optimizado para entradas limpias (declaraciones de financiacion, secciones JATS/XML y agradecimientos estructurados); para OCR muy degradado o atribuciones densas con multiples financiadores se recomienda la variante `-ct1` (2 pasadas) o el padre de 3 pasadas.
- El formato de salida `ct1` es especifico del runner `funding-entity-extractor`; fuera de ese pipeline no se garantiza la decodificacion directa a JSON sin implementar el codec.
- La extraccion de información tiene riesgo de alucinacion en identificadores de award y enlaces; la model card reporta 77,01% de Link F1 y 71,91% de exactitud de titularidad, valores que dejan margen de error en campos criticos.
- No se han publicado datos sobre sesgos por idioma ni sobre degradacion en lenguas de menor representacion (por ejemplo, sr, sk, gl, ca).
- La licencia Apache 2.0 permite uso comercial, pero no se documentan terminos adicionales ni requisitos de atribucion especificos mas alla de los de la propia licencia.
- El rendimiento reportado depende de un contenedor vLLM concreto con parches FP8 SM90; disparidades en version de vLLM o en el hardware pueden alterar los numeros.
- No hay informacion sobre longitud de contexto maxima ni sobre comportamiento en documentos muy extensos.
- El modelo se distribuye con `reasoning_effort=0.0`; no ofrece trazas de razonamiento explicito para auditoria (conviene el padre si se requiere justificar cada extraccion).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-fast
- Modelo base (padre): https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual
- Variante ct1 (2 pasadas): https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-pedagogical-rl-multiformat-multilingual-ct1
- Variante GRPO `-fast`: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast
- Dataset: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Dataset: https://huggingface.co/datasets/cometadata/openalex-fulltext-funding-harvest
- Dataset: https://huggingface.co/datasets/cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward
- Dataset: https://huggingface.co/datasets/cometadata/arxiv-funding-statement-extractions
- Otros enlaces (paper, blog, repositorio del runner): no disponibles en la informacion proporcionada.
