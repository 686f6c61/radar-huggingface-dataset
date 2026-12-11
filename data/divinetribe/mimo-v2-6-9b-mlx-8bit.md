# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original lo desarrolla el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) sobre Qwen3.5-9B de Alibaba, usando datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. Esta conversión concreta no modifica la calidad del modelo: solo lo reempaqueta para que funcione de forma nativa en Apple Silicon a través de mlx-vlm, manteniendo intacta la torre de visión.

La arquitectura es `Qwen3_5ForConditionalGeneration`, un modelo multimodal que combina una torre de visión `qwen3_5_vision` con un decodificador de texto `qwen3_5_text`. Cuenta con 9.409.813.744 parámetros (9,4B) y un tamaño de repo de 10,4 GB distribuido en dos shards. La cuantización emplea 8,864 bits por peso con group size 64, lo que reduce el peso a aproximadamente 9,7 GB y lo hace viable en máquinas Apple con 16 GB de memoria unificada.

Su relevancia actual radica en que permite ejecutar un agente multimodal de 9B con capacidades de visión y código íntegramente en local sobre hardware de consumo Apple, sin depender de APIs en la nube. El modelo base se distribuye bajo licencia MIT, lo que facilita su uso comercial y su integración en herramientas como Claude Code Local, un servidor nativo de MLX compatible con la API de Anthropic.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador qwen3_5_text) |
| Parámetros totales | 9.409.813.744 (9,4B) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits MLX (8,864 bits por peso, group size 64); existe versión bf16 en otro repo |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos shards, 10,4 GB de repo |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer multimodal densa: una torre de visión `qwen3_5_vision` procesa las imágenes y alimenta un decodificador de texto `qwen3_5_text`, todo bajo la clase `Qwen3_5ForConditionalGeneration`. El checkpoint original se construyó mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, con cobertura de programación, tareas de agente, codificación visual y ciberseguridad. La model card cita el informe técnico *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* como referencia del proceso, aunque no se detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

La innovación principal de esta publicación es la conversión a MLX de 8 bits con la torre de visión preservada, algo que no siempre se mantiene en cuantizaciones de modelos multimodales. Según el autor, en una prueba de control de calidad de pose la respuesta del build de 8 bits fue idéntica a la del build bf16, lo que sugiere que la reducción de precisión no degradó la lectura visual en ese caso concreto. No se documentan técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de tareas de agente de varios pasos.
- Generación y edición de código, incluyendo lectura de capturas de pantalla para reconstruir código.
- Codificación visual: descripción de imágenes, generación de texto alternativo para productos e interfaces.
- Comprensión de imágenes en formato image-text-to-text.
- Capacidades de ciberseguridad, según los datos de entrenamiento del modelo base.
- Ejecución local en Apple Silicon mediante mlx-vlm, con soporte de modo solo texto (`num_images=0`).
- Integración con la API de Anthropic a través de Claude Code Local.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Control de calidad de pose en aplicaciones de fitness o motion games: el modelo analiza un fotograma con un avatar superpuesto sobre la cámara y verifica si la figura dibujada tiene el número correcto de extremidades y una postura anatómicamente válida, tal como se documenta en la model card.
- Generación de texto alternativo para catálogos de producto e interfaces: se le pasa una imagen y devuelve una descripción breve y precisa que puede insertarse en pipelines de accesibilidad o SEO.
- Reconstrucción de código a partir de capturas de pantalla: útil para desarrolladores que documentan interfaces o migran prototipos visuales a código, aprovechando la ruta de codificación visual del modelo.
- Agente de programación local en Apple Silicon: integrado en Claude Code Local, puede resolver tareas de edición de código sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistente de desarrollo en portátiles con 16 GB de memoria unificada: la cuantización de 8 bits permite ejecutar el modelo completo en un MacBook, cubriendo conversaciones de código y consultas sobre imágenes.
- Automatización de tareas de agente con contexto visual: por ejemplo, interpretar una captura de pantalla de un panel de control y proponer acciones o generar el script que las ejecute.
- Análisis de imágenes en flujos de ciberseguridad: revisión de capturas de interfaces sospechosas o documentación visual, apoyándose en los datos de seguridad del entrenamiento original.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe técnico de MiMo-V2.6 citado en la model card y corresponden al checkpoint original, no a esta cuantización; se espera un efecto pequeño de la cuantización sobre las puntuaciones exactas. Otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos del autor y no forman parte de un leaderboard externo, por lo que no se reproducen aquí.

## Requisitos de hardware

- VRAM o memoria unificada estimada: aproximadamente 9,7 GB para los pesos en 8 bits, más overhead de ejecución; el autor indica que está pensado para máquinas de 16 GB.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) mediante MLX; no está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo Apple con 16 GB de memoria unificada; la versión bf16 requiere más memoria y se distribuye en un repo aparte.
- Despliegue: mlx-vlm como librería principal; también puede integrarse en Claude Code Local, que expone una API compatible con Anthropic.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (este) | 9,4B | no disponible | MIT | safetensors MLX 8-bit | Cuantización para Apple Silicon, visión intacta |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | MIT | safetensors | Checkpoint original, sin cuantizar |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | MIT | safetensors MLX bf16 | Misma conversión en precisión completa, mayor tamaño |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | safetensors | Modelo base del que parte el ajuste supervisado |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Qwen3.5-9B y de datos generados por MiMo, puede heredar sesgos de ambas fuentes.
- Riesgo de alucinación: presente como en cualquier modelo generativo; en tareas de visión puede describir elementos no presentes en la imagen, aunque la prueba documentada sugiere buena fidelidad en ese caso concreto.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se documentan en la información disponible.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y de los datos de entrenamiento originales.
- La cuantización de 8 bits puede alterar ligeramente las puntuaciones exactas de benchmarks respecto al checkpoint original.
- Requiere hardware Apple Silicon; no es ejecutable en GPU NVIDIA sin reconversión a otro formato.
- El modelo está pensado para mlx-vlm; otros runtimes (llama.cpp, vLLM, TGI) no están soportados de forma nativa según la información disponible.
- La model card incluye estadísticas promocionales del autor que no constituyen una evaluación independiente del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Modelo original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
