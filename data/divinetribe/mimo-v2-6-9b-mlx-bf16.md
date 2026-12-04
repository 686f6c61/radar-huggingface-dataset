# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversión a formato MLX en precisión completa (bf16) del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de los pesos originales de Xiaomi para que puedan ejecutarse de forma nativa en Apple Silicon mediante la librería mlx-vlm, manteniendo intacta la torre de visión. El modelo base es un ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren código, tareas de agente, coding visual y ciberseguridad.

La relevancia de esta ficha reside en que ofrece un modelo multimodal de 9.400 millones de parámetros con capacidades agénticas y de visión, ejecutable en hardware de consumo de Apple sin cuantización, lo que preserva la calidad original de los pesos. Frente a las variantes de 8 y 4 bits del mismo autor, esta build bf16 ocupa 18,8 GB en cuatro shards y está pensada para equipos con memoria unificada suficiente.

Arquitectónicamente es un transformer multimodal con decodificador de texto y torre de visión (Qwen3_5ForConditionalGeneration), con licencia MIT tanto en el checkpoint original como en esta conversión, lo que facilita su uso comercial y su integración en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; variantes 8-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 760 tensores en cuatro shards, 18,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: una torre de visión (qwen3_5_vision) que procesa imágenes y las proyecta al espacio del decodificador de texto (qwen3_5_text). El checkpoint base, MiMo-V2.6-Distill-Qwen-9B, se construyó mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por el equipo MiMo de Xiaomi, cubriendo código, tareas generales de agente, coding visual y ciberseguridad. No se especifica en la información disponible si hubo fases adicionales de RLHF o DPO, ni el volumen exacto de tokens de entrenamiento.

Esta conversión concreta no modifica la arquitectura ni los pesos: se limita a reempaquetar los tensores originales en formato MLX bf16, conservando la torre de visión completa. El trabajo técnico del autor se reduce a la conversión de formato para mlx-vlm, sin cuantización, de modo que cada peso mantiene su precisión bf16 original.

## Capacidades

- Generación de texto y razonamiento general sobre la base de Qwen3.5-9B.
- Generación de código y tareas de coding agéntico, con soporte para resolución de issues reales (evaluado en SWE-bench Verified).
- Comprensión de imágenes: descripción de escenas, lectura de capturas de pantalla, generación de alt-text para productos e interfaces.
- Coding visual: interpretación de imágenes y capturas para reconstruir o razonar sobre código.
- Tareas agénticas multi-paso, orientadas a flujos de trabajo de agentes de código.
- Procesamiento de entradas image-text-to-text mediante el pipeline multimodal.
- Modo solo texto disponible ejecutando con num_images=0 y sin argumento de imagen.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de código local en Apple Silicon: el modelo puede ejecutarse a través de un servidor compatible con la API de Anthropic sobre MLX, integrándose en flujos tipo Claude Code 100% en local, sin enviar código a servicios externos.
- Resolución de issues de GitHub: dado su rendimiento en SWE-bench Verified (61,1 avg@3), es adecuado para pipelines que reciben un issue y un repositorio y proponen un parche verificable.
- Control de calidad visual automatizado: el ejemplo de la model card muestra su uso para validar poses humanas en fotogramas de un juego de movimiento, contando extremidades y detectando artefactos; aplicable a QA de imágenes generadas o capturas.
- Generación de alt-text accesible: descripción automática de imágenes de producto e interfaces para cumplir requisitos de accesibilidad en catálogos y aplicaciones.
- Lectura de capturas de pantalla a código: reconstrucción de interfaces o extracción de información estructurada a partir de screenshots en tareas de desarrollo y soporte.
- Asistencia en ciberseguridad: el ajuste SFT incluye datos de ciberseguridad, por lo que puede apoyar análisis de código y revisión de configuraciones en entornos controlados.
- Prototipado multimodal en local: investigadores que necesitan un modelo de 9B con visión y sin cuantización para experimentos reproducibles en un Mac con memoria unificada suficiente.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos provienen del informe técnico de MiMo-V2.6 citado en la model card. Otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos de los autores y no leaderboards externos, por lo que no se recogen aquí como comparación pública. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 18,8 GB de pesos en bf16, más overhead de activaciones y KV cache; se recomienda un equipo con al menos 24-32 GB de memoria unificada para contexto moderado.
- Hardware objetivo: Apple Silicon (MLX). No está pensado para GPUs NVIDIA en este formato.
- Cabe en equipos de consumo Apple con memoria suficiente; para máquinas de 16 GB existe la variante 8-bit y para 8 GB la variante 4-bit del mismo autor.
- Despliegue: mlx-vlm como librería principal; también puede integrarse en servidores locales compatibles con la API de Anthropic según el proyecto Claude Code Local del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato / plataforma |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9,4B | no disponible | Si | MIT | MLX bf16, Apple Silicon |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | Si | MIT | safetensors original |
| Qwen/Qwen3.5-9B | 9B | no disponible | Si (arquitectura Qwen3.5 VLM) | no disponible en la informacion | safetensors |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | Si | MIT | MLX 8-bit, Apple Silicon |
| divinetribe/MiMo-V2.6-9B-MLX-4bit | 9,4B | no disponible | Si | MIT | MLX 4-bit, Apple Silicon |

En rendimiento de coding agéntico, el checkpoint original supera ligeramente a su base Qwen3.5-9B en SWE-bench Verified (61,1 frente a 60,0). Las variantes 8-bit y 4-bit del mismo autor sacrifican precisión a cambio de menor huella de memoria.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: hereda todos los sesgos y limitaciones del checkpoint original de Xiaomi y de Qwen3.5-9B.
- Riesgo de alucinación inherente a los modelos de lenguaje; el ejemplo de visión de la model card muestra un error real (colocó los brazos bajos en lugar de en guardia), lo que ilustra que la lectura de imágenes no es perfecta.
- Longitud de contexto e idiomas soportados no documentados en la información disponible; conviene verificarlos antes de usarlo en producción multilingüe o con contextos largos.
- El formato MLX limita su uso a Apple Silicon; no es directamente desplegable en GPUs NVIDIA sin conversión adicional.
- Aunque la licencia es MIT, deben respetarse las condiciones de los modelos base (Qwen3.5-9B y MiMo-V2.6) y de los datasets de entrenamiento originales.
- El rendimiento en benchmarks internos del autor (MiMo Code, MiMo Visual Coding) no es verificable de forma independiente.
- El repo tiene un volumen de descargas moderado (802 en el momento de la consulta) y un solo like, lo que sugiere poca validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
