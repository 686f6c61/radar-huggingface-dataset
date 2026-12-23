# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización en 8 bits para MLX del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original es un checkpoint de 9.400 millones de parámetros desarrollado por el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad.

La relevancia de esta conversión concreta es que preserva íntegra la torre de visión y reduce el peso a 8,864 bits por parámetro (9,7 GB en dos shards, group size 64), lo que permite ejecutar un modelo multimodal de 9B en máquinas Apple Silicon de 16 GB mediante la librería mlx-vlm. La arquitectura es Qwen3_5ForConditionalGeneration, con una torre qwen3_5_vision que alimenta el decodificador qwen3_5_text.

El modelo está orientado a uso agéntico y de código, con capacidad de leer imágenes y escribir código, y se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9,4B (modelo base); cuantización de 8,864 bits por peso |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX, group size 64 (existe versión bf16 del mismo autor) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos shards, 9,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: una torre de visión qwen3_5_vision que procesa la imagen y alimenta un decodificador de texto qwen3_5_text. El checkpoint original MiMo-V2.6-Distill-Qwen-9B se obtuvo por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, con cobertura declarada de programación, tareas agénticas generales, codificación visual y ciberseguridad. La model card cita el informe técnico "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026) como origen de los datos de rendimiento.

La contribución de este repositorio es exclusivamente la cuantización a 8 bits en MLX con group size 64, manteniendo la torre de visión sin cuantizar de forma agresiva para conservar la calidad multimodal. El autor indica que en una prueba de visión (control de calidad de pose sobre un fotograma de un juego de movimiento) la respuesta del build de 8 bits fue idéntica a la del build bf16.

## Capacidades

- Generación de texto y razonamiento en el decodificador qwen3_5_text.
- Comprensión de imágenes mediante la torre de visión: descripción de escenas, lectura de capturas de pantalla y generación de texto alternativo para imágenes de producto e interfaz.
- Generación de código y tareas de codificación visual (leer una captura y devolver código).
- Orientación agéntica: el modelo se describe como "agentic" y se emplea en tareas de agente de múltiples pasos.
- Capacidades declaradas en las etiquetas del repositorio: code, agentic, distillation, multimodal, image-text-to-text.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Control de calidad visual en aplicaciones de movimiento: el propio autor documenta el uso de un fotograma con un avatar superpuesto sobre una cámara en directo para verificar si la pose dibujada es anatómicamente correcta y si hay extremidades sobrantes o cruzadas. El modelo devuelve una descripción estructurada de la pose que sirve como señal de QC.
- Generación de texto alternativo para catálogos de producto e interfaces: el modelo describe imágenes de producto y capturas de UI, lo que permite automatizar metadatos de accesibilidad en pipelines de contenido.
- Conversión de capturas de pantalla a código: el modelo lee una captura de interfaz y produce el código correspondiente, útil para prototipado rápido o reconstrucción de UI a partir de referencias visuales.
- Asistente de programación local en Apple Silicon: con 9,7 GB en dos shards y mlx-vlm, el modelo cabe en un Mac de 16 GB y puede actuar como agente de código sin salida a la nube, integrándose en servidores locales compatibles con la API de Anthropic.
- Tareas agénticas de múltiples pasos en entornos de desarrollo: el modelo está ajustado sobre datos de tareas de agente generales y de ciberseguridad, por lo que es adecuado para automatizar operaciones sobre repositorios y flujos de trabajo con herramientas.
- Revisión de código asistida por imagen: combinar la lectura de diagramas de arquitectura o capturas de errores con la generación de código permite resolver incidencias donde el contexto llega en forma de imagen.
- Análisis de seguridad y auditoría: la cobertura declarada de ciberseguridad en los datos de entrenamiento lo hace apto para tareas de revisión y análisis de vulnerabilidades, siempre con supervisión humana.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos provienen del informe técnico de MiMo-V2.6 citado en la model card. Otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos de los autores y no leaderboards externos. El autor advierte de que estas puntuaciones corresponden al modelo original y que cabe esperar un efecto pequeño de la cuantización sobre las puntuaciones exactas.

## Requisitos de hardware

- VRAM/almacenamiento para inferencia: 9,7 GB de pesos en dos shards safetensors (8,864 bits por peso, group size 64). El autor indica que el build de 8 bits está pensado para máquinas de 16 GB.
- GPU recomendadas: Apple Silicon con MLX (el formato es MLX nativo y requiere mlx-vlm). No se proporcionan recomendaciones para GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon de 16 GB de memoria unificada; el build bf16 del mismo autor es la alternativa de calidad completa.
- Opciones de despliegue: mlx-vlm (librería declarada en el repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (este) | 9,4B (8,864 bits/peso) | no disponible | SWE-bench Verified 61,1 (modelo fuente) | MIT | MLX safetensors 8-bit |
| MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | SWE-bench Verified 61,1 (modelo fuente) | MIT | MLX safetensors bf16 |
| Qwen3.5-9B (base) | 9B | no disponible | SWE-bench Verified 60,0 | no disponible | no disponible |

La comparativa se limita a los tres modelos mencionados en la información proporcionada. El build bf16 del mismo autor ofrece la misma arquitectura y el mismo rendimiento declarado con mayor tamaño en disco; el modelo base Qwen3.5-9B es el punto de partida del ajuste supervisado y puntúa 1,1 puntos menos en SWE-bench Verified.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta una evaluación específica; como modelo de 9B orientado a código y agentes, conviene validar sus salidas en producción.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están disponibles en la información.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el modelo base también es MIT.
- La cuantización a 8 bits puede introducir pequeñas variaciones en las puntuaciones exactas respecto al modelo original; el autor solo verificó igualdad de respuesta en una prueba de visión concreta.
- El formato es MLX y depende de mlx-vlm; no es directamente desplegable en stacks basados en CUDA sin conversión.
- El repositorio tiene 759 descargas y 0 likes en el momento de la consulta; es una conversión de la comunidad, no un lanzamiento oficial de Xiaomi.
- El alcance del recuento de parámetros no está verificado por el repositorio; el tamaño de 9,4B procede de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Modelo base MiMo-V2.6-Distill-Qwen-9B: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
- Agent-12 local agent leaderboard: https://nicedreamzapp.github.io/agent12/
