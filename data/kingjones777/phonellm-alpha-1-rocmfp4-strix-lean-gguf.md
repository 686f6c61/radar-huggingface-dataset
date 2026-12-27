# kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF

## Resumen

PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF es una cuantizacion GGUF de 4 bits del modelo PhoneLLM Alpha 1, un fine-tune de todos los parametros de NVIDIA Nemotron 3 Nano 30B-A3B orientado a pipelines de voz y uso de herramientas. El modelo original lo desarrolla el equipo de Pipecat/Daily; esta ficha corresponde al trabajo de cuantizacion de kingjones777, orientado a GPUs AMD Strix Halo (gfx1151) mediante el formato propietario ROCmFP4.

El archivo ocupa 15,91 GiB (17,07 GB, 4,32 bits por peso de media) frente a los 58,8 GiB del BF16 de origen, con un cabezal de salida protegido en `q8_0` y una precision media superior a la de cuantizaciones K-quant convencionales en el cabezal. Su relevancia practica es que, segun las mediciones declaradas por el autor, esta es la cuantizacion mas pequena sin perdida medible frente a cuantizaciones mayores: el modelo pasa 3/5 en una sonda adversarial de llamada a herramientas, igual que los tiers de 30 GiB y por encima del control BF16 (1/5).

Es una ficha de despliegue especifica: solo funciona con builds de llama.cpp con soporte ROCmFPX/ROCmFP4 (tipos de tensor ggml 100-119), que no existe en el upstream estandar, y el modelo es texto-entrada/texto-salida (no incluye ASR ni TTS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (herencia de NVIDIA Nemotron 3 Nano 30B-A3B); capas recurrentes, expertos y expertos compartidos; routers en FP32 |
| Parametros totales | 31.577.940.288 (31,58 B) |
| Parametros activos | 3 B (A3B, segun el nombre del modelo base) |
| Longitud de contexto | 32.768 tokens en la configuracion recomendada (`-c 32768`); contexto maximo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | ROCmFP4 (4,25 bits/peso con una escala por 32 pesos; 4,5 bits/peso con dos escalas por 32 pesos), Q8_0 en el cabezal de salida, Q5_1 en los embeddings de entrada, FP32 en routers, capas recurrentes, normalizaciones y escalas; ftype 106 |
| Idiomas soportados | Ingles (en) |
| Licencia | BSD-2-Clause |
| Formato de pesos | GGUF (un unico archivo: `PhoneLLM-Alpha-1-Q4_0_ROCMFP4_STRIX_LEAN.gguf`) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts con aproximadamente 31,6 B de parametros y 3 B activos por token, derivado de NVIDIA Nemotron 3 Nano 30B-A3B. La arquitectura combina expertos enrutados, expertos compartidos, capas recurrentes y capas de atencion; segun los encabezados del archivo cuantizado, apenas 36 MB del total permanecen en FP32, que abarcan los routers (responsables de elegir los expertos), las capas recurrentes, las normalizaciones y las escalas. El indice de ocultos es `hidden_size` = 2688 y el vocabulario del cabezal es de 131.072 entradas.

PhoneLLM Alpha 1 es un fine-tune de todos los parametros de Nemotron 3 Nano 30B-A3B realizado por el equipo de Pipecat/Daily, pensado para la etapa LLM de un pipeline de voz y para llamadas a herramientas. En esta ficha no consta el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. Sobre la cuantizacion de kingjones777: el formato ROCmFP4 reduce el peso a 4,32 bits/peso de media y obliga a proteger el cabezal `output.weight` en `q8_0` porque `q6_K` usa superbloques de 256 elementos y `2688 % 256 = 128`, lo que provoca un fallo de asercion en ggml durante la cuantizacion. La correspondiente precaucion es que `llama-quantize --dry-run` no detecta este fallo: solo se manifiesta al escribir datos reales.

## Capacidades

- Generacion de texto en ingles (texto entrada, texto salida).
- Llamada a herramientas y function calling: el motor resuelve la plantilla como `peg-native` y devuelve `tool_calls` en `/v1/chat/completions` con `--jinja`.
- Uso en pipelines de agentes de voz (etapa LLM dentro de Pipecat, con ASR por delante y TTS por detras).
- Razonamiento multi-paso a traves de llamadas a herramientas; el modo thinking esta deshabilitado por recomendacion del vendor (`chat_template_kwargs: {"enable_thinking": false}`) y la temperatura recomendada es 0.
- Capacidades multilingues: no, solo ingles.
- Vision, audio o modalidades adicionales: no disponibles; el modelo no procesa ni genera audio por si mismo.
- Ejecucion dual en un mismo binario: backend HIP (ROCm) o Vulkan seleccionables en tiempo de ejecucion mediante `-dev`.

## Casos de uso

- Agente de voz en produccion: el modelo actua como etapa LLM en una arquitectura Pipecat (ASR -> LLM -> TTS). Es adecuado porque el presupuesto de voz-a-voz de Pipecat es de unos 1500 ms, con un objetivo de tiempo hasta el primer token de aproximadamente 650 ms para la etapa LLM, y esta cuantizacion deja unos 110 GB libres en una maquina de 128 GB para ejecutar STT y TTS junto al modelo.
- Asistente telefonico con acciones sobre sistemas: las llamadas a herramientas permiten consultar estados, crear registros o ejecutar operaciones desde una conversacion. La sonda de herramientas declarada por el autor (3/5 en casos adversariales, identica a los tiers de 30 GiB) respalda su idoneidad para tool calling.
- Atencion al cliente automatizada por voz: el modelo gestiona turnos dentro de una ventana de 32.768 tokens, suficiente para transcripciones largas de conversacion (identidad, historial de tickets y contexto de la llamada).
- Despliegue en hardware AMD Strix Halo (gfx1151): 15,91 GiB y una carga declarada de unos 10 s lo hacen viable en GPUs integradas de memoria unificada, con la ventaja de poder elegir HIP o Vulkan sin recompilar.
- Prototipado de function calling en pipelines agenticos: el autor lo recomienda como tier de partida por ser el tamano mas pequeno sin perdida medible; es una eleccion alternativa a piezas mas grandes cuando se necesita margen de memoria para tokens de contexto o modelos auxiliares.
- Evaluacion de cuantizaciones de 4 bits en GPUs AMD: el repositorio incluye la verificacion de carga, coherencia y llamada a herramientas de cada tier, lo que permite comparar ROCmFP4 frente a Q6/Q8 y frente al control BF16 en el mismo binario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica medida numerica es la sonda de herramientas adversarial declarada por el autor, entre tiers de la misma escalera de cuantizacion:

| Tier | Tamano | Sonda de herramientas |
|---|---:|---:|
| STRIX_LEAN (esta ficha) | 15,91 GiB | 3/5 |
| FAST | 15,83 GiB | 3/5 |
| COHERENT | 16,91 GiB | 2/5 |
| Q6_0_ROCMFPX_AGENT | 27,26 GiB | 3/5 |
| Q8_0_ROCMFPX | 30,37 GiB | 3/5 |
| Q8_0_ROCMFPX_AGENT | 30,84 GiB | 2/5 |
| Control BF16 | 58,8 GiB | 1/5 |

## Requisitos de hardware

- VRAM/tamano en disco: 15,91 GiB (17,07 GB) de archivo; en memoria unificada de Strix Halo el autor indica unos 110 GB libres en una maquina de 128 GB.
- GPU recomendadas: AMD Strix Halo con objetivo `gfx1151` (obligatorio para compilar con `-DAMDGPU_TARGETS=gfx1151`); tambien hay soporte de Vulkan, pero dentro de la misma pila ROCmFPX.
- GPU de consumo: solo GPUs AMD con soporte de los tipos de tensor 100-119; no es compatible con NVIDIA sin un build con esos tipos, que no consta en la informacion disponible.
- Despliegue: llama.cpp compilado con `-DGGML_HIP=ON -DGGML_VULKAN=ON` y soporte ROCmFPX; el `llama-server` debe listar `ROCm0` y `Vulkan0`. Requiere un build ROCmFPX personalizado; llama.cpp upstream no carga estos archivos (su tabla de tipos acaba en 43). No se documenta soporte en vLLM, Ollama ni TGI.
- Lanzamiento recomendado: `-dev ROCm0 -fa on -ngl 999 -fit off -np 1 -c 32768 -b 4096 -t 8 --jinja`.
- Latencia declarada: carga en aproximadamente 10 s; el objetivo de tiempo hasta el primer token de la etapa LLM en Pipecat es de unos 650 ms dentro de un presupuesto voz-a-voz de unos 1500 ms. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN (este) | 31,58 B totales / 3 B activos | 32.768 config. servidor; maximo no disponible | Sonda de herramientas 3/5 | BSD-2-Clause | GGUF 15,91 GiB, build ROCmFPX |
| `pipecat-ai/phonellm-alpha-1` | 31,58 B / 3 B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| `pipecat-ai/phonellm-alpha-1-nvfp4` | 31,58 B / 3 B activos | no disponible | no disponible | no disponible | Build NVFP4 oficial para NVIDIA Blackwell |
| `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` | 31,58 B / 3 B activos | no disponible | Sonda de herramientas 1/5 (control) | no disponible | Hugging Face, BF16 58,8 GiB |
| `kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF` (escalera completa) | 31,58 B / 3 B activos | 32.768 config. servidor | 2/5 a 3/5 segun tier | BSD-2-Clause | GGUF 15,83-30,84 GiB |

## Limitaciones y advertencias

- Es solo texto: no hace ASR ni TTS; requiere STT delante y TTS detras en cualquier pipeline de voz.
- Solo ingles; no se declaran capacidades multilingues.
- Requiere build ROCmFPX/ROCmFP4 de llama.cpp con tipos ggml 100-119; el llama.cpp estandar no cargara estos archivos y la compilacion esta pensada para GPUs AMD Strix Halo (gfx1151).
- La sonda de herramientas es adversarial y solo aprueba 3/5 casos; el modelo puede fallar en llamadas complejas o en casos limite, y el autor recomienda `temperature=0` con thinking deshabilitado.
- Riesgo de alucinacion: la informacion disponible no cuantifica la tasa de alucinacion; en produccion de voz conviene limitar las acciones con efectos mediante validacion y reglas adicionales.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el ingles como unico idioma implicita perdida de calidad en otros idiomas.
- La licencia BSD-2-Clause del repositorio permite uso comercial con atribucion; los terminos de los modelos base (Pipecat y NVIDIA) no constan en la informacion disponible y deben verificarse por separado.
- `q6_K` no es viable en el cabezal de salida por el indice de ocultos 2688; cualquier recuantizacion debe mantener un tipo con bloques de 32 elementos (`q8_0`) o compatible.
- Descargas muy bajas (138) y ningun like en el repositorio: la comunidad de verificacion es escasa; la sonda de herramientas la ejecuta el propio autor y no es un benchmark estandar.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-STRIX-LEAN-GGUF
- Escalera completa de cuantizaciones: https://huggingface.co/kingjones777/PhoneLLM-Alpha-1-ROCmFP4-GGUF
- Modelo base PhoneLLM Alpha 1: https://huggingface.co/pipecat-ai/phonellm-alpha-1
- Build NVFP4 para NVIDIA Blackwell: https://huggingface.co/pipecat-ai/phonellm-alpha-1-nvfp4
- Modelo base Nemotron 3 Nano 30B-A3B: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Pipecat: https://www.pipecat.ai/
- Daily: https://www.daily.co/
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
