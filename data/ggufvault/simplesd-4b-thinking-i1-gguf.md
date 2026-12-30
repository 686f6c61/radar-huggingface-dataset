# ggufvault/SimpleSD-4B-thinking-i1-GGUF

## Resumen

SimpleSD-4B-thinking-i1-GGUF es la edicion cuantizada en formato GGUF del modelo apple/SimpleSD-4B-thinking, publicada por el usuario ggufvault. El modelo original lo desarrolla Apple y deriva, segun la model card, de la linea de Qwen/Qwen3-4B-Thinking-2507: un transformer causal de 4,02 mil millones de parametros con arquitectura Qwen3ForCausalLM y una ventana de contexto maxima de 262.144 tokens.

La principal innovacion de esta variante es el entrenamiento mediante self-distillation (SimpleSD), que mejora el rendimiento en generacion de codigo sobre el modelo base sin cambiar la arquitectura ni el tamano. La cuantizacion IQ4_XS se ha generado con llama.cpp y un corpus de calibracion hibrido (chat, tool calling, matematicas y codigo), con proteccion de tensores de salida y embeddings en Q8_0.

Es relevante ahora porque permite desplegar localmente un modelo de razonamiento y codigo de 4B con contexto de 256K en GPU de consumo, usando Ollama, llama.cpp, LM Studio o Jan, y con soporte de tool calling incluido en la plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | IQ4_XS (iMatrix); versiones K-quants Q8_0, Q6_K, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | No disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF |
| Plantilla de chat | ChatML (Qwen / thinking-ready), con soporte `--jinja` |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Ajustes de generacion por defecto | temperature=0.6, top_p=0.95, top_k=20 |
| Tamano del repo | 2,4 GB |
| Descargas / likes | 535 / 1 |

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de 4,02B de parametros con arquitectura Qwen3ForCausalLM, la misma familia que Qwen3-4B-Thinking-2507. Soporta un contexto de 262.144 tokens y plantilla ChatML con etiquetas think para el modo razonamiento. La cuantizacion se realizo con llama.cpp mediante cuantizacion no lineal IQ_XS con imatrix y proteccion de tensores de salida y embeddings en Q8_0.

El entrenamiento del modelo base emplea self-distillation (SimpleSD): segun los datos de la model card, mejora a Qwen3-4B-Thinking-2507 en LiveCodeBench v6 (57,8 frente a 54,5 en pass@1; 71,4 frente a 67,5 en pass@5) y en LiveCodeBench v5 (63,1 frente a 59,6 en pass@1; 74,7 frente a 70,3 en pass@5). El corpus de calibracion de la cuantizacion combina Bartowski calibration_datav5, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca, con el objetivo de cubrir chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla ChatML.
- Razonamiento extendido en modo thinking (etiquetas think) heredado de Qwen3 Thinking.
- Generacion de codigo, con mejora medida en LiveCodeBench v6 y v5.
- Razonamiento matematico, reforzado en la calibracion con openai/gsm8k.
- Tool calling y function calling mediante bloques `<tool_call>` con argumentos en JSON.
- Multi-step reasoning y soporte de agentes, reflejado en la plantilla jinja con manejo de `<tool_response>`.
- Contexto largo de 262.144 tokens para documentos extensos y conversaciones prolongadas.
- Ejecucion local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente de codigo en local: el modelo puede integrarse en IDE o CLI mediante Ollama y llama.cpp para autocompletar y generar funciones completas en Python, con la mejora de LiveCodeBench como indicador de calidad en codigo.
- Razonamiento paso a paso sobre documentacion tecnica: con 262.144 tokens de contexto puede cargar repositorios, manuales o especificaciones extensas y responder preguntas con citas al contenido cargado.
- Agentes con uso de herramientas: la plantilla ChatML con `<tools>` y `<tool_call>` permite construir agentes que consulten APIs, ejecuten busquedas o llamen a funciones internas en flujos de trabajo multi-paso.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y respuestas en castellano o ingles si el modelo base lo cubre, todo ejecutado en infraestructura propia sin enviar datos a terceros.
- Generacion asistida de tests y refactors en CI: combinado con llama.cpp en servidores modestos para elaborar tests unitarios a partir de diffs o fragmentos de codigo.
- Analisis de logs y documentos largos: tareas de extraccion de informacion, resumen y clasificacion sobre textos de decenas de miles de tokens gracias a la ventana de 256K.
- Investigacion academica sobre distillation: el modelo serve como referencia reproducible de SimpleSD aplicado a Qwen3-4B-Thinking, y su version GGUF facilita experimentos en hardware limitado.
- Despliegue embebido en portatiles: el peso de 2,4 GB del repo permite ejecutar un modelo de razonamiento con cuantizacion IQ4_XS en GPUs de consumo y sistemas unificados de memoria.

## Benchmarks y rendimiento

Datos tomados de la model card (cifras del modelo base antes de cuantizar, proporcionadas por el autor de la cuantizacion):

| Modelo | LCBv6 pass@1 | LCBv6 pass@5 | LCBv5 pass@1 | LCBv5 pass@5 |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 54,5 | 67,5 | 59,6 | 70,3 |
| SimpleSD (este modelo, pre-cuantizacion) | 57,8 (+3,3) | 71,4 (+3,9) | 63,1 (+3,5) | 74,7 (+4,4) |

No se han publicado resultados de benchmarks para la version cuantizada IQ4_XS en la informacion disponible. No se han facilitado cifras de MMLU, HumanEval, GSM8K u otras pruebas fuera de LiveCodeBench.

## Requisitos de hardware

- VRAM estimada en inferencia: con Q4_K_M o IQ4_XS el peso ocupa aproximadamente 2,4-2,8 GB; con Q5_K_M unos 3 GB; con Q6_K unos 3,5 GB; con Q8_0 unos 4,5 GB. Hay que anadir memoria para la cache KV, que crece con el contexto configurado.
- GPU recomendadas: RTX 4090, RTX 4080, RTX 4070 Ti o cualquier GPU con 8 GB de VRAM para contextos cortos con Q4_K_M o IQ4_XS. Para contextos largos por encima de 32K conviene 12-16 GB o recurrir a offloading parcial en CPU.
- Cabe en GPU de consumo: si; en tarjetas con 6-8 GB para contextos moderados y en Apple Silicon con memoria unificada de 16 GB o mas para contextos extensos.
- Opciones de despliegue: llama.cpp (binario o servidor), Ollama, LM Studio, Jan, Open WebUI; la model card cita compatibilidad con endpoints y plantilla `--jinja`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia cualitativa, un modelo 4B denso en Q4 suele generar decenas de tokens por segundo en RTX 4060/4090, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento LCBv6 pass@1 |
|---|---|---|---|---|---|
| SimpleSD-4B-thinking-i1-GGUF (este modelo) | 4,02B | 262.144 | apple-amlr | GGUF IQ4_XS | 57,8 (pre-cuantizacion) |
| Qwen3-4B-Thinking-2507 | 4B | 262.144 (segun documentacion de Qwen) | Apache 2.0 (Qwen) | safetensors / GGUF | 54,5 |
| apple/SimpleSD-4B-thinking (original) | 4,02B | 262.144 | apple-amlr | safetensors | 57,8 |
| Versiones K-quants (ggufvault/SimpleSD-4B-thinking-GGUF) | 4,02B | 262.144 | apple-amlr | GGUF Q4_K_M / Q5_K_M / Q6_K / Q8_0 | No disponible para cuantizacion |

Nota: la licencia Apache 2.0 de Qwen3-4B-Thinking-2507 se indica segun la documentacion conocida de Qwen; la model card no la menciona explicitamente.

## Limitaciones y advertencias

- Licencia apple-amlr: es una licencia especifica de Apple con restricciones que deben revisarse antes de uso comercial; no se detallan en la informacion disponible y pueden ser mas restrictivas que Apache 2.0 o MIT.
- Idiomas soportados sin detallar en la model card; no se garantiza un rendimiento uniforme fuera de ingles y castellano.
- Riesgo de alucinacion inherente a modelos de 4B, especialmente en tareas de razonamiento y codigo fuera del dominio de entrenamiento.
- La cuantizacion IQ4_XS puede degradar ligeramente el rendimiento respecto a FP16/BF16; no se han publicado verificaciones cuantitativas de esa perdida.
- Contexto de 262.144 tokens: en hardware de consumo la cache KV puede consumir mas memoria que el propio modelo; conviene reducir el contexto o usar atencion flash o cuantizacion de cache si el runtime lo permite.
- Modo thinking (etiquetas think) mal gestionado puede producir respuestas con texto de razonamiento interno expuesto si no se filtra en la aplicacion cliente.
- Repositorio con 535 descargas y 1 like: validacion de la comunidad limitada; conviene probar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- El repositorio cubre solo los pesos cuantizados; el autor recomienda otro repositorio para las K-quants estandar y no incluye scripts de evaluacion ni benchmarks completos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/SimpleSD-4B-thinking-i1-GGUF
- Modelo base: https://huggingface.co/apple/SimpleSD-4B-thinking
- Modelo Qwen3 de referencia: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Repositorio de K-quants de ggufvault: https://huggingface.co/ggufvault/SimpleSD-4B-thinking-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Datasets de calibracion citados: https://huggingface.co/datasets/teknium/OpenHermes-2.5, https://huggingface.co/datasets/openai/gsm8k, https://huggingface.co/datasets/iamtarun/python_code_instructions_18k_alpaca
- Brand assets de ggufvault (logo citado en la model card): https://huggingface.co/datasets/ggufvault/brand-assets
