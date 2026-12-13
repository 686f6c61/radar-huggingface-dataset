# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo multimodal MiMo-V2.6-Distill-Qwen-9B, desarrollado por el equipo MiMo de Xiaomi. El modelo original se construye mediante ajuste supervisado (SFT) sobre Qwen3.5-9B de Alibaba, empleando datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. Esta versión concreta la publica el usuario divinetribe, que se limita a convertir los pesos a MLX manteniendo intacta la torre de visión.

La arquitectura es `Qwen3_5ForConditionalGeneration`, con una torre de visión `qwen3_5_vision` que alimenta un decodificador de texto `qwen3_5_text`, y suma 9.409.813.744 parámetros. La cuantización emplea precisión mixta con 5,059 bits por peso de media y tamaño de grupo 64, conservando las capas sensibles en mayor precisión, lo que da un repositorio de 6 GB pensado para equipos Apple Silicon con 8 GB de memoria unificada.

Su relevancia radica en que combina lectura de imágenes y generación de código en un único modelo de 9B que cabe en hardware de consumo, y en que su modelo base reporta 61,1 en SWE-bench Verified (avg@3), por delante de los 60,0 de Qwen3.5-9B. Está pensado para `mlx-vlm` y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX, precision mixta, 5,059 bits por peso, tamano de grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer multimodal de la familia Qwen3.5: una torre de visión procesa las imágenes y sus representaciones se inyectan en un decodificador de texto autoregresivo. El checkpoint original de Xiaomi se obtiene por ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, con mezcla de código, tareas agénticas, codificación visual y ciberseguridad. La model card cita el informe técnico *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement* (Xiaomi MiMo Team, 2026), aunque no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La única intervención de esta ficha es la cuantización a 4 bits en MLX con precisión mixta: las capas sensibles se mantienen en mayor precisión y la torre de visión se conserva intacta, de modo que el modelo sigue leyendo imágenes. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal. El autor indica que la versión bf16 es la de calidad completa y la de 8 bits la intermedia.

## Capacidades

- Generación de texto y razonamiento general sobre el decodificador Qwen3.5.
- Generación de código y tareas de agente de programación (el modelo base se evalúa en SWE-bench Verified).
- Comprensión de imágenes: descripción de contenido visual, lectura de capturas de pantalla y conversión de estas a código.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaces.
- Codificación visual: el modelo base se entrena con datos de "visual coding".
- Capacidades agénticas y de razonamiento multi-paso, según los tags del repositorio (`agentic`).
- Entrada multimodal image-text-to-text mediante `mlx-vlm`.
- Funcionamiento en modo solo texto (con `num_images=0` y sin argumento de imagen).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local sobre Apple Silicon: el modelo puede generar y revisar código en un Mac con 8 GB de memoria unificada, aprovechando su entrenamiento en tareas agénticas y su puntuación en SWE-bench Verified para resolver issues reales de repositorios.
- Lectura de capturas de pantalla a código: útil para reconstruir interfaces a partir de imágenes de una aplicación, ya que el modelo conserva la torre de visión y se entrena específicamente en codificación visual.
- Generación de alt-text accesible: se le pasan imágenes de producto o de interfaz y devuelve descripciones textuales para cumplir requisitos de accesibilidad en catálogos y aplicaciones web.
- Control de calidad visual en juegos o aplicaciones de movimiento: la model card documenta un caso real de verificación de pose (comprobar que una figura dibujada tiene extremidades correctas y postura plausible), aplicable a pipelines de validación automática de animaciones o avatares.
- Agente de código integrado en un flujo local tipo Claude Code: el autor lo publica como parte de su proyecto "Claude Code Local", de modo que puede emplearse como motor de un agente de programación que opera sin conexión.
- Análisis de imágenes técnicas en entornos con privacidad estricta: al ejecutarse en local con MLX, permite procesar capturas o fotos sensibles sin enviarlas a un servicio en la nube.
- Prototipado multimodal en investigación: sirve para experimentar con un modelo de 9B que lee imágenes y escribe código en un portátil Apple, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Los datos disponibles provienen del informe técnico del modelo base y de la model card del autor; la cuantización a 4 bits puede alterar ligeramente las cifras.

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos del autor y no proceden de un leaderboard externo, por lo que no se presentan aquí como comparables. No se han publicado resultados de benchmarks específicos de esta cuantización de 4 bits en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 6,0 GB en disco; en MLX la inferencia requiere aproximadamente esa cantidad de memoria unificada, y el autor indica que esta build está pensada para máquinas de 8 GB.
- Hardware objetivo: Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- GPU de consumo: sí cabe en equipos Apple con 8 GB de memoria unificada; las versiones bf16 y 8 bits requieren más memoria.
- Opciones de despliegue: `mlx-vlm` (librería oficial del repositorio). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (esta ficha) | 9,4B | no disponible | 61,1 (modelo base, avg@3) | MIT | MLX safetensors 4 bits |
| MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | no disponible | MIT | MLX 8 bits |
| MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | 61,1 (modelo base) | MIT | MLX bf16 |
| Qwen3.5-9B | 9B (aprox.) | no disponible | 60,0 | no disponible | safetensors |

Las tres builds MLX comparten arquitectura y difieren solo en precisión y tamaño. Frente a Qwen3.5-9B, el modelo MiMo añade datos de entrenamiento específicos de agente y codificación visual, con una mejora de 1,1 puntos en SWE-bench Verified según el informe del autor.

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión; el autor recomienda las versiones bf16 o 8 bits cuando se busca calidad máxima.
- Solo funciona con MLX y, por tanto, con hardware Apple Silicon; no es desplegable en GPU NVIDIA sin reconversión.
- La model card advierte de un sesgo del modelo en la lectura de poses: coloca los brazos bajos en lugar de en guardia, un rasgo del modelo original y no de la cuantización.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos demográficos.
- Los benchmarks citados corresponden al checkpoint original; no hay mediciones publicadas de esta build de 4 bits.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base y de Qwen3.5-9B antes de producción.
- El repositorio lo mantiene un tercero (divinetribe), no el equipo de Xiaomi; la calidad del empaquetado y el soporte dependen de ese autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Versión 8 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
