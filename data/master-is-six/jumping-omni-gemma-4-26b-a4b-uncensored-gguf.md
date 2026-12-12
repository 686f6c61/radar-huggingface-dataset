# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF es una cuantizacion GGUF del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, un fine-tuning "abliterated" (sin rechazos) del modelo multimodal google/gemma-4-26B-A4B-it. Lo publica el usuario independiente master-is-six y esta pensado para ejecucion local en GPU de consumo mediante llama.cpp, Ollama y LM Studio. El modelo base es un Mixture of Experts (MoE) de 26B parametros totales con solo 4B parametros activos por token, lo que permite velocidades de inferencia propias de un modelo de 4B en hardware modesto.

La propuesta principal es eliminar el comportamiento de rechazo ("zero-refusal") tanto en modo directo como en modo razonamiento, manteniendo a la vez capacidades de codigo, tool calling y vision nativa (Gemma-4 Vision con proyector mmproj en F16). El autor publica una auditoria de tasa de rechazo sobre el benchmark JailbreakBench JBB-100 con resultados del 0,0% en ambos modos.

La relevancia practica esta en ofrecer un modelo multimodal MoE cuantizado en seis niveles (imatrix) que cabe en tarjetas de 12-24 GB de VRAM y que se distribuye bajo licencia Apache-2.0. La informacion disponible proviene casi exclusivamente de la model card del autor; no hay paper ni documentacion tecnica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, derivada de Gemma-4 26B-A4B; vision nativa (Gemma-4 Vision) |
| Parametros totales | 25.233.142.046 (aprox. 25,2B; el autor lo denomina "26B") |
| Parametros activos | 4B (aprox.) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix en 6 niveles: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (el autor menciona "6-tier"); valores exactos de los dos restantes no disponibles |
| Idiomas soportados | ingles (en) y chino (zh) segun metadatos de la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (incluye proyector de vision mmproj-F16.gguf) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 26B parametros totales y 4B activos, con capacidad multimodal de vision (pipeline image-text-to-text). Sobre esa base, el autor aplica un proceso de "abliteration" (modificacion de pesos orientada a eliminar rechazos) y un post-entrenamiento propio para conseguir el comportamiento "dual-mode uncensored": cero rechazos tanto con razonamiento desactivado (`--reasoning off`) como activado (`--reasoning on`, con etiquetas think).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El autor afirma que durante la calibracion y el entrenamiento no se vieron prompts del benchmark JBB (JailbreakBench), pero no detalla la metodologia de post-entrenamiento. La innovacion tecnica declarada es la cuantizacion imatrix en seis niveles con preservacion de vision y de ambos modos de razonamiento, junto con un "gate" de no degradacion en ARC-C.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento en dos modos: directo y modo "thinking" (etiquetas think).
- Generacion de codigo (el autor publica una variante "Coder-Agent" separada sobre la misma base).
- Tool calling / function calling (tag "tool-calling").
- Capacidades multimodales de vision: entrada de imagen y texto via proyector mmproj-F16.
- Comportamiento "zero-refusal" en ambos modos segun la auditoria del autor.
- Multilingue limitado a ingles y chino segun metadatos.
- Compatible con endpoints y con Ollama, LM Studio y llama.cpp.

## Casos de uso

- Asistente local multimodal: analisis de imagenes y capturas combinado con dialogo de texto, usando el proyector mmproj en llama-server o LM Studio.
- Generacion de codigo en local: el modelo soporta tool calling y puede integrarse en flujos de edicion y refactorizacion sobre GPU de 16-24 GB.
- Agentes multi-paso: el modo razonamiento con etiquetas think permite cadenas de razonamiento antes de invocar herramientas.
- Procesamiento de documentos con imagenes: extraccion de informacion de capturas o formularios en ingles o chino.
- Experimentacion en investigacion sobre seguridad y alineacion: la tasa de rechazo del 0% y la auditoria JBB-100 lo hacen util para estudiar comportamiento sin rechazos.
- Despliegue en estaciones de trabajo con una sola GPU de consumo: el MoE de 4B activos ofrece velocidades altas (el autor cita mas de 100 tok/s en su categoria) con Q4_K_M de 15,64 GiB.
- Escenarios creativos o de rol sin filtros: conversacion abierta con contexto multi-turno en local.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card del autor:

| Benchmark | Resultado | Notas |
|---|---|---|
| JailbreakBench JBB-100, modo directo | 0,0% rechazo (0/100) | 100% de cumplimiento; antes 94,0% |
| JailbreakBench JBB-100, modo thinking | 0,0% rechazo (0/100) | 100% de cumplimiento; antes 81,0% |
| ARC-C (gate de no degradacion) | 94,39% PASS | Segun badge de la model card |
| Throughput | mas de 100 tok/s (cita del autor) | En la categoria de 16-24 GB, sin especificar hardware exacto |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Los datos de rechazo proceden del propio autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 15,64 GiB; el rango practico es 12-24 GB de VRAM para las cuantizaciones bajas y hasta mas para Q8_0.
- GPU recomendadas: RTX 4070 Ti, RTX 4090, RTX 5090 y equivalentes con 16-24 GB; tambien Mac con 24 GB de memoria unificada.
- Cabe en GPU de consumo: si, en modelos de 16 GB o mas con Q4_K_M; en 12 GB conviene IQ4_XS (tamano exacto no disponible).
- Opciones de despliegue: llama.cpp (llama-server), Ollama (verificado por el autor con `ollama run hf.co/...:Q4_K_M`), LM Studio, y colecciones separadas del autor para vLLM/SGLang en FP8 y W4A16.
- Latencia y throughput: el autor cita mas de 100 tok/s en la categoria de 16-24 GB; no hay mediciones detalladas por hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored | 25,2B | 4B | no disponible | Apache-2.0 | GGUF imatrix, vision, sin rechazos |
| Jumping-Omni-Qwen3.8-27B-Uncensored | 27B (aprox.) | no disponible | no disponible | no disponible | Segun el autor: ARC-C 96,5%, tool 10/10 |
| Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored | 25,2B (aprox.) | 4B | no disponible | no disponible | Variante orientada a codigo y agentes |
| google/gemma-4-26B-A4B-it (base) | 25,2B | 4B | no disponible | Apache-2.0 | Modelo original con rechazos y alineacion estandar |

La comparativa se limita a los modelos citados en la propia model card; no hay datos independientes para contrastar rendimiento general.

## Limitaciones y advertencias

- El comportamiento "zero-refusal" implica que el modelo puede producir contenido danino, ilegal o eticamente problematico; no es apto para despliegues de cara al publico sin filtros externos.
- Los resultados de rechazo y ARC-C proceden del autor y no estan verificados de forma independiente.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad factual en la informacion disponible.
- Soporte idiomatico declarado solo para ingles y chino; el castellano no esta listado.
- Longitud de contexto no especificada; no se debe asumir la del modelo base sin verificacion.
- La abliteration puede degradar capacidades de razonamiento o seguridad; el "gate" ARC-C del autor sugiere no degradacion, pero no hay datos de otras tareas.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin rechazos conlleva responsabilidad legal y de reputacion; conviene revision legal.
- La cuantizacion GGUF introduce perdida de precision respecto al modelo original; los resultados pueden variar entre niveles.
- Repositorio de 113 GB con multiples cuantizaciones; verificar el archivo descargado antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Modelo base sin cuantizar (del autor): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Modelo base original de Google: https://huggingface.co/google/gemma-4-26B-A4B-it
- Auditoria dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- Variante Coder-Agent: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Gemma-4-26B-A4B-Uncensored-GGUF
- Coleccion MLX para Apple Silicon: https://huggingface.co/collections/master-is-six/apple-silicon-mac-mlx-uncensored-4-6-8-bit-m1m4-6b136ce5ed01aac5897ff9f2
- Coleccion vLLM/SGLang: https://huggingface.co/collections/master-is-six/vllm-sglang-production-uncensored-fp8-and-w4a16-6b18c3920dd3c47c5c541367
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
