# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización en 8 bits (formato MLX, group size 64) del modelo multimodal MiMo-V2.6-Distill-Qwen-9B, publicado por el usuario divinetribe. El checkpoint original lo desarrolla el equipo Xiaomi MiMo y se obtiene mediante fine-tuning supervisado de Qwen3.5-9B con datos generados por MiMo que cubren programación, tareas de agente generales, programación visual y ciberseguridad.

El modelo combina una torre de visión con un decodificador de texto para tareas image-text-to-text, con 9,4 mil millones de parámetros. Esta conversión mantiene intacta la torre de visión y empaqueta los pesos en dos shards de 9,7 GB con una media de 8,864 bits por peso, lo que permite ejecutarlo en equipos Apple Silicon de 16 GB mediante la librería mlx-vlm.

Su relevancia radica en ofrecer un modelo agéntico y multimodal ejecutable en local sobre Apple Silicon con licencia MIT, con un rendimiento declarado de 61,1 en SWE-bench Verified (avg@3) frente a los 60,0 del Qwen3.5-9B base, según el informe técnico de MiMo-V2.6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9,4 mil millones (checkpoint base); recuento no verificado en este repo |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (group size 64; 8,864 bits por peso); existe versión bf16 de referencia |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos shards, 9,7 GB; el repositorio ocupa 10,4 GB |

## Arquitectura y entrenamiento

El checkpoint base es un modelo condicional de Qwen3.5: una torre de visión `qwen3_5_vision` alimenta un decodificador de texto `qwen3_5_text`, con 9,4 mil millones de parámetros en total. MiMo-V2.6-Distill-Qwen-9B se construye mediante fine-tuning supervisado de Qwen3.5-9B sobre datos generados por MiMo centrados en programación, tareas de agente, programación visual y ciberseguridad. El informe técnico citado, *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (Xiaomi MiMo Team, 2026), indica trabajo de reinforcement learning en la línea de modelos MiMo-V2.6.

Esta conversión concreta no ha modificado la arquitectura: solo aplica cuantización a 8 bits en formato MLX con group size 64 y conserva la torre de visión sin cuantizar, de modo que el modelo mantiene la capacidad de leer imágenes y generar código en Apple Silicon. El autor informa de que, en una prueba cualitativa de lectura de pose, la salida del build 8-bit fue idéntica a la del build bf16.

## Capacidades

- Generación de texto y código, con etiqueta `code` en el modelo base.
- Flujos agénticos: etiqueta `agentic` y fine-tuning orientado a tareas de agente, incluidos cambios de código validados en SWE-bench Verified.
- Multimodal image-text-to-text: lectura de imágenes y generación de alt-text para productos e interfaces, además de reconstruir código a partir de capturas de pantalla.
- Programación visual: generación y edición de código a partir de imágenes o capturas.
- Modo solo texto: se ejecuta con `num_images=0` y sin argumento `image`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de seguridad y ciberseguridad: los datos de entrenamiento incluyen este dominio según la model card.
- Multilingüismo: no disponible.

## Casos de uso

- Agente de programación local en Apple Silicon: integrado en herramientas tipo agente que editan repositorios y resuelven incidencias reales de GitHub; el modelo está entrenado para tareas agénticas y presenta 61,1 en SWE-bench Verified.
- Generación de alt-text y descripciones de producto: a partir de imágenes de catálogo o capturas de interfaz, el modelo produce descripciones estructuradas; la torre de visión intacta permite leer el contenido de la imagen directamente.
- Conversión de capturas a código (screenshot-to-code): el modelo reconstruye código a partir de capturas de pantalla de interfaces, lo que encaja con el vocabulario de programación visual de sus datos de entrenamiento.
- Control de calidad automatizado por imagen: análisis de fotogramas o videojuegos de movimiento para verificar recuento de extremidades y coherencia de pose, tarea en la que el autor ha documentado su uso sobre fotogramas reales.
- Asistencia en ciberseguridad: revisión de código y análisis de artefactos en entornos con requisitos de ejecución local, apoyándose en la parte de ciberseguridad del corpus de entrenamiento y en la ausencia de envío de datos a la nube.
- Asistente conversacional multimodal de escritorio: conversaciones por turnos con imágenes en aplicaciones macOS, usando MLX para evitar GPU dedicada; la ventana de contexto no está publicada, por lo que hay que verificar el límite del config antes de diseñar flujos largos.
- Empaquetado en aplicaciones locales con requisitos de privacidad: por los 9,7 GB de pesos, es adecuado para despliegue en portátiles de 16 GB y ejecución sin cuota de API.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos de MiMo Code y MiMo Visual Coding que menciona el informe son conjuntos de evaluación internos de los autores, no leaderboards externos, y en la model card no se publican sus cifras. Las puntuaciones corresponden al modelo en precisión original; se espera un efecto pequeño de la cuantización en las puntuaciones exactas.

## Requisitos de hardware

- VRAM/ memoria unificada: el build 8-bit ocupa 9,7 GB en dos shards; el repositorio completo son 10,4 GB. Está pensado para máquinas Apple Silicon de 16 GB.
- GPU recomendadas: Apple Silicon (MLX); no está destinado a NVIDIA por su formato MLX.
- Variante de mayor calidad: bf16 de divinetribe, con mayor requisito de memoria y calidad completa, indicado para equipos con más memoria unificada.
- Opciones de despliegue: mlx-vlm (librería oficial indicada) y servidores compatibles con la API de Anthropic para ejecución local, según el proyecto Claude Code Local del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura / formato | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (este repo) | 9,4B (en 8-bit MLX) | Condicional con torre de visión, MLX | no disponible | SWE-bench Verified 61,1 (modelo base) | MIT | Hugging Face, mlx-vlm |
| MiMo-V2.6-Distill-Qwen-9B | 9,4B | Condicional con torre de visión, pasos originales | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face |
| MiMo-V2.6-9B-MLX-bf16 (mismo autor) | 9,4B (bf16) | Condicional con torre de visión, MLX | no disponible | no disponible (misma calidad que el original) | MIT | Hugging Face |
| Qwen3.5-9B | 9B | Modelo base de texto de Qwen3.5 | no disponible | SWE-bench Verified 60,0 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Sesgos: no disponible; no se documentan sesgos concretos en la model card.
- Alucinación: en la prueba cualitativa de pose el modelo situó los brazos abajo en lugar de en guardia, aunque de forma consistente con el build bf16; hay que validar salidas visuales en producción.
- Limitación de entorno: este repo está preparado para MLX y Apple Silicon; en NVIDIA o servidores Linux con CUDA habría que usar el modelo base con otro formato.
- La cuantización a 8 bits introduce un efecto pequeño en las puntuaciones exactas; para máxima calidad se recomienda el build bf16.
- Longitud de contexto e idiomas no publicados: hay que comprobar la configuración del modelo antes de diseñar flujos con contexto largo.
- Licencia MIT: permite uso comercial, pero conviene revisar los términos del checkpoint base (también MIT) y de Qwen3.5-9B.
- Los datos de evaluación internos de MiMo (MiMo Code, MiMo Visual Coding) no son comparables con leaderboards externos.
- El recuento de parámetros del repo no está verificado; no conviene inferir consumo de memoria a partir de esa cifra.

## Enlaces

- Repo Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión bf16 MLX: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Perfil del autor: https://huggingface.co/divinetribe
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorios del autor: https://github.com/nicedreamzapp
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
