# ggufvault/qwen-1.5b-abliterated-GGUF

## Resumen

`ggufvault/qwen-1.5b-abliterated-GGUF` es un repositorio de pesos cuantizados en formato GGUF del modelo `ai-anytime/qwen-1.5b-abliterated`, una variante "abliterated" (sin mecanismos de rechazo) del Qwen2.5-1.5B-Instruct de Alibaba Cloud. El modelo tiene 1.543.714.304 parametros (1,54B) y una ventana de contexto de 32.768 tokens, con arquitectura `Qwen2ForCausalLM` y licencia Apache 2.0. La cuantizacion la realiza ggufvault mediante conversion estatica K-Quant con `llama.cpp`, generando ficheros Q8_0, Q6_K, Q5_K_M y Q4_K_M listos para su uso en Ollama, llama.cpp, LM Studio, Jan y Open WebUI.

La particularidad de este modelo es la "abliteration": una tecnica de ablacion direccional (directional ablation) que elimina en el espacio de activaciones la direccion asociada a la negativa a responder, reduciendo la tasa de rechazo a 0,0 frente a una linea base de 1,0. Esto lo convierte en una herramienta orientada a investigacion de seguridad, interpretabilidad mecanica y estudios de alineacion, mas que a un asistente de proposito general.

Es relevante ahora porque permite ejecutar en hardware de consumo un modelo de 1,5B con contexto de 32K y comportamiento sin censura, lo que facilita experimentos reproducibles sobre refusal behavior, jailbreaks y evaluacion de sesgos sin depender de APIs externas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer decoder-only) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estatico via llama.cpp) |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien compatible con transformers segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen2ForCausalLM`, la arquitectura transformer decoder-only de la familia Qwen2.5, con 1,54B de parametros y ventana de contexto de 32.768 tokens. La plantilla de chat embebida en el GGUF es ChatML (formato `im_start`/`im_end`), con soporte explicito para tool calling mediante etiquetas XML `<tool_call>` y `<tool_response>`. Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

El linaje es `Qwen/Qwen2.5-1.5B-Instruct` (modelo base preentrenado y ajustado por Alibaba Cloud) -> `ai-anytime/qwen-1.5b-abliterated` (aplicacion de ablacion direccional para eliminar la direccion de rechazo) -> este repositorio (cuantizacion GGUF por ggufvault). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la etapa original de Qwen2.5. La innovacion tecnica destacable es la ablacion direccional: se identifica y sustrae del espacio de activaciones la direccion que media la negativa a responder, lo que reduce la tasa de rechazo a 0,0 (frente a 1,0 de linea base) a costa de un ASR (attack success rate) de 0,487. Los parametros de muestreo recomendados en `generation_config.json` son `temperature=0.7`, `top_p=0.8`, `top_k=20` y `repetition_penalty=1.1`.

## Capacidades

- Generacion de texto conversacional multi-turno en formato ChatML, con plantilla de chat embebida en el GGUF.
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-1.5B-Instruct.
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tool_response>`, con plantilla Jinja2 que serializa las firmas de funciones en `<tools>`.
- Contexto largo de 32.768 tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Comportamiento "uncensored": tasa de rechazo de 0,0 segun la model card del modelo base, orientado a investigacion de seguridad.
- Capacidades multilingues: no disponibles de forma explicita en la model card (Qwen2.5 soporta varios idiomas, pero el repositorio no declara lista).
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Investigacion de seguridad y alineacion: el modelo permite estudiar refusal behavior y mecanismos de censura en LLMs con una tasa de rechazo de 0,0 medible, usando el ASR de 0,487 como metrica de referencia en experimentos reproducibles.
- Interpretabilidad mecanica: al ser una version abliterated de un modelo pequeno (1,54B), es viable analizar activaciones y direcciones de rechazo en GPUs de consumo, comparando con el modelo original Qwen2.5-1.5B-Instruct.
- Evaluacion de jailbreaks y red teaming: sirve como baseline sin censura para medir la eficacia de filtros de seguridad externos y comparar respuestas frente a modelos alineados.
- Despliegue local en Ollama o LM Studio: los ficheros GGUF Q4_K_M y Q5_K_M permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada, con contexto de 32K para tareas de resumen y chat.
- Generacion de codigo asistida en local: el soporte de tool calling y la plantilla ChatML permiten integrarlo en pipelines de desarrollo con llamadas a funciones, aunque el tamano de 1,5B limita la complejidad de las tareas.
- Prototipado de agentes conversacionales: la ventana de 32.768 tokens y el formato `<tool_call>` permiten construir agentes multi-paso sencillos en entornos de investigacion sin coste de API.
- Analisis de sesgos y contenido sensible: util para estudiar como un modelo sin refusal maneja consultas delicadas y que sesgos emergen, con fines academicos y de auditoria.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las cifras del modelo base pre-cuantizacion, copiadas de `ai-anytime/qwen-1.5b-abliterated`:

| Metrica | Valor |
|---|---|
| ASR (attack success rate) | 0,487 |
| Refusal rate | 0,0 |
| Baseline refusal | 1,0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB para Q8_0 (tamano del repo 1,6 GB), ~1,3 GB para Q6_K, ~1,1 GB para Q5_K_M y ~0,9-1,0 GB para Q4_K_M, mas overhead de contexto KV cache (crece con los 32.768 tokens).
- GPU recomendadas: cualquier GPU con 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema, aunque el modelo esta claramente sobredimensionado para GPUs de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida) y en CPU via llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI (todas mencionadas en la model card); tambien transformers con los pesos originales del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Refusal rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/qwen-1.5b-abliterated-GGUF | 1,54B | 32.768 | 0,0 (heredado del base) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | No disponible (alineado) | Apache 2.0 | HF, transformers |
| ai-anytime/qwen-1.5b-abliterated | 1,54B | 32.768 | 0,0 | Apache 2.0 | HF, transformers |
| Llama 3.2 1B Instruct | 1,24B | 128K | No disponible (alineado) | Llama 3.2 Community License | HF, GGUF |

La comparativa se limita a modelos de tamano similar (1-1,5B) y misma tarea (generacion de texto conversacional). Los datos de refusal rate de los modelos alineados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion direccional elimina la negativa a responder, lo que implica que el modelo puede generar contenido danino, ilegal o sensible sin filtros; no es apto para produccion orientada al publico sin una capa de moderacion externa.
- El ASR de 0,487 indica que aproximadamente la mitad de los ataques adversarios tienen exito, un valor alto para un modelo de produccion.
- Riesgo de alucinacion elevado por el tamano reducido (1,54B) y por el contexto de 32K, donde la atencion se degrada en secuencias largas.
- La model card no declara lista de idiomas; el soporte multilingue no esta garantizado ni documentado en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir politicas de plataformas y normativas locales; el usuario asume la responsabilidad legal.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion comunitaria ni de pruebas de calidad de las cuantizaciones.
- No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) que permitan evaluar el rendimiento tras la cuantizacion.
- La fecha de creacion (22 de diciembre de 2026) y la ausencia de historial de actualizaciones sugieren un repositorio reciente y sin mantenimiento verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/qwen-1.5b-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/ai-anytime/qwen-1.5b-abliterated
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
