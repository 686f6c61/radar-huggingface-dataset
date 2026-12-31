# ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF

## Resumen

Repositorio de cuantizaciones GGUF en formato i1 (iMatrix) del modelo `Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED`, publicado por el usuario ggufvault. Se trata de una derivación cuantizada del fine-tuning de DavidAU sobre la línea `trohrbaugh/Qwen3.5-9B-heretic-v2`, orientado a escritura creativa, generación de tramas y continuidad de escenas sin restricciones de contenido. El objetivo del repositorio es ofrecer pesos listos para ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

El modelo base cuenta con 8.953.803.264 parámetros según los metadatos del Hub (la model card indica 9,41B y arquitectura `Qwen3_5ForConditionalGeneration`). Esta edición concreta incluye únicamente cuantizaciones no lineales `IQ4_NL` e `IQ4_XS` calibradas con el corpus `bartowski_v6` (mezcla de chat, tool calling, código y cadena de pensamiento), con protección de tensores de salida y embeddings en `Q8_0`. La licencia declarada es Apache 2.0 y los idiomas soportados son inglés y chino.

Su relevancia radica en que permite desplegar un modelo de casi 9B con etiquetas think y plantilla ChatML en hardware de consumo, manteniendo el comportamiento de un fine-tuning específico de ficción y escritura creativa. El repositorio tiene 3.376 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer denso) |
| Parametros totales | 8.953.803.264 (8,95B); la model card indica 9,41B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS (iMatrix / i1-GGUF); Q8_0 en tensores de salida y embeddings |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repositorio de 12,8 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es `Qwen3_5ForConditionalGeneration`, un transformer denso de la familia Qwen 3.5 con aproximadamente 9B parámetros. La plantilla de chat es ChatML con soporte de etiquetas think, copiada del modelo base de DavidAU (7.756 caracteres, compatible con `--jinja`). Los tokens de parada son `<|im_end|>` y `<|im_start|>`.

El proceso de cuantización emplea cuantizaciones no lineales compactas `IQ*` con protección de tensores de salida y embeddings en `Q8_0`, calibradas con el corpus `bartowski_v6` (GGUFVault v6 Hybrid: chat, tool, code y CoT). La composición del dataset de calibración incluye `Bartowski calibration_datav5.txt`, `teknium/OpenHermes-2.5`, `openai/gsm8k` e `iamtarun/python_code_instructions_18k_alpaca`, con parámetros de calibración `--chunks 40` y `--chunk 512` (aproximadamente 20.480 tokens). No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Escritura creativa y de ficción: generación de tramas, subtramas, historias y continuación de escenas.
- Modo de razonamiento con etiquetas think (heredado del modelo base).
- Soporte de tool calling / function calling mediante plantilla ChatML con bloque `<tools>` y `<tool_call>`.
- Compatibilidad con plantillas Jinja2 y `--jinja` en llama.cpp.
- Capacidades multimodales declaradas en la plantilla (referencias a imagen y vídeo con `<|vision_start|>` y `<|image_pad|>`), aunque no se confirma que los pesos GGUF incluyan torre de visión.
- Ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.

## Casos de uso

- Escritura creativa y narrativa: el modelo está afinado específicamente para generación de tramas, subtramas y continuación de escenas, por lo que se puede usar como asistente de escritura en flujos de novela o guion con prompts de sistema que definan personajes y estilo.
- Generación de ficción interactiva: con la plantilla ChatML y etiquetas think, puede mantener conversaciones multi-turno donde el usuario dirige la trama y el modelo propone giros argumentales.
- Asistente de escritura en local con Ollama: al estar en GGUF con cuantizaciones IQ4, se puede desplegar en un portátil o estación de trabajo sin GPU dedicada de gama alta, integrándolo en editores mediante la API de Ollama.
- Automatización de guiones y storyboards: la capacidad de generar subtramas y continuar escenas permite producir borradores estructurados por capítulos o escenas que luego se revisan manualmente.
- Integración con tool calling en pipelines creativos: la plantilla incluye soporte de `<tool_call>`, lo que permite conectar el modelo a funciones externas (búsqueda de referencias, gestión de documentos) desde LM Studio o llama.cpp.
- Prototipado de agentes conversacionales sin censura: al ser una variante "uncensored" y "heretic", puede emplearse en entornos de investigación sobre comportamiento de modelos sin filtros, siempre que se cumplan las obligaciones de la licencia Apache 2.0 y las políticas de uso aplicables.
- Evaluación comparativa de cuantizaciones: el repositorio sirve para medir el impacto de IQ4_NL frente a IQ4_XS en tareas de generación creativa y tool calling frente a los K-quants estándar publicados en el repositorio hermano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 12,8 GB y las cuantizaciones IQ4 de un modelo de ~9B suelen situarse en el rango de 5-6 GB por archivo, aunque no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs con 8 GB o más de VRAM para IQ4, pero no se confirma en la información proporcionada.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF | 8,95B | No disponible | Apache 2.0 | GGUF (IQ4_NL, IQ4_XS) | Cuantización iMatrix del fine-tuning de DavidAU |
| ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF | 8,95B | No disponible | Apache 2.0 | GGUF (Q8_0, Q6_K, Q5_K_M, Q4_K_M) | K-quants estándar del mismo modelo base |
| DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED | 8,95B | No disponible | Apache 2.0 | Pesos originales (transformers) | Modelo base sin cuantizar |
| trohrbaugh/Qwen3.5-9B-heretic-v2 | No disponible | No disponible | No disponible | No disponible | Linaje upstream del fine-tuning |

## Limitaciones y advertencias

- El modelo es una variante "uncensored" y "heretic": puede generar contenido sensible o inapropiado sin los filtros habituales de los modelos alineados. Requiere controles adicionales en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados en la información disponible.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada en la información proporcionada.
- Las cuantizaciones IQ4 introducen pérdida de precisión frente a los pesos originales; el impacto en tareas de razonamiento y tool calling no está medido en la información disponible.
- Aunque la licencia es Apache 2.0, el modelo base es un fine-tuning de terceros y las condiciones de uso del linaje upstream (`trohrbaugh/Qwen3.5-9B-heretic-v2`) no se detallan en la información proporcionada.
- La plantilla Jinja2 incluye referencias a imagen y vídeo, pero no se confirma que los pesos GGUF soporten entrada multimodal real.
- El repositorio tiene 0 likes y 3.376 descargas; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-i1-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED
- Linaje upstream: https://huggingface.co/trohrbaugh/Qwen3.5-9B-heretic-v2
- Repositorio hermano con K-quants estándar: https://huggingface.co/ggufvault/Qwen3.5-9B-Claude-4.6-HighIQ-THINKING-HERETIC-UNCENSORED-GGUF
- Perfil del cuantizador: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
