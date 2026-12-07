# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversión a formato MLX en precisión bf16 del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original lo desarrolla el equipo MiMo de Xiaomi y se construye mediante ajuste supervisado (SFT) sobre Qwen3.5-9B, empleando datos generados por MiMo que cubren programación, tareas de agente generales, codificación visual y ciberseguridad. Esta conversión concreta mantiene intacta la torre de visión, de modo que el modelo puede leer imágenes y escribir código de forma nativa sobre Apple Silicon.

La arquitectura es `Qwen3_5ForConditionalGeneration`, con una torre de visión `qwen3_5_vision` que alimenta un decodificador de texto `qwen3_5_text`, y suma 9.409.813.744 parámetros. El repositorio ocupa 18,8 GB repartidos en cuatro shards y 760 tensores, sin cuantización: todos los pesos son bf16 originales. Se distribuye bajo licencia MIT y está pensado para la librería mlx-vlm.

Su relevancia actual radica en que ofrece una ruta de ejecución local, en hardware de Apple, de un modelo agéntico de 9B con capacidades multimodales y de código, sin renunciar a la precisión completa. El autor publica además variantes de 8 bits y 4 bits para equipos con menos memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador qwen3_5_text) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta version); existen variantes 8-bit y 4-bit en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, bf16, 4 shards, 760 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: un codificador de visión (`qwen3_5_vision`) que proyecta las representaciones de imagen hacia un decodificador de texto (`qwen3_5_text`). El checkpoint original se obtiene por ajuste supervisado de Qwen3.5-9B sobre datos generados por el propio equipo MiMo, orientados a programación, tareas agénticas, codificación visual y ciberseguridad. La model card del autor de la conversión no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, y tampoco menciona fases de RLHF o DPO para este checkpoint SFT.

La innovación técnica de esta publicación es la conversión a MLX en bf16 con la torre de visión preservada, lo que permite ejecutar inferencia multimodal nativa en Apple Silicon mediante mlx-vlm. No se aplica cuantización, por lo que los pesos coinciden con los bf16 del checkpoint fuente.

## Capacidades

- Generación de texto y razonamiento general sobre la base Qwen3.5-9B.
- Generación y edición de código, con orientación a tareas de agente de programación.
- Comprensión de imágenes: descripción de contenido visual, control de calidad de pose, generación de texto alternativo para imágenes de producto e interfaz.
- Lectura de capturas de pantalla para reconstruir código (codificación visual).
- Capacidades agénticas y de razonamiento multi-paso, según la orientación del entrenamiento SFT.
- Ejecución multimodal y solo texto con la misma librería (num_images=0 para texto).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Agente de programación local en macOS: el modelo puede integrarse en un servidor compatible con la API de Anthropic sobre MLX para ejecutar tareas de edición de código en local, aprovechando su entrenamiento SFT en tareas agénticas y su puntuación en SWE-bench Verified.
- Control de calidad visual en aplicaciones de movimiento o realidad aumentada: tal como demuestra el ejemplo de la model card, se le puede pedir que verifique si una figura dibujada corresponde a una pose humana correcta y detecte extremidades extra o cruces, leyendo directamente los píxeles.
- Generación de texto alternativo accesible: el modelo describe imágenes de producto e interfaz para poblar atributos alt en catálogos y aplicaciones, manteniendo la torre de visión intacta.
- Reconstrucción de código a partir de capturas: a partir de una imagen de pantalla puede generar el código correspondiente, útil en tareas de migración o documentación de interfaces.
- Asistencia en ciberseguridad: dado su entrenamiento en datos de seguridad, puede apoyar en revisión de código y análisis de tareas relacionadas, siempre con supervisión humana.
- Prototipado multimodal en equipos de 16 o 8 GB: mediante las variantes 8-bit y 4-bit publicadas por el mismo autor, se puede desplegar en portátiles Apple con memoria limitada para pruebas de concepto de visión y código.
- Automatización de tareas de oficina con capturas: leer documentos o pantallas y resumir o transformar su contenido en texto estructurado.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61.1 | 60.0 |

Los datos proceden del informe técnico de MiMo-V2.6 citado en la model card. Otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos del autor y no leaderboards externos. No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio bf16 ocupa 18,8 GB, por lo que se recomienda un equipo Apple con al menos 24 GB de memoria unificada para dejar margen al contexto y a la torre de visión.
- Variante 8-bit: aproximadamente la mitad del tamaño, indicada para máquinas de 16 GB.
- Variante 4-bit: la más pequeña, indicada para máquinas de 8 GB.
- GPU: el formato MLX está diseñado para Apple Silicon (series M1, M2, M3, M4); no es directamente compatible con CUDA ni con GPU NVIDIA como A100, H100 o RTX 4090 sin conversión adicional.
- Opciones de despliegue: mlx-vlm como librería principal; el autor lo integra en un servidor local compatible con la API de Anthropic dentro del proyecto Claude Code Local.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9,4B | no disponible | 61.1 (heredado del checkpoint fuente) | MIT | MLX, Apple Silicon |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | 61.1 | MIT | Pesos originales |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60.0 | no disponible en la información | Pesos originales |

La comparación se limita a los datos aportados en la model card; no se dispone de información sobre otros modelos de la misma categoría para ampliar la tabla.

## Limitaciones y advertencias

- El ejemplo de control de calidad de pose muestra un fallo real: el modelo situó los brazos abajo en lugar de en guardia, por lo que la precisión visual no es perfecta y requiere validación.
- Riesgo de alucinación inherente a los modelos de lenguaje; en tareas de código y seguridad conviene revisión humana.
- No se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar riesgos específicos.
- No se especifican los idiomas soportados ni la longitud de contexto, lo que limita la planificación en producción.
- El formato MLX restringe el despliegue a Apple Silicon; no es portable directamente a CUDA.
- La licencia MIT permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el modelo fuente más allá de lo que establece dicha licencia.
- El repositorio tiene un volumen bajo de descargas (897) y un solo like, por lo que la validación comunitaria es escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
