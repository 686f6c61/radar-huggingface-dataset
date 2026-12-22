# jatterg/Muse-Glimmer-30B-GEMQ-GGUF

## Resumen

Muse-Glimmer-30B-GEMQ-GGUF es una colección de cuantizaciones GGUF de precisión mixta (sub-3,5 bits) del modelo Meta Muse-Glimmer-30B (27.854.794.240 parámetros, 52 capas densas), publicada por el usuario jatterg. El objetivo declarado es reducir el peso del modelo de los 15,59 GiB del `Q4_K_M` oficial a entre 8,79 y 11,35 GiB, de modo que pueda ejecutarse en GPUs de 6 GB de VRAM (por ejemplo, GTX 1660 Ti, Turing SM75) combinadas con 16 GB de RAM del sistema mediante descarga parcial de capas (`-ngl`) y caché KV cuantizada (`q4_0`).

La relevancia práctica radica en el método de cuantización: un `imatrix` calibrado con 150 fragmentos de cuatro dominios (prosa, matemáticas/razonamiento, código Python/CUDA y JSON/tool-calls) y una asignación de precisión mixta por capas guiada por sensibilidad (`GEMQ`), que preserva `norm` en F16, `output`/`token_embd` en Q4_K, capas de borde en Q4_K/IQ3_XS, `attn` en IQ4_XS y `ffn_down` en IQ3_XS, mientras comprime `ffn_up`/`ffn_gate` a IQ2_S/IQ2_XXS.

Se distribuye bajo licencia Apache-2.0 en el repositorio, aunque los pesos cuantizados son derivados del modelo base y quedan sujetos a la licencia de este. El repositorio ocupa 32,5 GB e incluye los tres GGUF, la matriz de importancia, el corpus de calibración, un informe técnico y scripts de cuantización e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 52 capas (según la model card); detalles de atención no disponibles |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configuración usada en los benchmarks y en el quickstart) |
| Tipos de cuantizacion | Precisión mixta sub-3,5 bits: F16 (`norm`), Q4_K (`output`/`token_embd`, capas de borde), IQ4_XS (`attn`), IQ3_XS (`ffn_down`, capas de borde), IQ2_S/IQ2_XXS (`ffn_up`/`ffn_gate`). Tres variantes: 2,71 BPW, 3,10 BPW y 3,50 BPW |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (repositorio); pesos derivados sujetos a la licencia de `meta-models/Muse-Glimmer-30B-GGUF` |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas y 27,85B de parámetros. La model card no documenta datos de entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO), por lo que esa información no está disponible.

La innovación de esta publicación es el proceso de cuantización, no la arquitectura. Se aplica un `imatrix` calibrado con 150 fragmentos de 416 KiB que mezclan `Salesforce/wikitext` (prosa), `openai/gsm8k` (matemáticas y razonamiento), `bigcode/humanevalpack` (código Python/CUDA) y prompts estructurados de JSON/tool-calls. Sobre esa matriz se resuelve un problema de optimización convexa de presupuesto de distorsión (`scripts/gemq_allocator.py`) que asigna bits por tensor según su sensibilidad, inspirado en GEMQ y MoEQuant. El resultado son tres variantes con 2,71, 3,10 y 3,50 bits por peso (BPW) medio, frente a los 4,81 BPW del `Q4_K_M` de referencia.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: el corpus de calibración incluye GSM8K, lo que sugiere soporte para tareas aritméticas y de razonamiento multi-paso, aunque no hay evaluación publicada específica.
- Generación de código: calibrado con HumanEvalPack (Python/CUDA).
- Soporte de tool calling y salidas JSON estructuradas: el `imatrix` incluye prompts de tool-call y JSON, y la model card menciona el formato de chat de la API OpenAI-compatible de `llama-server`.
- Servido mediante API compatible con OpenAI (`/v1/chat/completions`) y cliente Python de streaming sin dependencias (`scripts/infer.py`).
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local en equipos con GPU de gama de entrada: con `muse-hybrid-10.5G.gguf`, `-ngl 22`, caché KV `q4_0` y FlashAttention, el pico de VRAM medido es de 5.100 MiB, lo que permite ejecutar un modelo de 27,85B en una GTX 1660 Ti (6 GB) con más de 1 GiB de margen y 16 GB de RAM del sistema.
- Servicio de chat en un servidor con GPU de 12-24 GB: con `-ngl 99` el modelo cabe completo en una RTX 3060 12 GB, 3090 o 4090; en la RTX 4090 se midieron 76,71 tok/s de decodificación con la variante de 10,07 GiB.
- Asistentes de código en local: el calibrado con HumanEvalPack y el soporte de tool calling permiten integrarlo en flujos de autocompletado o revisión de código sin enviar datos a la nube.
- Prototipado de agentes con salida JSON: la calibración con prompts de tool-call y el servidor compatible con OpenAI facilitan conectar el modelo a frameworks de agentes que esperan `/v1/chat/completions`.
- Evaluación comparativa de técnicas de cuantización: el repositorio incluye `muse_imatrix.dat`, `calibration_balanced.txt`, `REPORT.md` y scripts de barrido, útiles para reproducir el estudio de compromiso calidad/velocidad entre 2,71 y 3,50 BPW.
- Despliegue en entornos con restricciones de memoria: la variante de 8,79 GiB (`muse-hybrid-9.0G.gguf`) reduce el peso un 43,6 % respecto al `Q4_K_M` y alcanza 87,00 tok/s en RTX 4090, a costa de retener el 79,96 % de la masa top-p.
- Chat interactivo por línea de comandos: `python3 scripts/infer.py --auto-serve --chat` levanta el servidor y abre una sesión de chat sin dependencias externas.

## Benchmarks y rendimiento

Mediciones del autor en NVIDIA GeForce RTX 4090 (CUDA 13.0), `llama.cpp` 1.2.0-dev (`CUDA_ARCHS=75;89`, FlashAttention activado), 30 fragmentos × 512 tokens (15.360 tokens), frente al `Q4_K_M` oficial de 15,59 GiB:

| Fichero | Tamano (GiB) | vs. base | BPW medio | Top-p igual (%) | Delta p medio (%) | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Aceleracion |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `Q4_K_M` (base) | 15,59 | — | 4,81 | 100,00 | 0,000 | 3.758,58 | 52,51 | 1,00x |
| `muse-hybrid-11.5G.gguf` | 11,35 | -27,2 % | 3,50 | 89,88 | -1,341 | 3.698,89 | 70,31 | 1,34x |
| `muse-hybrid-10.5G.gguf` (recomendado) | 10,07 | -35,4 % | 3,10 | 85,52 | -2,982 | 3.392,48 | 76,71 | 1,46x |
| `muse-hybrid-9.0G.gguf` | 8,79 | -43,6 % | 2,71 | 79,96 | -5,583 | 3.064,28 | 87,00 | 1,66x |

Verificación de servido híbrido con 6 GB de VRAM (`muse-hybrid-10.5G.gguf`, contexto 8192, `-ngl 22 -ctk q4_0 -ctv q4_0 -fa on`): pico de VRAM de 5.100 MiB (4,98 GiB); con `-t 14`, 612,25 tok/s de prefill y 4,64 tok/s de decodificación.

No se han publicado resultados de benchmarks de calidad de tarea (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad de distribución y velocidad, no exactitud.

## Requisitos de hardware

- VRAM para servido híbrido: 5.100 MiB de pico con `muse-hybrid-10.5G.gguf`, `-ngl 22`, caché KV `q4_0` y contexto de 8192, más 16 GB de RAM del sistema.
- VRAM para servido completo en GPU: entre 12 y 24 GB según variante y contexto; el autor cita RTX 3060 12 GB, RTX 3090 y RTX 4090 con `-ngl 99`.
- GPU de consumo compatibles: GTX 1660 Ti (6 GB, SM75), RTX 2060, RTX 3060; el binario se compiló con `CUDA_ARCHS=75;89`.
- Despliegue: `llama.cpp` (`llama-server`, con `-fa on`, `-ctk q4_0`, `-ctv q4_0`), cliente Python `scripts/infer.py`; no se mencionan vLLM, TGI ni Ollama.
- Rendimiento: 76,71 tok/s de decodificación y 3.392,48 tok/s de prefill en RTX 4090 con la variante recomendada; 4,64 tok/s de decodificación en configuración híbrida con 14 hilos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| `muse-hybrid-10.5G.gguf` (esta ficha) | 27,85B | 8192 | GGUF, 10,07 GiB, 3,10 BPW | Apache-2.0 (repo) | 85,52 % top-p, 76,71 tok/s en RTX 4090 |
| `Q4_K_M` de `meta-models/Muse-Glimmer-30B-GGUF` | 27,85B | No disponible | GGUF, 15,59 GiB, 4,81 BPW | La del modelo base | Referencia de calidad; 52,51 tok/s en RTX 4090 |
| `muse-hybrid-9.0G.gguf` | 27,85B | 8192 | GGUF, 8,79 GiB, 2,71 BPW | Apache-2.0 (repo) | 79,96 % top-p, 87,00 tok/s en RTX 4090 |
| Otras alternativas de 30B cuantizadas | No disponible | No disponible | No disponible | No disponible | No hay datos en la información proporcionada |

## Limitaciones y advertencias

- Las métricas publicadas (top-p igual, delta p medio) miden fidelidad respecto al `Q4_K_M`, no exactitud en tareas; no hay evaluación en MMLU, HumanEval ni GSM8K, por lo que el impacto real de bajar a 2,71 BPW sobre razonamiento y código es desconocido.
- La variante de 8,79 GiB retiene solo el 79,96 % de la masa top-p con un delta p medio de -5,583 %; el autor recomienda la de 10,07 GiB como compromiso.
- El rendimiento en configuración híbrida cae a 4,64 tok/s de decodificación, insuficiente para uso interactivo fluido.
- El campo de idiomas del Hub está vacío y la model card no documenta cobertura multilingüe; no se debe asumir buen rendimiento fuera del inglés.
- Los pesos cuantizados son derivados de `meta-models/Muse-Glimmer-30B-GGUF` y quedan sujetos a la licencia del modelo base, no solo a la Apache-2.0 del repositorio; conviene verificar los términos del upstream antes de uso comercial.
- La cuantización sub-3,5 bits con `IQ2_S`/`IQ2_XXS` en los tensores FFN puede degradar tareas sensibles a precisión numérica; se recomienda validar en el dominio de uso concreto.
- Los benchmarks se midieron con `llama.cpp` 1.2.0-dev, CUDA 13.0 y FlashAttention activado; otros backends o versiones pueden dar cifras distintas.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual del modelo base ni de las variantes cuantizadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jatterg/Muse-Glimmer-30B-GEMQ-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Motor de referencia: https://github.com/meta-models/muse-inference
- Runtime y cuantizador: https://github.com/ggml-org/llama.cpp
- Dataset de calibración (prosa): https://huggingface.co/datasets/Salesforce/wikitext
- Dataset de calibración (matemáticas): https://huggingface.co/datasets/openai/gsm8k
- Dataset de calibración (código): https://huggingface.co/datasets/bigcode/humanevalpack
- GPTQ: https://arxiv.org/abs/2210.17323
- AWQ: https://arxiv.org/abs/2306.00978
- QuIP#: https://arxiv.org/abs/2402.04396
- QuaRot: https://arxiv.org/abs/2404.00456
- SpinQuant: https://arxiv.org/abs/2405.16406
- MoEQuant: https://arxiv.org/abs/2505.03804
- MxMoE: https://arxiv.org/abs/2505.05799
- EAQuant: https://arxiv.org/abs/2506.13329
- KVmix: https://arxiv.org/abs/2506.08018
- MixKVQ: https://arxiv.org/abs/2512.19206
