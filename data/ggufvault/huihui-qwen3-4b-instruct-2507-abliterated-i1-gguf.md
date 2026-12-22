# ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF

## Resumen

Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF es una version cuantizada en formato GGUF del modelo Huihui-Qwen3-4B-Instruct-2507-abliterated, publicada por el usuario ggufvault. Se trata de una variante "abliterated" (eliminacion de direcciones de rechazo en los pesos) del Qwen3-4B-Instruct-2507 original de Qwen, con 4.022.468.096 parametros y una arquitectura Qwen3ForCausalLM de tipo transformer denso.

El modelo emplea cuantizacion no lineal IQ4_XS generada con llama.cpp e iMatrix, orientada a despliegue local en motores como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. Su relevancia reside en ofrecer una ventana de contexto de hasta 262.144 tokens en un modelo de 4B parametros, con licencia Apache 2.0 y un perfil de cuantizacion afinado con un corpus mixto de chat, tool calling, codigo y razonamiento.

El repositorio ocupa 2,4 GB y esta pensado para entornos con VRAM limitada, manteniendo el formato de chat ChatML de la familia Qwen con soporte de etiquetas think y function calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer denso) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_XS (iMatrix), con proteccion Q8_0 en tensores de salida y embedding |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); libreria transformers |
| Modelo base | huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated |
| Linea upstream | Qwen/Qwen3-4B-Instruct-2507 |
| Plantilla de chat | ChatML (Qwen / thinking-ready), Jinja2 embebida en tokenizer.chat_template |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.7, top_p=0.8, top_k=20 |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3 (Qwen3ForCausalLM) con 4,02B parametros. No es un modelo MoE: todos los parametros participan en cada token generado. La ventana de contexto maxima declarada es de 262.144 tokens. La plantilla de chat ChatML se copio de huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated, con soporte Jinja2 (`--jinja`) y etiquetas think.

La variante "abliterated" proviene de huihui-ai, que aplica tecnicas de abliteracion sobre los pesos del Qwen3-4B-Instruct-2507 para reducir los mecanismos de rechazo. Sobre esa variante, ggufvault aplica una cuantizacion IQ4_XS con iMatrix y proteccion Q8_0 en tensores de salida y embedding. El corpus de calibracion es `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo declarado de cubrir chat multi-turno, function calling, razonamiento matematico y codigo. No se dispone de datos sobre el numero de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato ChatML, con soporte de system prompt y turnos multi-turno.
- Razonamiento y matematicas: el modelo base Qwen3-4B-Instruct-2507 reporta resultados en AIME25, HMMT25 y ZebraLogic, y la plantilla admite etiquetas think para modo de razonamiento.
- Generacion de codigo: el modelo base reporta resultados en LiveCodeBench v6, MultiPL-E y Aider-Polyglot.
- Tool calling / function calling: la plantilla Jinja2 incluye soporte explicito para `<tools>` y `<tool_call>` con argumentos en JSON.
- Capacidades de agente: el modelo base reporta resultados en BFCL-v3, TAU1-Retail, TAU1-Airline y TAU2-Retail.
- Multilingue: no disponible en la informacion proporcionada (los tags no detallan idiomas).
- Modo "uncensored": la variante abliterated reduce los rechazos del modelo original.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno largas con historial extenso y documentos de referencia, desplegado en local via Ollama o llama.cpp.
- Agentes con tool calling: la plantilla ChatML con `<tools>` y `<tool_call>` permite integrar el modelo en pipelines que invocan APIs externas, con soporte de function calling en JSON.
- Generacion de codigo en local: el modelo base reporta 35,1 en LiveCodeBench v6 y 76,8 en MultiPL-E; la cuantizacion IQ4_XS permite ejecutarlo en GPU de consumo para asistencia de codigo en IDE.
- Razonamiento matematico asistido: el modelo base reporta 47,4 en AIME25 y 31,0 en HMMT25; util para resolucion de problemas paso a paso con etiquetas think.
- Procesamiento de documentos largos: la ventana de 256K tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo extensas sin troceado agresivo.
- Despliegue en entornos sin conexion: al ser GGUF con licencia Apache 2.0, puede ejecutarse en estaciones de trabajo aisladas con LM Studio, Jan o llama.cpp sin dependencia de APIs externas.
- Generacion creativa y redaccion: el modelo base reporta 83,5 en Creative Writing v3 y 83,4 en WritingBench; la variante abliterated reduce rechazos en contenido creativo sensible.

## Benchmarks y rendimiento

Los datos siguientes corresponden al modelo base Qwen/Qwen3-4B-Instruct-2507 (cifras de referencia previas a la cuantizacion), copiados en la model card:

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2* | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |

No se han publicado resultados de benchmarks especificos para la version cuantizada IQ4_XS ni para la variante abliterated en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,4 GB en IQ4_XS; la VRAM necesaria es aproximadamente 2,5-3,5 GB incluyendo overhead de contexto KV cache, que crece con la longitud de contexto (hasta 256K tokens puede requerir bastante mas memoria).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para contexto corto; para contexto largo (decenas de miles de tokens) se recomienda 8-16 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; tambien en GPUs integradas o CPU con suficiente RAM.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF (este) | 4,02B | 262.144 | Apache 2.0 | GGUF IQ4_XS | Variante abliterated cuantizada |
| Qwen3-4B-Instruct-2507 (base upstream) | 4,02B | 262.144 | Apache 2.0 | safetensors | Modelo original sin abliterar |
| Huihui-Qwen3-4B-Instruct-2507-abliterated | 4,02B | 262.144 | Apache 2.0 | safetensors | Variante abliterated sin cuantizar |
| ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF | 4,02B | 262.144 | Apache 2.0 | GGUF Q8_0/Q6_K/Q5_K_M/Q4_K_M | Cuantizaciones K-quants estandar del mismo autor |

No se dispone de datos de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina mecanismos de rechazo, lo que reduce las salvaguardas del modelo original y puede generar contenido que el Qwen3-4B-Instruct-2507 rechazaria; requiere revision y filtrado en produccion.
- Riesgo de alucinacion inherente a modelos de 4B parametros; no se han publicado evaluaciones de fiabilidad especificas para la variante cuantizada.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a los pesos originales en safetensors; el impacto exacto en benchmarks no esta documentado.
- La ventana de 262.144 tokens es la maxima declarada, pero el rendimiento en contextos muy largos con cuantizacion de 4 bits no esta verificado.
- Idiomas soportados no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Licencia Apache 2.0 permite uso comercial, pero la variante abliterated puede incumplir politicas de uso aceptable de terceros; revisar terminos antes de desplegar.
- El modelo tiene 0 descargas y 0 likes en el Hub, sin historial de validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-i1-GGUF
- Modelo base (abliterated): https://huggingface.co/huihui-ai/Huihui-Qwen3-4B-Instruct-2507-abliterated
- Modelo upstream (Qwen): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones K-quants estandar del mismo autor: https://huggingface.co/ggufvault/Huihui-Qwen3-4B-Instruct-2507-abliterated-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
