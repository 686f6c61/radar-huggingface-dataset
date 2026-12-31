# ggufvault/lumi-4b-GGUF

## Resumen

lumi-4b-GGUF es la distribucion cuantizada en formato GGUF del modelo lumi-4b, desarrollado por ceia-research y cuantizado por ggufvault para su ejecucion local con llama.cpp, Ollama, LM Studio o Jan. Se trata de un modelo de generacion de texto de 3.973.556.832 parametros (3,97B) orientado al portugues, derivado de la linea de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 mediante entrenamiento continuado y destilacion de conocimiento.

La relevancia de esta version reside en su ventana de contexto de 262.144 tokens y su arquitectura NemotronHForCausalLM, combinadas con cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso del modelo a un rango manejable en GPU de consumo. El repo ocupa 10,2 GB e incluye plantilla de chat ChatML con soporte de tool calling y un modo de razonamiento configurable, lo que permite integrarlo en flujos agente y de conversacion multi-turno.

El modelo esta pensado para desarrolladores que necesitan inferencia en portugues en maquinas locales sin depender de API externas, con un equilibrio entre contexto largo y requisitos de VRAM modestos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NemotronHForCausalLM (`nemotron_h`), transformer causal de la familia Nemotron 3 Nano |
| Parametros totales | 3.973.556.832 (3,97B) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Estaticas K-Quant: Q8_0, Q6_K, Q5_K_M, Q4_K_M (iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado) |
| Idiomas soportados | Portugues (pt), segun metadatos del Hub y model card |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base ceia-research/lumi-4b) |

Datos adicionales: libreria `transformers` con `custom_code`, pipeline `text-generation`, plantilla de chat ChatML (Qwen / Thinking-Ready) de 10.503 caracteres embebida en `tokenizer.chat_template`, tokens de parada `<|im_end|>` y `<|im_start|>`, y valores por defecto de generacion `temperature=1.0`, `top_p=1.0`.

## Arquitectura y entrenamiento

La arquitectura declarada es `NemotronHForCausalLM` (tipo `nemotron_h`), perteneciente a la familia NVIDIA Nemotron 3 Nano: un modelo causal de 3,97B de parametros con ventana maxima de 262.144 tokens. No se especifica en la informacion disponible si emplea mezcla de expertos (MoE), mezcla hibrida con capas de estado espacial u otros mecanismos, por lo que los parametros activos quedan como no disponibles.

El modelo base ceia-research/lumi-4b se ha obtenido en parte mediante entrenamiento continuado (continual-pretraining) y destilacion de conocimiento (knowledge-distillation) sobre corpus listados en la model card: FinePDFs-edu y FineWeb-2 de HuggingFaceFW, GigaVerbo-v2 de Polygl0t, Nemotron-CC-v2.1, Nemotron-Pretraining-Specialized-v1.1 y Nemotron-Pretraining-SFT-v1 de NVIDIA. No se detallan el numero total de tokens vistos, la composicion porcentual del dataset ni el uso explicito de RLHF o DPO; los datos de SFT vienen implícitos en el uso de Nemotron-Pretraining-SFT-v1. La cuantizacion concretada en este repositorio se realizo con llama.cpp y emplea un corpus de calibracion propio llamado `bartowski_v6` con mezcla estratificada de chat, tool calling, CoT matematico (gsm8k) y codigo Python (python_code_instructions_18k_alpaca).

## Capacidades

- Generacion de texto conversacional en portugues con plantilla ChatML.
- Modo de razonamiento encadenado (thinking) habilitable mediante la variable `enable_thinking` de la plantilla Jinja; se recomienda truncar el contenido think en turnos anteriores (`truncate_history_thinking`).
- Tool calling y function calling mediante bloques `<tool_call>` con JSON `{name, arguments}` y definicion de herramientas en `<tools>`.
- Soporte para conversaciones multi-turno con historial completo en una ventana de 262.144 tokens.
- Aplicaciones agente con multiples pasos de razonamiento y llamadas a herramientas.
- Capacidades inferidas del recipe de entrenamiento (code, matematicas, CoT), aunque la model card no detalla evaluaciones por tarea.
- No se declara soporte de vision, audio ni multimodalidad en la informacion disponible.

## Casos de uso

- Atencion al cliente en portugues: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) alojando el historial completo del cliente y la base de conocimiento en un unico prompt.
- Asistentes con tool calling en local: los bloques `<tool_call>` y `<tools>` permiten conectar el modelo a funciones de negocio (consulta de pedidos, busqueda documental) sin servidores externos.
- Generacion y revision de codigo en IDE: la ventana larga permite introducir archivos o varias dependencias en el contexto y el corpus de calibracion incluye codigo Python, lo que favorece tareas de autocompletado y refactorizacion locales.
- Procesamiento de documentos extensos en portugues: la combinacion de 262K de contexto y una cuantizacion ligera (Q4_K_M) encaja en resumen y extraccion sobre contratos, informes o expedientes judiciales sin troceado.
- Agentes ofimaticos o de automatizacion: con razonamiento think activable y llamadas a herramientas, el modelo puede planificar y ejecutar cadenas de acciones como consulta a APIs, redaccion de correos o actualizacion de registros.
- Chatbots escolares o de atencion publica en portugues sobre GPU de consumo: la licencia `other` debe revisarse antes de desplegar, pero la huella (unos pocos GB en Q4_K_M) permite operar el modelo en estaciones de trabajo modestas.
- Evaluacion comparativa de modelos destilados de Nemotron 3 Nano: util como punto de referencia local para medir cuantizaciones GGUF del mismo modelo base frente a las variantes i1.

## Benchmarks y rendimiento

La model card enlaza las graficas `pt_benchmarks.svg` y `en_benchmarks.svg` del modelo base ceia-research/lumi-4b, pero no reproduce resultados numericos en texto. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, no publicada por el autor): entre ~2,5 y 3,5 GB para Q4_K_M, ~3,5-4,5 GB para Q5_K_M y ~5-6 GB para Q6_K, dependiendo de la longitud de contexto activa.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM cubre todos los niveles; GPU de datacenter (A100, H100, L40S, RTX A6000) para maximizar contexto y concurrencia.
- GPU de consumo: cabe en RTX 4070, RTX 4080, RTX 4090, RTX 3090 y en portatiles con GPU discretas de 6-8 GB si se usa Q4_K_M y contexto contenido.
- Opciones de despliegue: llama.cpp (backend nativo de estos GGUF), Ollama, LM Studio, Jan, Open WebUI; despliegue servidor via `llama-server` o vLLM solo con pesos safetensors del modelo base.
- Latencia y throughput: no disponibles (el repo no publica mediciones).
- Aviso: la ventana de 262.144 tokens excede la VRAM de GPU de consumo si se explota al maximo; requiere tecnicas de KV cache fuera de GPU o atencion por bloques no documentadas en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| ggufvault/lumi-4b-GGUF (Q4_K_M) | 3,97B | 262.144 | pt | other | GGUF | Cuantizacion estatica K-Quant; rama i-Quant separada `lumi-4b-i1-GGUF` |
| ceia-research/lumi-4b | 3,97B | 262.144 | pt | other | safetensors | Modelo base sin cuantizar; mismas capacidades |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible en esta ficha | multilingue | no disponible en esta ficha | safetensors | Ancestro de la linea; no es específico de portugues |

La comparativa con alternativas externas de 4B orientadas a portugues (por ejemplo derivados de Llama o Qwen ajustados en `pt`) no se puede completar con datos verificables a partir de la informacion disponible; sus cifras de parametros, contexto y licencia deberian consultarse en sus propias fichas antes de fijar una decision.

## Limitaciones y advertencias

- Licencia `other`: se trata de una licencia no estandar. Antes de uso comercial hay que revisar integramente los terminos en el repositorio base ceia-research/lumi-4b y en NVIDIA-Nemotron-3-Nano-4B-BF16, ya que la cadena de dependencias puede imponer condiciones adicionales.
- El modelo esta declarado exclusivamente para portugues; la calidad en castellano, ingles u otros idiomas puede degradarse y no esta garantizada.
- No hay benchmarks numericos publicados en la informacion disponible; la calidad real frente al modelo base sin cuantizar y frente a alternativas no se puede cuantificar.
- La cuantizacion introduce perdida de precision; se recomienda validar Q4_K_M frente a Q8_0 en tareas sensibles (matematicas, tool calling estricto).
- Riesgo de alucinacion propio de un modelo de ~4B con destilacion: los hechos y citas deben verificarse en produccion.
- El modo de razonamiento (thinking) duplica el consumo de tokens y puede disparar latencias en contextos largos; hay que habilitar `truncate_history_thinking` para evitar crecimiento descontrolado del historial.
- `custom_code` en `transformers` implica confianza en el codigo del repositorio base al cargarlo con `trust_remote_code=True`.
- Contexto real util: aunque el limite es 262.144 tokens, no se documenta la degradacion de calidad mas alla de 32K-128K; conviene medir en el caso de uso concreto.
- No se declaran capacidades multimodales ni de audio; si el caso de uso las requiere, este modelo no es adecuado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/lumi-4b-GGUF
- Repositorio i1 (iQuants): https://huggingface.co/ggufvault/lumi-4b-i1-GGUF
- Modelo base: https://huggingface.co/ceia-research/lumi-4b
- Linea upstream: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Graficas de benchmarks del modelo base: https://huggingface.co/ceia-research/lumi-4b/resolve/main/pt_benchmarks.svg y https://huggingface.co/ceia-research/lumi-4b/resolve/main/en_benchmarks.svg
