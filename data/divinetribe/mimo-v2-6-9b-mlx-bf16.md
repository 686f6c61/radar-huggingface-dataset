# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversión a formato MLX en precisión completa bf16 del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. No se trata de un modelo entrenado desde cero, sino de un reempaquetado de los pesos originales de Xiaomi en el formato que consume la librería mlx-vlm, manteniendo intacta la torre de visión para que el modelo pueda leer imágenes y escribir código de forma nativa en Apple Silicon. El checkpoint original lo desarrolla el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) sobre Qwen3.5-9B, con datos generados por MiMo que cubren programación, tareas agénticas generales, codificación visual y ciberseguridad.

El modelo resuelve el problema de ejecutar un modelo multimodal de 9.400 millones de parámetros en hardware Apple sin depender de CUDA ni de servicios en la nube. La relevancia actual está en el auge de los agentes de código locales: este checkpoint se integra en el proyecto Claude Code Local, que sirve una API compatible con Anthropic de forma totalmente on-device. La arquitectura es Qwen3_5ForConditionalGeneration, con una torre de visión qwen3_5_vision conectada a un decodificador de texto qwen3_5_text, y la licencia MIT del modelo base se mantiene en esta conversión.

Al ser una conversión y no un modelo nuevo, sus capacidades y límites son los del checkpoint de Xiaomi. El repositorio ocupa 18,8 GB repartidos en cuatro shards y 760 tensores, y el autor ofrece además variantes cuantizadas de 8 bits y 4 bits para equipos con 16 GB y 8 GB de memoria unificada respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este repositorio; el autor publica variantes 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, bf16), 760 tensores en cuatro shards |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5: un codificador de visión (qwen3_5_vision) que proyecta las características visuales al espacio del decodificador de texto (qwen3_5_text). El checkpoint de Xiaomi se obtiene por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, con cuatro dominios declarados: programación, tareas agénticas generales, codificación visual y ciberseguridad. La model card no detalla el volumen de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT; esos datos no están disponibles en la información proporcionada.

La conversión de divinetribe no modifica pesos ni arquitectura: solo reempaqueta el checkpoint original en bf16 para mlx-vlm, conservando la torre de visión que muchas conversiones descartan. La model card original de MiMo-V2.6 se titula "Scaling Reinforcement Learning Towards Self-Improvement", lo que sugiere que el linaje completo del modelo incluye etapas de aprendizaje por refuerzo, aunque el detalle de las mismas no se especifica en esta ficha.

## Capacidades

- Generación de texto y razonamiento general, heredados del decodificador Qwen3.5-9B.
- Generación y edición de código, con especial énfasis en tareas de agente de programación (resolución de issues reales).
- Comprensión de imágenes: descripción de escenas, conteo de objetos y verificación de poses, según el ejemplo de control de calidad incluido en la model card.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaz.
- Lectura de capturas de pantalla y conversión a código.
- Capacidades agénticas y de razonamiento multi-paso, orientadas a tareas de codificación visual y ciberseguridad.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.

## Casos de uso

- Agente de código local en Apple Silicon: el modelo se integra en Claude Code Local, que expone una API compatible con Anthropic servida de forma on-device mediante mlx-vlm, permitiendo resolver issues de repositorios sin enviar código a la nube.
- Corrección de errores en producción: con una puntuación de 61,1 en SWE-bench Verified, es adecuado para pipelines que reciben un issue de GitHub, localizan los ficheros afectados y proponen un parche verificable con tests.
- Control de calidad visual en tiempo real: el ejemplo de la model card muestra la verificación de una pose humana en un frame de un juego de movimiento, contando extremidades y detectando artefactos; el mismo flujo sirve para inspección de montajes o detección de defectos visuales.
- Accesibilidad y documentación: generación automática de alt-text para catálogos de producto e interfaces, aprovechando la torre de visión intacta en esta conversión.
- Reconstrucción de código a partir de capturas: lectura de screenshots de aplicaciones o dashboards para generar el markup o los componentes correspondientes, útil en migraciones de interfaz.
- Asistente de ciberseguridad: análisis de configuraciones y revisión de código con orientación a vulnerabilidades, uno de los dominios declarados en el entrenamiento SFT del checkpoint original.
- Prototipado sin GPU: investigadores que trabajan en portátiles Mac pueden evaluar un modelo multimodal de 9,4B en bf16 sin infraestructura CUDA, gracias al backend MLX.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

El único dato externo y verificable que cita la model card es SWE-bench Verified. El resto de métricas del informe técnico de MiMo-V2.6 (MiMo Code, MiMo Visual Coding) corresponden a conjuntos de evaluación internos del autor y no a leaderboards externos, por lo que no se incluyen aquí como comparación fiable. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de visión en la información disponible.

## Requisitos de hardware

- VRAM para bf16: los pesos ocupan 18,8 GB, por lo que se recomienda un mínimo de 20-24 GB de memoria unificada para dejar margen al contexto y a las activaciones.
- Variante 8-bit: aproximadamente la mitad del tamaño, pensada para equipos con 16 GB de memoria unificada.
- Variante 4-bit: la más pequeña, orientada a equipos con 8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (familias M1/M2/M3/M4 Pro, Max y Ultra). No es compatible de forma nativa con CUDA; para GPUs NVIDIA habría que recurrir al checkpoint original de Xiaomi en otro formato.
- Cabe en GPU de consumo: sí, en Mac con 24 GB o más para bf16; en RTX 4090 (24 GB) solo mediante el checkpoint original y herramientas distintas de MLX.
- Opciones de despliegue: mlx-vlm para inferencia directa en Python; el proyecto Claude Code Local ofrece un servidor compatible con la API de Anthropic sobre MLX. No se contemplan vLLM, llama.cpp, Ollama ni TGI para este repositorio concreto, al estar en formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9,4B | no disponible | 61,1 (avg@3) | MIT | Hugging Face, formato MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | 61,1 (avg@3) | MIT | Hugging Face, checkpoint original |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60,0 | no disponible en la información | Hugging Face |

La comparativa se limita a los tres modelos citados en la documentación del repositorio. No se dispone de datos de otros modelos de tamaño similar (por ejemplo, variantes de 7B-9B de otras familias) en la información proporcionada, por lo que no se incluyen.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier sesgo, alucinación o limitación del checkpoint de Xiaomi se hereda sin cambios.
- Riesgo de alucinación inherente a los modelos de 9B en tareas de razonamiento largo y en la descripción de imágenes ambiguas; el propio ejemplo de la model card admite un error de lectura (posición de los brazos) en la verificación de pose.
- La longitud de contexto no se especifica en la información disponible, lo que impide garantizar conversaciones multi-turno extensas o repositorios grandes.
- Idiomas soportados no documentados: no se puede confirmar un rendimiento fiable en castellano ni en otros idiomas distintos del inglés.
- El soporte de tool calling y de modo de razonamiento extendido no está confirmado explícitamente.
- Dependencia exclusiva del ecosistema MLX y de hardware Apple Silicon; no es desplegable en infraestructura NVIDIA sin recurrir al checkpoint original.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del checkpoint base de Xiaomi y de Qwen3.5-9B, ya que la model card de esta conversión no reproduce los términos completos de los modelos de origen.
- El repositorio tiene un volumen de descargas bajo (958 en el momento de la consulta) y un solo like, lo que reduce la validación comunitaria de la conversión.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Checkpoint original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
