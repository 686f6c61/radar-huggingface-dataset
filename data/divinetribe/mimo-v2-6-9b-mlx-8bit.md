# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantización de 8 bits en formato MLX del checkpoint MiMo-V2.6-Distill-Qwen-9B, publicado por el equipo MiMo de Xiaomi bajo licencia MIT. El modelo original es un ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. Esta conversión concreta la firma el usuario divinetribe y mantiene intacta la torre de visión, de modo que el modelo lee imágenes y escribe código de forma nativa sobre Apple Silicon.

Arquitectónicamente es un modelo multimodal `Qwen3_5ForConditionalGeneration`: una torre de visión `qwen3_5_vision` que alimenta un decodificador de texto `qwen3_5_text`, con 9.409.813.744 parámetros totales y un peso de 8.864 bits por parámetro. El repositorio ocupa 10,4 GB repartidos en dos shards, con group size 64, y está pensado para máquinas con 16 GB de memoria unificada; el autor publica además una versión bf16 de calidad completa.

Su relevancia actual radica en que empaqueta un modelo agéntico de 9B con capacidades de visión y código en un formato que corre en hardware de consumo de Apple mediante mlx-vlm, sin renunciar a la torre visual. El autor documenta que la cuantización no alteró la respuesta del modelo en una prueba cualitativa de lectura de pose, y cita 61,1 (avg@3) en SWE-bench Verified para el checkpoint SFT de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration` (torre de visión `qwen3_5_vision` + decodificador `qwen3_5_text`) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits MLX (8,864 bits por peso, group size 64); existe versión bf16 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), dos shards, 10,4 GB de repositorio |

## Arquitectura y entrenamiento

El modelo de origen es un transformer multimodal de la familia Qwen3.5. La torre de visión procesa imágenes y las proyecta sobre el decodificador de texto, que genera la respuesta; el checkpoint se distribuye como `Qwen3_5ForConditionalGeneration` con 9,4B parámetros. El entrenamiento del checkpoint original consistió en un ajuste supervisado de Qwen3.5-9B sobre datos generados por el equipo MiMo, con cobertura de programación, tareas agénticas generales, codificación visual y ciberseguridad. El informe técnico citado, *MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement*, enmarca el modelo en una línea de trabajo de escalado de aprendizaje por refuerzo orientado a la auto-mejora.

Esta conversión concreta no reentrena nada: aplica cuantización de 8 bits en MLX con group size 64 y conserva la torre de visión sin tocar. El autor indica que el resultado son 8,864 bits por peso y 9,7 GB en dos shards, aproximadamente la mitad del tamaño de la versión bf16, y que en la prueba de lectura de pose la respuesta fue idéntica a la del build bf16. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO adicionales sobre este checkpoint SFT.

## Capacidades

- Generación de texto y razonamiento general sobre la base Qwen3.5-9B.
- Generación de código y resolución de tareas de programación, con orientación agéntica.
- Comprensión de imágenes: la torre de visión se mantiene intacta en esta cuantización.
- Codificación visual: lectura de capturas de pantalla y conversión a código.
- Generación de texto alternativo (alt-text) para imágenes de producto e interfaces.
- Tareas de agente y razonamiento multi-paso, según la orientación del checkpoint original.
- Modo solo texto disponible invocando `num_images=0` y sin argumento `image`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Control de calidad de pose en aplicaciones de movimiento: el modelo recibe un fotograma con un avatar translúcido superpuesto a la cámara y verifica si la figura dibujada es una pose humana correcta, si hay extremidades extra o cruces de rodillas. El autor documenta este flujo como ejemplo real y señala que la señal de QC es precisamente el recuento de extremidades.
- Generación de alt-text para catálogos de producto y capturas de interfaz: se envía la imagen al modelo y se obtiene una descripción en lenguaje natural apta para accesibilidad o metadatos, aprovechando que la torre de visión sobrevive a la cuantización.
- Reconstrucción de código a partir de capturas de pantalla: el modelo lee una imagen de una UI y devuelve código, lo que encaja en flujos de prototipado rápido y migración de diseños a implementación.
- Agente de programación en local sobre Apple Silicon: integrado en el servidor MLX nativo de API Anthropic del proyecto Claude Code Local, el modelo actúa como agente que ejecuta tareas de código sin salir del dispositivo, lo que resulta adecuado por su orientación agéntica y su tamaño contenido.
- Asistencia en tareas de ciberseguridad: el checkpoint original incluye datos de ciberseguridad en su SFT, por lo que puede emplearse en revisión de configuraciones, análisis de fragmentos sospechosos o explicación de hallazgos, siempre con supervisión humana.
- Despliegue en portátiles de 16 GB: al ocupar 9,7 GB en dos shards, cabe en máquinas Apple con memoria unificada de 16 GB, lo que permite prototipar agentes multimodales sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: al existir build bf16 y build de 8 bits del mismo autor, sirve para medir el impacto real de la cuantización en tareas de visión y código sobre el mismo hardware.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe técnico de MiMo-V2.6 citado en la model card. El autor advierte de que las demás cifras del informe (MiMo Code, MiMo Visual Coding y similares) corresponden a conjuntos de evaluación internos de los autores y no a leaderboards externos. No se han publicado resultados de benchmarks específicos para esta cuantización de 8 bits; el autor señala que cabe esperar un efecto pequeño de la cuantización sobre las puntuaciones exactas.

## Requisitos de hardware

- VRAM/memoria estimada: 9,7 GB de pesos en dos shards; el repositorio completo ocupa 10,4 GB. En Apple Silicon se usa memoria unificada, por lo que se recomienda un mínimo de 16 GB para dejar margen al contexto y a los buffers de inferencia.
- GPU recomendadas: Apple Silicon con memoria unificada de 16 GB o superior (el formato es MLX, nativo de Apple). No aplica a GPU NVIDIA o AMD en esta conversión.
- Cabe en GPU de consumo: sí, en equipos Apple de 16 GB; la versión bf16 requiere más memoria y no está pensada para ese umbral.
- Opciones de despliegue: `mlx-vlm` (librería declarada del repo), con el ejemplo de carga y generación incluido en la model card; integración con el servidor MLX de API Anthropic del proyecto Claude Code Local. vLLM, llama.cpp, Ollama y TGI no se mencionan para este formato.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (esta ficha) | 9,41B | no disponible | SWE-bench Verified 61,1 (modelo de origen) | MIT | Hugging Face, formato MLX 8-bit |
| MiMo-V2.6-9B-MLX-bf16 | 9,41B | no disponible | mismo modelo de origen | MIT | Hugging Face, formato MLX bf16 |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,41B | no disponible | SWE-bench Verified 61,1 | MIT | Hugging Face, checkpoint original |
| Qwen/Qwen3.5-9B | 9B | no disponible | SWE-bench Verified 60,0 | no disponible en la información | Hugging Face, modelo base |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada; al derivar de Qwen3.5-9B y de datos generados por MiMo, hereda los sesgos de ambas fuentes, que no se documentan.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de factualidad para este checkpoint ni para esta cuantización.
- Limitaciones de contexto e idioma: la longitud de contexto no está indicada y los idiomas soportados figuran como no disponibles; conviene verificar ambos antes de usarlo en producción multilingüe.
- Restricciones de licencia: MIT, lo que permite uso comercial con atribución; el autor recuerda que el trabajo de calidad es de Xiaomi, Qwen y mlx-vlm, y que la única aportación de esta conversión es la cuantización.
- Efecto de la cuantización: el autor solo documenta una comparación cualitativa en una única imagen de pose; no hay una evaluación sistemática del impacto del 8-bit en código, matemáticas o visión general.
- Formato exclusivo: al ser MLX, no es directamente utilizable en ecosistemas CUDA; requiere Apple Silicon y `mlx-vlm`.
- Naturaleza del checkpoint: es un SFT destilado, no el modelo completo de la línea MiMo-V2.6; las cifras de benchmarks corresponden al modelo de origen, no a esta conversión.
- Advertencia de la model card: las estadísticas de descargas y estrellas incluidas en el README son dinámicas y proceden del propio autor; no deben tomarse como validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Versión bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Checkpoint original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- SWE-bench: https://www.swebench.com/
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
