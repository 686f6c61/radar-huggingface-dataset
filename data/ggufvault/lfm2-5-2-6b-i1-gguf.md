# ggufvault/LFM2.5-2.6B-i1-GGUF

## Resumen

LFM2.5-2.6B-i1-GGUF es la version cuantizada en formato GGUF del modelo LFM2.5-2.6B de LiquidAI, preparada por el usuario ggufvault mediante llama.cpp con cuantizacion no lineal de tipo iMatrix (perfiles IQ4_NL, IQ4_XS e IQ3_M) y proteccion de tensores de embedding y salida en Q8_0. El modelo base pertenece a la familia LFM2.5 de LiquidAI, orientada a despliegue en el borde (edge), con 2.697.198.592 parametros (~2,70B), arquitectura Lfm2ForCausalLM y una ventana de contexto maxima de 131.072 tokens.

El problema que resuelve es el de disponer de un modelo conversacional compacto y multilingue (arabe, chino, ingles, frances, aleman, hindi, indonesio e italiano) que pueda ejecutarse localmente en hardware modesto con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, manteniendo capacidades de tool calling, razonamiento matemático y generacion de codigo. La cuantizacion iMatrix reduce el peso en disco y memoria frente al modelo original, lo que resulta relevante ahora para despliegues en portatiles y GPUs de consumo con cuantizaciones de 3 y 4 bits.

El repositorio ocupa 4,6 GB en el Hub, se distribuye bajo licencia `other` y cuenta con 3.606 descargas desde su publicacion el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm2ForCausalLM (transformer causal de la familia LFM2/Liquid) |
| Parametros totales | 2.697.198.592 (~2,70B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); variantes estandar Q8_0, Q6_K, Q5_K_M y Q4_K_M en repositorio separado |
| Idiomas soportados | arabe (ar), chino (zh), ingles (en), frances (fr), aleman (de), hindi (hi), indonesio (id), italiano (it) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); plantilla Jinja2 embebida en `tokenizer.chat_template` |
| Parametros de generacion por defecto | temperature=0,1; top_k=50; repetition_penalty=1,1 |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), tokens EOS `<\|im_end\|>` y `<\|im_start\|>` |

## Arquitectura y entrenamiento

El modelo base es LFM2.5-2.6B de LiquidAI, con clase de arquitectura Lfm2ForCausalLM y 2,70B parametros. La model card del cuantizador no detalla la composicion interna de las capas ni el numero de tokens de entrenamiento del modelo original, por lo que esos datos no estan disponibles en la informacion proporcionada. La plantilla de chat es ChatML con soporte de etiquetas think, lo que indica un modo de razonamiento intermedio pensado para modelos conversacionales con capacidad de cadena de pensamiento.

El proceso de cuantizacion se realizo con llama.cpp aplicando un perfil de calibracion de tipo iMatrix (`sota_protect`, corpus de referencia `bartowski_v6`, descrito como GGUFVault v6 Hybrid con chat, tool calling, codigo y chain-of-thought). El dataset de calibracion combina `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se protege en Q8_0 el tensor de salida y los embeddings para reducir la degradacion de calidad en cuantizaciones de baja precision (IQ3_M e IQ4_NL).

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento matematico (benchmarks AIME25) y de instrucciones (IFBench, Multi-IF, IFStruct).
- Generacion de codigo (LiveCodeBenchv6).
- Tool calling / function calling con formato `<tool_call>` en la plantilla, validado en BFCLv4 y ToolSandbox.
- Evaluacion en entornos de agentes (Claw-Eval, PinchBench, BrowseComp+ / OpenClaw, tau-cubed-Bench Banking).
- Modo de razonamiento con etiquetas think (la plantilla admite `preserve_thinking`).
- Soporte multilingue en ocho idiomas: ar, zh, en, fr, de, hi, id, it.
- Compatible con flujos con herramientas JSON embebidas en el prompt de sistema.

## Casos de uso

- Asistente conversacional local en portatil: con ~2,7B parametros y cuantizacion IQ4_XS, el modelo cabe en GPUs de consumo de 4-6 GB de VRAM y permite un asistente multilingue sin conexion en Ollama o LM Studio, con contexto de hasta 131.072 tokens para conversaciones largas con documentos.
- Atencion al cliente automatizada: el soporte de ChatML y de tool calling con `<tool_call>` permite integrarlo en un backend que consulte APIs de pedidos o tickets; la ventana de 128K posibilita mantener historial largo y adjuntar politicas completas en el prompt de sistema.
- Agentes de automatizacion de tareas con herramientas: los resultados en BFCLv4 (56,88), ToolSandbox (77,83) y tau-cubed-Bench Banking (5,67) lo hacen apto para pipelines de agentes con llamadas encadenadas a funciones, especialmente en entornos de bajo presupuesto computacional.
- Generacion de codigo asistida en editores locales: LiveCodeBenchv6 = 59,41 (por debajo de Qwen3.5-9B con 69,86 pero por encima de gemma-4-E2B-it con 54,92) lo hace usable como autocompletado y generacion de funciones en IDEs con extension que invoque llama.cpp o llama-cpp-python.
- Razonamiento matematico y resolucion de problemas con modo thinking: AIME25 = 51,87, cercano a Qwen3.5-4B (49,33) y por encima de gemma-4-E2B-it (26,33), lo que lo hace adecuado para tutoria o resolucion de problemas paso a paso en aplicaciones educativas locales.
- Despliegue en entornos edge sin GPU dedicada: con cuantizacion IQ3_M (~1,5-2 GB) puede ejecutarse en CPU con llama.cpp en mini-PCs o Raspberry Pi 5 con 8 GB, sirviendo como chatbot interno o clasificador de intenciones y extraccion de datos.
- Evaluacion comparativa de cuantizaciones en pipelines internos: el repositorio incluye tres niveles de cuantizacion (IQ3_M, IQ4_XS, IQ4_NL), lo que permite medir el trade-off calidad/memoria en tareas de codigo, matemáticas y tool calling antes de elegir una version para produccion.

## Benchmarks y rendimiento

Los datos proceden de la model card del cuantizador, copiados de LiquidAI/LFM2.5-2.6B y corresponden al modelo base antes de cuantizar; no hay mediciones especificas de las versiones GGUF publicadas.

| Benchmark | LFM2.5-2.6B | gemma-4-E2B-it (5,1B) | gemma-4-E4B-it (8B) | Qwen3.5-4B (4,7B) | Qwen3.5-9B (9,7B) |
|---|---:|---:|---:|---:|---:|
| AA-Omni-Public Index | -29,50 | -74,47 | -49,03 | -54,30 | -50,43 |
| AA-Omni-Public Acc | 8,13 | 6,37 | 8,33 | 17,63 | 21,30 |
| AA-Omni-Public Non-hallu | 59,04 | 13,67 | 37,42 | 12,66 | 8,84 |
| AIME25 | 51,87 | 26,33 | 34,27 | 49,33 | 56,07 |
| LiveCodeBenchv6 | 59,41 | 54,92 | 63,77 | 60,85 | 69,86 |
| IFBench | 59,17 | 34,08 | 39,24 | 48,40 | 56,47 |
| Multi-IF | 80,07 | 69,44 | 77,35 | 55,67 | 62,55 |
| IFStruct | 85,49 | 64,85 | 76,65 | 36,25 | 78,50 |
| BFCLv4 | 56,88 | 36,98 | 46,39 | 50,56 | 60,13 |
| ToolSandbox | 77,83 | 52,40 | 65,00 | 75,55 | 76,44 |
| τ³-Bench Banking | 5,67 | 3,35 | 4,12 | 5,45 | 5,15 |
| Claw-Eval average (EN) | 62,85 | 53,14 | 58,02 | 62,28 | 66,53 |
| PinchBench | 68,22 | 44,24 | 55,09 | 71,26 | 71,45 |
| BrowseComp+ (OpenClaw) | 26,89 | 8,31 | 15,90 | 24,46 | 27,23 |

No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF de este repositorio en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia (2,70B parametros, mas overhead de KV cache): IQ3_M ~1,5-2,0 GB; IQ4_XS ~1,7-2,3 GB; IQ4_NL ~1,8-2,5 GB; las variantes K-quant estandar (Q4_K_M, Q5_K_M, Q6_K, Q8_0) del repositorio separado van de ~1,8 GB a ~3,0 GB.
- KV cache: con 131.072 tokens de contexto completo, el consumo de KV cache crece de forma significativa respecto al peso de los parametros; no se ha publicado el factor exacto de escalado en esta informacion, por lo que en contextos muy largos se recomienda usar cuantizacion del KV cache o limitar el contexto efectivo segun la GPU.
- GPUs recomendadas: tarjetas de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 pueden ejecutar el modelo con amplio margen y contextos largos; GPUs de datacenter A100/H100 solo aportan valor con batched serving o contexto extendido, dado el tamano reducido del modelo.
- Caben en consumer GPU: si, en cualquier GPU con 4 GB o mas para IQ3_M/IQ4_XS a contexto moderado; en iGPU y CPU se puede usar llama.cpp con IQ3_M en maquinas con 8 GB de RAM o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (via llama.cpp/Ollama), transformers con backend compatible. El repositorio incluye plantilla Jinja2 (`--jinja` listo) en `tokenizer.chat_template`.
- Latencia y throughput estimados: no disponible (no se proporcionan mediciones en la informacion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AIME25 | LiveCodeBenchv6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-2.6B-i1-GGUF (este) | 2,70B | 131.072 | 51,87 (base) | 59,41 (base) | other | Hugging Face, GGUF para llama.cpp/Ollama/LM Studio |
| gemma-4-E2B-it | 5,1B | no disponible | 26,33 | 54,92 | no disponible | Hugging Face |
| gemma-4-E4B-it | 8B | no disponible | 34,27 | 63,77 | no disponible | Hugging Face |
| Qwen3.5-4B | 4,7B | no disponible | 49,33 | 60,85 | no disponible | Hugging Face |
| Qwen3.5-9B | 9,7B | no disponible | 56,07 | 69,86 | no disponible | Hugging Face |

El modelo destaca en razonamiento y tool calling por peso (AIME25 51,87 frente a gemma-4-E2B-it 26,33 e IFStruct 85,49 frente a Qwen3.5-4B 36,25), mientras que en LiveCodeBenchv6 Qwen3.5-9B y gemma-4-E4B-it lo superan. La ventaja practica principal es su huella de memoria reducida para despliegue local.

## Limitaciones y advertencias

- Licencia `other`: no se detalla el texto exacto en la informacion proporcionada; antes de uso comercial es obligatorio revisar los terminos de la licencia del modelo base (LiquidAI/LFM2.5-2.6B) y del repositorio ggufvault.
- Las cuantizaciones IQ3_M e IQ4_XS, al ser de 3-4 bits, degradan tareas sensibles a precision (matematicas, tool calling con formatos estrictos, codigo); los benchmarks publicados corresponden al modelo sin cuantizar, no a los GGUF.
- Riesgo de alucinacion estandar de modelos de 2,7B: el indicador AA-Omni-Public Non-hallu de 59,04 es bajo en terminos absolutos aunque superior al de los modelos comparados; en entornos criticos se requiere validacion externa.
- Ventana de 131.072 tokens son la maxima teorica; no hay datos publicados sobre rendimiento efectivo con contextos largos (needle-in-a-haystack, coherencia, coste de KV cache) en este repositorio.
- Idiomas: aunque soporta 8 idiomas, no se han publicado evaluaciones por idioma; los benchmarks son mayoritariamente en ingles y no hay garantia de calidad equivalente en arabe, hindi o indonesio.
- Plantilla ChatML con etiquetas think: implica que en produccion hay que gestionar correctamente la preservacion o eliminacion de esas etiquetas y los tokens EOS (`<|im_end|>`, `<|im_start|>`); una mala configuracion en llama.cpp/Ollama produce salidas truncadas.
- Repositorio recente (publicado el 22 de diciembre de 2026, con 0 likes) y sin resultados de benchmarks ni guias de repro de calidad de las cuantizaciones; conviene validarlo contra el modelo base en el caso de uso concreto.
- Los parametros de generacion sugeridos (temperature 0,1, top_k 50, repetition_penalty 1,1) son los del modelo base; las cuantizaciones de baja precision pueden requerir ajustes, pero no hay datos de calibracion de temperatura publicados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/LFM2.5-2.6B-i1-GGUF
- Repositorio de K-quants estandar: https://huggingface.co/ggufvault/LFM2.5-2.6B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Modelo base previo: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- llama.cpp: https://github.com/ggml-org/llama.cpp
