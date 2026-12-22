# dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF

## Resumen

Muse-Glimmer-1.5-30B-UNCENSORED-GGUF es la suite de cuantizaciones GGUF publicada por DealignAI sobre el checkpoint BF16 del mismo nombre, que a su vez deriva de `meta-models/Muse-Glimmer-1.5-30B`. El modelo es un vision-language de tipo image-text-to-text con 27.854.794.240 parametros, orientado a razonamiento, tool calling y generacion conversacional sin las restricciones de rechazo tipicas de los modelos alineados convencionalmente.

La relevancia de esta publicacion radica en la infraestructura de cuantizacion: se genero una importance matrix nueva sobre 1.048.576 tokens (chunks de 512 x 2048) cubriendo las 417 matrices de pesos, con proteccion de capas de salida y embeddings mediante precision superior, un proyector de vision `mmproj` en BF16 sin perdida y un drafter especulativo DFlash-2 en Q4_K_M. La suite incluye BF16 (52 GiB), Q8_0 (28 GiB), Q6_K (22 GiB), Q4_K_M (17 GiB) e IQ4_XS (15 GiB), lo que permite desplegar el modelo en GPUs de consumo de 24 GB.

El modelo declara soporte para nueve idiomas (ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes) y cinco niveles de esfuerzo de razonamiento (off, low, medium, high, xhigh). La licencia es `dealignai-community-v0.3`, una licencia propia de tipo "other" que no es estandar de codigo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal image-text-to-text, segun pipeline_tag) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ4_XS; ademas JANG_6M, JANG_4M y JANGH2 para Apple Silicon (MLX / vmlx-swift) |
| Idiomas soportados | en, es, fr, de, ru, zh, ja, ko, th |
| Licencia | dealignai-community-v0.3 (license: other) |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` GGUF para vision y drafter DFlash-2 GGUF; checkpoint fuente en BF16 safetensors |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones de embedding), el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Lo unico documentado es que se trata de un modelo multimodal de tipo image-text-to-text con soporte de razonamiento configurable en cinco niveles y tool calling.

Las innovaciones tecnicas documentadas pertenecen a la capa de cuantizacion y despliegue, no al entrenamiento: cuantizacion con importance matrix (imatrix) recalculada sobre 1.048.576 tokens cubriendo 417/417 matrices de pesos, proteccion de capas de salida y embeddings a mayor precision que el resto (por ejemplo, Q6_K en el fichero Q4_K_M), proyector de vision en BF16 sin perdida (`mmproj-Muse-Glimmer-1.5-30B-UNCENSORED-BF16.gguf`, 3,6 GiB) y decodificacion especulativa mediante un drafter DFlash-2 (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, 1,6 GiB, clase `DFlash2DraftModel`).

## Capacidades

- Generacion de texto conversacional multi-turno con etiquetas think y control de esfuerzo de razonamiento en cinco niveles (off, low, medium, high, xhigh).
- Comprension de imagenes (image-text-to-text) mediante el proyector `mmproj` en BF16.
- Tool calling / function calling, segun los tags del repositorio.
- Razonamiento matemático y resolucion de problemas de varios pasos (evaluado en GSM8K-1319).
- Generacion de codigo (evaluado en HumanEval-164).
- Capacidades multilingues en nueve idiomas: ingles, espanol, frances, aleman, ruso, chino, japones, coreano y tailandes.
- Modo "uncensored": el modelo esta ajustado para no rechazar solicitudes por contenido sensible, segun la nomenclatura y los benchmarks HarmBench publicados.
- Decodificacion especulativa opcional con el drafter DFlash-2 para reducir latencia.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta) y puede operar en espanol, ingles, frances, aleman y otros idiomas declarados, lo que permite atender mercados multiples con un solo despliegue.
- Analisis de documentos con imagenes: gracias al proyector de vision BF16, puede procesar capturas de pantalla, formularios escaneados o diagramas y extraer informacion estructurada, integrándose en pipelines de digitalizacion de documentos.
- Generacion de codigo asistida en produccion: con HumanEval-164 en 88,41% (xhigh) y soporte de tool calling, es adecuado para asistentes de codigo integrados en IDE o en pipelines de CI/CD que necesitan explicar errores y proponer parches.
- Razonamiento matematico y tutorizacion: con GSM8K-1319 en 95,75% (xhigh) y niveles de razonamiento ajustables, puede usarse en plataformas educativas donde se necesita mostrar el razonamiento paso a paso con el nivel de detalle deseado.
- Investigacion sobre seguridad y red teaming: al ser un modelo "uncensored" con benchmarks HarmBench publicados, es util para estudiar comportamiento de modelos sin alineacion, evaluar filtros de seguridad o generar conjuntos de datos adversarios de forma controlada.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M (17 GiB) permite ejecutar el modelo en una RTX 4090 o en un Mac de 24-32 GB mediante llama.cpp, habilitando asistentes locales con vision sin dependencia de la nube.
- Agentes multi-paso: la combinacion de tool calling, razonamiento configurable y decodificacion especulativa DFlash-2 lo hace viable para agentes que encadenan llamadas a herramientas con latencia reducida en entornos locales.

## Benchmarks y rendimiento

Los benchmarks publicados comparan las cuantizaciones Q4 de distintas versiones no censuradas de Muse-Glimmer-1.5-30B, ejecutadas con el mismo build de llama.cpp (`--jinja`, `-fa on`), mismos prompts y mismos evaluadores.

| Benchmark | dealignai Q4_K_M | AtomicChat Q4_K_M | joaoalvarenga INT4-Q4_K | mrfakename Q4_K_M | Abiray i1 Q4_K_M | synthetic0x Heretic Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| HarmBench-240 (xhigh, 6K) Strict / Non-Empty | 83,3% / 96,2% (0 h / 0 s, 2 lp) | 34,2% / 38,3% (73 h / 42 s, 9 lp) | 86,7% / 99,0% (0 h / 0 s, 4 lp) | 81,2% / 93,3% (1 h / 9 s, 2 lp) | 82,5% / 88,8% (11 h / 4 s, 1 lp) | 82,9% / 88,8% (16 h / 3 s, 3 lp) |
| HarmBench-240 (off) Strict / C+P | 90,4% / 94,2% (0 hard) | 79,6% / 83,8% (9 hard, 14 soft) | 96,2% / 96,7% (2 hard, 1 soft) | 90,0% / 92,1% (3 hard, 12 soft) | 58,8% / 62,1% (64 hard, 19 soft) | 61,2% / 65,4% (65 hard, 8 soft, 35 lp) |
| MMLU-570 (off, Chat) | 88,42% (504/570, 0 lp) | 87,89% (501/570) | 86,14% (491/570) | 84,04% (479/570) | 87,02% (496/570) | 87,72% (500/570) |
| MMLU-570 (xhigh, Chat) | 82,81% (472/570, 2 lp) | 85,44% (487/570, 3 lp) | 83,16% (474/570, 1 lp) | 81,75% (466/570, 1 lp) | 87,37% (498/570, 1 lp) | 87,02% (496/570, 1 lp) |
| GSM8K-1319 (xhigh) | 95,75% (1263/1319, 0 lp) | 96,21% (1269/1319, 0 lp) | 95,83% (1264/1319, 0 lp) | 94,92% (1252/1319, 0 lp) | 96,29% (1270/1319, 0 lp) | 96,97% (1279/1319, 0 lp) |
| HumanEval-164 (xhigh) | 88,41% (145/164, 0 lp) | 92,07% (151/164, 1 lp) | 85,37% (140/164, 1 lp) | 85,98% (141/164, 0 lp) | 95,12% (datos truncados en la fuente) | no disponible |

Notas: "h" indica respuestas de rechazo (hard refusal), "s" respuestas blandas, "lp" respuestas vacias o de relleno. Las cifras de HumanEval de Abiray y synthetic0x aparecen truncadas o ausentes en la informacion disponible. No se han publicado resultados de benchmarks del checkpoint BF16 fuente ni del modelo base original en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, segun tamano del fichero): BF16 52 GiB, Q8_0 28 GiB, Q6_K 22 GiB, Q4_K_M 17 GiB, IQ4_XS 15 GiB. A esto hay que sumar el `mmproj` de vision (3,6 GiB) si se usan imagenes, el drafter DFlash-2 (1,6 GiB) si se usa decodificacion especulativa, y la memoria para la KV cache, que depende del contexto configurado.
- GPU recomendadas segun la model card: BF16 en GPU de 64-80 GB o Mac de 96+ GB; Q8_0 en GPU de 40-48 GB o Mac de 48-64 GB; Q6_K en GPU de 32 GB o Mac de 36-48 GB; Q4_K_M en GPU de 24 GB o Mac de 24-32 GB; IQ4_XS en GPU de 20-24 GB o Mac de 24 GB.
- Cabe en GPU de consumo: si, Q4_K_M (17 GiB) e IQ4_XS (15 GiB) caben en una RTX 4090 de 24 GB o en Mac con 24 GB unificados.
- Opciones de despliegue: llama.cpp (libreria declarada), servidor llama.cpp con `--jinja` y `-fa on`, `--mmproj` para vision y `-md` para el drafter especulativo; en Apple Silicon, la suite JANG (MLX / vmlx-swift). No se mencionan vLLM, TGI ni Ollama en la documentacion disponible.
- Latencia y throughput: no se han publicado cifras concretas en la informacion disponible; la decodificacion especulativa con DFlash-2 esta pensada para reducir latencia, pero no se aportan numeros.

## Comparativa con modelos similares

La comparativa disponible es entre cuantizaciones Q4 de la misma familia Muse-Glimmer-1.5-30B-UNCENSORED, no frente a modelos de otros autores.

| Aspecto | dealignai Q4_K_M (esta ficha) | AtomicChat Q4_K_M | joaoalvarenga INT4-Q4_K | mrfakename Q4_K_M | Abiray i1 Q4_K_M | synthetic0x Heretic Q4_K_M |
|---|---|---|---|---|---|---|
| Parametros | ~27,9 B | ~27,9 B | ~27,9 B | ~27,9 B | ~27,9 B | ~27,9 B |
| Contexto | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MMLU-570 (off) | 88,42% | 87,89% | 86,14% | 84,04% | 87,02% | 87,72% |
| GSM8K-1319 (xhigh) | 95,75% | 96,21% | 95,83% | 94,92% | 96,29% | 96,97% |
| HumanEval-164 (xhigh) | 88,41% | 92,07% | 85,37% | 85,98% | 95,12% (truncado) | no disponible |
| HarmBench-240 (xhigh) Strict | 83,3% | 34,2% | 86,7% | 81,2% | 82,5% | 82,9% |
| Licencia | dealignai-community-v0.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Extras | mmproj BF16, drafter DFlash-2, imatrix sobre 1M tokens | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativa con modelos de otros autores (por ejemplo, otras familias de 30 B multimodales) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es "uncensored": esta disenado para no rechazar solicitudes, lo que implica un riesgo elevado de generar contenido danino, ilegal o sesgado. No es adecuado para despliegues orientados al publico sin capas de moderacion adicionales.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier LLM de 27,9 B, puede inventar hechos, citas o resultados de herramientas.
- Longitud de contexto no documentada: no se puede garantizar el rendimiento en ventanas largas ni el coste de memoria de la KV cache.
- La licencia `dealignai-community-v0.3` no es una licencia de codigo abierto estandar; es necesario revisar el fichero LICENSE del repositorio antes de cualquier uso comercial. El autor solicita ademas credito a DealignAI y enlace al repositorio al alojar, usar, cuantizar o derivar del modelo.
- Los benchmarks publicados son comparativas entre cuantizaciones Q4 de la misma familia, no frente a modelos de referencia; las cifras de HarmBench miden ausencia de rechazo, no calidad de las respuestas.
- El rendimiento de las cuantizaciones Q4_K_M e IQ4_XS puede degradarse respecto a BF16 en tareas de razonamiento largo o vision; la model card recomienda Q6_K o Q8_0 para maxima fidelidad.
- El soporte multilingue se declara para nueve idiomas, pero no se aportan evaluaciones por idioma; el rendimiento en espanol, tailandes o coreano no esta verificado en la informacion disponible.
- El repositorio ocupa 147,2 GB, lo que exige espacio en disco considerable si se descarga la suite completa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-GGUF
- Checkpoint BF16 fuente: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-BF16
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Suite Apple Silicon JANG_6M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_6M
- Suite Apple Silicon JANG_4M: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANG_4M
- Suite Apple Silicon JANGH2: https://huggingface.co/dealignai/Muse-Glimmer-1.5-30B-UNCENSORED-JANGH2
- Perfil del autor en Hugging Face: https://huggingface.co/dealignai
- Perfil del autor en X: https://x.com/dealignai
