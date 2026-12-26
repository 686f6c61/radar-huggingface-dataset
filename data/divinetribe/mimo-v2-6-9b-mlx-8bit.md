# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización en 8 bits (formato MLX, group size 64) del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe para su uso con la librería mlx-vlm en Apple Silicon. El modelo original es un modelo agéntico multimodal de 9,4B parámetros desarrollado por el equipo MiMo de Xiaomi, obtenido mediante supervisión fine-tuning de Qwen3.5-9B sobre datos generados por MiMo que cubren programación, tareas agénticas generales, codificación visual y ciberseguridad.

La relevancia de esta versión concreta es práctica: reduce el peso a 9,7 GB en dos shards (8,864 bits por peso) manteniendo intacta la torre de visión, lo que permite ejecutar un modelo visión-lenguaje de 9B en máquinas Apple con 16 GB de memoria unificada. El autor indica que en su comprobación de visión la respuesta fue idéntica a la de la versión bf16, aunque recomienda esta última cuando se busque calidad máxima.

La arquitectura es Qwen3_5ForConditionalGeneration, con una torre de visión qwen3_5_vision conectada a un decodificador de texto qwen3_5_text. La licencia es MIT y el modelo está pensado para su integración en flujos de agentes locales, como el proyecto Claude Code Local del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9,4B (según la model card del checkpoint base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX, group size 64 (8,864 bits por peso); existe versión bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos shards, 9,7 GB; repositorio de 10,4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration: un codificador visual qwen3_5_vision que alimenta a un decodificador de texto qwen3_5_text, lo que habilita la modalidad image-text-to-text. El checkpoint base MiMo-V2.6-Distill-Qwen-9B se construyó mediante supervisión fine-tuning de Qwen3.5-9B (Alibaba) sobre datos generados por el equipo MiMo de Xiaomi, cubriendo programación, tareas agénticas generales, codificación visual y ciberseguridad. La model card cita el informe técnico "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026), lo que sugiere que el pipeline de entrenamiento del modelo original incluyó refuerzo por aprendizaje, aunque no se detallan en la información disponible los volúmenes de tokens, la composición exacta del dataset ni si hubo DPO o RLHF en esta etapa concreta.

La contribución de este repositorio es exclusivamente la cuantización a 8 bits en formato MLX con group size 64, conservando la torre de visión sin cuantizar de forma agresiva. El autor reporta que en una prueba cualitativa de visión (evaluación de una pose humana en un fotograma de un juego de movimiento) la salida del modelo 8-bit fue idéntica a la de la versión bf16, lo que respalda que la reducción de precisión no degradó la lectura visual en ese caso.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta imágenes y texto como entrada y produce respuestas en lenguaje natural.
- Comprensión de imágenes: lectura de escenas, conteo de objetos y partes del cuerpo, evaluación de poses y descripción de contenido visual.
- Generación de código a partir de capturas de pantalla: la model card menciona que el modelo puede leer screenshots y convertirlos en código.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaces de usuario.
- Capacidades agénticas: etiquetado como "agentic" y "code", orientado a tareas de agente y multi-paso.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no están documentados.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Control de calidad de poses en aplicaciones de fitness o juegos de movimiento: el modelo puede analizar un fotograma con un avatar superpuesto sobre una escena de cámara y verificar si la figura tiene el número correcto de extremidades, si las rodillas no están cruzadas y si la postura es anatómicamente plausible, tal como se demuestra en el ejemplo de la model card.
- Generación de alt-text accesible: para catálogos de producto o capturas de interfaz, el modelo describe la imagen en lenguaje natural, lo que permite poblar atributos alt en pipelines de publicación web.
- Conversión de capturas de pantalla a código: a partir de una imagen de una interfaz o de un componente visual, el modelo puede producir el código correspondiente, útil en flujos de prototipado rápido en local.
- Asistente de programación en local sobre Apple Silicon: al ser un modelo agéntico de 9B con licencia MIT y cuantización de 9,7 GB, puede integrarse en servidores locales compatibles con la API de Anthropic (como Claude Code Local) para tareas de edición de código sin enviar datos a la nube.
- Análisis de imágenes en dispositivos con 16 GB de memoria unificada: la cuantización 8-bit permite ejecutar un VLM de 9B en portátiles Apple con 16 GB, habilitando casos de inspección visual offline en entornos sin GPU dedicada.
- Evaluación automatizada de imágenes en pipelines de QA: el modelo puede recibir lotes de imágenes y emitir juicios estructurados sobre contenido visual (por ejemplo, detección de artefactos anatómicos o de composición) como paso previo a revisión humana.
- Prototipado de agentes multimodales: gracias a su orientación agéntica y a la modalidad image-text-to-text, sirve para experimentar con agentes que combinan lectura de pantalla y acciones de código en un entorno local.

## Benchmarks y rendimiento

La model card cita un único benchmark público externo para el checkpoint base (no para la cuantización concreta): SWE-bench Verified, con una puntuación de 61,1 (avg@3) para MiMo-V2.6-Distill-Qwen-9B, frente a 60,0 de su base Qwen3.5-9B. El autor advierte de que otras métricas del informe técnico (MiMo Code, MiMo Visual Coding, etc.) son conjuntos de evaluación internos de los autores y no leaderboards externos. No se publican resultados de benchmarks para esta versión 8-bit MLX; se espera un efecto pequeño de la cuantización sobre las puntuaciones exactas.

| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) | Esta versión 8-bit MLX |
|---|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 | no disponible |
| MiMo Code (evaluación interna) | no disponible en la información | no disponible | no disponible |
| MiMo Visual Coding (evaluación interna) | no disponible en la información | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,7 GB de pesos en dos shards; el repositorio ocupa 10,4 GB. En Apple Silicon se recomienda al menos 16 GB de memoria unificada, según indica el propio autor ("for 16 GB machines").
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no está pensado para GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos Apple con 16 GB o más de memoria unificada; no aplica a GPUs NVIDIA en este formato.
- Opciones de despliegue: mlx-vlm (librería indicada en la model card), con ejemplo de carga mediante `mlx_vlm.load` y `generate`; también se menciona su uso dentro de Claude Code Local a través de un servidor local compatible con la API de Anthropic. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (este) | 9,4B | no disponible | SWE-bench Verified 61,1 (heredado del base) | MIT | Hugging Face, formato MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (bf16) | 9,4B | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | no disponible (calidad completa según el autor) | MIT | Hugging Face, formato MLX |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | SWE-bench Verified 60,0 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- La cuantización a 8 bits introduce un efecto pequeño pero esperable sobre las puntuaciones exactas de los benchmarks; el autor recomienda la versión bf16 cuando se requiera calidad máxima.
- La evaluación cualitativa de visión reportada se basa en un único fotograma; no hay una batería pública de pruebas de visión para esta cuantización.
- No se documentan los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe concreto.
- No se documenta la longitud de contexto, lo que impide planificar tareas que dependan de ventanas largas.
- Riesgo de alucinación: no se aportan datos específicos; como en cualquier VLM de 9B, las descripciones visuales y el código generado deben validarse.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribución; sin embargo, el modelo deriva de Qwen3.5-9B y de MiMo-V2.6-Distill-Qwen-9B, cuyas condiciones deben respetarse también.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA sin reconversión.
- El modelo está etiquetado como "agentic" y "code"; su uso en producción como agente autónomo requiere supervisión y límites de acción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Checkpoint base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización XiaomiMiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Versión bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
