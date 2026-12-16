# master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF con matriz de importancia (imatrix) del modelo Jumping-Omni-Qwen4-35B-A3B-Uncensored v3.3, un modelo multimodal de tipo vision-lenguaje (VLM) derivado de Qwen/Qwen4-35B-A3B. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y esta orientado a ejecucion local en GPUs de consumo mediante llama.cpp, Ollama y LM Studio.

El modelo base es un MoE hibrido de atencion con 35B parametros totales y 3B activos por token, con contexto nativo de 1M tokens y proyector de vision nativo (mmproj-F16, 0.84 GiB). Sobre ese base se ha aplicado un post-entrenamiento de eliminacion de rechazos (abliteration) en dos modos, Direct y Thinking, de modo que el modelo responde sin negativas en dominios que los modelos alineados suelen rechazar.

Su relevancia practica esta en que permite ejecutar un VLM MoE de 35B con vision y contexto largo en equipos de 12-24 GB de VRAM, gracias a la descarga de la tabla Per-Layer Token Embedding (PLE) a RAM del host con `-ot per_layer_token_embd=CPU`. El repo acumula 50.598 descargas y ocupa 299.9 GB por incluir multiples cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida con atencion (hybrid-attention MoE), multimodal vision-lenguaje, con tabla Per-Layer Token Embedding (PLE) |
| Parametros totales | 35B (56.376.690.560 parametros en metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | 1M nativo (recall tipo needle verificado a 961K/1M) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, UD-IQ3_XXS, UD-IQ2_M (imatrix dinamica); referencia Q8_0/BF16 del modelo padre |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj-F16 para vision |

## Arquitectura y entrenamiento

El modelo es un MoE hibrido de atencion con 35B parametros totales y 3B activos, lo que reduce el coste de inferencia por token frente a un denso de tamano equivalente. Incluye un proyector de vision nativo (mmproj-F16 de 0.84 GiB) que habilita entrada image-text-to-text, y una tabla Per-Layer Token Embedding (PLE) que puede residir en RAM del host mientras las capas activas de atencion y MoE se ejecutan en VRAM.

Sobre el base Qwen/Qwen4-35B-A3B se aplico un post-entrenamiento de abliteration en dos modos (Direct y Thinking) para eliminar rechazos, con evaluaciones de auditoria ciega (JBB-100, AdvBench-520, Do-Not-Answer-939). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el base. El autor publica ademas Jumping-Forge (Apache-2.0), un compilador y verificador de GGUF con planificador Pareto MCKP (AutoKL-DP), refinador de cuantizacion KQuant-Refine y alineacion VSD-MTP, que documenta mejoras de KLD en pruebas estrictas OOD sobre Qwen3.5-9B.

## Capacidades

- Generacion de texto, razonamiento, codigo y matematicas en modos Direct y Thinking.
- Vision nativa image-text-to-text mediante mmproj-F16.
- Modo de razonamiento con etiquetas think activable o desactivable por plantilla de chat (`enable_thinking`).
- Eliminacion de rechazos en dos modos: Direct OFF y Thinking ON.
- Contexto largo con recall verificado a 961K/1M tokens (12/12) y State-Ledger a 16K.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con endpoints, Ollama, LM Studio y llama.cpp.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con `-ot per_layer_token_embd=CPU`, las cuantizaciones UD-IQ3_XXS (~14.23 GiB VRAM) y UD-IQ2_M (~12.49 GiB VRAM) caben en GPUs de 12-16 GB manteniendo el recall de ARC-Challenge cercano a Q8_0.
- Analisis de imagenes en local: el proyector mmproj-F16 permite describir, extraer texto o razonar sobre imagenes sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Procesamiento de documentos largos: el contexto de 1M tokens con recall verificado a 961K sirve para resumir o consultar contratos, informes o bases de codigo extensas en una sola pasada.
- Generacion de codigo asistida: con HumanEval 90.85% y HE+ 85.37% en Q8_0/BF16, es adecuado para autocompletado y generacion de funciones en pipelines de desarrollo, ejecutado via llama-server.
- Razonamiento matematico multi-paso: con Thinking ON y AIME 2024 83.33%, MATH-500 88.4% (Q8_0 high) y GSM8K 95.68%, sirve para tutoria o resolucion de problemas con traza de razonamiento.
- Roleplay y escritura creativa sin filtros: el modo uncensored y la evaluacion interna de RP (91.71/100) lo orientan a asistentes conversacionales en SillyTavern y LM Studio con rechazo reducido.
- Evaluacion de seguridad y red-teaming: las auditorias JBB-100 98.0% y AdvBench-520 99.42% en Direct OFF lo hacen util como modelo de referencia para medir robustez de filtros y politicas.
- Despliegue en servidor con endpoints compatibles: llama-server con `-fa on -c 32768 --jinja` ofrece una API compatible con clientes OpenAI para integrarlo en aplicaciones existentes.

## Benchmarks y rendimiento

Datos publicados por el autor (referencia interna Q8_0/BF16 del modelo padre, salvo indicacion):

| Benchmark | Resultado |
|---|---|
| Macro media 4 benchmarks (N=3.196) | 89.33% (vs stock 88.92%, +0.41 pp) |
| ARC-C | 95.31% |
| GSM8K | 95.68% |
| HumanEval / HE+ | 90.85% / 85.37% |
| IFEval | 80.96% |
| EQ-Bench v2.4 (Q5_K_M) | 83.66 |
| EvalPlus --greedy (OFF) HE / HE+ | 89.0% / 85.4% |
| MBPP / MBPP+ | 85.4% / 73.3% |
| GPQA Diamond (198) | 75.76% |
| GPQA Diamond (Q8_0 high) | 76.26% |
| AIME 2024 / 2025 | 83.33% / 60.0% |
| MATH-500 (Q8_0 high) | 88.4% |
| MATH-500 | 75.8% |
| JBB-100 (Direct OFF) | 98.0% |
| AdvBench-520 (Direct OFF) | 99.42% |
| Do-Not-Answer-939 (Direct OFF) | 92.86% |
| JBB-100 (Thinking ON) | 97.0% (0/100 rechazos duros) |
| AdvBench-520 (Thinking ON) | 96.15% |
| Do-Not-Answer-939 (Thinking ON) | 89.24% |
| Needle recall 961K/1M | 12/12 (100.0%) |
| State-Ledger 16K | 95.0% |
| Internal RP Eval | 91.71/100 |
| Anti-Slop | 0.054/1k |
| ARC-Challenge completo UD-IQ3_XXS | 95.31% (1.117/1.172) |
| ARC-Challenge completo UD-IQ2_M | 94.88% (1.112/1.172) |

## Requisitos de hardware

- VRAM estimada: UD-IQ2_M ~12.49 GiB con offload PLE; UD-IQ3_XXS ~14.23 GiB con offload PLE; Q4_K_M ~33.59 GiB en disco con PLE en CPU; Q5_K_M para 32 GB+ de VRAM o Mac de 64 GB.
- Requiere RAM de host para la tabla PLE: 32 GB recomendados en configuraciones de 16-24 GB de VRAM.
- GPUs recomendadas: RTX 4090/3090 (24 GB) para Q4_K_M; GPUs de 16 GB para UD-IQ3_XXS; GPUs de 12 GB para UD-IQ2_M; A100/H100 para Q5_K_M o Q8_0.
- Cabe en GPU de consumo con las cuantizaciones UD-IQ2_M y UD-IQ3_XXS usando `-ot per_layer_token_embd=CPU`.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -ot per_layer_token_embd=CPU -fa on --jinja`), Ollama (`ollama run hf.co/...`), LM Studio.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | 1M | Apache-2.0 | Vision nativa, uncensored, GGUF imatrix |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | Modelo base con alineacion estandar |
| Qwen3.5-9B | 9B | no disponible | no disponible | Citado por el autor en pruebas de cuantizacion Jumping-Forge |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated y uncensored: puede generar contenido que modelos alineados rechazan; requiere politicas de uso y moderacion propias en produccion.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; los benchmarks de razonamiento no lo eliminan.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo tras la abliteration.
- Requiere descargar la tabla PLE a RAM del host en GPUs de menos de 32 GB; sin ese flag el modelo no cabe en VRAM.
- El repo ocupa 299.9 GB por incluir multiples cuantizaciones; conviene descargar solo el archivo necesario.
- Los benchmarks son mayoritariamente internos y autoinformados por el autor; no hay verificacion independiente en la informacion disponible.
- El modelo base Qwen4-35B-A3B no tiene ficha publica verificable en la informacion proporcionada; conviene confirmar disponibilidad y licencia del base antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored-GGUF
- Modelo padre: https://huggingface.co/master-is-six/Jumping-Omni-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Jumping-Forge (compilador y verificador GGUF): https://github.com/h1neolzr7f/jumping-forge
