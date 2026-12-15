# Grawnch/Qwen3.8-27B-2.68bpw-Weave

## Resumen

Qwen3.8-27B-2.68bpw-Weave es un checkpoint cuantizado de forma agresiva del modelo Qwen/Qwen3.8-27B, publicado por el usuario Grawnch bajo el formato propietario "Weave" (wave-quant). El modelo comprime los pesos a un presupuesto efectivo de 2,6789 bits por peso, lo que reduce el repositorio completo a 8,63 GiB en disco (9,3 GB segun la API de Hugging Face), permitiendo ejecutar un modelo de 27.000 millones de parametros en GPUs Blackwell de consumo con 12 GB de VRAM.

El checkpoint incluye decodificacion especulativa mediante Multi-Token Prediction (MTP) calibrado en la capa 64, y se distribuye junto con un runtime propietario en formato SASS precompilado para arquitectura sm_120 (Blackwell), denominado qfn_sm120_unified, en su version v22.4.0. La relevancia actual reside en que demuestra una via practica para servir modelos de 27B en hardware consumer Blackwell con velocidades de decodificacion de 97-182 tok/s, algo inusual para ese tamano en GPUs de gama alta de consumo.

La licencia declarada es Apache 2.0, heredada del modelo base, aunque el uso practico esta fuertemente condicionado por la dependencia del runtime propietario Weave y por el requisito de GPU sm_120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido de 64 capas (modelo base Qwen3.8-27B) con MTP en capa 64 |
| Parametros totales | 27.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por defecto en servidor; prefill medido hasta 32.768 tokens |
| Tipos de cuantizacion | Weave wave-quant, 2,6789 bpw efectivos (2.68 bpw nominal) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentado (globals.safetensors, layers_00_03.safetensors a layers_60_63.safetensors, mtp.safetensors, sm120_manifest.json) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen3.8-27B es un transformer hibrido de 64 capas, segun la model card. La cuantizacion Weave aplica un esquema wave-quant con un presupuesto de pesos de 2,6789 bits por peso, lo que situa el checkpoint completo en 8,63 GiB. Los shards estan aplanados en la raiz del repositorio junto con el tokenizer, la plantilla de chat (chat_template.jinja) y un manifiesto sm120_manifest.json.

La innovacion tecnica principal es la integracion de Multi-Token Prediction (MTP) calibrado en la capa 64 para decodificacion especulativa, que permite generar varios tokens por paso de decodificacion y acelera la inferencia en modo especulativo. El checkpoint se distribuye con un runtime SASS precompilado exclusivo para sm_120 (Blackwell) que expone un servidor compatible con la API de OpenAI y con la API de Anthropic Messages. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si el modelo base empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat, con soporte de modo de razonamiento (thinking mode) mediante etiquetas think, que se pueden emitir en delta.reasoning_content o en linea en el contenido.
- Tool calling y function calling completos: definicion de herramientas, respuestas multi-turno con rol tool y conversion automatica de XML a JSON tipado con streaming de argumentos.
- Razonamiento multi-paso y uso en agentes, con endpoints compatibles con OpenAI Responses API (Codex CLI) y Anthropic Messages API (Claude Code).
- Generacion de codigo, con soporte de Fill-in-the-Middle (FIM) mediante el token <|fim_prefix|>.
- Generacion de JSON estructurado mediante response_format (json_object y json_schema).
- Decodificacion especulativa integrada (MTP) que acelera la generacion en codigo, matematicas, JSON y prosa.
- Batching continuo con peticiones concurrentes que comparten la GPU.
- Cache de prefijo fijada de forma asincrona para reutilizar prefijos de sistema y esquemas de herramientas.
- Control de presupuesto de razonamiento (thinking_token_budget) y guardas anti-repeticion.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo soporta tool calling, FIM y streaming de argumentos, por lo que puede integrarse en editores o CLIs tipo Claude Code o Codex CLI usando los endpoints /v1/messages y /v1/responses. Su velocidad especulativa en codigo (150,08 tok/s) lo hace apto para edicion interactiva.
- Atencion al cliente automatizada: el servidor expone /v1/chat/completions con streaming SSE y batching continuo, lo que permite gestionar conversaciones multi-turno concurrentes con contexto de hasta 8.192 tokens por defecto.
- Generacion de JSON estructurado en pipelines: con response_format json_schema y el modo especulativo (181,04 tok/s en JSON), es adecuado para extraccion de datos y salida validada en servicios backend.
- Agentes autonomos con herramientas: el soporte de tool calling multi-turno, el presupuesto de razonamiento configurable y la recuperacion automatica de etiquetas think permiten construir agentes que encadenan llamadas a funciones sin abortar la respuesta.
- Despliegue en estacion de trabajo con GPU consumer: el perfil --force-12gb cabe en GPUs Blackwell de 12 GB con menos de 11,0 GiB residentes incluyendo MTP y KV de 8K, lo que permite servir el modelo en un equipo personal para pruebas y desarrollo.
- Servicio de inferencia de alta concurrencia: con batching continuo y decodificacion por lotes de hasta 536,6 tok/s en B=16, puede atender varias peticiones simultaneas en una RTX PRO 6000 o RTX 5090.
- Evaluacion de tecnicas de cuantizacion: el checkpoint y su runtime sirven como banco de pruebas para estudiar el impacto de 2,68 bpw en calidad frente al modelo base de 27B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se publican mediciones de throughput del runtime v1.5.1 en RTX PRO 6000 (sm_120a):

| Metrica | Contexto / lote | Medido (v1.5.1) |
|---|---|---|
| Decodificacion simple M=1 | B=1 | 97,34 tok/s |
| Decodificacion especulativa | B=1 | codigo 150,08; matematicas 182,69; JSON 181,04; prosa 138,69 tok/s |
| Decodificacion por lotes | B=4 / B=8 / B=16 (2K ctx) | 176,3 / 365,2 / 536,6 tok/s |
| Prefill S=512 | 512 tokens | 4.383,4 tok/s (116,81 ms) |
| Prefill S=2048 | 2.048 tokens | 4.943,0 tok/s (414,32 ms) |
| Prefill S=8192 | 8.192 tokens | 4.584,3 tok/s (1.786,98 ms) |
| Prefill S=32768 | 32.768 tokens | 3.521,9 tok/s (9.304,14 ms) |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 8,63 GiB en disco; el perfil de 12 GB consume menos de 11,0 GiB residentes incluyendo MTP y KV de 8K.
- GPU recomendadas: NVIDIA Blackwell sm_120, es decir, RTX PRO 6000 96 GB, RTX 5090 32 GB o GPUs Blackwell de consumo con 12 GB o mas. El runtime es SASS precompilado para sm_120 y no funciona en arquitecturas anteriores.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) y en Blackwell de 12 GB mediante el flag --force-12gb.
- Opciones de despliegue: runtime propietario Weave (qfn_sm120_unified v22.4.0), con servidor OpenAI-compatible en http://localhost:8000/v1, endpoints Anthropic Messages y OpenAI Responses, y CLI wv-serve. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Requisitos de software: Linux x86_64, Python 3.13, torch 2.14.1+cu130 (CUDA 13.0), transformers >= 5.22.1 y safetensors. Existe runtime para Windows segun la model card.
- Latencia y throughput: prefill de 116,81 ms para 512 tokens y 414,32 ms para 2.048 tokens; decodificacion simple de 97,34 tok/s y especulativa de hasta 182,69 tok/s en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-2.68bpw-Weave | 27B | 8.192 (hasta 32.768 en prefill) | Weave 2,68 bpw | Apache 2.0 | Hugging Face, runtime propietario sm_120 |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16/FP16 (presumible) | Apache 2.0 | Hugging Face |
| Alternativas de 27B cuantizadas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de calidad del modelo base ni de otras alternativas cuantizadas en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia total del runtime propietario Weave (qfn_sm120_unified), distribuido como wheel SASS precompilado; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Restriccion de hardware severa: solo funciona en GPU NVIDIA Blackwell sm_120; no es ejecutable en Ampere, Ada ni Hopper.
- La cuantizacion a 2,68 bpw es extremadamente agresiva y puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones de calidad que lo confirmen o refuten.
- La licencia Apache 2.0 aplica al modelo base, pero el runtime y el formato Weave son de terceros y su licencia de uso comercial no esta detallada en la informacion disponible.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se documentan tasas de alucinacion.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingue mas alla de la del modelo base.
- El contexto por defecto del servidor es 8.192 tokens, inferior a la ventana completa del modelo base.
- La model card menciona el uso de etiquetas think en el modo de razonamiento; los clientes deben gestionar correctamente su separacion del contenido para evitar fugas en la respuesta final.
- El modelo se publica con 1 like y 2.137 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Qwen3.8-27B-2.68bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Runtime universal Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- Requisitos del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/requirements.txt
