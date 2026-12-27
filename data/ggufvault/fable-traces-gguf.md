# ggufvault/fable-traces-GGUF

## Resumen

fable-traces-GGUF es la version cuantizada en formato GGUF del modelo AliesTaha/fable-traces, un ajuste fino de Qwen3-4B-Instruct-2507 con 4.022.468.096 parametros. El repositorio lo publica ggufvault, que genera los ficheros con llama.cpp en cuantizaciones estaticas K-Quant (Q6_K, Q5_K_M y Q4_K_M) para su uso en Ollama, LM Studio, Jan y Open WebUI. El modelo conserva la plantilla de chat ChatML del modelo base y la licencia Apache-2.0.

Su relevancia practica es la de un modelo instruct pequeno orientado a conversacion y llamadas a herramientas, pensado para ejecucion local en hardware de consumo. La cuantizacion reduce el tamano del repositorio a 9,0 GB repartidos entre varias variantes, lo que permite desplegar el modelo en GPU consumer de 8-16 GB de VRAM segun la precision elegida.

Al tratarse de una cuantizacion, las cifras de rendimiento disponibles corresponden al modelo base Qwen3-4B-Instruct-2507, no a una evaluacion independiente de esta variante; se incluyen como referencia previa al proceso de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (4,02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no se indica en la informacion proporcionada) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (variantes IQ4_NL, IQ4_XS, IQ3_M en repo aparte ggufvault/fable-traces-i1-GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base AliesTaha/fable-traces) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion estatica K-Quant de AliesTaha/fable-traces mediante llama.cpp. El modelo base declara su linaje sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4,02B parametros. No se documentan en la informacion disponible detalles del proceso de ajuste de AliesTaha/fable-traces (datos, volumen de tokens, RLHF o DPO). El chat template es ChatML, copiado del modelo base y compatible con la flag `--jinja`; los tokens de parada son `<|im_start|>` e `<|im_end|>`.

El proceso de cuantizacion usa el corpus de calibracion bartowski_v6 (GGUFVault v6 Hybrid), compuesto por la mezcla de chat, herramientas, codigo y chain-of-thought de Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k y iamtarun/python_code_instructions_18k_alpaca. Esta mezcla estratificada persigue preservar el comportamiento en conversacion multiturno, function calling, matematicas y fragmentos de codigo tras la cuantizacion.

## Capacidades

- Generacion de texto y conversacion instructiva en ingles mediante plantilla ChatML.
- Llamada a funciones y herramientas siguiendo el formato de etiquetas XML `<tool_call>` y `<tools>` definido en la plantilla Jinja2 embebida en el GGUF.
- Razonamiento matematico y de logica (el modelo base reporta resultados en AIME25, HMMT25 y ZebraLogic).
- Generacion de codigo y tareas polyglot (benchmarks LiveCodeBench y MultiPL-E en el modelo base).
- Razonamiento multi-paso, evaluado en el modelo base con BFCL-v3 y los entornos TAU1/TAU2.
- Capacidades de seguimiento de instrucciones (IFEval) y escritura creativa (Creative Writing v3, WritingBench) segun las cifras del modelo base.
- Multilingue: solo ingles declarado.

## Casos de uso

- Asistentes conversacionales desplegados en local con Ollama o LM Studio: el formato GGUF y la plantilla ChatML permiten arrancar el modelo en interfaces como Open WebUI sin infraestructura en la nube.
- Automatizacion con tool calling: la plantilla Jinja2 soporta herramientas en etiquetas `<tools>` y respuestas en `<tool_call>`, adecuado para agentes que consultan APIs externas mediante BFCL-v3 style orchestration.
- Generacion de codigo de asistencia en el editor: con 4,02B parametros y variantes Q4_K_M el modelo cabe en GPU consumer y puede integrarse en flujos locales de autocompletado o revision de fragmentos Python.
- Prototipado de agentes multi-paso en entornos de simulacion (TAU1-Retail, TAU1-Airline): util para pruebas locales de politicas de conversacion antes de mover cargas a modelos mayores.
- Investigacion academica sobre cuantizacion: las variantes K-Quant permiten comparar degradacion Q8_0 vs Q6_K vs Q5_K_M vs Q4_K_M sobre el mismo modelo base.
- Ejecucion en portatiles o equipos sin GPU dedicada via llama.cpp en CPU, gracias a las cuantizaciones de 4 y 5 bits.
- Edge deployment en Jetson u otros dispositivos con memoria limitada, usando Q4_K_M.

## Benchmarks y rendimiento

Cifras copiadas del modelo base Qwen/Qwen3-4B-Instruct-2507, previas a la cuantizacion. No se han publicado resultados de benchmarks de esta variante GGUF tras el proceso de cuantizacion en la informacion disponible.

| Benchmark | Qwen3-4B-Instruct-2507 | Qwen3-4B Non-Thinking | Qwen3-30B-A3B Non-Thinking | GPT-4.1-nano-2025-04-14 |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 58,0 | 69,1 | 62,8 |
| MMLU-Redux | 84,2 | 77,3 | 84,1 | 80,2 |
| GPQA | 62,0 | 41,7 | 54,8 | 50,3 |
| SuperGPQA | 42,8 | 32,0 | 42,2 | 32,2 |
| AIME25 | 47,4 | 19,1 | 21,6 | 22,7 |
| HMMT25 | 31,0 | 12,1 | 12,0 | 9,7 |
| ZebraLogic | 80,2 | 35,2 | 33,2 | 14,8 |
| LiveBench 20241125 | 63,0 | 48,4 | 59,4 | 41,5 |
| LiveCodeBench v6 | 35,1 | 26,4 | 29,0 | 31,5 |
| MultiPL-E | 76,8 | 66,6 | 74,6 | 76,3 |
| Aider-Polyglot | 12,9 | 13,8 | 24,4 | 9,8 |
| IFEval | 83,4 | 81,2 | 83,7 | 74,5 |
| Arena-Hard v2 | 43,4 | 9,5 | 24,8 | 15,9 |
| Creative Writing v3 | 83,5 | 53,6 | 68,1 | 72,7 |
| WritingBench | 83,4 | 68,5 | 72,2 | 66,9 |
| BFCL-v3 | 61,9 | 57,6 | 58,6 | 53,0 |
| TAU1-Retail | 48,7 | 24,3 | 38,3 | 23,5 |
| TAU1-Airline | 32,0 | 16,0 | 18,0 | 14,0 |
| TAU2-Retail | 40,4 | 28,1 | 31,6 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia (aprox., incluye pesos y cache KV a contextos moderados): Q8_0 ~5 GB, Q6_K ~3,5 GB, Q5_K_M ~2,8 GB, Q4_K_M ~2,4 GB. Para contextos largos hay que anadir la cache KV correspondiente.
- GPU recomendadas: A100, H100 o L40S para inferencia con contexto largo y batching; RTX 4090 o RTX 3090 para maximo headroom con Q8_0; GPU con 8-12 GB (RTX 4070, RTX 3060 Ti) para Q5_K_M o Q6_K.
- Cabe en GPU consumer: si; tipicamente en GPU con 6 GB o mas para Q4_K_M y Q5_K_M, y 8 GB o mas para Q6_K.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la model card indica compatibilidad con endpoints (tag endpoints_compatible) y transformers como libreria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fable-traces-GGUF (este repo) | 4,02B | no disponible | apache-2.0 | GGUF local, Ollama, LM Studio | Cuantizacion de AliesTaha/fable-traces sobre Qwen3-4B-Instruct-2507 |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | no disponible en la info | apache-2.0 | Hugging Face (safetensors) | Modelo origen de la cadena de ajuste |
| Qwen3-4B Non-Thinking | 4,02B | no disponible en la info | apache-2.0 | Hugging Face | Referencia de comparacion en la model card |
| Qwen3-30B-A3B Non-Thinking | ~30B totales (MoE) | no disponible en la info | apache-2.0 | Hugging Face | Modelo MoE mayor; mejor en Aider-Polyglot y algunos agentes, peor en conocimiento/razonamiento |

No se dispone de datos del ajuste espanol AliesTaha/fable-traces frente a otros instruct de 4B fuera de la familia Qwen3, por lo que la comparativa se limita a los modelos referenciados en la model card.

## Limitaciones y advertencias

- Solo ingles declarado (`language: en`); no se garantiza un rendimiento correcto en castellano ni en otros idiomas mas alla del ingles.
- Las cifras de benchmarks corresponden al modelo base Qwen3-4B-Instruct-2507; no hay evaluaciones publicadas del ajuste fable-traces ni de esta variante cuantizada, por lo que el rendimiento real puede diferir.
- Si bien la cuantizacion K-Quant degrada poco en tareas generales, Aider-Polyglot y tareas de codigo complejo suelen ser las mas sensibles en modelos de 4B; se recomienda validar antes de uso en produccion.
- Riesgo de alucinacion esperable en un modelo de 4B sin RLHF documentado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y el ajuste pueden anadir condiciones no recogidas en la informacion disponible.
- El modelo no esta validado para casos de alto riesgo (decisiones medicas, legales o financieras) sin revision humana.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere un ajuste reciente y sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ggufvault/fable-traces-GGUF
- Modelo base (ajuste): https://huggingface.co/AliesTaha/fable-traces
- Linaje upstream: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Cuantizaciones iMatrix (IQ4_NL, IQ4_XS, IQ3_M): https://huggingface.co/ggufvault/fable-traces-i1-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
