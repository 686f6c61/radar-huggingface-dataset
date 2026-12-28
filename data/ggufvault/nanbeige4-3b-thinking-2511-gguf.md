# ggufvault/Nanbeige4-3B-Thinking-2511-GGUF

## Resumen

Nanbeige4-3B-Thinking-2511-GGUF es la version cuantizada en formato GGUF del modelo Nanbeige4-3B-Thinking-2511, publicado por el usuario ggufvault a partir del modelo original de Nanbeige (BOSS直聘, plataforma de empleo china). El modelo base es un transformer de 3.933.637.120 parametros (3,93B) con arquitectura LlamaForCausalLM y una ventana de contexto maxima de 65.536 tokens, disenado para generacion de texto conversacional con modo "thinking" (etiquetas think) y soporte de function/tool calling.

Esta version concreta resuelve el problema de despliegue local: ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, listas para ejecutarse en Ollama, llama.cpp, LM Studio, Jan y Open WebUI sin necesidad de GPU de datacenter. Es relevante ahora porque permite correr un modelo de 3,93B con contexto de 64K en hardware consumer, manteniendo un template de chat ChatML compatible con el ecosistema Qwen y con soporte de tool calling.

El repo ocupa 13,5 GB y acumula 1.106 descargas desde su creacion el 22 de diciembre de 2026, con licencia Apache 2.0 y soporte de idiomas ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parametros totales | 3.933.637.120 (3,93B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quant); edicion iMatrix aparte con IQ4_NL, IQ4_XS, IQ3_M, etc. |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (generado con llama.cpp); repo base en safetensors |
| Template de chat | ChatML (Qwen / thinking-ready), plantilla Jinja2 embebida en el GGUF |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Tamano del repo | 13,5 GB |
| Modelo base | Nanbeige/Nanbeige4-3B-Thinking-2511 |
| Linea de origen | Nanbeige/Nanbeige4-3B-Base |
| Cuantizado por | ggufvault |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de tipo LlamaForCausalLM con 3,93B de parametros. El modelo base Thinking-2511 se presenta como una variante "thinking" del Nanbeige4-3B-Base, es decir, entrenada para emitir razonamiento intermedio mediante etiquetas think antes de la respuesta final, y con un template de chat ChatML compatible con Qwen que incluye plantillas para function calling con bloques `<tools>` y `<tool_call>`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset del modelo original ni si se aplico RLHF, DPO u otro metodo de alineacion. Respecto al proceso de cuantizacion, la model card indica que las cuantizaciones usan el corpus de calibracion "GGUFVault v6 Hybrid (Chat + Tool + Code + CoT)", compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, pensado para cubrir chat multi-turno, llamadas a funciones, matematicas con cadena de pensamiento y codigo. El proceso se realizo con conversion K-Quant estatica de llama.cpp.

## Capacidades

- Generacion de texto conversacional multi-turno con template ChatML.
- Modo "thinking": el modelo emite razonamiento con etiquetas think (hereda la naturaleza Thinking-2511 del modelo base).
- Soporte de tool calling / function calling mediante bloques XML `<tools>`, `<tool_call>` y `<tool_response>`, con plantilla Jinja2 que gestiona llamadas encadenadas (multi-step tool).
- Razonamiento matematico y cadena de pensamiento, reforzado en el corpus de calibracion con GSM8K.
- Generacion de codigo, reforzada con codigo Python del corpus de calibracion.
- Capacidades multilingues limitadas a ingles y chino.
- Compatibilidad directa con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI.
- Sin capacidades de vision, audio ni multimodalidad segun la informacion disponible.

## Casos de uso

- Asistente conversacional local en Ollama: gracias a la cuantizacion Q4_K_M o Q5_K_M y a los 64K tokens de contexto, puede gestionar conversaciones largas en equipos consumer sin dependencia de la nube.
- Agentes con function calling en flujos de automatizacion: el template ChatML con soporte de `<tools>` y multi-step tool permite construir agentes que consulten APIs o ejecuten acciones encadenadas.
- Generacion de codigo asistida en el IDE: con cuantizacion Q6_K o Q8_0 mantiene calidad de codigo Python y puede integrarse en LM Studio o Jan para autocompletado y explicacion.
- Tutoria o resolucion de problemas matematicos paso a paso: el modo thinking produce cadenas de razonamiento utiles para explicar soluciones, reforzado por el corpus de calibracion con GSM8K.
- Sistemas de atencion al cliente bilingues ingles-chino: soporta los dos idiomas declarados, adecuado para mercados con usuarios chinos e internacionales.
- Clasificacion y extraccion de informacion con contexto largo: la ventana de 65.536 tokens permite procesar documentos extensos o historiales completos en una sola pasada.
- Prototipado de chatbots Open WebUI: el repo incluye plantilla Jinja2 lista para Open WebUI y endpoints compatibles, lo que reduce el tiempo de integracion.
- Investigacion sobre modelos "thinking" de 3B: permite reproducir experimentos de alineacion y razonamiento en presupuesto limitado con Apache 2.0.

## Benchmarks y rendimiento

La model card referencia graficas de rendimiento del modelo base (`figures/nbg_performance.png` en el repo de Nanbeige), pero no publica los valores numericos de benchmarks en el texto disponible. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Nanbeige4-3B-Thinking-2511 (base) | Nanbeige4-3B-Thinking-2511-GGUF (Q4_K_M etc.) |
|---|---|---|
| MMLU | no disponible | no disponible |
| HumanEval | no disponible | no disponible |
| GSM8K | no disponible | no disponible |
| Cualquier metrica adicional | no disponible (solo grafica referenciada) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia del modelo de 3,93B: aproximadamente 4-5 GB en Q8_0, 3-4 GB en Q6_K, 2,8-3,5 GB en Q5_K_M y 2,3-3 GB en Q4_K_M (estimacion por tamano de parametros, no publicada).
- GPU recomendadas para uso sin cuantizar/alta calidad: A100, H100 o L40S; en cuantizacion GGUF son suficientes GPUs consumer.
- Cabe en GPU consumer: si, en tarjetas con 4-6 GB de VRAM o superiores (RTX 3060, RTX 4060, RTX 4070, RTX 4090) usando Q4_K_M o Q5_K_M; en CPU solo o con GPU integrada tambien es viable con Q4_K_M.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (todas declaradas en la model card); soporte de endpoints compatible con transformers.
- Latencia y throughput estimados: no disponibles (no se publican cifras en la informacion proporcionada).
- Contexto de 64K implica mayor consumo de KV cache: con 65.536 tokens la memoria de la cache puede superar el tamano de los pesos, por lo que el limite practico dependera del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nanbeige4-3B-Thinking-2511-GGUF (este) | 3,93B | 65.536 | Apache 2.0 | GGUF en Hugging Face, Ollama/llama.cpp/LM Studio | Enfoque "thinking" y tool calling, bilingue en/zh |
| Nanbeige4-3B-Thinking-2511 (base) | 3,93B | 65.536 | Apache 2.0 | safetensors en Hugging Face | Version no cuantizada, requiere transformers/PyTorch |
| Nanbeige4-3B-Base | no disponible | no disponible | no disponible | Hugging Face | Modelo predecesor sin modo thinking |
| Qwen2.5-3B-Instruct | no disponible en la info | no disponible en la info | no disponible en la info | no disponible en la info | Referencia por tamaño similar y template ChatML compatible |

La comparativa se limita a los datos disponibles; no se dispone de cifras de benchmarks para comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente en ingles y chino y ser un modelo de 3,93B, es esperable sesgo hacia esos contextos culturales, aunque no se detalla.
- Riesgo de alucinacion: el modo thinking puede generar cadenas de razonamiento plausibles pero incorrectas; no hay evaluacion de fidelidad publicada.
- Limitaciones de contexto e idioma: ventana de 65.536 tokens, pero la calidad mas alla de cierto punto no esta medida; solo soporta ingles y chino.
- Restricciones de licencia: Apache 2.0 en el repo GGUF y en el base declarado; permite uso comercial, pero conviene verificar la licencia del modelo original Nanbeige4-3B-Thinking-2511 antes de produccion.
- Advertencias de cuantizacion: las cuantizaciones Q4_K_M y Q5_K_M pueden degradar el razonamiento y el tool calling respecto a Q8_0; para agentes en produccion se recomienda Q6_K o Q8_0.
- Contexto largo y KV cache: con 64K tokens el consumo de memoria puede exceder la VRAM de GPUs consumer, especialmente con cuantizaciones altas.
- El template de chat incluye prompts por defecto en chino (persona "南北阁") cuando no hay system prompt; revisar antes de desplegar en produccion.
- La model card solo incluye una grafica de rendimiento referenciada, sin tabla numerica; no se pueden validar afirmaciones de rendimiento con datos.
- Repo publicado por un cuantizador tercero (ggufvault), no por el autor original: si se requiere trazabilidad, verificar reproducibilidad frente al modelo base.

## Enlaces

- Repo GGUF: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511
- Linea de origen: https://huggingface.co/Nanbeige/Nanbeige4-3B-Base
- Edicion iMatrix iQuants: https://huggingface.co/ggufvault/Nanbeige4-3B-Thinking-2511-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Grafica de rendimiento referenciada: https://huggingface.co/Nanbeige/Nanbeige4-3B-Thinking-2511/resolve/main/figures/nbg_performance.png
