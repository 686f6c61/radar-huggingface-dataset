# hamzah0asadullah/Schauspieler-1B

## Resumen

Schauspieler 1B es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario hamzah0asadullah y especializado en generación de texto para roleplay conversacional. El modelo se entrenó sobre el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, un corpus orientado a personajes y tarjetas de rol, con el objetivo de producir respuestas coherentes y en personaje en conversaciones multi-turno.

Con 752 millones de parámetros reales (etiquetado comercialmente como "1B") y un tamaño de repositorio de 1,5 GB en formato safetensors, se posiciona como un modelo pequeño (SLM) pensado para ejecutarse en hardware de consumo. Su relevancia radica en ofrecer una alternativa ligera y de licencia Apache 2.0 para aplicaciones de rol, narrativa interactiva y agentes conversacionales con personajes definidos, donde modelos más grandes resultan innecesarios o demasiado costosos de desplegar.

El entrenamiento se realizó durante aproximadamente 26 horas en una AMD RX 7900 XT, a lo largo de tres épocas y con una longitud de contexto de entrenamiento de unos 10 240 tokens. El autor indica que el modelo se ajustó con formato ChatML y un estilo de prompt específico, y que el dataset cubrió exclusivamente roleplay.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-0.8B, tipo `qwen3_5_text`) |
| Parámetros totales | 752 393 024 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | ~10 240 tokens durante el entrenamiento; no se especifica la ventana máxima oficial |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer denso de la familia Qwen 3.5 con pipeline de generación de texto. Sobre esa base se aplicó un ajuste fino supervisado con el dataset Gryphe/Sonnet3.5-Charcard-Roleplay, compuesto por tarjetas de personaje y conversaciones de rol. El entrenamiento se llevó a cabo en una AMD RX 7900 XT durante unas 26 horas, con tres épocas y una longitud de contexto de aproximadamente 10 240 tokens.

El autor reporta que la precisión media por token en evaluación pasó de ~0,5 a ~0,7 durante el entrenamiento. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación posteriores. El formato de prompt empleado es ChatML con etiquetas `im_start`/`im_end`, y el estilo de prompt incluye un bloque de sistema con la tarjeta del personaje (personalidad, descripción, etiquetas y relación con el usuario), seguido de turnos de asistente y usuario. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional orientada a roleplay y narrativa interactiva.
- Interpretación de personajes definidos mediante tarjetas de personaje en el bloque de sistema.
- Mantenimiento de conversaciones multi-turno con contexto de hasta ~10 240 tokens (según entrenamiento).
- Soporte de formato ChatML con etiquetas `im_start`/`im_end`.
- Capacidad multilingüe limitada al inglés (`en`).
- Razonamiento y otras capacidades generales: el autor advierte que el dataset solo cubrió roleplay, por lo que el razonamiento "puede o no funcionar".
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Narrativa interactiva y juegos de rol por texto: el modelo puede encarnar personajes definidos en el prompt de sistema y mantener coherencia a lo largo de conversaciones de varios miles de tokens, gracias al contexto de entrenamiento de ~10 240 tokens.
- Chatbots de personaje en comunidades y demos: su tamaño reducido (752 M de parámetros) permite desplegarlo en GPUs de consumo o incluso en CPU con cuantización, lo que facilita prototipos y demos públicas.
- Generación de diálogos para guiones y ficción: útil para producir réplicas en personaje con estilo consistente, integrable en pipelines de escritura asistida.
- Simulación de conversaciones para entrenamiento de agentes conversacionales: puede generar turnos de usuario o personaje en escenarios controlados.
- Evaluación de técnicas de ajuste fino en modelos pequeños: sirve como caso de estudio reproducible (dataset público, hiperparámetros documentados) para investigar roleplay en SLM.
- Integración en endpoints compatibles con OpenAI: el autor ofrece un endpoint vía AI Horde (`koboldcpp/hamzah0asadullah/Schauspieler-1B`) y una demo en chat.xetute.com, lo que permite probarlo sin infraestructura propia.
- Aplicaciones educativas de escritura creativa: asistencia en la creación de personajes y diálogos en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado por el autor es la precisión media por token en evaluación, que pasó de ~0,5 a ~0,7 durante el entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en fp16/bf16 para los 752 M de parámetros; aproximadamente 0,5-1 GB con cuantización de 4-8 bits (estimación basada en el tamaño de parámetros, no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor entrenó en una AMD RX 7900 XT, pero la inferencia es viable en GPUs consumer como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU consumer: sí, en la mayoría de GPUs con 4 GB o más de VRAM; también es viable en CPU con cuantización.
- Opciones de despliegue: `transformers` (librería declarada); el autor menciona despliegue vía koboldcpp/AI Horde, lo que sugiere compatibilidad con llama.cpp tras conversión a GGUF. No se documentan vLLM ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Schauspieler 1B | 752 M | ~10 240 tokens (entrenamiento) | Roleplay (finetune de Qwen3.5-0.8B) | Apache 2.0 | Hugging Face, AI Horde, demo web |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible en la información | Modelo generalista | No disponible en la información | Hugging Face |
| Alternativas de roleplay de tamaño similar | No disponible | No disponible | Roleplay | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento con otros modelos de roleplay en la información proporcionada.

## Limitaciones y advertencias

- El dataset de entrenamiento cubrió exclusivamente roleplay, por lo que el rendimiento en tareas generales (razonamiento, matemáticas, código) es incierto y el propio autor advierte que el razonamiento "puede o no funcionar".
- Idioma limitado al inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje pequeños; no se han publicado evaluaciones de fidelidad.
- El estilo de prompt es específico (ChatML con tarjeta de personaje); desviarse del formato puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse antes de producción.
- El endpoint público ofrecido por el autor puede estar caído ocasionalmente y no ofrece garantías de disponibilidad.
- No se han publicado cuantizaciones oficiales ni benchmarks; el despliegue en producción requeriría validación propia.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un dataset de roleplay en inglés, puede reflejar sesgos presentes en dicho corpus.

## Enlaces

- Hugging Face: https://huggingface.co/hamzah0asadullah/Schauspieler-1B
- Modelo base: https://hf.co/Qwen/Qwen3.5-0.8B
- Dataset de entrenamiento: https://huggingface.co/datasets/Gryphe/Sonnet3.5-Charcard-Roleplay
- Demo web: https://chat.xetute.com/lcpp
- Endpoint AI Horde (compatible OpenAI): https://oai.aihorde.net/v1/chat/completions (modelo `koboldcpp/hamzah0asadullah/Schauspieler-1B`, API key `0000000000`)
- Apoyo al autor: https://ko-fi.com/hamzah0asadullah
- Imagen de portada (Danbooru): https://danbooru.donmai.us/posts/12564447?q=kinoko_no_sato
