# cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1

## Resumen

Inkling 2 Mini CT1 es un modelo especializado en extracción de metadatos de financiación científica (funder, awards, award IDs, esquemas y títulos de proyectos) a partir de texto completo de artículos académicos. Lo desarrolla cometadata y se distribuye como un fine-tune de tipo GRPO con recompensa mixta sobre el checkpoint `...-variant`, con adaptación a un formato de salida posicional compacto denominado `ct1` que reduce drásticamente los tokens de sintaxis generados. El modelo cubre 24 idiomas y está pensado para integrarse en el pipeline `funding-entity-extractor`.

La arquitectura es un transformer con núcleo recurrente ("looped core layers") y mezcla de expertos: 128 expertos con `topk=4`, dos pasadas recurrentes y 36 visitas de capa por token, sobre un total de 26.388.641.280 parámetros. La innovación principal es doble: por un lado, el formato de cableado `ct1` comprime la generación unas 3,35 veces respecto a JSON canónico; por otro, el modelo conserva la profundidad recurrente de dos pasadas para mantener robustez ante texto ruidoso de PDF/OCR.

Es relevante ahora porque demuestra que un modelo de extracción de información especializado puede alcanzar un throughput de 474-504 sentencias por segundo en una H200 con un coste de 2,75 dólares por millón de sentencias deduplicadas, manteniendo paridad de F1 con la variante JSON de referencia en los splits limpios multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con núcleo recurrente (looped core layers) y mezcla de expertos (MoE) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | `topk=4` de 128 expertos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mxfp8, fp8 (W8A8 FP8 para la variante base en SM90); GGUF no disponible |
| Idiomas soportados | bg, ca, cs, de, en, es, fr, gl, hu, id, it, ja, ko, ms, nl, pl, pt, ru, sk, sr, tr, uk, vi, zh (24 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 29,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de `cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant`, un transformer con capas centrales recurrentes que se visitan varias veces por token. En esta variante CT1 se mantienen dos pasadas recurrentes (36 visitas de capa por token) y una selección de 4 expertos de 128 por token, lo que reduce el coste computacional frente a la variante de referencia con `topk=8`. El ajuste se realizó con GRPO (Group Relative Policy Optimization) con recompensa mixta, sobre una mezcla de datasets que incluye `funding-entity-extraction-dataset-mix-multi-format-multilingual`, `openalex-fulltext-funding-harvest`, `funding-extraction-artifact-data-mix-grpo-mixed-reward` y `arxiv-funding-statement-extractions`.

La innovación técnica central es el formato de cableado `ct1`, declarado en `wire_codec.json`, que sustituye los objetos JSON con claves repetidas por arrays posicionales biyectivos con el JSON canónico. Según la model card, las claves de campo consumían el 71 % de los tokens generados en el formato JSON estándar; con `ct1` la media baja a 31,6 tokens por sentencia. El checkpoint incluye además soporte de decodificación especulativa (tag `speculative-decoding`) y está empaquetado para vLLM 0.34.1rc1.dev353+g94e09ea83 con cuantización mxfp8.

## Capacidades

- Extracción de entidades de financiación: nombre del financiador, identificadores de award, esquema de financiación y título del proyecto.
- Generación de texto conversacional y extracción de información estructurada en 24 idiomas.
- Salida en formato compacto `ct1` (tuplas posicionales) decodificable de forma biyectiva a JSON canónico.
- Integración con tooling de extracción por lotes mediante `funding-entity-extractor`, que lee `wire_codec.json` y emite columnas JSON y struct de PyArrow.
- Soporte de decodificación especulativa para acelerar la inferencia.
- Procesamiento de texto ruidoso de PDF/OCR gracias a la profundidad recurrente de dos pasadas.
- No se documentan capacidades de visión, audio ni tool calling genérico en la información disponible.

## Casos de uso

- Extracción masiva de financiación en repositorios académicos: procesar lotes de artículos de OpenAlex o arXiv con `funding-entity-extractor` para poblar metadatos de funders y awards; el throughput de 474-504 sentencias por segundo en H200 lo hace viable a escala de millones de documentos.
- Enriquecimiento de bases de datos bibliográficas: normalizar declaraciones de financiación heterogéneas (JATS/XML, PDF, texto plano) a un esquema común de 24 idiomas, con decodificación `ct1` a JSON para su ingesta en pipelines de datos.
- Monitorización de producción científica financiada: detectar qué agencias y programas aparecen en publicaciones de un dominio concreto para informes de política científica, aprovechando la paridad de F1 multilingüe en splits limpios.
- Procesamiento de corpus con OCR degradado: usar la variante de dos pasadas para recuperar Award IDs en pasajes ruidosos, donde la model card reporta +6,46 puntos de F1 frente a la variante `-fast`.
- Construcción de grafos de financiación: extraer relaciones funder-award-proyecto y cargarlas como structs de PyArrow para análisis de redes de colaboración institucional.
- Despliegue de bajo coste en clústeres con vLLM: servir el modelo en contenedores con cuantización mxfp8 y decodificación especulativa para reducir el coste por millón de sentencias a 2,75 dólares en H200.
- Extracción multilingüe en servicios editoriales: procesar declaraciones de financiación en 24 idiomas durante la fase de maquetación de revistas, con validación de parseo del 99,94 %.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput en shard-00000 (10.000 papers, H200) | 11.558 sentencias en 22,90 s de inferencia GPU |
| Sentencias deduplicadas por segundo | 504,63 |
| Sentencias crudas únicas por segundo | 474,02 |
| Tokens de completion por segundo | 16.555 |
| Tasa de parseo correcto | 99,94 % (11.551 de 11.558) |
| Throughput en slice prod_1000 (warm, prefix cache) | 623,22 sentencias/s (420,52 cold raw, 460,10 cold dedup, 99,90 % parse ok) |
| Coste por millón de sentencias deduplicadas | 2,75 USD (vs. 10,63 USD del baseline JSON pre-SM90) |
| Speedup frente a baseline JSON | 4,55x crudo, 3,86x deduplicado |
| Tiempo de inferencia en benchmark v5 (7.698 pasajes, 24 idiomas) | 37,68 s (vs. 140,2 s, 3,72x más rápido) |
| F1 macro frente a variante `-fast` | +1,35 a +1,84 puntos |
| F1 de Award ID en `degraded_openalex/test` | +6,46 puntos frente a `-fast` |
| F1 de Funder en `bare/arxiv_test` | 93,24 % (vs. 93,13 % en `tinker_v5`) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 26,4 mil millones de parámetros y pesos safetensors de 29,7 GB, la inferencia en mxfp8/fp8 requiere del orden de 30-40 GB de VRAM, aunque el dato exacto no se publica.
- GPU recomendadas: NVIDIA H200 (mediciones oficiales de la model card); compatible con vLLM 0.34.1rc1.dev353+g94e09ea83 y kernels SM90.
- GPU de consumo: no se documenta soporte en RTX 4090 ni en GPUs consumer; el tamaño del modelo y la cuantización mxfp8 apuntan a hardware de centro de datos.
- Opciones de despliegue: vLLM (soporte oficial con contenedor fijado), `funding-entity-extractor` como cliente de extracción; llama.cpp, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: 22,90 s para 10.000 papers en una H200; 16.555 tokens de completion por segundo; 623,22 sentencias/s en caliente con prefix caching.

## Comparativa con modelos similares

| Modelo | Parametros | Pasadas / expertos | Formato de salida | Throughput (H200) | Coste / 1M dedup | Licencia |
|---|---|---|---|---|---|---|
| `...-ct1` (este modelo) | 26,4 B | 2 pasadas, 36 visitas, topk=4 de 128 | `ct1` compacto, 31,6 tokens | 474,0 raw / 504,6 dedup stmts/s | 2,75 USD | Apache 2.0 |
| `...-fast` | no disponible | 1 pasada, 24 visitas, topk=4 de 128 | `ct1` compacto, 30,9 tokens | 858,3 raw / 913,7 dedup stmts/s | 1,52 USD | Apache 2.0 |
| `...-variant` | 26,4 B (repo base) | 2 pasadas, 36 visitas, topk=8 de 128 | JSON compacto, 106 tokens | 164,7 raw / 210,5 dedup stmts/s (SM90 W8A8 FP8) | 6,60 USD | Apache 2.0 |

## Limitaciones y advertencias

- Modelo especializado: su rendimiento fuera de la extracción de financiación científica no está documentado y no debe asumirse.
- Riesgo de alucinación en identificadores de award y nombres de funder, especialmente en texto OCR muy degradado; la tasa de parseo del 99,94 % no equivale a exactitud semántica.
- El formato `ct1` requiere decodificación cliente-side mediante `wire_codec.json`; un consumidor que espere JSON directo necesitará la variante `...-variant` o implementar el decodificador.
- La ventana de contexto no se publica, lo que impide planificar pasajes largos sin validación empírica.
- El soporte de despliegue documentado se limita a vLLM con una versión concreta y kernels SM90; otros backends no están verificados.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan cláusulas adicionales sobre datos de entrenamiento ni garantías de no infracción.
- El modelo se publicó con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción fuera del autor.
- Los benchmarks reportados proceden exclusivamente de la model card del autor; no se han verificado de forma independiente.

## Enlaces

- [Hugging Face: cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-ct1)
- [Modelo base: ...-variant](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-variant)
- [Variante rápida: ...-fast](https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-fast)
- [Dataset: funding-entity-extraction-dataset-mix-multi-format-multilingual](https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual)
- [Dataset: openalex-fulltext-funding-harvest](https://huggingface.co/datasets/cometadata/openalex-fulltext-funding-harvest)
- [Dataset: funding-extraction-artifact-data-mix-grpo-mixed-reward](https://huggingface.co/datasets/cometadata/funding-extraction-artifact-data-mix-grpo-mixed-reward)
- [Dataset: arxiv-funding-statement-extractions](https://huggingface.co/datasets/cometadata/arxiv-funding-statement-extractions)
