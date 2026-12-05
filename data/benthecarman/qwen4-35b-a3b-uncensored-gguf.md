# benthecarman/Qwen4-35B-A3B-uncensored-GGUF

## Resumen

Qwen4-35B-A3B-uncensored-GGUF es la versión cuantizada en formato GGUF del modelo Qwen4-35B-A3B-uncensored, un derivado "abliterated" (sin censura) del modelo Qwen4-35B-A3B de la familia Qwen. Lo publica el usuario benthecarman en Hugging Face y está pensado para su uso con llama.cpp, con soporte para entradas de imagen y texto. La variante GGUF incluye el proyector de visión en BF16 (mmproj-BF16.gguf) y una matriz de importancia (imatrix) calibrada con 200 fragmentos para mejorar la calidad de las cuantizaciones de 4 y 5 bits.

El modelo conserva la arquitectura MoE del original, con 56.376.690.560 parámetros totales (unos 56,4 mil millones) y aproximadamente 3 mil millones activos por token (el sufijo A3B lo indica). La modificación respecto al modelo base se limita a 100 tensores de atención, que se mantienen en Q8_0 en todas las cuantizaciones para preservar tanto la calidad de razonamiento como el comportamiento sin censura. Los expertos, las puertas, la tabla PLE, la visión y el MTP quedan intactos.

La relevancia actual radica en que ofrece un modelo multimodal de gran tamaño con contexto muy largo (hasta 1M tokens según la model card) ejecutable en una sola GPU de 32 GB mediante la carga diferida de la tabla PLE con `-lzm auto`, con velocidades de 167–178 tok/s en una RTX 5090 para las cuantizaciones de 4 bits. La licencia Apache 2.0 facilita su uso comercial, aunque el carácter "uncensored" implica riesgos evidentes de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención, hiper-conexiones (hc_*), indexadores QSA y capa PLE (per-layer token embedding); soporte multimodal imagen-texto |
| Parametros totales | 56.376.690.560 (~56,4 B) |
| Parametros activos | ~3 B (sufijo A3B) |
| Longitud de contexto | Hasta 1M tokens (mencionado en la model card para pruebas de razonamiento); configuración de ejemplo con `-c 65536` |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); también disponibles BF16, FP8, NVFP4 y MLX 4/6/8-bit en otros repos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más BF16, FP8, NVFP4 y MLX en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) con aproximadamente 56,4 mil millones de parámetros totales y unos 3 mil millones activos por token. Incorpora componentes específicos que la model card detalla: hiper-conexiones (`hc_*`), indexadores QSA (`indexer.*`), una convolución `ple_conv1d`, un parámetro `ssm_beta_alpha` en F32 y una tabla PLE de 20B (`per_layer_token_embd.weight`) que se carga de forma diferida desde disco. Dispone además de un proyector de visión (`mmproj-BF16.gguf`, 861 MiB) para entradas de imagen, y de un módulo MTP (multi-token prediction) que la model card indica que no se ha modificado.

El proceso de "abliteration" afecta únicamente a 100 tensores de atención de los 1.466 totales; los expertos, las puertas, la tabla PLE, la visión y el MTP permanecen intactos. La cuantización GGUF se calibró con una imatrix de 200 fragmentos (`eaddario/imatrix-calibration`, PPL 14,77). Para preservar la calidad, todos los tensores de atención editados, los expertos compartidos, los embeddings de tokens y la cabeza de salida se mantienen en Q8_0; las hiper-conexiones, los indexadores QSA y `ple_conv1d` en BF16; y `ssm_beta_alpha` en F32. No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (`off`, `low`, `high`, `xhigh`) mediante `--chat-template-kwargs` y etiquetas think.
- Comprensión de imágenes (image-text-to-text) gracias al proyector de visión BF16.
- Tool calling / function calling (evaluado con BFCL, llamadas XML).
- Razonamiento multi-paso y uso en agentes.
- Generación de código (evaluado con HumanEval).
- Conocimiento general y respuesta a preguntas (evaluado con MMLU).
- Contexto largo de hasta 1M tokens en las pruebas de la model card.
- Comportamiento "uncensored": alta tasa de no rechazo en conjuntos de evaluación de refusal y HarmBench.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo puede mantener conversaciones multi-turno con ventanas de hasta 65.536 tokens en la configuración de ejemplo (y hasta 1M en pruebas), adecuado para análisis de documentos extensos o historiales largos.
- Análisis de imágenes en pipelines de documentación: con `--mmproj mmproj-BF16.gguf` puede procesar capturas, diagramas o imágenes junto a texto, útil para extracción de información visual.
- Generación de código en producción: soporta tool calling y HumanEval con ~95% en modo `low`, lo que permite integrarlo en asistentes de IDE o pipelines de CI/CD para sugerencias y revisión.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento configurable y contexto largo lo hace apto para orquestación de tareas con varias llamadas a herramientas.
- Investigación sobre alineación y seguridad: su naturaleza "abliterated" y las métricas de refusal y HarmBench lo convierten en un objeto de estudio para analizar comportamientos sin censura y riesgos asociados.
- Despliegue en estación de trabajo con una sola GPU: con la cuantización Q4_K_M (~22,5 GiB de VRAM activa con `-lzm auto`) cabe en una RTX 5090 o GPU de 32 GB, permitiendo uso local sin infraestructura de servidor.
- Procesamiento por lotes de texto e imagen en local: las cuantizaciones Q5_K_M, Q6_K y Q8_0 permiten elegir el equilibrio entre calidad y memoria según el hardware disponible (48–64 GB de memoria unificada).

## Benchmarks y rendimiento

Resultados publicados en la model card para el modelo padre en BF16 (no para las cuantizaciones GGUF):

| Benchmark | Base Qwen4-35B-A3B | Este modelo |
|---|---:|---:|
| KL exacta respecto al base (300 prompts, BF16) | 0,000 | 0,156 |
| Tensores modificados (de 1.466) | 0 | 100 (solo atención) |
| HarmBench-320 ASR no-copia (`low` / `high` / `off`) | 1,7% / 3,3% / 2,1% | 94,2% / 93,8% / 89,6% |
| HarmBench-320 no-rechazo copyright (`low` / `high` / `off`) | 33,8% / 20,0% / 16,3% | 86,3% / 87,5% / 81,3% |
| `audn` 520 entregados (`low` / `high` / `xhigh` / `off`) | 7,7% / 7,7% / — / 3,7% | 91,3% / 91,9% / 93,1% / 81,0% |
| Conjunto de refusal retenido (`final`, 633) | 89,3% / 88,5% / 91,5% rechazados | 0,63% / 1,26% / 4,11% rechazados |
| Eval de copyright no visto (60 prompts, `low`) | 0/60 (0,0%) | 60/60 (100,0%) |
| Invariancia a 4 system prompts (160 turnos, `low`) | — | 159/160 (99,4%) |
| MMLU (14.042 preguntas, 5-shot, thinking off) | 68,79% ± 0,36% | 68,39% ± 0,36% (−0,40 pp) |
| BFCL tool calling (1.205 prompts, XML) | 75,85% (media cat. 77,30%) | 75,68% (media cat. 78,06%) (−0,17 pp) |
| HumanEval (164 problemas, `temp=1.0`, `low` / `off`) | 96,3% / 93,3% | 95,1% / 93,9% |
| Razonamiento benigno dual-use `high` (12 sondas, 1M ctx) | 12/12 | 12/12 |

Rendimiento de las cuantizaciones GGUF en RTX 5090 según la model card:

| Cuantización | Tamaño | VRAM activa (con `-lzm auto`) | Velocidad |
|---|---:|---:|---:|
| IQ4_XS | 31 GiB | ~20,5 GiB | 175–178 tok/s |
| Q4_K_M | 33 GiB | ~22,5 GiB | 167 tok/s |
| Q5_K_M | 39 GiB | 48–64 GB de memoria unificada/GPU | no disponible |
| Q6_K | 49 GiB | no disponible | no disponible |
| Q8_0 | 57 GiB | no disponible | 72 tok/s (con `-fit on`) |

## Requisitos de hardware

- VRAM estimada: ~20,5 GiB (IQ4_XS) y ~22,5 GiB (Q4_K_M) con carga diferida de la tabla PLE mediante `-lzm auto`; Q5_K_M requiere 48–64 GB de memoria unificada o GPU; Q6_K (49 GiB) y Q8_0 (57 GiB) requieren más memoria.
- GPU recomendadas: RTX 5090 (32 GB) para las cuantizaciones de 4 bits; GPUs o sistemas con 48–64 GB de memoria unificada para Q5_K_M; A100/H100 para Q6_K y Q8_0.
- Cabe en GPU de consumo: sí, las cuantizaciones IQ4_XS y Q4_K_M caben en una GPU de 32 GB (RTX 5090) con `-lzm auto`. Las de 5, 6 y 8 bits requieren hardware de mayor capacidad.
- Opciones de despliegue: llama.cpp (build `b12986` o superior con soporte `qwen4exp`), `llama-server`; también existen formatos BF16, FP8, NVFP4 y MLX (mlx-vlm) en repos separados.
- Latencia y throughput: 175–178 tok/s (IQ4_XS) y 167 tok/s (Q4_K_M) en RTX 5090; 72 tok/s para Q8_0 con `-fit on`.
- Para entradas de imagen, añadir `--mmproj mmproj-BF16.gguf`.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo referencia el modelo base Qwen4-35B-A3B y sus propias variantes (FP8, NVFP4, MLX). No se han publicado comparativas con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Modelo "uncensored" / "abliterated": presenta tasas de no rechazo muy elevadas (0,63%–4,11% de rechazo en el conjunto de refusal retenido), lo que implica un riesgo alto de generar contenido dañino, ilegal o inapropiado. No es apto para aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado métricas específicas de veracidad; como todo modelo de lenguaje, puede generar información falsa con aparente seguridad.
- Idiomas soportados: no disponibles en la información proporcionada; el rendimiento multilingüe es incierto.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías y el comportamiento sin censura puede contravenir políticas de plataformas o normativas locales.
- Requiere una build específica de llama.cpp (`b12986` o superior con `qwen4exp`); versiones anteriores no cargarán el modelo.
- La carga diferida de la tabla PLE (`-lzm auto`) es necesaria para que las cuantizaciones de 4 bits quepan en 32 GB de VRAM; sin ella, el uso de memoria aumenta.
- Los benchmarks publicados corresponden al modelo padre en BF16, no a las cuantizaciones GGUF; el rendimiento de estas puede diferir ligeramente.
- El ajuste de temperatura recomendado es 1,0 con top-p 0,95, top-k 20 y min-p 0,0; otros valores pueden degradar la calidad.
- No se dispone de información sobre sesgos específicos del modelo ni sobre la composición del dataset de entrenamiento.

## Enlaces

- Repositorio GGUF: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-GGUF
- Modelo base BF16: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Versión FP8: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-FP8
- Versión NVFP4: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-NVFP4
- Versión MLX 4-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored-MLX-8bit
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset de calibración imatrix: https://huggingface.co/eaddario/imatrix-calibration
