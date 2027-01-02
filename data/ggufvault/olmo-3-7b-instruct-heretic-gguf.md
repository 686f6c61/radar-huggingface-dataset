# ggufvault/Olmo-3-7B-Instruct-heretic-GGUF

## Resumen

Olmo-3-7B-Instruct-heretic-GGUF es la version cuantizada en formato GGUF del modelo yadavkapil7155/Olmo-3-7B-Instruct-heretic, un ajuste "abliterated" (sin mecanismos de rechazo) de la familia Olmo 3 de AllenAI. Lo publica el usuario ggufvault, que se limita a convertir los pesos originales a cuantizaciones estaticas K-Quant mediante llama.cpp. El modelo resuelve el problema de ejecutar un LLM de 7.300 millones de parametros en hardware de consumo con contextos largos y un grado de censura reducido.

La arquitectura es Olmo3ForCausalLM, un transformer decoder-only con 7.298.011.136 parametros y una ventana de contexto maxima de 65.536 tokens. La cuantizacion permite desplegarlo en llama.cpp, Ollama, LM Studio, Jan o Open WebUI sin GPU de datacenter.

Su relevancia actual radica en que ofrece una alternativa local de 7B con licencia Apache 2.0, plantilla ChatML y cuantizaciones desde Q8_0 hasta Q4_K_M, orientada a flujos conversacionales en ingles y a casos donde el filtrado excesivo del modelo original resulta limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmo3ForCausalLM (transformer decoder-only) |
| Parametros totales | 7.298.011.136 (7,30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (y variantes iMatrix IQ4_NL, IQ4_XS, IQ3_M en el repo i1-GGUF) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transformers/llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Olmo 3, con 7,30B de parametros y una ventana de contexto de 65.536 tokens. La plantilla de chat es ChatML, con tokens de parada `<|im_end|>` y `<|im_start|>`, y los valores de muestreo por defecto en `generation_config.json` son `temperature=0.6` y `top_p=0.95`.

El linaje parte de allenai/Olmo-3-7B-Instruct-DPO, pasa por el ajuste heretic/abliterated de yadavkapil7155/Olmo-3-7B-Instruct-heretic y termina en esta conversion GGUF. La cuantizacion es estatica K-Quant generada con llama.cpp, calibrada sobre el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, codigo y CoT), compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`. No se detallan en la informacion disponible los datos de entrenamiento originales del Olmo 3 ni el proceso de RLHF/DPO previo.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Razonamiento y matematicas (se reportan resultados en MATH, AIME 2024/2025, OMEGA, BigBenchHard y ZebraLogic).
- Generacion de codigo y resolucion de problemas de programacion (HumanEvalPlus, MBPP+, LiveCodeBench v3).
- Seguimiento de instrucciones (IFEval, IFBench).
- Uso de herramientas y function calling (se reportan simples y BFCL en la tabla del modelo base).
- Comportamiento "abliterated": reduccion deliberada de rechazos (39/100 refusals frente a 98/100 del Olmo 3 Instruct original).
- Contexto largo de 65.536 tokens.
- Compatible con puntos de conexion de la API de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno con la plantilla ChatML y hasta 65.536 tokens de contexto, ejecutandose via Ollama o LM Studio en estaciones de trabajo con GPU de consumo.
- Generacion de codigo asistida en IDE o pipelines: con soporte de tool calling y resultados de HumanEvalPlus/MBPP+ en el rango de la familia Olmo 3, puede integrarse en asistentes de codigo locales sin enviar datos a la nube.
- Analisis de documentos largos: la ventana de 65.536 tokens permite resumir o extraer informacion de articulos, logs o informes extensos en una sola pasada.
- Prototipado de agentes con function calling: la calibracion del GGUF incluye tool calling y CoT, lo que facilita experimentar con flujos multi-paso en entornos controlados.
- Investigacion sobre alineacion y censura: al ser una variante abliterated, se usa para estudiar diferencias de comportamiento y tasas de rechazo respecto al Olmo 3 Instruct original (39/100 frente a 98/100).
- Despliegue en entornos sin conexion: los ficheros GGUF de 4 a 8 bits permiten operar en portatiles o servidores on-premise sin GPU de datacenter.
- Chatbot especializado en dominios donde el filtrado excesivo resulta limitante: util para evaluar respuestas tecnicas sin rechazos frecuentes, siempre con moderacion a nivel de aplicacion.

## Benchmarks y rendimiento

Cifras copiadas del modelo base yadavkapil7155/Olmo-3-7B-Instruct-heretic (referencia pre-cuantizacion):

| Metrica | Este modelo heretic | Olmo-3-7B-Instruct original |
|---|---|---|
| KL divergence | 0,1749 | 0 (por definicion) |
| Refusals | 39/100 | 98/100 |

| Skill | Benchmark | Olmo 3 Instruct 7B DPO | Olmo3 Instruct 7B | Qwen 3 8B (no reasoning) | Qwen 2.5 7B |
|---|---|---|---|---|---|
| Math | MATH | 79,6 | 87,3 | 82,3 | 71,0 |
| Math | AIME 2024 | 23,5 | 44,3 | 26,2 | 11,3 |
| Math | AIME 2025 | 20,4 | 32,5 | 21,7 | 6,3 |
| Reasoning | BigBenchHard | 69,3 | 71,2 | 73,7 | 68,8 |
| Reasoning | ZebraLogic | 28,4 | 32,9 | 25,4 | 10,7 |
| Coding | HumanEvalPlus | 72,9 | 77,2 | 79,8 | 74,9 |
| Coding | MBPP+ | 55,9 | 60,2 | 64,4 | 62,6 |
| Coding | LiveCodeBench v3 | 18,8 | 29,5 | 53,2 | 34,5 |
| IF | IFEval | 82,0 | 85,6 | 86,3 | 73,4 |
| Knowledge | MMLU | 69,1 | 69,1 | 80,4 | 77,2 |
| Chat | AlpacaEval 2 LC | 43,3 | 40,9 | 49,8 | 23,0 |
| Tool Use | BFCL | 49,6 | 49,8 | 60,2 | 55,8 |
| Safety | Safety | 90,2 | 87,3 | 78,0 | 73,4 |

No hay benchmarks del propio fichero GGUF cuantizado en la informacion disponible; las cifras corresponden al modelo base previo a la cuantizacion.

## Requisitos de hardware

- VRAM estimada (inferencia, pesos aproximadamente): Q8_0 ~8 GB, Q6_K ~6 GB, Q5_K_M ~5 GB, Q4_K_M ~4,5 GB; sumar KV cache segun la longitud de contexto (a 64K tokens crece notablemente).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100/H100 para mayor throughput y contextos largos, o Apple Silicon unificado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para Q4_K_M/Q5_K_M; Q8_0 requiere aproximadamente 10-12 GB recomendados.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI, y variantes iMatrix iQuants en el repo `ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark clave (MMLU) | Codigo (HumanEvalPlus) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (heretic GGUF) | 7,30B | 65.536 | 69,1 (base) | 77,2 (base) | Apache 2.0 | GGUF + fuente |
| Olmo 3 Instruct 7B | ~7,3B | 65.536 | 69,1 | 77,2 | Apache 2.0 | HF oficial |
| Qwen 3 8B (no reasoning) | ~8B | no disponible | 80,4 | 79,8 | no disponible en la info | HF |
| Qwen 2.5 7B | ~7B | no disponible | 77,2 | 74,9 | no disponible en la info | HF |

Frente a los Qwen equivalentes, el modelo de AllenAI tiene una ventaja en licencia Apache 2.0 y en AlpacaEval 2 LC del linaje Olmo, pero queda por debajo en MMLU y LiveCodeBench.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se garantiza calidad en castellano.
- El ajuste abliterated reduce rechazos (39/100): mayor riesgo de generar contenido sensible, inapropiado o sujeto a politicas de uso; se requiere moderacion externa en produccion.
- La divergencia KL de 0,1749 frente al original implica que el heretic se aleja de la distribucion de referencia.
- Riesgo de alucinacion presente, comun en modelos de 7B y acentuado en contextos fuera de dominio.
- Los benchmarks presentados son del modelo base; la cuantizacion introduce perdida menor no cuantificada en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las implicaciones legales y de seguridad del "uncensored" recaen en el usuario.
- La calibracion del GGUF esta orientada a chat, codigo, herramientas y CoT; el rendimiento en otras tareas puede degradarse.
- No apto para produccion sin evaluacion propia en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-GGUF
- Modelo base heretic: https://huggingface.co/yadavkapil7155/Olmo-3-7B-Instruct-heretic
- Linaje upstream: https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Olmo 3 Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Variante iMatrix: https://huggingface.co/ggufvault/Olmo-3-7B-Instruct-heretic-i1-GGUF
- Autor ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset: https://huggingface.co/datasets/allenai/Dolci-Instruct-RL-7B
