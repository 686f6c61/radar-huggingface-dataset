# ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF

## Resumen

Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 es un modelo de lenguaje de 4.205.751.296 de parámetros (la model card indica 4,54B) obtenido al destilar el comportamiento de Opus 4.6 sobre una base Qwen3.5-4B, y posteriormente sometido a un proceso de "ablación de rechazos" (heretic). El modelo original lo publica Crownelius; esta ficha corresponde a la reedición cuantizada en GGUF preparada por ggufvault para su despliegue local con llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, con plantilla de chat ChatML compatible con modo de razonamiento y con llamadas a herramientas en formato JSON. El interés práctico del modelo radica en que, siendo de tamaño 4B, está afinado con un corpus de destilación de más de 2.500 ejemplos de razonamiento y conversación (junto con datos de escritura creativa multiturno y código), lo que lo sitúa en el rango de modelos que caben en GPU de consumo.

La aportación concreta de este repositorio son los ficheros GGUF con cuantización estática K-Quants (`Q6_K`, `Q5_K_M`, `Q4_K_M`), calibrados con el corpus híbrido GGUFVault v6 (chat, herramientas, código y cadena de pensamiento). El repositorio ocupa 9,8 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer, base Qwen3.5) |
| Parámetros totales | 4.205.751.296 (metadatos del Hub); 4,54B según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-Quants estáticos); variantes iMatrix iQuants en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5, con clase declarada `Qwen3_5ForConditionalGeneration` y plantilla de chat ChatML de 7.816 caracteres embebida en el GGUF, compatible con `--jinja` y con tokens de parada `<|im_end|>` y `<|im_start|>`. La plantilla contempla marcadores de visión (`<|vision_start|>`, `<|image_pad|>`, `<|video_pad|>`), pero la model card no acredita que el modelo tenga capacidades multimodales activas.

El entrenamiento no se documenta en detalle, pero sí los conjuntos de datos declarados, orientados a destilación de razonamiento y conversación: `crownelius/Opus4.6-No-Reasoning-260x`, `crownelius/Opus-4.6-Reasoning-2100x-formatted`, `crownelius/Creative_Writing_Multiturn_Enhanced`, `peteromallet/dataclaw-peteromallet`, `TeichAI/Pony-Alpha-15k` y `crownelius/Pony-Alpha-3000x-formatted`. No consta el número total de tokens ni si se aplicó RLHF o DPO. La labor de este repositorio es exclusivamente de cuantización: conversión K-Quant estática con llama.cpp y calibración mediante el corpus GGUFVault v6 Hybrid, compuesto por `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`.

## Capacidades

- Generación de texto conversacional multirretorno con plantilla ChatML.
- Modo de razonamiento (las etiquetas think aparecen contempladas en la plantilla de chat; la model card describe la plantilla como "Thinking-Ready").
- Llamada a funciones y herramientas mediante bloques JSON `tool_call` y bloque `<tools>` en el mensaje de sistema.
- Flujos de agente y razonamiento multi-paso, según los tags `agent` y `conversational`.
- Generación de código, respaldada por la calibración con instrucciones de código Python.
- Resolución de problemas matemáticos, respaldada por la calibración con GSM8K.
- Escritura creativa multiturno, respaldada por el dataset `Creative_Writing_Multiturn_Enhanced`.
- Capacidad multimodal: la plantilla incluye marcadores de imagen y vídeo, pero no se acredita soporte efectivo; no disponible.

## Casos de uso

- Asistente local de atención al cliente: el modelo puede gestionar conversaciones multiturno con plantilla ChatML y, si el backend expone cabeceras de herramientas, invocar APIs de consulta de pedidos o estado de cuenta; la incógnita es la longitud de contexto, que no está documentada.
- Agente de automatización en escritorio: con llama.cpp, Ollama o LM Studio y plantilla Jinja activada, se puede usar como planificador que emite bloques `tool_call` para ejecutar acciones locales, aprovechando su tamaño de 4B para correr junto a otras aplicaciones.
- Generación de código asistida en IDE local: la calibración con `python_code_instructions_18k_alpaca` y el modo "Thinking-Ready" permiten usarlo como autocompletado conversacional en entornos sin conexión.
- Prototipado de asistentes con razonamiento ligero: para desarrolladores que quieren evaluar un modelo que emite razonamiento interno antes de responder sin depender de servidores externos.
- Investigación en seguridad y alineación: el modelo base declara una reducción de rechazos de 99/100 a 8/100 frente a `unsloth/Qwen3.5-4B`, lo que lo convierte en material de estudio sobre comportamiento de rechazo, con las advertencias de seguridad que ello implica.
- Evaluación comparativa de cuantizaciones: al ofrecer Q8_0, Q6_K, Q5_K_M y Q4_K_M del mismo modelo, es adecuado para medir la degradación de calidad por cuantización en tareas de chat y código.
- Escritura creativa multiturno local: aprovechando el dataset de escritura creativa, sirve para talleres o generación de ficción por capítulos con continuidad conversacional.

## Benchmarks y rendimiento

Los datos disponibles proceden del modelo base `tvall43/Qwen3.5-4B-heretic` (previos a la cuantización) y miden el efecto de la ablación de rechazos, no la calidad general:

| Métrica | Este modelo (base heretic) | Original (`unsloth/Qwen3.5-4B`) |
|---|---|---|
| Divergencia KL | 0,0361 | 0 (por definición) |
| Rechazos | 8/100 | 99/100 |

La model card enlaza una figura de resultados de Qwen3.5 en modelos de tamaño pequeño, pero no incluye la tabla numérica. No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros en la información disponible, ni métricas específicas de las cuantizaciones GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~2,5 GB y ~3 GB para Q4_K_M, entre ~3 GB y ~3,5 GB para Q5_K_M, y entre ~3,5 GB y ~4 GB para Q6_K, más el espacio de caché KV (dependiente de la longitud de contexto, no documentada); Q8_0 en torno a 4,5 GB.
- GPU recomendadas: una RTX 4090 o RTX 3090 lo ejecuta con holgura en cualquier cuantización; una RTX 3060 de 12 GB o una RTX 4060 de 8 GB son suficientes incluso en Q8_0 con contexto moderado.
- Cabe en GPU de consumo: sí, en la mayoría de GPU con 6 GB o más de VRAM usando Q4_K_M o Q5_K_M; también es viable en Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y cualquier motor compatible con GGUF; la plantilla Jinja embebida requiere `--jinja` en llama.cpp para el modo conversacional y de herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5 (GGUF) | 4,2B-4,54B | no disponible | Refusals 8/100, KL 0,0361 (base) | other | GGUF en ggufvault; base en Crownelius |
| tvall43/Qwen3.5-4B-heretic | ~4B | no disponible | Refusals 8/100, KL 0,0361 | no disponible | Hugging Face |
| unsloth/Qwen3.5-4B | ~4B | no disponible | Refusals 99/100 (referencia) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Licencia "other": no se detallan los términos en la model card; conviene revisar el repositorio del modelo base antes de cualquier uso comercial.
- El modelo procede de una variante "heretic" con rechazos reducidos drásticamente (de 99/100 a 8/100): es esperable que produzca contenido que otros modelos rechazarían, lo que exige controles adicionales en producción.
- La divergencia KL de 0,0361 respecto al Qwen3.5-4B original indica que el comportamiento se ha desplazado; no es un modelo equivalente al original en distribución de respuestas.
- No hay información sobre idiomas soportados; el rendimiento en castellano no está acreditado.
- La longitud de contexto no está documentada, lo que impide planificar aplicaciones con ventanas largas.
- La model card no documenta sesgos, tasas de alucinación ni datos de entrenamiento cuantitativos (tokens, composición exacta, RLHF/DPO).
- Las cuantizaciones Q4_K_M y Q5_K_M introducen pérdida adicional de calidad no medida en la información disponible.
- La plantilla de chat contempla marcadores de visión, pero no se acredita soporte multimodal efectivo; no debe asumirse.
- El repositorio tiene 0 descargas y 0 "likes": no hay evidencia comunitaria de validación.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-GGUF
- Modelo base: https://huggingface.co/Crownelius/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5
- Linaje upstream (Qwen3.5-4B-heretic): https://huggingface.co/tvall43/Qwen3.5-4B-heretic
- Modelo original Qwen3.5-4B: https://huggingface.co/unsloth/Qwen3.5-4B
- Variantes iMatrix iQuants: https://huggingface.co/ggufvault/Crow-4B-Opus-4.6-Distill-Heretic_Qwen3.5-i1-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset `crownelius/Opus4.6-No-Reasoning-260x`: https://huggingface.co/datasets/crownelius/Opus4.6-No-Reasoning-260x
- Dataset `crownelius/Opus-4.6-Reasoning-2100x-formatted`: https://huggingface.co/datasets/crownelius/Opus-4.6-Reasoning-2100x-formatted
- Dataset `crownelius/Creative_Writing_Multiturn_Enhanced`: https://huggingface.co/datasets/crownelius/Creative_Writing_Multiturn_Enhanced
- Dataset `peteromallet/dataclaw-peteromallet`: https://huggingface.co/datasets/peteromallet/dataclaw-peteromallet
- Dataset `TeichAI/Pony-Alpha-15k`: https://huggingface.co/datasets/TeichAI/Pony-Alpha-15k
- Dataset `crownelius/Pony-Alpha-3000x-formatted`: https://huggingface.co/datasets/crownelius/Pony-Alpha-3000x-formatted
