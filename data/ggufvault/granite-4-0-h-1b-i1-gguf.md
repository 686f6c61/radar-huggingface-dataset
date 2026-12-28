# ggufvault/granite-4.0-h-1b-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo `granite-4.0-h-1b` de IBM, publicado en la coleccion `ggufvault` por el usuario del mismo nombre. Se trata de una conversion a GGUF mediante llama.cpp de los pesos originales de `ibm-granite/granite-4.0-h-1b`, pensada para despliegue local en entornos como Ollama, llama.cpp, LM Studio, Jan u Open WebUI, con un perfil de cuantizacion no lineal de tipo IQ (`IQ4_NL`, `IQ4_XS`, `IQ3_M`) y proteccion de tensores de salida y embeddings a `Q8_0`.

El modelo base es un modelo de 1,46 mil millones de parametros totales construido sobre la arquitectura `GraniteMoeHybridForCausalLM`, con una ventana de contexto maxima de 131.072 tokens. Es relevante porque permite ejecutar un modelo conversacional con contexto de 128K en hardware de consumo, a costa de una reduccion de precision derivada de la cuantizacion a 4 y 3 bits efectivos.

Esta ficha describe especificamente la coleccion i1-GGUF del autor ggufvault; los datos sobre entrenamiento, idiomas y benchmarks corresponden al modelo base de IBM y no estan documentados en la model card de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoeHybridForCausalLM (hibrida tipo MoE, segun la etiqueta `granitemoehybrid`) |
| Parametros totales | 1.461.538.368 (1,46B) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (i1-GGUF con iMatrix y proteccion de tensores a Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 3,4 GB; pesos originales del base en safetensors en el hub de IBM) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre `GraniteMoeHybridForCausalLM`, una arquitectura hibrida que combina componentes de mezcla de expertos (MoE) con otra variante de atencion o estado, sin que la model card detalle el detalle exacto de los bloques. El modelo base cuenta con 1,46B de parametros totales y una ventana de 131.072 tokens; no se indica el numero de parametros activos por token ni la distribucion de expertos.

El proceso de cuantizacion emplea quants no lineales de la familia IQ generados con llama.cpp, con perfil de proteccion de tensores denominado `sota_protect` y matriz de importancia iMatrix. La calibracion usa el corpus `bartowski_v6`, compuesto por `bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con el objetivo de cubrir de forma estratificada chat multi-turno, tool calling, matematicas encadenadas (CoT) y codigo. No se documenta el proceso de entrenamiento (tokens, composicion del dataset original, RLHF o DPO) del modelo base en esta ficha.

Las cuantizaciones estaticas K-quant (`Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`) se publican en un repositorio separado del mismo autor: `ggufvault/granite-4.0-h-1b-GGUF`. La plantilla de chat Jinja2 se copia del tokenizador del modelo base y esta embebida en el GGUF, con soporte de `--jinja`.

## Capacidades

- Generacion de texto conversacional multi-turno hasta 131.072 tokens de contexto.
- Formato de chat Jinja2 con mensajes de sistema y plantilla especializada para documentos (`<documents>`), orientada a responder estrictamente alineado con los documentos proporcionados.
- Soporte de tool calling y function calling mediante etiquetas XML `<tools>` y `<tool_call>` con argumentos en JSON; el modelo notifica al usuario cuando la herramienta no esta disponible.
- Capacidad de razonamiento encadenado (el corpus de calibracion incluye GSM8K), aunque no se documenta un modo explicito de pensamiento.
- Generacion de codigo, por la inclusion de `python_code_instructions_18k_alpaca` en el corpus de calibracion (indicio de dominio, no garantia de rendimiento medido).
- Compatible con `endpoints_compatible`, es decir, despliegue como endpoint de inferencia de texto.
- Capacidades multimodales, de audio o de vision: no disponibles en esta cuantizacion (pipeline `text-generation`).
- Idiomas adicionales al ingles: no disponible.

## Casos de uso

- Asistente local en portatil o mini-PC: con cuantizacion IQ3_M o IQ4_XS, el modelo cabe en memoria de 1-2 GB y permite ejecutar un asistente conversacional privado sin conexion en aplicaciones de texto como Ollama o LM Studio.
- Atencion al cliente y chat documental (RAG): la plantilla Jinja2 dispone de un modo de inyeccion de documentos que obliga al modelo a ceñirse a las fuentes, util para escenarios donde se exige no inventar respuestas; la ventana de 131.072 tokens permite introducir varios documentos largos en un solo prompt.
- Automatizacion con agentes y function calling: las etiquetas `<tools>` y `<tool_call>` permiten que el modelo solicite funciones con argumentos JSON en un bucle de agente multi-paso, adecuado para agentes ligeros en entornos con recursos limitados.
- Prototipado rapido de productos de IA generativa sobre CPU: los quants IQ reducen el peso a unos pocos GB y permiten validar prompts, plantillas de chat y flujos de tool calling en cualquier estacion de trabajo antes de escalar a un modelo mayor.
- Asistente de programacion de bajo coste en entornos aislados: con el corpus de calibracion centrado en codigo, puede usarse para completar y explicar fragmentos de Python en un entorno sin acceso a red, integrado en herramientas tipo continua.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio i1-GGUF con iMatrix y el repositorio de K-quants permiten comparar en igualdad de condiciones la degradacion entre IQ4_NL, IQ4_XS, IQ3_M y Q4_K_M sobre las mismas tareas de chat y tool calling.
- Despliegue en sistemas embebidos o en contenedores con memoria restringida: gracias a la cuantizacion IQ3_M, puede empaquetarse en imagenes pequenas para pipelines de texto con baja latencia de arranque.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se aportan cifras oficiales; por el tamano del repo (3,4 GB, que incluye todas las versiones), cada quant individual debe ocupar aproximadamente 1-2 GB de pesos (IQ3_M en el extremo inferior e IQ4_NL en el superior), mas la cache KV proporcional al contexto elegido. La cache para 131.072 tokens sera el factor dominante y no cabe en GPUs de consumo con ese contexto completo.
- GPU recomendadas: no disponible en la documentacion; por tamano, cualquier GPU con 4 GB o mas de VRAM deberia poder cargar las cuantizaciones, llegando a 8-12 GB si se amplia mucho el contexto.
- Cabe en GPU de consumo: si, en quants IQ3_M e IQ4_XS, con contexto moderado, en tarjetas como RTX 3060, RTX 4060 y superiores de 6-8 GB; tambien en ejecucion por CPU con RAM equivalente.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI (indicadas en la model card); el repositorio es compatible con endpoints de inferencia de texto (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| ggufvault/granite-4.0-h-1b-i1-GGUF | 1,46B | 131.072 | GGUF IQ4_NL, IQ4_XS, IQ3_M (iMatrix) | Apache 2.0 | Ficha actual |
| ggufvault/granite-4.0-h-1b-GGUF | 1,46B | 131.072 | GGUF K-quants (Q8_0 a Q4_K_M) | Apache 2.0 (base) | Misma familia, cuantizacion estatica |
| ibm-granite/granite-4.0-h-1b | 1,46B | 131.072 | safetensors (transformers) | Apache 2.0 | Modelo base original |
| Modelos de 1-1,5B de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No comparables con datos verificados en la documentacion |

## Limitaciones y advertencias

- La cuantizacion a 3 y 4 bits introduce degradacion de calidad frente al modelo en `bfloat16` o `fp16`; no se han publicado mediciones de perdida (perplexity o benchmarks) para estas variantes i1-GGUF.
- El modelo base tiene solo 1,46B de parametros: la precision en tareas complejas de razonamiento, matematicas o tool calling multi-paso sera limitada frente a modelos de mayor tamano, independientemente de la cuantizacion.
- No hay informacion publicada sobre idiomas soportados; la plantilla de chat y el corpus de calibracion estan mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Riesgo de alucinacion inherente a los modelos de generacion de texto; el modo de documentos de la plantilla ayuda a mitigarlo, pero no lo elimina.
- Los sesgos del modelo base no estan documentados en esta ficha; deben evaluarse en el repositorio de IBM.
- La licencia apache-2.0 permite uso comercial, pero el autor de la cuantizacion (ggufvault) no ofrece garantias sobre la calidad ni el soporte de los ficheros publicados.
- El contexto nominal de 131.072 tokens es teorico: ventanas muy grandes incrementan drasticamente el consumo de memoria de la cache KV y degradan la calidad de recuperacion en modelos pequenos.
- El repositorio no incluye cartas modelo independientes ni adaptaciones: es una conversion sin afinado adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ggufvault/granite-4.0-h-1b-i1-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-1b
- Linea upstream (base sin instrucciones): https://huggingface.co/ibm-granite/granite-4.0-h-1b-base
- K-quants del mismo autor: https://huggingface.co/ggufvault/granite-4.0-h-1b-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
