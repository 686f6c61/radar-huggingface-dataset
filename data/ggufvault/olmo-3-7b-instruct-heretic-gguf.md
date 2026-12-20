# ggufvault/Olmo-3-7B-Instruct-heretic-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-GGUF es la version cuantizada en formato GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, una variante "abliterated" (sin mecanismos de rechazo) del Olmo-3-7B-Instruct-DPO de AI2 (Allen Institute for AI). El repositorio lo mantiene el usuario ggufvault y ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio, Jan y Open WebUI, con cuantizaciones estaticas K-Quant en Q8_0, Q6_K, Q5_K_M y Q4_K_M.

El modelo tiene 7.298.011.136 parametros (7,30B), arquitectura Olmo3ForCausalLM (transformer causal decoder-only), una ventana de contexto de 65.536 tokens y plantilla de chat ChatML. Su rasgo diferencial es la eliminacion de la capa de rechazo: segun las cifras del modelo base, pasa de 98/100 rechazos en el Olmo-3-7B-Instruct original a 39/100, con una divergencia KL de 0,1749 respecto al original.

Es relevante para desarrolladores que necesitan un modelo de 7B ejecutable en GPU de consumo con contexto largo (64K), licencia Apache 2.0 y comportamiento menos restrictivo en generacion, a costa de una perdida medible de calidad en algunas tareas de razonamiento y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer causal decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (64K) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quant estaticos via llama.cpp); IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tambien transformers en el modelo base) |
| Tamano del repositorio | 19,7 GB |
| Plantilla de chat | ChatML (compatible con --jinja) |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95 |
| Corpus de calibracion | bartowski_v6 (GGUFVault v6 Hybrid: chat + tool + code + CoT) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de la familia Olmo 3 de AI2, con 7,30B de parametros y ventana de contexto de 65.536 tokens. El modelo base yadavkapil7155/Olmo-3-7B-Instruct-heretic deriva de allenai/Olmo-3-7B-Instruct-DPO, que a su vez parte de Olmo-3-7B-Instruct-SFT. El dataset de instrucciones/RL asociado en las etiquetas del Hub es allenai/Dolci-Instruct-RL-7B.

La modificacion "heretic" consiste en una ablacion de direcciones de rechazo (abliteration) que reduce la tasa de negativas del modelo: de 98/100 rechazos en el Olmo-3-7B-Instruct original a 39/100, con una divergencia KL de 0,1749 frente al original. No se documenta en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion detallada del dataset de ablacion. La cuantizacion se realizo con llama.cpp mediante conversion K-Quant estatica, calibrada con un corpus hibrido (bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca) orientado a chat multi-turno, tool calling, razonamiento matematico y codigo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y matematicas: el modelo base obtiene 87,3 en MATH, 44,3 en AIME 2024 y 32,5 en AIME 2025 segun la tabla de referencia.
- Generacion de codigo: 77,2 en HumanEvalPlus, 60,2 en MBPP+ y 29,5 en LiveCodeBench v3 en el modelo base.
- Tool calling / function calling: soportado por el linaje Olmo 3 Instruct (BFCL 49,8 en el modelo base).
- Seguimiento de instrucciones: IFEval 85,6 e IFBench 32,3 en el modelo base.
- Contexto largo de 65.536 tokens para conversaciones multi-turno y documentos extensos.
- Modo sin censura ("abliterated"): menor tasa de rechazo en peticiones que el modelo original rechazaria.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistente conversacional local en ingles: desplegado con Ollama o LM Studio en un portatil con GPU de 8-12 GB, usando Q5_K_M o Q4_K_M para mantener el modelo en VRAM y aprovechar la plantilla ChatML.
- Generacion de codigo en pipelines de desarrollo: el linaje Olmo 3 Instruct soporta tool calling y el modelo rinde 77,2 en HumanEvalPlus, por lo que puede integrarse en asistentes de IDE o scripts de autocompletado con llama.cpp como backend.
- Analisis de documentos largos: la ventana de 65.536 tokens permite resumir o extraer informacion de contratos, informes o transcripciones sin trocear el texto en exceso.
- Prototipado de agentes multi-paso: con tool calling y contexto largo, sirve para experimentos de agentes que encadenan llamadas a funciones y razonamiento intermedio en entornos de investigacion.
- Evaluacion de modelos sin censura: util para investigadores que estudian el efecto de la ablacion de rechazo sobre calidad y seguridad, comparando con el Olmo-3-7B-Instruct original.
- Chatbot de atencion al cliente en ingles con respuestas menos restrictivas: adecuado para dominios donde el modelo original rechaza peticiones legitimas (por ejemplo, temas sensibles de salud o legales), siempre con supervision humana.
- Generacion de contenido creativo sin filtros: escritura de ficcion, guiones o dialogos donde el modelo original aplicaria rechazos innecesarios.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo base antes de la cuantizacion (copiados de yadavkapil7155/Olmo-3-7B-Instruct-heretic). No se han publicado resultados de benchmarks especificos para los ficheros GGUF cuantizados.

| Metrica | Este modelo (base) | Olmo-3-7B-Instruct original |
|---|---|---|
| Divergencia KL | 0,1749 | 0 (por definicion) |
| Rechazos | 39/100 | 98/100 |

| Skill | Benchmark | Olmo 3 Instruct 7B DPO | Olmo3 Instruct 7B | Qwen 3 8B (no reasoning) | Qwen 2.5 7B | Olmo 2 7B Instruct |
|---|---|---|---|---|---|---|
| Math | MATH | 79,6 | 87,3 | 82,3 | 71,0 | 30,1 |
| Math | AIME 2024 | 23,5 | 44,3 | 26,2 | 11,3 | 1,3 |
| Math | AIME 2025 | 20,4 | 32,5 | 21,7 | 6,3 | 0,4 |
| Reasoning | BigBenchHard | 69,3 | 71,2 | 73,7 | 68,8 | 43,8 |
| Reasoning | ZebraLogic | 28,4 | 32,9 | 25,4 | 10,7 | 5,3 |
| Reasoning | AGI Eval English | 64,0 | 64,4 | 76,0 | 69,8 | 56,1 |
| Coding | HumanEvalPlus | 72,9 | 77,2 | 79,8 | 74,9 | 25,8 |
| Coding | MBPP+ | 55,9 | 60,2 | 64,4 | 62,6 | 40,7 |
| Coding | LiveCodeBench v3 | 18,8 | 29,5 | 53,2 | 34,5 | 7,2 |
| IF | IFEval | 82,0 | 85,6 | 86,3 | 73,4 | 72,2 |
| IF | IFBench | 29,3 | 32,3 | 29,3 | 28,4 | 26,7 |
| Knowledge | MMLU | 69,1 | 69,1 | 80,4 | 77,2 | 61,6 |
| QA | GPQA | 37,9 | 40,4 | 44,6 | 35,6 | 31,3 |
| Chat | AlpacaEval 2 LC | 43,3 | 40,9 | 49,8 | 23,0 | 18,3 |
| Tool Use | BFCL | 49,6 | 49,8 | 60,2 | 55,8 | no disponible |
| Safety | Safety | 90,2 | 87,3 | 78,0 | 73,4 | 93,1 |

## Requisitos de hardware

- VRAM estimada para inferencia (7,30B): Q8_0 ~8,5-9 GB; Q6_K ~6,5-7 GB; Q5_K_M ~5,5-6 GB; Q4_K_M ~4,5-5 GB (mas overhead de contexto KV; con 64K de contexto el KV cache anade varios GB adicionales).
- GPU recomendadas: A100 40GB, H100 80GB o L40S para contexto completo de 64K y alto throughput; RTX 4090 (24 GB) para Q8_0 con contexto medio; RTX 3090 (24 GB) equivalente.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 12 GB (Q5_K_M/Q4_K_M con contexto moderado) y en GPUs de 8 GB solo con Q4_K_M y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el modelo base tambien es compatible con transformers y endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olmo-3-7B-Instruct-heretic-GGUF (este) | 7,30B | 65.536 | Apache 2.0 | Variante abliterated, GGUF K-Quant, solo ingles |
| allenai/Olmo-3-7B-Instruct-DPO | 7,30B | 65.536 | Apache 2.0 | Modelo original con rechazos (98/100), referencia de calidad |
| Qwen 2.5 7B | 7,6B aprox. | 128K (segun modelo) | Apache 2.0 | Mejor MMLU (77,2) y LiveCodeBench (34,5), multilingue |
| Olmo 2 7B Instruct | 7B | 4K aprox. | Apache 2.0 | Generacion anterior, mucho peor en MATH y codigo |

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta rendimiento multilingue.
- La ablacion de rechazo reduce la seguridad del modelo: la metrica Safety baja de 90,2 (DPO) a 87,3 en el modelo base, y el modelo puede generar contenido que el original rechazaria. Requiere filtros y supervision en produccion.
- Divergencia KL de 0,1749 respecto al original implica degradacion medible en algunas tareas; los benchmarks mostrados son del modelo base, no de los GGUF cuantizados.
- Riesgo de alucinacion propio de un modelo de 7B, especialmente en conocimiento factual (PopQA 14,1 en el modelo base, GPQA 40,4).
- Las cuantizaciones Q4_K_M y Q5_K_M pueden degradar aun mas el rendimiento en matematicas y codigo; se recomienda Q6_K o Q8_0 si la VRAM lo permite.
- El contexto de 64K consume mucha VRAM en KV cache; en GPU de consumo habra que reducir la ventana efectiva.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir politicas de plataformas o requisitos regulatorios.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria del autor ggufvault.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Modelo base: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linaje upstream: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Olmo-3-7B-Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Repo i1-GGUF (iQuants): https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
