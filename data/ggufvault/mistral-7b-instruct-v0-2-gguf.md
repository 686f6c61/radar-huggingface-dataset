# ggufvault/Mistral-7B-Instruct-v0.2-GGUF

## Resumen

Mistral-7B-Instruct-v0.2-GGUF es la version cuantizada en formato GGUF del modelo instructivo Mistral-7B-Instruct-v0.2, publicado por el usuario ggufvault a partir de los pesos originales de mistralai. El modelo base es un transformer decoder-only de 7.241.732.096 parametros (~7,24B) con una ventana de contexto de 32.768 tokens, disenado para generacion de texto conversacional y ajuste por instrucciones.

El repositorio ofrece cuantizaciones estaticas K-Quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, pensadas para ejecucion local en runtimes como llama.cpp, Ollama, LM Studio, Jan u Open WebUI. Al reducir el peso de los pesos, el modelo puede desplegarse en GPU de consumo y en CPU, lo que lo hace relevante para desarrolladores que necesitan un asistente de chat autocontenido sin depender de API externas.

La licencia es Apache 2.0 y el repo ocupa 23,4 GB en total. El modelo incluye una plantilla de chat Mistral embebida en el GGUF, lista para usar con `--jinja`, y esta orientado a text-generation con soporte de tool calling segun la plantilla del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MistralForCausalLM) |
| Parametros totales | 7.241.732.096 (~7,24B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos generados con llama.cpp) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors originales en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 7,24B de parametros con arquitectura MistralForCausalLM y ventana de contexto de 32.768 tokens. Esta es una version cuantizada del modelo instructivo original de mistralai/Mistral-7B-Instruct-v0.2; el proceso de cuantizacion se realizo mediante conversion estatica K-Quant con llama.cpp, produciendo archivos Q8_0, Q6_K, Q5_K_M y Q4_K_M. No se dispone en la informacion proporcionada de detalles sobre los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO o tecnicas como sliding window attention, aunque el modelo base si las incorpora).

El proceso de calibracion de la cuantizacion utilizo el corpus `bartowski_v6`, descrito como un mix hibrido de chat, tool calling, codigo y chain-of-thought combinando `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se emplearon los parametros `--chunks 40` y `--chunk 512`, equivalentes a unos 20.480 tokens de calibracion. El repositorio incluye una plantilla Jinja2 embebida en `tokenizer.chat_template` con el formato de chat Mistral, valida para `--jinja`, sistema de mensajes y tool calling.

## Capacidades

- Generacion de texto conversacional multi-turno en formato chat Mistral.
- Razonamiento y resolucion de problemas matematicos (dataset de calibracion incluye GSM8K).
- Generacion y asistencia de codigo (el corpus de calibracion incluye instrucciones de codigo Python).
- Soporte de tool calling / function calling mediante la plantilla Mistral con secciones `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]`.
- Capacidad de chain-of-thought (la calibracion incluye ejemplos CoT).
- Operacion con ventana de contexto de 32.768 tokens, adecuada para conversaciones largas y documentos extensos.
- Compatibilidad con runtimes locales: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Soporte de system prompt y system/developer messages en la plantilla de chat.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de atencion al cliente local: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens y system prompt definido, ejecutandose en local para evitar enviar datos de clientes a terceros.
- Generacion de codigo asistida en el editor: al ser un GGUF ejecutable con llama.cpp u Ollama, se integra como backend local de asistentes tipo Continue, Aider o similares sin coste por token.
- Ejecucion de agentes con tool calling: la plantilla Mistral con `[AVAILABLE_TOOLS]` y `[TOOL_CALLS]` permite que el modelo invoque funciones en flujos agenticos de varios pasos (por ejemplo, consultar APIs internas o ejecutar consultas).
- Razonamiento matematico y problemas de un solo paso o varios: el modelo base esta calibrado con ejemplos GSM8K y CoT, util para asistencia educativa o resolucion de problemas en pipelines internos.
- Chatbot de documentacion tecnica: con 32K de contexto se puede inyectar documentacion en el system prompt o en turnos previos y consultar sobre ella en un entorno autocontenido.
- Despliegue en equipos sin GPU dedicada: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en CPU o en GPU de consumo, util para prototipos, demos y entornos de desarrollo.
- Clasificacion y extraccion de informacion estructurada: con un system prompt especifico se puede usar como extractor de campos a partir de textos largos dentro de la ventana de 32K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita los datasets de calibracion (OpenHermes-2.5, GSM8K, instrucciones de codigo Python) pero no reporta metricas de evaluacion del modelo cuantizado ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (orientativa, calculada a partir de los 7,24B de parametros):
  - Q8_0: aproximadamente 7,5-8 GB en pesos, mas overhead de contexto.
  - Q6_K: aproximadamente 6-6,5 GB.
  - Q5_K_M: aproximadamente 5,5-6 GB.
  - Q4_K_M: aproximadamente 4,5-5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; RTX 4090, RTX 4080 o RTX 3090 para uso individual con Q8_0 o Q6_K; GPUs de 8 GB de VRAM pueden con Q4_K_M.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con Q4_K_M o Q5_K_M; en 12-16 GB con Q6_K o Q8_0.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y otros runtimes compatibles con GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ggufvault/Mistral-7B-Instruct-v0.2-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Hugging Face, 1.656 descargas |
| mistralai/Mistral-7B-Instruct-v0.2 (modelo base) | 7,24B | 32.768 | Apache 2.0 | safetensors (PyTorch) | Repositorio oficial de mistralai |
| ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF | 7,24B | 32.768 | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS, IQ3_M, etc.) | Repositorio iQuant del mismo autor |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a formato, licencia y contexto.

## Limitaciones y advertencias

- Alucinacion: el modelo puede generar contenido plausible pero incorrecto, especialmente en contextos largos o en temas de baja frecuencia; no hay verificacion factual integrada.
- Idiomas: la informacion proporcionada no detalla los idiomas soportados; el modelo base esta entrenado principalmente en ingles y no hay garantia de calidad equivalente en otros idiomas.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible; el modelo hereda los sesgos de los datos de entrenamiento del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar tambien las condiciones del modelo base original de mistralai.
- Cuantizacion: los archivos K-Quant introducen cierta perdida de calidad respecto a los pesos originales en safetensors; las cuantizaciones de menor bit (Q4_K_M) pueden degradar tareas de razonamiento complejo.
- Plantilla de chat: el uso correcto depende de aplicar la plantilla Mistral embebida; prompts mal formateados degradan la calidad de la respuesta y el soporte de tool calling.
- Cadena de calibracion: la calibracion se realizo sobre ~20.480 tokens (40 chunks de 512), lo que puede no representar todos los dominios de uso.
- Fecha de creacion del repositorio: 2026-12-14, con ultima actualizacion 2026-12-24; los datos de evaluacion pueden cambiar con el tiempo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Repositorio iQuant del mismo autor: https://huggingface.co/ggufvault/Mistral-7B-Instruct-v0.2-i1-GGUF
- Pagina del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de calibracion citado: `Bartowski calibration_datav5.txt`
- Dataset de calibracion citado: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset de calibracion citado: https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibracion citado: https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
