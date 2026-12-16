# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original es un VLM de 9,4B parámetros desarrollado por el equipo MiMo de Xiaomi, obtenido mediante SFT de Qwen3.5-9B sobre datos generados por MiMo que cubren código, tareas de agente, coding visual y ciberseguridad. La arquitectura es Qwen3_5ForConditionalGeneration, con una torre de visión qwen3_5_vision conectada a un decodificador de texto qwen3_5_text.

Esta conversión mantiene intacta la torre de visión y aplica cuantización mixta de 4 bits (5,059 bits por peso, grupo de 64) para reducir el peso a 5,6 GB, pensada para máquinas Apple Silicon de 8 GB de memoria unificada. Es relevante porque permite ejecutar un VLM agéntico de 9B con capacidades de visión y código en local sobre hardware de consumo, con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de visión qwen3_5_vision + decodificador qwen3_5_text) |
| Parámetros totales | 9,4B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits MLX, mixta (5,059 bits por peso, grupo de 64); disponibles también bf16 y 8 bits en otros repos del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx-vlm |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-9B de Alibaba, con arquitectura Qwen3_5ForConditionalGeneration: una torre de visión qwen3_5_vision que alimenta a un decodificador de texto qwen3_5_text. El checkpoint MiMo-V2.6-Distill-Qwen-9B se obtuvo por SFT (supervised fine-tuning) de Qwen3.5-9B sobre datos generados por el equipo MiMo de Xiaomi, que cubren coding, tareas generales de agente, coding visual y ciberseguridad. La model card cita el informe técnico "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026), aunque no detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

La conversión de divinetribe aplica cuantización mixta de 4 bits en MLX con grupo de 64, manteniendo las capas sensibles en mayor precisión (5,059 bits por peso de media) y conservando la torre de visión sin cuantizar. El autor indica que el modelo superó la misma prueba de lectura de pose que las versiones bf16 y 8 bits antes de publicarse. No se mencionan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento, incluyendo modo de pensamiento con etiquetas think (heredado del linaje Qwen3.5).
- Comprensión de imágenes multimodal (image-text-to-text): descripción de escenas, lectura de figuras y poses, lectura de capturas de pantalla.
- Generación de código, con foco en coding visual (convertir capturas de pantalla en código) y tareas de agente de software.
- Tareas de agente y razonamiento multi-paso, con soporte para tool calling / function calling (el modelo base está etiquetado como "agentic" y "code").
- Generación de alt-text para imágenes de producto e interfaces de usuario.
- Capacidades de ciberseguridad (según los datos de entrenamiento del modelo original).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con entrada de imagen (por ejemplo, capturas de pantalla de errores de una aplicación) y responder con texto, aprovechando su pipeline image-text-to-text y su naturaleza conversacional.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para resolver issues de GitHub o generar parches, con un rendimiento de 61,1 en SWE-bench Verified (avg@3) en el checkpoint SFT original.
- Agentes de software locales: al ejecutarse en Apple Silicon con mlx-vlm, puede actuar como agente de código en local sin enviar datos a la nube, dentro del proyecto Claude Code Local del autor.
- Generación de alt-text y descripciones de imágenes: el modelo escribe alt-text para imágenes de producto y de UI, útil en pipelines de accesibilidad y catalogación.
- Lectura de capturas de pantalla a código: conversión de screenshots de interfaces en código funcional, una capacidad de coding visual destacada por el autor.
- Control de calidad de visión por pose: el autor documenta un ejemplo real de QC de un juego de movimiento, donde el modelo verifica si una figura dibujada tiene una pose humana correcta y si sobran o faltan extremidades.
- Asistencia en ciberseguridad: análisis y tareas de seguridad en local, aprovechando los datos de entrenamiento del modelo original en ese dominio.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

El único benchmark público citado es SWE-bench Verified, con 61,1 para el checkpoint SFT frente a 60,0 de su base Qwen3.5-9B. El autor advierte de que los números de cuantización a 4 bits pueden variar ligeramente respecto al checkpoint original, y que otras métricas del informe (MiMo Code, MiMo Visual Coding) son evaluaciones internas de los autores. No se han publicado resultados de benchmarks específicos de esta versión cuantizada a 4 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,6 GB de pesos en 4 bits; con overhead de contexto y activaciones, encaja en máquinas Apple Silicon de 8 GB de memoria unificada (el autor indica que es la build más pequeña, para máquinas de 8 GB).
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4), ya que el formato MLX solo se ejecuta en hardware de Apple. No es compatible con CUDA.
- Cabe en GPU de consumo: sí, en Mac con 8 GB o más de memoria unificada. No aplica a GPU NVIDIA/AMD.
- Opciones de despliegue: mlx-vlm (librería oficial de este repo), con carga mediante `mlx_vlm.load` y generación con `mlx_vlm.generate`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en esta versión MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (este) | 9,4B | no disponible | SWE-bench Verified 61,1 (checkpoint SFT original) | MIT | Hugging Face, solo MLX |
| MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | no disponible | MIT | Hugging Face, solo MLX |
| MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | no disponible | MIT | Hugging Face, solo MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | Hugging Face, pesos originales |
| Qwen/Qwen3.5-9B | 9B | no disponible | SWE-bench Verified 60,0 (avg@3) | no disponible | Hugging Face |

Las alternativas más directas son las otras dos cuantizaciones del mismo autor (8 bits y bf16), que ofrecen mayor calidad a cambio de más memoria. Frente al checkpoint original de Xiaomi, esta versión sacrifica algo de precisión para reducir el peso a 5,6 GB y habilitar la ejecución en 8 GB.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con MLX; no es desplegable en GPU NVIDIA ni en entornos CUDA.
- La cuantización a 4 bits introduce pérdida de precisión: el autor advierte de que las puntuaciones exactas pueden variar respecto al checkpoint original.
- El autor documenta un sesgo concreto del modelo: en la prueba de pose, coloca los brazos bajos en lugar de en guardia alta, un rasgo del modelo y no de la cuantización.
- Riesgo de alucinación en tareas de visión: en el ejemplo de QC, el modelo señala ambigüedad en la alineación de articulaciones cuando la figura se superpone a una persona real.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y los datos de entrenamiento provienen de terceros (Qwen y Xiaomi) cuyas condiciones deben verificarse.
- El recuento de parámetros no está verificado según la información de Hugging Face.
- Los benchmarks distintos de SWE-bench Verified son evaluaciones internas de los autores, no leaderboards externos.
- El modelo está etiquetado como "base_model" cuantizado; no se han publicado evaluaciones independientes de esta conversión concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Versión bf16: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Versión 8 bits: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
