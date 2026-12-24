# ggufvault/AgentCPM-Explore-i1-GGUF

## Resumen

AgentCPM-Explore-i1-GGUF es la edicion cuantizada en formato GGUF del modelo openbmb/AgentCPM-Explore, publicada por el usuario ggufvault. El modelo original pertenece a la familia Qwen3 (arquitectura Qwen3ForCausalLM) y su linaje ascendente es Qwen/Qwen3-4B-Thinking-2507, lo que lo situa como un modelo de 4.411.424.256 parametros (etiquetado como 4.02B en la model card) orientado a generacion de texto conversacional con capacidades de razonamiento y de agente.

El repositorio ofrece cuantizaciones no lineales IQ4_NL e IQ4_XS generadas con llama.cpp mediante calibracion iMatrix (perfil sota_protect, corpus bartowski_v6), con proteccion de tensores de salida y embeddings en Q8_0. El objetivo es permitir el despliegue local del modelo en entornos de consumo mediante Ollama, llama.cpp, LM Studio, Jan y Open WebUI, manteniendo una ventana de contexto maxima de 262.144 tokens.

Su relevancia actual reside en que traslada un modelo de 4B con modo thinking y soporte de function calling a un formato ejecutable en hardware modesto, con licencia Apache 2.0 y plantilla de chat ChatML compatible con el ecosistema Qwen. La model card incluye ademas las cifras de benchmarks del modelo base pre-cuantizacion, lo que permite estimar el rendimiento esperado tras la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 4.411.424.256 (etiquetado como 4.02B en la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (calibracion iMatrix, perfil sota_protect, tensores de salida/embeddings en Q8_0) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, Ollama, LM Studio, Jan, Open WebUI) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3ForCausalLM, un transformer causal decoder-only de la familia Qwen3. El modelo base openbmb/AgentCPM-Explore deriva de Qwen/Qwen3-4B-Thinking-2507, un modelo de 4B parametros entrenado con modo thinking (etiquetas think) y plantilla de chat ChatML con tokens especiales `<|im_start|>` y `<|im_end|>`. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset del modelo base ni si se aplicaron fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La cuantizacion de este repositorio utiliza un perfil iMatrix (i1-GGUF) con el corpus de calibracion bartowski_v6, descrito como una mezcla hibrida de chat, tool calling, codigo y chain-of-thought. La composicion del dataset de calibracion incluye Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. Se aplica proteccion de tensores de salida y embeddings en Q8_0 (perfil sota_protect) para reducir la degradacion en las capas mas sensibles a la cuantizacion. La plantilla Jinja2 de chat viene embebida en el campo `tokenizer.chat_template` del GGUF y soporta tool calling mediante etiquetas XML `<tools>`, `<tool_call>` y `<tool_response>`.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Modo de razonamiento (thinking) heredado de Qwen3-4B-Thinking-2507, con etiquetas think.
- Razonamiento matematico y de conocimiento general (heredado del modelo base).
- Generacion de codigo y resolucion de problemas de programacion.
- Tool calling / function calling mediante JSON dentro de etiquetas `<tool_call>` y respuestas en `<tool_response>`.
- Soporte de agentes y razonamiento multi-paso, con gestion de conversaciones multi-turno con herramientas.
- Capacidades multilingues limitadas al ingles segun la model card (idioma declarado: en).
- Capacidades de vision y audio: no disponibles.

## Casos de uso

- Asistentes conversacionales locales: el modelo puede gestionar conversaciones multi-turno en ingles con una ventana de 262.144 tokens, ejecutandose en local via Ollama o llama.cpp sin dependencia de la nube.
- Agentes de automatizacion de tareas: con soporte de function calling y razonamiento multi-paso, se puede integrar en flujos donde el modelo decide que herramienta invocar y procesa la respuesta en etiquetas `<tool_response>`.
- Generacion de codigo asistida en IDE: el modelo hereda capacidades de LiveCodeBench y CFEval del base; puede usarse en entornos como LM Studio o Jan integrados con el editor para autocompletado y explicacion de codigo.
- Resolucion de problemas matematicos y reasoning: el modo thinking permite generar cadenas de razonamiento antes de la respuesta final, util para tutoria y verificacion de calculos.
- Despliegue en entornos con recursos limitados: las cuantizaciones IQ4_NL e IQ4_XS reducen el peso del modelo para ejecutarse en GPU de consumo o incluso CPU, siendo adecuado para prototipado y demos locales.
- Procesamiento de documentos largos en ingles: la ventana de 256K tokens permite resumir, extraer informacion o responder preguntas sobre textos extensos sin trocear en exceso.
- Integracion via API compatible: los tags indican endpoints_compatible, de modo que puede servirse con un servidor compatible con la API de OpenAI y consumirse desde aplicaciones existentes.

## Benchmarks y rendimiento

Las cifras siguientes corresponden al modelo base pre-cuantizacion (Qwen/Qwen3-4B-Thinking-2507) tal como aparecen en la model card; no hay benchmarks especificos de la version GGUF cuantizada.

| Benchmark | Qwen3-30B-A3B Thinking | Qwen3-4B Thinking | Qwen3-4B-Thinking-2507 |
|---|---|---|---|
| MMLU-Pro | 78.5 | 70.4 | 74.0 |
| MMLU-Redux | 89.5 | 83.7 | 86.1 |
| GPQA | 65.8 | 55.9 | 65.8 |
| SuperGPQA | 51.8 | 42.7 | 47.8 |
| AIME25 | 70.9 | 65.6 | 81.3 |
| HMMT25 | 49.8 | 42.1 | 55.5 |
| LiveBench 20241125 | 74.3 | 63.6 | 71.8 |
| LiveCodeBench v6 (25.02-25.05) | 57.4 | 48.4 | 55.2 |
| CFEval | 1940 | 1671 | 1852 |
| OJBench | 20.7 | 16.1 | 17.9 |
| IFEval | 86.5 | 81.9 | 87.4 |
| Arena-Hard v2 | 36.3 | 13.7 | 34.9 |
| Creative Writing v3 | 79.1 | 61.1 | 75.6 |
| WritingBench | 77.0 | 73.5 | 83.3 |
| BFCL-v3 | 69.1 | 65.9 | 71.2 |
| TAU1-Retail | 61.7 | 33.9 | 66.1 |
| TAU1-Airline | 32.0 | 32.0 | 48.0 |
| TAU2-Retail | 34.2 | 38.6 | 53.5 |
| TAU2-Airline | 36.0 | 28.0 | 58.0 |

No se han publicado resultados de benchmarks en la informacion disponible para esta cuantizacion GGUF concreta.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5.8 GB en total; las cuantizaciones IQ4_NL e IQ4_XS de un modelo de ~4.4B parametros suelen situarse en torno a 2.5-3 GB de pesos, a lo que se anade el overhead de contexto KV (que crece con la ventana; con 256K tokens el consumo de KV es significativo y puede requerir tecnicas como KV cache cuantizado).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM puede ejecutar las cuantizaciones IQ4; para ventanas de contexto largas se recomienda 16 GB o mas (RTX 4090, A100, H100) por el coste del KV cache.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y GPUs integradas con suficiente memoria unificada; en GPUs de 8 GB cabe la cuantizacion con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI, segun los tags del repositorio; tambien puede servirse con endpoints compatibles con la API de OpenAI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AgentCPM-Explore-i1-GGUF (este) | ~4.4B (4.02B etiquetado) | 262.144 | apache-2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantizacion iMatrix de openbmb/AgentCPM-Explore |
| openbmb/AgentCPM-Explore | 4.02B | 262.144 | apache-2.0 | safetensors (no confirmado) | Modelo base sin cuantizar |
| Qwen/Qwen3-4B-Thinking-2507 | 4.02B | 262.144 | apache-2.0 (segun linaje) | safetensors | Modelo de origen del linaje, con modo thinking |
| Qwen3-4B Thinking | 4.02B | no disponible | apache-2.0 | safetensors | Version anterior del base, con benchmarks en la tabla |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la model card; al estar entrenado principalmente en ingles, puede presentar sesgos propios de los datos anglosajones.
- Riesgo de alusionacion: como cualquier modelo generativo, puede producir contenido plausible pero incorrecto; el modo thinking no elimina este riesgo y las cuantizaciones IQ4 pueden incrementar ligeramente la degradacion respecto al modelo en punto flotante.
- Limitaciones de idioma: la model card declara unicamente ingles ("en"); no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Limitaciones de contexto: aunque la ventana es de 262.144 tokens, el consumo de memoria KV a esa longitud puede limitar el despliegue en GPU de consumo.
- Restricciones de licencia: apache-2.0 permite uso comercial con las obligaciones habituales de atribucion y conservacion del aviso de licencia; conviene verificar la licencia del modelo base openbmb/AgentCPM-Explore y del linaje Qwen3.
- Caveat de produccion: la model card no incluye benchmarks de la version cuantizada; se recomienda evaluar la degradacion de rendimiento en las tareas concretas antes de usar en produccion. Los archivos de cuantizacion IQ4 son especificos de llama.cpp y requieren versiones recientes del runtime.
- Plantilla de chat: es necesario usar la plantilla ChatML embebida con `--jinja` en llama.cpp y respetar los tokens de parada `<|im_end|>` e `<|im_start|>` para evitar respuestas truncadas o mal formadas en tool calling.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/AgentCPM-Explore-i1-GGUF
- Modelo base: https://huggingface.co/openbmb/AgentCPM-Explore
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Cuantizaciones K-Quants del mismo autor: https://huggingface.co/ggufvault/AgentCPM-Explore-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
