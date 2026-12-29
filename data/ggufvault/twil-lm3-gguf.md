# ggufvault/TwIL-LM3-GGUF

## Resumen

TwIL-LM3-GGUF es la version cuantizada en formato GGUF del modelo webAI-Official/TwIL-LM3, una adaptacion de SmolLM3-3B orientada al razonamiento formal y logico. Lo publica el usuario ggufvault, que genera conversiones estaticas K-Quant con llama.cpp para su uso en entornos locales como Ollama, LM Studio, llama.cpp, Jan o Open WebUI. El modelo base tiene 3,08 mil millones de parametros, arquitectura SmolLM3ForCausalLM y una ventana de contexto maxima de 65.536 tokens.

El problema que resuelve es doble: por un lado, ofrecer una variante de SmolLM3 afinada con tecnicas de LoRA, model merging, wise-ft y refuerzo con GRPO especificamente orientada a tareas de logica formal y razonamiento; por otro, facilitar su ejecucion en hardware de consumo mediante cuantizaciones Q6_K, Q5_K_M y Q4_K_M. El repositorio ocupa 6,9 GB e incluye la plantilla de chat ChatML de Qwen adaptada para pensamiento y tool calling.

Es relevante ahora porque demuestra que un modelo de 3B puede mejorar de forma medible sobre su base en benchmarks de razonamiento logico (logicbench, drop, csqa) manteniendo tasas de generacion muy altas (15.880 tokens por segundo segun las cifras del autor) y ocupando un espacio manejable en disco, lo que lo hace apto para despliegues locales sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolLM3ForCausalLM (transformer causal) |
| Parametros totales | 3,08B |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estaticos); variantes IQ (IQ4_NL, IQ4_XS, IQ3_M) en repositorio aparte |
| Idiomas soportados | Ingles (en) |
| Licencia | other |
| Formato de pesos | GGUF (generado con llama.cpp) |
| Modelo base | webAI-Official/TwIL-LM3 (linaje HuggingFaceTB/SmolLM3-3B) |
| Plantilla de chat | ChatML (Qwen / Thinking-Ready), lista para --jinja |
| Tokens de parada | `<|im_end|>`, `<|im_start|>` |
| Muestreo por defecto | temperature=0.6, top_p=0.95 |
| Tamano del repositorio | 6,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolLM3ForCausalLM, un transformer causal decoder-only de 3,08B de parametros con contexto de 65.536 tokens. Segun los tags del repositorio, el afinado del modelo base se realizo combinando LoRA, model merging, wise-ft y refuerzo con GRPO, tecnicas orientadas a mejorar el razonamiento sobre una base ya preentrenada. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset original de afinado en la informacion disponible.

La cuantizacion se realizo con llama.cpp mediante conversiones K-Quant estaticas (Q8_0, Q6_K, Q5_K_M, Q4_K_M). El corpus de calibracion empleado por ggufvault es bartowski_v6 (GGUFVault v6 Hybrid), una mezcla de Bartowski calibration_datav5.txt con OpenHermes-2.5, gsm8k y python_code_instructions_18k_alpaca, disenada para cubrir chat multi-turno, tool calling, razonamiento matematico chain-of-thought y codigo. Existen cuantizaciones ponderadas tipo iMatrix (IQ) en el repositorio ggufvault/TwIL-LM3-i1-GGUF.

## Capacidades

- Generacion de texto conversacional con la plantilla ChatML.
- Razonamiento formal y logico, con mejoras medibles en logicbench, bbh_logic, drop y csqa frente a SmolLM3-3B.
- Razonamiento matematico y aritmetico con cadena de pensamiento (gsm8k, svamp, math500, gsm_symbolic).
- Modo de pensamiento activable o desactivable mediante la plantilla de chat (modo /think y /no_think).
- Tool calling y function calling con el formato `<tool_call>` documentado en la model card.
- Generacion de codigo, segun el corpus de calibracion (python_code_instructions) y los tags del modelo.
- Razonamiento multietapa de tipo chain-of-thought y estrategia (strategyqa, musr).
- Capacidad multilingue limitada al ingles.
- Compatibilidad con endpoints y runtimes de llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Asistente local de razonamiento logico: en un entorno sin conexion, el modelo puede resolver problemas de logica proposicional y simbolica usando la ventana de 65.536 tokens para incluir el enunciado completo y ejemplos previos sin truncar; logicbench (0,7167) y bbh_logic (0,6633) muestran rendimiento superior a la base.
- Automatizacion de atencion al cliente con herramientas externas: la plantilla ChatML admite tool calling, por lo que el modelo puede invocar consultas a bases de datos o APIs para resolver incidencias multi-turno.
- Generacion de codigo en entornos de desarrollo local: ocupa poco espacio (repo de 6,9 GB) y se puede integrar en Ollama o LM Studio junto a editores como continuacion de codigo, aprovechando su corpus de calibracion con instrucciones Python.
- Tareas de extraccion y respuesta sobre documentos: el benchmark drop (0,7467) indica cierta capacidad de razonamiento sobre texto, util para sistemas de preguntas y respuestas sobre pasajes largos.
- Motor de agentes de bajo coste: con tool calling y modo de pensamiento configurable, sirve para agentes ligeros que planifican varios pasos y actuan sobre herramientas.
- Prototipado e investigacion de tecnicas de entrenamiento (GRPO, merging): al ser un modelo ligero que cabe en GPU de consumo, permite experimentar con fine-tuning y evaluacion de razonamiento formal sin infraestructura pesada.

## Benchmarks y rendimiento

Los datos proceden del modelo base (webAI-Official/TwIL-LM3) antes de la cuantizacion y comparan con SmolLM3-3B base, Llama-3.2-3B, LFM2-2.6B, LFM2.5-8B-A1B, Qwen3-8B y gpt-oss-120b.

| Dataset | TwIL-LM3 | SmolLM3-3B base | Llama-3.2-3B | LFM2-2.6B | LFM2.5-8B-A1B | Qwen3-8B | gpt-oss-120b |
|---|---:|---:|---:|---:|---:|---:|---:|
| gsm8k | 0,8733 | 0,8833 | 0,8300 | 0,8767 | 0,9133 | 0,9567 | 0,9767 |
| svamp | 0,8500 | 0,8567 | 0,8200 | 0,9000 | 0,9133 | 0,9400 | 0,9400 |
| gsm_symbolic | 0,7567 | 0,7633 | 0,8067 | 0,9767 | 0,9267 | 0,8133 | 0,8467 |
| arc_cot | 0,8467 | 0,8400 | 0,7967 | 0,8667 | 0,9033 | 0,9633 | 0,9667 |
| logicbench | 0,7167 | 0,6467 | 0,5733 | 0,6267 | 0,7200 | 0,8567 | 0,8533 |
| strategyqa | 0,6500 | 0,6333 | 0,6533 | 0,6433 | 0,6667 | 0,7400 | 0,7867 |
| drop | 0,7467 | 0,7000 | 0,6733 | 0,6900 | 0,6633 | 0,8833 | 0,8500 |
| csqa | 0,7367 | 0,7067 | 0,7500 | 0,7433 | 0,7700 | 0,8633 | 0,8367 |
| musr | 0,4957 | 0,4997 | 0,4932 | 0,4867 | 0,5703 | 0,6301 | 0,6852 |
| mmlu_redux | 0,6667 | 0,6633 | 0,6000 | 0,7133 | 0,8367 | 0,8500 | 0,9467 |
| ifeval | 0,6433 | 0,6767 | 0,7167 | 0,7300 | 0,8900 | 0,8400 | 0,7900 |
| rudas_ood | 0,0365 | 0,0209 | 0,0733 | 0,0017 | 0,0061 | 0,0468 | 0,0000 |
| bbh_logic | 0,6633 | 0,6667 | 0,5333 | 0,5713 | 0,7700 | 0,6367 | 0,9980 |
| math500 | 0,6900 | 0,7000 | 0,4233 | 0,7133 | 0,7800 | 0,6100 | 0,8433 |
| Macro (10 datasets CoT) | 0,7339 | 0,7193 | 0,6997 | 0,7523 | 0,7884 | 0,8493 | 0,8689 |
| Macro (14 datasets) | 0,6694 | 0,6612 | 0,6245 | 0,6814 | 0,7378 | 0,7591 | 0,8086 |
| tok/s | 15880 | 15564 | 16160 | 25230 | 22480 | 9420 | 3374 |
| Longitud media generada | 482 | 626 | 510 | ~796 | ~1327 | ~1931 | 801 |
| ans/s | 32,9 | 24,9 | 31,7 | ~31,7 | ~16,9 | 4,9 | 4,2 |

Nota: estas cifras corresponden al modelo sin cuantizar; las cuantizaciones GGUF introducen degradacion adicional, no calculada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,08B de parametros, Q4_K_M ronda los 2 GB, Q5_K_M unos 2,3-2,5 GB, Q6_K unos 2,7-3 GB y Q8_0 cerca de 3,5 GB (estimaciones orientativas a partir del tamano de pesos; no verificadas en la informacion disponible).
- GPU recomendadas: cualquier GPU con 4-6 GB de VRAM o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A10G, A100, H100); en GPU de datacenter se puede ejecutar en precision completa o Q8_0.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU con cuantizaciones Q4_K_M mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; la plantilla ChatML requiere soporte --jinja.
- Latencia y throughput: el autor del modelo base reporta 15.880 tokens/s y 32,9 respuestas/s en su entorno de evaluacion; la latencia concreta en GPU de consumo no esta disponible.
- Tamano en disco: repositorio completo de 6,9 GB con los distintos niveles de cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TwIL-LM3 (GGUF) | 3,08B | 65.536 | Macro 14 datasets 0,6694 | other | GGUF via ggufvault; base en webAI-Official |
| SmolLM3-3B (base) | 3B | 65.536 | Macro 14: 0,6612 | license indicada en su repo (no disponible aqui) | Hugging Face |
| Llama-3.2-3B | 3,2B | 128.000 (segun su model card) | Macro 14: 0,6245 | Llama 3.2 Community License (no disponible en esta ficha) | Hugging Face |
| LFM2-2.6B | 2,6B | no disponible | Macro 14: 0,6814 | no disponible | Hugging Face |
| Qwen3-8B | 8B | no disponible | Macro 14: 0,7591 | no disponible | Hugging Face |

TwIL-LM3 supera a SmolLM3-3B base y a Llama-3.2-3B en razonamiento logico (logicbench, drop, csqa), pero queda por detras de Qwen3-8B y gpt-oss-120b en la mayoria de las metricas generales, y por debajo de LFM2-2.6B en als metricas de groserias como gsm_symbolic.

## Limitaciones y advertencias

- Solo soporta ingles de forma oficial; respuestas en castellano pueden ser de menor calidad.
- Licencia "other": deben revisarse las condiciones exactas del repositorio base antes de cualquier uso comercial.
- Las cuantizaciones GGUF Q4_K_M y Q5_K_M pueden degradar la precision en tareas de razonamiento formal; el autor no publica evaluaciones especificas de las versiones cuantizadas.
- Sesgos y alucinaciones propios de un modelo de 3B entrenado principalmente con datos en ingles.
- Rendimiento bajo en musr (0,4957), rudas_ood (0,0365) e ifeval (0,6433): no es adecuado para instruccion compleja estricta ni para razonamiento fuera de distribucion.
- Contexto de 65.536 tokens nominales, pero el rendimiento en ventanas muy largas puede degradarse y no esta documentado.
- En benchmarks de razonamiento puro (gsm8k, mmlu_redux) no supera a su base SmolLM3-3B, por lo que el beneficio se limita a tareas logicas y de extraccion.
- Requiere la plantilla ChatML y los tokens de parada correctos; sin ella pueden aparecer generaciones mal formadas.
- El marcado "Alcance del recuento de parametros sin verificar"; se toma el dato 3,08B de la model card del autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/TwIL-LM3-GGUF
- Modelo base: https://huggingface.co/webAI-Official/TwIL-LM3
- Linaje SmolLM3-3B: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Cuantizaciones iMatrix: https://huggingface.co/ggufvault/TwIL-LM3-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
