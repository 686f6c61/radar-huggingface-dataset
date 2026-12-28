# ggufvault/Arch-Router-1.5B-i1-GGUF

## Resumen

Arch-Router-1.5B-i1-GGUF es la version cuantizada en formato GGUF del modelo Arch-Router-1.5B de Katanemo, publicada por el usuario ggufvault. Se trata de un modelo especializado en enrutamiento de consultas (routing) y clasificacion de preferencias, disenado para decidir que modelo o dominio debe atender una peticion dentro de un sistema multi-modelo. Su relevancia actual radica en que permite desplegar un enrutador ligero en local, sin depender de APIs externas.

El modelo base emplea la arquitectura Qwen2ForCausalLM con 1.543.714.304 parametros totales (aproximadamente 1,54B) y una ventana de contexto de 32.768 tokens. Esta version i1-GGUF aplica cuantizaciones no lineales compactas con proteccion de tensores de salida y embedding en Q8_0, pensadas para ejecucion en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La ficha corresponde exclusivamente a la variante cuantizada; los datos de entrenamiento y capacidades del modelo original se desconocen en detalle mas alla de lo indicado en la model card, por lo que se marcan como no disponibles cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2ForCausalLM (transformer causal) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (imatrix); Q8_0/Q6_K/Q5_K_M/Q4_K_M en repo separado |
| Idiomas soportados | ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); plantilla ChatML embebida |

Datos adicionales: modelo base katanemo/Arch-Router-1.5B, linaje upstream Qwen/Qwen2.5-1.5B-Instruct, tamano del repositorio 2,8 GB, libreria transformers, pipeline text-generation. Parametros de generacion por defecto del origen: temperature=0,7, top_p=0,8, top_k=20, repetition_penalty=1,1.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen2 (Qwen2ForCausalLM), con 1,54B de parametros y contexto de 32K tokens. La cuantizacion se ha realizado con llama.cpp mediante cuantizaciones no lineales compactas del tipo IQ* con proteccion de tensores de salida y embedding en Q8_0, un perfil denominado sota_protect y construido a partir del corpus de referencia bartowski_v6.

El corpus de calibracion es el GGUFVault v6 Hybrid, compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, es decir, una mezcla estratificada de chat multi-turno, tool calling, cadenas de pensamiento matematicas y codigo. No se dispone de informacion sobre el entrenamiento del modelo base original (tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas especificas de ese entrenamiento: no disponible.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Enrutamiento de consultas y seleccion de preferencias, tarea principal del modelo segun sus etiquetas (routing, preference).
- Soporte de tool calling / function calling mediante etiquetas XML `tools`, `tool_call` y `tool_response` en la plantilla Jinja2.
- Capacidad de clasificacion de dominio sobre prompts largos gracias a la ventana de 32K tokens.
- Integracion en conversaciones multi-turno con roles system, user, assistant y tool.
- Compatibilidad con los endpoints y clientes habituales de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Enrutamiento multi-modelo en produccion: Arch-Router decide que modelo o proveedor debe responder a cada consulta, ahorrando coste y latencia al no enviar todas las peticiones al modelo mas grande.
- Clasificacion de dominios en un gateway LLM: integrado como primer eslabon de un proxy de inferencia, etiqueta la consulta (codigo, matematicas, chat, tool use) antes de redirigirla.
- Seleccion de preferences en aplicaciones personalizadas: el modelo puntua o clasifica preferencias del usuario para elegir entre respuestas candidatas.
- Filtrado de intenciones en sistemas de agentes: con contexto de 32K puede recibir el historial completo y decidir si la siguiente accion requiere tool calling.
- Despliegue local en portatil o estacion de trabajo con Ollama o LM Studio: al tratarse de una cuantizacion IQ3_M/IQ4_XS de 1,54B, cabe en GPUs consumer y permite probar el enrutador sin infraestructura en nube.
- Pipeline de evaluacion de routers: usado como linea base comparativa al medir la precision de seleccion de modelo frente a heuristicas o a clasificadores tradicionales.
- Preprocesamiento de datos en fine-tuning: etiquetar consultas por dominio en un dataset de instrucciones antes de entrenar o curar un SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizaciones IQ3_M/IQ4_XS, aproximadamente 1,0-1,5 GB de VRAM para los pesos mas el contexto KV; con Q4_K_M en torno a 1,2 GB; con IQ4_NL/XS ligeramente por debajo.
- Cabe en GPUs consumer: si, en tarjetas de 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090 con enorme margen) y en Apple Silicon con 8 GB unificados.
- GPUs de datacenter: compatible con A100, H100, L40S y similares, aunque el modelo es mucho mas pequeno de lo que estas tarjetas justificarian.
- Despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints; TGI y vLLM no se mencionan en la informacion disponible.
- Plantilla Jinja2: incluida en el GGUF (`tokenizer.chat_template`, 2.506 caracteres) y lista para `--jinja`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arch-Router-1.5B-i1-GGUF (este) | 1,54B | 32K | Routing / preference | other | HF (GGUF) |
| katanemo/Arch-Router-1.5B | 1,54B | 32K | Routing / preference | other | HF (full weights) |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32K | Chat general | no disponible | HF |
| ggufvault/Arch-Router-1.5B-GGUF | 1,54B | 32K | Routing / preference | other | HF (K-quants) |

El modelo base comparte arquitectura y tamano con Qwen2.5-1.5B-Instruct, del que deriva, por lo que la diferencia funcional es la especializacion en enrutamiento. No se dispone de datos comparativos de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Licencia `other`: es necesario revisar los terminos especificos del modelo base katanemo/Arch-Router-1.5B antes de uso comercial; no se detallan en la informacion disponible.
- Idioma: solo ingles; el rendimiento en castellano no esta garantizado.
- Alucinacion: como todo modelo generativo, puede producir etiquetas o decisiones de enrutamiento incorrectas; conviene validar con umbrales y evaluacion propia.
- Cuantizacion agresiva: las variantes IQ3_M e IQ4_XS pueden degradar ligeramente la precision de clasificacion frente a los pesos completos; se recomienda validar la variante elegida con un conjunto representativo de consultas.
- Uso en produccion: el modelo no incluye mecanismos propios de seguridad ni moderacion; requiere filtros adicionales en el gateway.
- Plantilla ChatML y tokens EOS (`<|im_start|>`, `<|im_end|>`): un uso incorrecto de la plantilla degradara la salida, especialmente en tool calling.
- Sesgos conocidos: no disponible.
- Contexto: aunque soporta 32K tokens, no se dispone de informacion sobre la calidad del modelo en ventanas muy largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/Arch-Router-1.5B-i1-GGUF
- Modelo base: https://huggingface.co/katanemo/Arch-Router-1.5B
- Linaje upstream: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repo de K-quants estandar: https://huggingface.co/ggufvault/Arch-Router-1.5B-GGUF
- Pagina del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
