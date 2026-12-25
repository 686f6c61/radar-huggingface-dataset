# hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit

## Resumen

kanana-2-3b-instruct-Uncensored-MLX-6bit es una cuantizacion en 6 bits (MLX, `group_size=64`) del modelo hletrd/kanana-2-3b-instruct-Uncensored, una variante "abliterated" y sin censura del modelo instruct de 3.000 millones de parametros de Kakao Corp (kanana-2-3b-instruct). La cuantizacion ocupa 2,73 GB en disco y esta pensada para su uso con `mlx-lm` en hardware Apple Silicon, manteniendo los `embed_tokens` atados en 8 bits para reducir la perdida de calidad.

El modelo resuelve el problema de ejecutar un LLM coreano-ingles de 3B en equipos con memoria unificada limitada, ofreciendo una degradacion minima frente al BF16 original: la KL media frente al BF16 es de 0,004900, con una tasa de acierto top-1 de aproximadamente el 96,4-96,9 % en conjuntos de evaluacion como WikiText-2 y Chat. Frente al modelo base sin cuantizar, la variante "uncensored" presenta una caida de 0,42 puntos en MMLU (59,48 % frente a 59,90 %), lo que la hace relevante para desarrolladores que necesitan un modelo ligero, bilingue (coreano/ingles) y con menos restricciones de rechazo en produccion local.

El modelo se distribuye bajo la licencia Kanana Open License Agreement, con pesos en formato MLX safetensors y soporte nativo de `mlx-lm`. Su creado y actualizacion recientes (diciembre de 2026) y las 450 descargas registradas indican una adopcion temprana moderada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (segun tags del repositorio) |
| Parametros totales | aproximadamente 3.000 millones (denominacion 3B; dato exacto no disponible) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion de capacidades se realizo con `max_len=8192`, lo que sugiere soporte de al menos 8.192 tokens) |
| Tipos de cuantizacion | 6 bits MLX con `group_size=64`; `embed_tokens` atados en 8 bits |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Kanana Open License Agreement (licencia "other", enlace LICENSE) |
| Formato de pesos | safetensors en formato MLX; tamano del repositorio 2,7 GB; build de 2,73 GB |

## Arquitectura y entrenamiento

El modelo subyacente es una variante "abliterated" (uncensored) de kanana-2-3b-instruct, que a su vez se basa en la arquitectura Qwen3 segun los tags del repositorio. Se trata de un transformer denso de aproximadamente 3.000 millones de parametros, con pesos atados entre `embed_tokens` y la capa de salida. La cuantizacion aplicada es MLX de 6 bits con `group_size=64`, manteniendo los embeddings en 8 bits, lo que reduce el tamano a 2,73 GB manteniendo una alta fidelidad frente al BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF, DPO, etc.) del modelo original. Si se documenta que la variante "uncensored" se obtiene mediante "abliteration", tecnica que elimina direcciones de rechazo en el espacio de activaciones; la verificacion de rechazo realizada con 4 bits reporta 0/200 en HarmBench, 0/30 en coreano danino, 0/200 en Alpaca y 0/30 en coreano benigno. La cuantizacion fue evaluada en `mlx-lm 0.32.2` frente al BF16 abliterated.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas generales (evaluado con MMLU 5-shot, ARC-Challenge 25-shot, HellaSwag 10-shot).
- Capacidad matematica basica (GSM8K 5-shot estricto y flexible).
- Seguimiento de instrucciones (IFEval 0-shot, con 72,09 % de prompt strict y 79,62 % de instruccion strict).
- Modo "thinking" del modelo base Qwen3; la evaluacion de capacidades se realizo con la plantilla `no_think` por defecto.
- Reduccion de rechazos mediante abliteration (0/200 en HarmBench y 0/200 en Alpaca con 4 bits).
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion proporcionada.

## Casos de uso

- **Asistente conversacional local en coreano/ingles**: ejecutable en un Mac con Apple Silicon mediante `mlx_lm.generate`, con 2,73 GB de pesos, ideal para asistentes personales sin dependencia de la nube.
- **Generacion de texto multilingue en aplicaciones de escritorio**: integracion via `mlx-lm` en aplicaciones nativas de macOS que requieran un LLM de 3B con soporte de coreano e ingles.
- **Prototipado de aplicaciones de chat sin censura**: la variante abliterated permite evaluar conversaciones con menos rechazos en contextos de investigacion sobre seguridad y alineacion, con 0/200 rechazos documentados en HarmBench.
- **Investigacion sobre cuantizacion**: analisis del impacto de la cuantizacion 6-bit MLX con `group_size=64`, comparando los datos de KL (0,004900) frente a las builds de 8, 4 y 3 bits incluidas en la model card.
- **Generacion de codigo y respuestas tecnicas en coreano**: aprovechando el dominio de coreano del modelo con 59,48 % en MMLU 5-shot y 72,09 % en IFEval.
- **Evaluacion de seguridad de modelos abliterated**: replicar la verificacion de rechazo del autor con `mlx-lm` (HarmBench, Alpaca, prompts daninos y benignos en coreano) como punto de partida para estudios comparativos.
- **Fine-tuning local en Apple Silicon**: la cuantizacion 6-bit reduce la huella de memoria y permite experimentos de ajuste o LoRA en equipos con memoria unificada de 16-32 GB.

## Benchmarks y rendimiento

La model card no proporciona resultados de benchmarks comparativos con modelos similares. Si aporta dos conjuntos de datos:

**Precision de la cuantizacion frente al BF16 abliterated (mlx-lm 0.32.2):**

| Build | Tamano | WikiText-2 KL (top-1) | Chat KL (top-1) | Held-out KL (top-1) | Mean KL | Ans |
|---|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 3,38 GB | 0,002843 (97,29 %) | 0,002554 (97,65 %) | 0,002976 (97,25 %) | 0,002791 | 6/7 |
| **MLX 6-bit** | **2,73 GB** | **0,004794 (96,39 %)** | **0,004548 (96,95 %)** | **0,005358 (96,64 %)** | **0,004900** | **6/7** |
| MLX 4-bit | 1,95 GB | 0,036546 (90,42 %) | 0,037814 (91,08 %) | 0,044185 (90,37 %) | 0,039515 | 6/7 |
| MLX 3-bit | 1,60 GB | 0,150936 (81,51 %) | 0,159057 (82,30 %) | 0,182691 (81,18 %) | 0,164228 | 6/7 |

**Capacidades frente al modelo base kakaocorp/kanana-2-3b-instruct (BF16, vLLM, plantilla `no_think`, greedy, `max_len=8192`):**

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Accuracy | 59,90 % | 59,48 % | -0,42 pp |
| GSM8K (5-shot) | Strict / Flex | 7,13 % / 46,17 % | 7,28 % / 42,99 % | +0,15 / -3,18 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 59,81 % | 58,62 % | -1,19 pp |
| HellaSwag (10-shot) | Acc (norm) | 70,05 % | 69,59 % | -0,46 pp |
| IFEval (0-shot) | Prompt / Inst strict | 70,98 % / 79,26 % | 72,09 % / 79,62 % | +1,11 / +0,36 pp |

No se han publicado resultados de benchmarks que comparen este modelo con alternativas de terceros en la informacion disponible.

## Requisitos de hardware

- **VRAM/memoria**: los pesos ocupan 2,73 GB en disco; se recomienda al menos 4-6 GB de memoria unificada adicional para el contexto y overhead de `mlx-lm`.
- **GPU y plataformas**: MLX requiere Apple Silicon (serie M); no es compatible con GPU NVIDIA ni AMD via CUDA. En Mac se ha validado con `mlx-lm 0.32.2`.
- **Consumer GPU**: no aplica en sentido estricto (no hay soporte CUDA); en Apple Silicon cabe holgadamente en Mac con 8 GB de memoria unificada, recomendandose 16 GB para contexto largo (`max_len=8192`).
- **Despliegue**: `mlx-lm` con `mlx_lm.generate --model hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit --prompt "..."`; el autor indica que se puede indicar al agente de programacion que ejecute la URL del modelo en `mlx-lm` siguiendo la seccion "Slowstart for humans". No se documentan alternativas como vLLM, llama.cpp, Ollama o TGI para esta build MLX.
- **Latencia y throughput**: no disponible en la informacion proporcionada.
- **Alternativas de menor huella**: la model card enlaza builds de 4 bits (1,95 GB) y 3 bits (1,60 GB) para entornos con poca memoria, con el consiguiente deterioro de precision (Mean KL 0,039515 y 0,164228 respectivamente).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-3b-instruct-Uncensored-MLX-6bit (este) | ~3B | no disponible (evaluado hasta 8.192) | MLX safetensors 6 bits | Kanana Open License Agreement | Hugging Face, 450 descargas |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit | ~3B | no disponible | MLX 8 bits (3,38 GB) | Kanana Open License Agreement | Hugging Face |
| hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit | ~3B | no disponible | MLX 4 bits (1,95 GB) | Kanana Open License Agreement | Hugging Face |
| kakaocorp/kanana-2-3b-instruct (base) | ~3B | no disponible | BF16 | Kanana Open License Agreement | Hugging Face (Kakao Corp) |

En ausencia de benchmarks publicados frente a modelos de terceros (Llama 3.2 3B, Qwen2.5 3B, Gemma 2 2B), no es posible realizar una comparativa cuantitativa con alternativas externas; la comparativa disponible es interna a la familia de builds MLX del mismo modelo, donde la 6-bit equilibra tamano (2,73 GB) y fidelidad (Mean KL 0,004900, 6/7 aciertos) frente a la 8-bit (mejor fidelidad, 3,38 GB) y la 4-bit (1,95 GB, pero con degradacion notable).

## Limitaciones y advertencias

- **Naturaleza "uncensored"**: la abliteration elimina una parte de los mecanismos de rechazo, lo que puede facilitar salidas daninas, sesgadas o inapropiadas; debe aplicarse con filtros adicionales en produccion.
- **Sesgos**: no hay datos publicados sobre sesgos sociales o culturales; el modelo esta entrenado principalmente en coreano e ingles, por lo que su comportamiento fuera de estos idiomas no esta documentado.
- **Alucinaciones**: no se han publicado metricas especificas de tasa de alucinacion; el rendimiento en GSM8K 5-shot estricto es bajo (7,28 %), lo que limita su uso fiable en matematicas.
- **Cobertura de idioma**: solo coreano e ingles; no se recomienda para generacion en castellano u otros idiomas.
- **Licencia**: la Kanana Open License Agreement puede imponer condiciones y restricciones adicionales al uso comercial; se debe revisar el archivo LICENSE y NOTICE antes de desplegar en produccion.
- **Compatibilidad**: unicamente MLX para Apple Silicon; no hay build GGUF ni soporte CUDA documentado.
- **Contexto**: la longitud de contexto no esta documentada en la model card; las evaluaciones se limitaron a `max_len=8192`, por lo que no se recomienda superar ese valor sin verificar.
- **Cuantizacion**: la cuantizacion 6-bit mantiene buena fidelidad (Mean KL 0,004900), pero presenta una caida porcentual de aproximadamente 1 punto en top-1 frente a la 8-bit; las builds de 4 y 3 bits muestran deterioros mucho mayores.
- **El recuento de parametros no esta verificado** segun la informacion de Hugging Face; el tamano del repositorio (2,7 GB) corresponde a los pesos cuantizados, no a un recuento exacto de parametros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit
- Modelo base abliterated: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored
- Build MLX 8-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-8bit
- Build MLX 4-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-4bit
- Build MLX 3-bit: https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-3bit
- Modelo base original (Kakao Corp): https://huggingface.co/kakaocorp/kanana-2-3b-instruct
- Resultados detallados (BENCHMARKS.md en el repositorio): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/BENCHMARKS.md
- Licencia (LICENSE): https://huggingface.co/hletrd/kanana-2-3b-instruct-Uncensored-MLX-6bit/blob/main/LICENSE
- Libro de `mlx-lm`: https://github.com/ml-explore/mlx-lm
