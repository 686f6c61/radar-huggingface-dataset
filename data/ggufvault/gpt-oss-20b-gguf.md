# ggufvault/gpt-oss-20b-GGUF

## Resumen

`ggufvault/gpt-oss-20b-GGUF` es la version cuantizada en formato GGUF del modelo `openai/gpt-oss-20b`, publicada por el usuario ggufvault. El modelo base es un transformer causal `GptOssForCausalLM` de 20.914.757.184 parametros (aproximadamente 20,91B) con una ventana de contexto maxima de 131.072 tokens, distribuido bajo licencia Apache 2.0.

Esta publicacion concreta no es un modelo nuevo, sino una conversion estatica mediante K-Quants (Q8_0, Q6_K, Q5_K_M y Q4_K_M) generada con llama.cpp, pensada para ejecucion local en runtimes como Ollama, llama.cpp, LM Studio, Jan y Open WebUI. El repositorio ocupa 67,4 GB e incluye la plantilla de chat Harmony de OpenAI/GPT-OSS con soporte para tool calling y razonamiento por esfuerzo configurable.

Su relevancia actual reside en que permite desplegar un modelo de 20,91B y 128K de contexto en hardware de consumo o en estaciones de trabajo con GPU unica, sin depender de endpoints en la nube, manteniendo la licencia permisiva Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal, clase `GptOssForCausalLM` (`gpt_oss`) |
| Parametros totales | 20.914.757.184 (~20,91B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos via llama.cpp); iQuants IQ4_NL, IQ4_XS, IQ3_M en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien etiquetado para transformers); cuantizacion de 8 bits / mxfp4 en metadatos |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer causal identificada como `GptOssForCausalLM` (`gpt_oss`), con 20,91B de parametros y una ventana de contexto de 131.072 tokens. La model card de esta conversion no detalla la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base `openai/gpt-oss-20b` y no se reproducen aqui.

La innovacion tecnica de esta publicacion es la cuantizacion: conversion estatica K-Quants con llama.cpp sobre un corpus de calibracion propio denominado `bartowski_v6` (GGUFVault v6 Hybrid), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. Se trata de una mezcla estratificada de chat multi-turno, function/tool calling, razonamiento matematico chain-of-thought y fragmentos de codigo, orientada a preservar calidad en esos dominios tras la cuantizacion. La plantilla de chat Harmony (OpenAI/GPT-OSS) se copia integra desde el modelo base e incluye soporte de `--jinja`, tokens de parada `<|return|>` y `<|end|>`, y parametros como `builtin_tools` (browser, python), `model_identity` y `reasoning_effort` (por defecto "medium").

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 128K tokens.
- Razonamiento con nivel de esfuerzo configurable (`reasoning_effort`: low/medium/high) segun la plantilla Harmony.
- Soporte de tool calling / function calling mediante esquemas de herramientas renderizados en la plantilla de chat.
- Soporte de herramientas integradas declaradas en la plantilla: `browser` y `python`.
- Capacidades de codigo y matematicas reforzadas por el corpus de calibracion (GSM8K, instrucciones de codigo Python).
- Compatibilidad con endpoints y runtimes: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun etiquetas).
- Capacidades multilingues: no disponibles (no se documentan idiomas soportados).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente local de codigo: con 20,91B de parametros y cuantizacion Q4_K_M o Q5_K_M, el modelo cabe en una GPU de consumo de 24 GB y permite autocompletado, explicacion y refactorizacion de codigo en entornos sin conexion, usando la plantilla Harmony con el rol de asistente.
- Agente con tool calling en local: la plantilla incluye renderizado de esquemas de herramientas y soporte de `builtin_tools` (browser, python), lo que permite construir agentes que invocan funciones externas y ejecutan pasos encadenados sin salir del entorno local.
- Analisis de documentos largos: la ventana de 131.072 tokens permite cargar contratos, informes o bases de codigo extensas en una sola pasada para resumen, extraccion de entidades o preguntas y respuestas sobre el documento.
- Atencion al cliente automatizada: conversaciones multi-turno con historial largo y respuestas controladas mediante el prompt de sistema, desplegable con Ollama o llama.cpp en servidores modestos.
- Razonamiento matematico asistido: el corpus de calibracion incluye GSM8K y el modo de razonamiento por esfuerzo permite activar cadenas de pensamiento mas largas para problemas de varios pasos.
- Evaluacion y benchmarking de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo base, sirve para medir la degradacion de calidad frente al modelo original en tareas de chat, codigo y matematicas.
- Prototipado en estaciones de trabajo sin GPU dedicada: las variantes Q4_K_M y Q5_K_M pueden ejecutarse en CPU con llama.cpp, lo que permite probar flujos de agentes antes de escalar a hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta `eval-results` y describe el corpus de calibracion, pero no incluye tablas con metricas (MMLU, HumanEval, GSM8K u otras) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia (20,91B de parametros): aproximadamente 22-24 GB en Q8_0, 17-19 GB en Q6_K, 14-16 GB en Q5_K_M y 12-14 GB en Q4_K_M, sin contar el overhead de contexto KV cache (que crece con los 128K tokens de ventana).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para Q8_0 con contexto largo; RTX 4090 (24 GB) o RTX A6000 (48 GB) para Q5_K_M/Q6_K con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M o Q5_K_M y contexto reducido; en GPUs de 16 GB solo con cuantizaciones mas agresivas no incluidas en este repo (los iQuants IQ4_XS/IQ3_M estan en el repositorio separado `ggufvault/gpt-oss-20b-i1-GGUF`).
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y vLLM (segun etiquetas del repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `ggufvault/gpt-oss-20b-GGUF` (este) | 20,91B | 131.072 | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | Conversion K-Quants de `openai/gpt-oss-20b` |
| `openai/gpt-oss-20b` | 20,91B | 131.072 | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar; referencia de calidad |
| `ggufvault/gpt-oss-20b-i1-GGUF` | 20,91B | 131.072 | Apache 2.0 | GGUF (iQuants IQ4_NL, IQ4_XS, IQ3_M) | Misma base con cuantizacion ponderada iMatrix, para hardware mas limitado |
| Otras alternativas de ~20B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de precision respecto al modelo base; Q4_K_M es la variante mas agresiva de este repositorio y puede degradar tareas de razonamiento o codigo complejo.
- La model card no documenta sesgos conocidos, idiomas soportados ni evaluaciones de seguridad; deben asumirse los riesgos habituales de un modelo de lenguaje de proposito general.
- Riesgo de alucinacion no cuantificado en esta publicacion: no hay benchmarks publicados que permitan estimar la tasa de errores factuales.
- La ventana de 131.072 tokens exige un KV cache considerable; usar contexto completo en GPU de 24 GB con Q5_K_M o superior puede no ser viable.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones del modelo base `openai/gpt-oss-20b` y de los datasets de calibracion (OpenHermes-2.5, GSM8K, python_code_instructions_18k_alpaca) por si imponen restricciones adicionales.
- El repositorio ocupa 67,4 GB, por lo que la descarga completa requiere espacio en disco significativo; es posible descargar solo el archivo de la cuantizacion deseada.
- El autor de la conversion es un usuario de la comunidad (ggufvault), no OpenAI; la trazabilidad de la calibracion depende de la documentacion del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/gpt-oss-20b-GGUF
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Repositorio de iQuants: https://huggingface.co/ggufvault/gpt-oss-20b-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
