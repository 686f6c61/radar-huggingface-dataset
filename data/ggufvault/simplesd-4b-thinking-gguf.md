# ggufvault/SimpleSD-4B-thinking-GGUF

## Resumen

SimpleSD-4B-thinking es un modelo de lenguaje de 4.022 millones de parametros (4,02 B) desarrollado originalmente por Apple y afinado mediante tecnicas de self-distillation sobre la linea de Qwen3-4B-Thinking-2507. Resuelve el problema de mejorar el razonamiento y la generacion de codigo en modelos de tamano medio sin aumentar el numero de parametros, incorporando un modo de pensamiento con etiquetas think que guia la cadena de razonamiento antes de la respuesta final.

Este repositorio concreto, publicado por ggufvault, ofrece versiones cuantizadas en formato GGUF del modelo original (Q6_K, Q5_K_M y Q4_K_M) generadas con llama.cpp, lo que permite desplegarlo localmente en Ollama, llama.cpp, LM Studio, Jan u Open WebUI. La arquitectura es Qwen3ForCausalLM con una ventana de contexto de hasta 262.144 tokens y una licencia apple-amlr que condiciona el uso comercial.

Es relevante ahora porque el modelo mejora las cifras de LiveCodeBench de su base (hasta +4,4 puntos en pass@5 en LCBv5) manteniendo un tamano de 4 B que cabe en GPUs de consumo, y porque el ecosistema GGUF facilita la integracion en flujos de desarrollo sin infraestructura de inferencia dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only) |
| Parametros totales | 4.022.468.096 (4,02 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256 K) |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (este repo); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | no disponible |
| Licencia | apple-amlr |
| Formato de pesos | GGUF (cuantizacion estatica K-quant); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Thinking-2507, un transformer decoder-only de la familia Qwen3 con 4,02 B de parametros y una ventana de contexto nativa de 262.144 tokens. Sobre esta base, Apple aplico un proceso de self-distillation cuyo objetivo es reforzar el razonamiento y la generacion de codigo: las cifras de LiveCodeBench del modelo afinado mejoran respecto al base en todos los casos (pass@1 +3,3 en LCBv6, +3,5 en LCBv5; pass@5 +3,9 y +4,4 respectivamente). No se han publicado detalles del conjunto de datos de entrenamiento ni del protocolo de RLHF/DPO en la informacion disponible.

La cuantizacion GGUF de este repositorio se realizo con llama.cpp mediante K-quants estaticos. Para la calibracion se uso el corpus `bartowski_v6` en su variante "GGUFVault v6 Hybrid", que combina el fichero de calibracion `calibration_datav5.txt` de Bartowski con `teknium/OpenHermes-2.5`, `openai/gsm8k` y `iamtarun/python_code_instructions_18k_alpaca`. La plantilla de chat ChatML con soporte de pensamiento (Qwen, con etiquetas think) se copia del modelo base e incluye soporte de tool calling mediante etiquetas `tool_call` y bloques `<tools>`; la parametrizacion por defecto es temperature 0,6, top_p 0,95 y top_k 20.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto largo (hasta 262.144 tokens).
- Modo de razonamiento explicito con etiquetas think antes de responder.
- Generacion de codigo, con mejoras medidas en LiveCodeBench respecto al modelo base.
- Razonamiento matematico (el corpus de calibracion incluye GSM8K y el linaje Qwen3 destaca en tareas de CoT).
- Soporte de tool calling / function calling mediante el formato JSON en etiquetas `tool_call` dentro de bloques `<tools>`.
- Soporte de agentes y razonamiento en varios pasos (la plantilla Jinja2 contempla `multi_step_tool`).
- Uso de plantilla ChatML compatible con `--jinja` en llama.cpp.
- Capacidades multilingues: no disponible en la informacion (los idiomas no estan declarados).

## Casos de uso

- Asistente de codigo en IDE local: con 4 B en Q4_K_M ocupa pocos gigabytes y el modo thinking mejora la calidad en tareas de programacion; se integra en LM Studio, Jan o extensiones que hablen llama.cpp.
- Revision y correccion de codigo en pipelines de CI: el modelo puede generar y evaluar parches, y su soporte de tool calling permite invocar analisis de lint o tests mediante function calling.
- Atencion al cliente automatizada: la ventana de 262.144 tokens permite mantener historicos muy largos de conversacion en un unico contexto; la cuantizacion Q5_K_M o Q6_K reduce el coste de VRAM en despliegue.
- Agentes de razonamiento con herramientas: la plantilla soporta series de tool calls y respuestas `<tool_response>`, adecuada para asistentes que consultan APIs externas.
- Tutor o apoyo en matematicas: el modo thinking expone la cadena de razonamiento y el modelo esta calibrado en parte con datos de GSM8K.
- Analisis de documentos de gran extension: la ventana de 256 K permite ingerir documentos largos (informes, bases de codigo) en una sola pasada sin trocear.
- Generacion de scripts de automatizacion: el modelo base se entrena para code generation y el formato GGUF permiten ejecutarlo en estaciones de trabajo sin GPU dedicada de datacenter.

## Benchmarks y rendimiento

Datos copiados de la model card de `apple/SimpleSD-4B-thinking` (cifras del modelo base sin cuantizar; no hay cifras especificas para las versiones GGUF):

| Modelo | LCBv6 pass@1 | LCBv6 pass@5 | LCBv5 pass@1 | LCBv5 pass@5 |
|---|---|---|---|---|
| Qwen3-4B-Thinking-2507 (base) | 54,5 | 67,5 | 59,6 | 70,3 |
| + SimpleSD (este modelo) | 57,8 (+3,3) | 71,4 (+3,9) | 63,1 (+3,5) | 74,7 (+4,4) |

No se han publicado mas resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (modelo de 4,02 B): Q6_K aproximadamente 3,4 GB de pesos; Q5_K_M aproximadamente 2,9 GB; Q4_K_M aproximadamente 2,5 GB (estimacion segun tamano de archivo tipico; el repo pesa 9,0 GB en total con todas las cuantizaciones). Sumar KV cache para el contexto usado, que puede crecer hasta ~262 K tokens.
- GPU recomendadas: A100, H100 o cualquier GPU con >= 8 GB de VRAM para Q4_K_M/Q5_K_M a contextos moderados; para contextos largos (100 K+) se recomienda GPU de datacenter (A100 40/80 GB o H100) o bien cuantizacion Q4_K_M con KV en offload.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con holgura, RTX 3080/4080 (10-16 GB) con Q4_K_M/Q5_K_M, y en GPUs de 8 GB con Q4_K_M a contextos cortos.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier runtime compatible con GGUF; el repo tambien marca `endpoints_compatible` para endpoints compatibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (LCBv5 pass@5) |
|---|---|---|---|---|
| SimpleSD-4B-thinking (este) | 4,02 B | 262.144 | apple-amlr | 74,7 |
| Qwen3-4B-Thinking-2507 (base) | 4 B | 262.144 | apache-2.0 (segun el modelo original) | 70,3 |
| Qwen3-8B-Thinking | 8 B | 131.072 (aprox.) | apache-2.0 | no disponible en esta informacion |
| Otros modelos GGUF 4 B | no disponible | no disponible | no disponible | no disponible |

El principal comparable directo es el modelo base Qwen3-4B-Thinking-2507, del que SimpleSD mejora las metricas de LiveCodeBench entre 3,3 y 4,4 puntos. Frente a modelos de 8 B, este modelo ofrece menos parametros pero ventana de contexto mayor (262 K) y licencia apple-amlr mas restrictiva que las licencias permisivas de la familia Qwen.

## Limitaciones y advertencias

- Licencia apple-amlr: es una licencia propietaria de Apple con condiciones de uso comercial; es necesario revisar y aceptar sus terminos antes de utilizarlo en produccion.
- Idioma: la informacion disponible no declara los idiomas soportados; el comportamiento multilingue no esta garantizado.
- Riesgo de alucinacion: como todo modelo de 4 B, puede inventar hechos y APIs, especialmente en contextos muy largos o fuera de su dominio.
- Las cuantizaciones K-quant introducen perdida de precision; los benchmarks reportados corresponden al modelo base sin cuantizar, no a las versiones Q4_K_M/Q5_K_M/Q6_K.
- El contexto de 262.144 tokens es costoso en memoria KV cache; desplegarlo en GPUs de consumo solo es practico con contextos reducidos.
- El modelo no es MoE, por lo que toda la matriz de 4,02 B se ejecuta en cada token.
- No hay garantias de rendimiento en tareas de vision, audio u otras modalidades; no hay informacion sobre capacidades multimodales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/SimpleSD-4B-thinking-GGUF
- Repositorio i1-GGUF (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/SimpleSD-4B-thinking-i1-GGUF
- Modelo base: https://huggingface.co/apple/SimpleSD-4B-thinking
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del autor: https://huggingface.co/ggufvault
- Paper o blog de referencia: no disponible
