# ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF

## Resumen

Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF es la version cuantizada en formato GGUF del modelo Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5, un modelo de lenguaje de 4,54 mil millones de parametros derivado de la familia Qwen3.5 (linaje tvall43/Qwen3.5-4B-heretic) y afinado con destilacion de datos procedentes de Opus 4.6, escritura creativa multiturno y datasets de agentes. Lo publica ggufvault, un repositorio especializado en conversion de modelos a GGUF para su despliegue local.

El modelo resuelve el problema de ejecutar un asistente conversacional de 4B con capacidad de tool calling y formato ChatML en hardware de consumo, evitando la dependencia de APIs externas. La variante "heretic" reduce drasticamente las negativas del modelo original: segun la model card, pasa de 99/100 rechazos en unsloth/Qwen3.5-4B a 8/100, con una divergencia KL de 0,0361 respecto al modelo de referencia.

Su relevancia ahora radica en que combina un tamano manejable (4,54B parametros, repo de 9,8 GB con todas las cuantizaciones) con cuantizaciones estaticas K-Quants (Q6_K, Q5_K_M, Q4_K_M) listas para llama.cpp, Ollama, LM Studio, Jan y Open WebUI, lo que facilita su integracion en flujos de trabajo locales de agentes y generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, segun metadatos del modelo base) |
| Parametros totales | 4.205.751.296 (metadatos Hub); la model card indica 4,54B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6_K, Q5_K_M, Q4_K_M (estaticas K-Quants); variantes iMatrix iQuants (IQ4_NL, IQ4_XS, IQ3_M) en repo separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (tambien disponible en transformers el modelo base) |

## Arquitectura y entrenamiento

La arquitectura declarada es Qwen3_5ForConditionalGeneration, correspondiente a la familia Qwen3.5 de 4B. El modelo es una destilacion ("Distill") de Crow sobre Qwen3.5-4B-heretic, afinada con una mezcla de datasets: crownelius/Opus4.6-No-Reasoning-260x, crownelius/Opus-4.6-Reasoning-2100x-formatted, crownelius/Creative_Writing_Multiturn_Enhanced, peteromallet/dataclaw-peteromallet, TeichAI/Pony-Alpha-15k y crownelius/Pony-Alpha-3000x-formatted. No se detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO.

La cuantizacion se realizo con llama.cpp mediante conversion estatica K-Quant (Q8_0, Q6_K, Q5_K_M, Q4_K_M), calibrada con el corpus bartowski_v6 (GGUFVault v6 Hybrid), que mezcla chat multiturno, tool calling, razonamiento matematico (gsm8k) y codigo Python (python_code_instructions_18k_alpaca). El chat template es ChatML (Qwen / Thinking-Ready), de 7.816 caracteres, compatible con `--jinja`. La model card menciona etiquetas think dentro del template, lo que indica soporte de modo razonamiento en el formato de prompt.

## Capacidades

- Generacion de texto conversacional multiturno con formato ChatML.
- Tool calling / function calling mediante bloques `<tool_call>` con JSON de argumentos.
- Modo razonamiento (thinking) segun el chat template "Thinking-Ready" y la mencion de etiquetas think.
- Escritura creativa y narrativa multiturno (dataset Creative_Writing_Multiturn_Enhanced).
- Razonamiento matematico y resolucion de problemas (dataset gsm8k en la calibracion).
- Generacion de codigo (dataset python_code_instructions en la calibracion).
- Comportamiento orientado a agentes (tag "agent"), con menor tasa de rechazos (8/100 frente a 99/100 del Qwen3.5-4B original).
- Soporte de imagenes y video en el chat template (marcadores `<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), aunque no se confirma que el modelo tenga pesos de vision.
- Capacidades multilingues: no disponible (los idiomas no estan declarados).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multiturno en formato ChatML y puede ejecutar tool calling para consultar bases de datos o sistemas de ticketing en local, sin enviar datos a terceros.
- Agentes locales de automatizacion: al soportar `<tool_call>` y el tag "agent", puede integrarse en pipelines de agentes que invocan funciones (busqueda, calculo, escritura de ficheros) mediante llama.cpp o Ollama.
- Asistentes de programacion en el editor: la calibracion incluye codigo Python y el modelo genera codigo y explica fragmentos, desplegable con LM Studio o Jan en un portatil con GPU de consumo.
- Generacion de contenido creativo: el afinado con Creative_Writing_Multiturn_Enhanced lo hace adecuado para redaccion narrativa, guiones y dialogos multiturno con coherencia de estilo.
- Razonamiento matematico asistido: la inclusion de gsm8k en la calibracion y el modo thinking permiten resolver problemas paso a paso en entornos educativos o de validacion.
- Prototipado de chatbots sin censura restrictiva: la variante "heretic" reduce los rechazos a 8/100, util para evaluar respuestas en dominios donde el modelo original se negaba sistematicamente.
- Inferencia en el borde (edge): con cuantizacion Q4_K_M cabe en GPUs consumer y en CPU via llama.cpp, permitiendo despliegue en dispositivos sin conexion a internet.

## Benchmarks y rendimiento

La model card incluye cifras de referencia del modelo base (pre-cuantizacion) respecto al Qwen3.5-4B original:

| Metrica | Este modelo (base Crow) | Modelo original (unsloth/Qwen3.5-4B) |
|---|---|---|
| Divergencia KL | 0,0361 | 0 (por definicion) |
| Rechazos | 8/100 | 99/100 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card enlaza una imagen de resultados de Qwen3.5 de tamano pequeno, pero no se proporcionan valores numericos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,54B parametros, aproximadamente 6-7 GB en Q6_K, 5-6 GB en Q5_K_M y 4-5 GB en Q4_K_M (estimacion orientativa; no se publican cifras exactas).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones altas; A100/H100 solo si se sirve en lote o con contexto muy largo.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM usando Q4_K_M; en Q6_K requiere 8 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI; el repo indica compatibilidad con endpoints. No se menciona vLLM ni TGI para GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 (GGUF) | 4,54B | no disponible | Rechazos 8/100, KL 0,0361 | other | GGUF en ggufvault |
| tvall43/Qwen3.5-4B-heretic | 4B (aprox.) | no disponible | Rechazos 8/100, KL 0,0361 | other | HF |
| unsloth/Qwen3.5-4B | 4B (aprox.) | no disponible | Rechazos 99/100 | no disponible | HF |
| Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 | 4,54B | no disponible | no disponible | other | HF (pesos completos) |

La comparativa se limita al linaje declarado en la model card; no se dispone de datos de otros modelos de 4B fuera de esta familia.

## Limitaciones y advertencias

- La licencia es "other" y no se especifican los terminos de uso comercial; es necesario consultar la licencia del modelo base (Crownelius) y del ancestro Qwen3.5 antes de uso en produccion.
- No se declaran los idiomas soportados; el rendimiento fuera del ingles y del chino (idiomas habituales de Qwen) no esta verificado.
- La variante "heretic" reduce los rechazos a 8/100, lo que implica un menor filtrado de contenido sensible; en despliegues publicos conviene anadir capas de moderacion.
- Riesgo de alucinacion inherente a modelos de 4B destilados; no se reportan evaluaciones de fidelidad factual.
- La longitud de contexto no se declara en la informacion disponible, por lo que no se puede garantizar el comportamiento en ventanas largas.
- Las cuantizaciones K-Quants de baja precision (Q4_K_M) pueden degradar la calidad en tareas de razonamiento y codigo respecto a Q6_K.
- El chat template incluye marcadores de vision y video, pero no se confirma que el modelo tenga capacidad multimodal real; no asumir soporte de imagenes.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Linaje upstream: https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Referencia Qwen3.5-4B: https://huggingface.co/unsloth/Qwen3.5-4B
- Variante iMatrix iQuants: https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset crownelius/Opus4.6-No-Reasoning-260x: https://huggingface.co/datasets/crownelius/Opus4.6-No-Reasoning-260x
- Dataset crownelius/Opus-4.6-Reasoning-2100x-formatted: https://huggingface.co/datasets/crownelius/Opus-4.6-Reasoning-2100x-formatted
- Dataset crownelius/Creative_Writing_Multiturn_Enhanced: https://huggingface.co/datasets/crownelius/Creative_Writing_Multiturn_Enhanced
- Dataset peteromallet/dataclaw-peteromallet: https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet
- Dataset TeichAI/Pony-Alpha-15k: https://huggingface.co/datasets/TeichAI/Pony-Alpha-15k
- Dataset crownelius/Pony-Alpha-3000x-formatted: https://huggingface.co/datasets/crownelius/Pony-Alpha-3000x-formatted
