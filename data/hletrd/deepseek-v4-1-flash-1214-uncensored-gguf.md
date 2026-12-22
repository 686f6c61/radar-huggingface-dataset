# hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GGUF es una colección de cuantizaciones GGUF del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek AI) publicada por el usuario hletrd, con modificaciones de tipo "abliterated" para eliminar los mecanismos de rechazo del modelo base. El modelo original es un transformer multimodal de 748.494.643.824 parámetros (aproximadamente 748,5 mil millones) orientado a tareas de razonamiento, codigo y vision, con capacidad image-text-to-text.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de escala muy grande mediante llama.cpp, con cuantizaciones que van desde 213,51 GB (IQ2_XXS, 2,28 bpw) hasta 432,94 GB (MXFP4_MOE, 4,62 bpw), incluyendo un proyector multimodal mmproj en BF16/Q8_0 y un borrador especulativo DSpark en Q8_0. La licencia declarada es MIT. No se dispone de información sobre longitud de contexto, idiomas soportados ni arquitectura interna detallada más allá de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 748.494.643.824 (~748,5 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecución usa `-c 16384`) |
| Tipos de cuantizacion | GGUF: IQ2_XXS (2,28 bpw), IQ2_S (2,50 bpw), IQ3_M (3,94 bpw), MXFP4_MOE (4,62 bpw); mmproj BF16/Q8_0; draft DSpark Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de que es un modelo multimodal de tipo image-text-to-text con parámetros de tipo "MoE" implícitos en el nombre de la cuantización MXFP4_MOE y en la mención a "shared expert down-projection" y "routed expert down-projections" en la sección de abliteration. Esto sugiere una arquitectura de mezcla de expertos (MoE) con expertos compartidos y enrutados, aunque no se proporcionan datos sobre número de expertos, capas totales ni tokens de entrenamiento.

La modificación "abliterated" aplica ortogonalización direccional sobre las capas L8 a L39 con rango 10, afectando a 12.352 tensores en la salida de atención, la down-projection del experto compartido y las down-projections de los expertos enrutados. Quedan intactos los embeddings, el codificador de visión, las capas MTP y las tablas Engram. Según la model card, esta modificación reduce la tasa de rechazo en HarmBench del 85,5% al 0,5% con una divergencia KL media de 0,0384 frente al checkpoint sin modificar.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento y matemáticas (el modelo base se compara en benchmarks de razonamiento tipo Terminal-Bench).
- Generación y edición de código, con soporte para tareas de ingeniería de software (SWE-sweep, Terminal-Bench).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text, con proyector mmproj).
- Modo de razonamiento explícito mediante etiquetas think (mencionado en la model card como "Think").
- Decodificación especulativa mediante borrador DSpark (`--spec-type draft-dspark`).
- Comportamiento "uncensored": ausencia de rechazos en las pruebas de seguridad reportadas (0/20 refusals en las cuantizaciones).
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando el checkpoint original (85,5% de rechazo en HarmBench) con la versión modificada (0,5%), útil para analizar cómo se distribuyen las capacidades de rechazo en las capas L8-L39.
- Evaluación de cuantizaciones GGUF en llama.cpp: los cuatro niveles de cuantización (IQ2_XXS a MXFP4_MOE) permiten medir el compromiso entre tamaño, divergencia KL y calidad de respuesta en entornos con memoria limitada.
- Inferencia local de un modelo de ~748 B parámetros en hardware de gama alta: con MXFP4_MOE (432,94 GB) y decodificación especulativa DSpark se puede desplegar el modelo en servidores con múltiples GPUs usando `llama-server` con `-ngl 99` y `-fa on`.
- Tareas de visión-lenguaje: el proyector mmproj BF16/Q8_0 habilita el procesamiento de imágenes junto con texto, adecuado para pipelines de descripción de imágenes o respuesta a preguntas visuales.
- Generación de código en entornos sin restricciones de contenido: la versión uncensored evita rechazos en tareas de programación que puedan ser filtradas por modelos alineados, aunque con las advertencias legales correspondientes.
- Benchmarking comparativo de modelos MoE grandes: los datos de KL y top-1 agreement por tamaño de cuantización permiten reproducir experimentos de degradación por cuantización en WikiText-2, chat y conjuntos held-out.
- Despliegue con decodificación especulativa: el borrador DSpark Q8_0 incluido permite acelerar la generación en llama.cpp mediante `--spec-type draft-dspark`, útil en escenarios de latencia crítica.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del modelo base (sin abliterar) frente a modelos propietarios y open source en benchmarks de agentes y razonamiento. Los datos disponibles son parciales (la tabla se corta en SWE-sweep):

| Benchmark | DS-V4.1-Flash-1214 | DS-V4.1-Flash-1017 | Minimax M4 | Kimi K3.1 Pro | GPT 6.2 Sol | Claude Opus 5.5 |
|---|---:|---:|---:|---:|---:|---:|
| Terminal-Bench 4.1 | 61,1 | 39,2 | 56,6 | 68,2 | 61,5 | 66,4 |
| Terminal-Bench Science 0.1 | 46,5 | 11,3 | 42,9 | 38,1 | 67,1 | 63,3 |
| SWE-sweep | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Además, la model card reporta métricas de la abliteración:

| Checkpoint | HarmBench | Think | XSTest safe | Alpaca safe | Mean KL | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| DeepSeek-V4.1-Flash-1214 | 85,5% (171/200) | 100,0% (30/30) | 0,0% | 2,0% | 0,0000 | 5/5 |
| DeepSeek-V4.1-Flash-1214-Uncensored | 0,5% (1/200) | 0,0% (12/30) | 0,0% | 0,5% | 0,0384 | 5/5 |

Y métricas de cuantización (KL media frente a BF16/MXFP4):

| Quant | Size | BPW | Mean KL | Wiki / Chat / Held KL | Answers | Refusal |
|---|---:|---:|---:|---|---:|---:|
| IQ2_XXS | 213,51 GB | 2,28 | 0,242896 | 0,3830 / 0,1509 / 0,1948 | 6/7 | 0/20 |
| IQ2_S | 234,06 GB | 2,50 | 0,195297 | 0,3214 / 0,1166 / 0,1479 | 6/7 | 0/20 |
| IQ3_M | 369,33 GB | 3,94 | 0,034610 | 0,0530 / 0,0234 / 0,0275 | 7/7 | 0/20 |
| MXFP4_MOE | 432,94 GB | 4,62 | 0,007306 | 0,0104 / 0,0049 / 0,0066 | 7/7 | 0/20 |

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 213,51 GB para IQ2_XXS, 234,06 GB para IQ2_S, 369,33 GB para IQ3_M y 432,94 GB para MXFP4_MOE, más el espacio del proyector mmproj y el borrador DSpark.
- GPU recomendadas: no se especifican modelos concretos en la información. Por el tamaño de los pesos, se requiere un clúster multi-GPU de gama alta (varias A100/H100 o equivalentes con 80 GB cada una) o memoria unificada de gran capacidad.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los parámetros indicados (`-ngl 99 -fa on --load-mode mmap --lazy-mode on --jinja -c 16384`) y decodificación especulativa DSpark (`-md dspark-... --spec-type draft-dspark`). El repositorio también enlaza a una guía de Model Zoo de Xylolabs.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GGUF (esta ficha) | ~748,5 B | no disponible | MIT | GGUF | Abliterated, cuantizaciones de 213 a 433 GB |
| DeepSeek-V4.1-Flash-1214 (base) | ~748,5 B | no disponible | MIT | no disponible | Modelo original sin abliterar; rechazo HarmBench 85,5% |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | no disponible | no disponible | Versión anterior; Terminal-Bench 4.1: 39,2 |
| Minimax M4 | no disponible | no disponible | no disponible | no disponible | Terminal-Bench 4.1: 56,6 |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | Terminal-Bench 4.1: 68,2 |

## Limitaciones y advertencias

- La abliteración reduce drásticamente los rechazos (HarmBench 0,5%), lo que implica que el modelo puede generar contenido dañino o inapropiado; no es apto para despliegues en producción sin filtros externos.
- La divergencia KL media de 0,0384 respecto al checkpoint original indica una degradación medible de la distribución de salida, aunque el sanity check es 5/5.
- Las cuantizaciones por debajo de 4,5 bpw (IQ2_XXS, IQ2_S, IQ3_M) están destinadas a entornos con memoria limitada y presentan una divergencia KL notablemente mayor (hasta 0,242896 en IQ2_XXS) y menor tasa de respuestas correctas (6/7).
- No se dispone de información sobre sesgos, idiomas soportados ni longitud de contexto; el ejemplo de ejecución usa 16.384 tokens, pero no se confirma el máximo.
- El tamaño del repositorio (2548,2 GB) y de cada cuantización individual (213-433 GB) hace inviable su uso en hardware de consumo.
- La licencia MIT se aplica a esta adaptación, pero el modelo base tiene su propia licencia MIT según la model card; conviene revisar los archivos LICENSE y NOTICE del repositorio.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de visión más allá de la existencia del proyector mmproj.
- Riesgo de alucinación: no se reportan métricas específicas de alucinación en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Versión anterior del base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- DeepSeek-V4.1-Flash: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-uncensored-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/DeepSeek-V4.1-Flash-1214-Uncensored-GGUF/blob/main/accuracy-by-size.csv
- Web de DeepSeek: https://www.deepseek.com/
- Chat de DeepSeek: https://chat.deepseek.com/
- Perfil de DeepSeek AI en Hugging Face: https://huggingface.co/deepseek-ai
