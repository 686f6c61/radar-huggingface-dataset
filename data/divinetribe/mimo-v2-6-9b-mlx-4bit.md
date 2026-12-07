# divinetribe/MiMo-V2.6-9B-MLX-4bit

## Resumen

MiMo-V2.6-9B-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original lo desarrolla el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) sobre Qwen3.5-9B de Alibaba, empleando datos generados por MiMo que cubren programación, tareas de agente, codificación visual y ciberseguridad. Esta versión concreta conserva la torre de visión intacta, de modo que el modelo puede leer imágenes y escribir código de forma nativa en Apple Silicon.

La arquitectura es Qwen3_5ForConditionalGeneration, un decodificador de texto qwen3_5_text alimentado por una torre de visión qwen3_5_vision, con 9.409.813.744 parámetros totales. La cuantización emplea precisión mixta a 5,059 bits por peso de media (las capas sensibles se mantienen a mayor precisión), tamaño de grupo 64 y un peso de repositorio de 6,0 GB. Está pensada para equipos con 8 GB de memoria unificada y se apoya en la librería mlx-vlm.

Su relevancia actual reside en que ofrece capacidades agénticas y multimodales verificadas (lectura de imágenes, generación de alt-text, conversión de capturas a código) en un tamaño que cabe en portátiles Mac, con licencia MIT y un rendimiento en SWE-bench Verified de 61,1 (avg@3) según el informe técnico de MiMo-V2.6, por delante de su base Qwen3.5-9B (60,0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits MLX con precision mixta (5,059 bits por peso de media, group size 64); existen builds bf16 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), libreria mlx-vlm |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: una torre de visión qwen3_5_vision que proyecta representaciones visuales hacia un decodificador de texto qwen3_5_text de tipo transformer. El checkpoint original se obtuvo por ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por el equipo MiMo, abarcando programación, tareas generales de agente, codificación visual y ciberseguridad. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO en este checkpoint concreto; el informe técnico citado se titula "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement", lo que sugiere un componente de RL en la familia, aunque no se detalla su aplicación a esta variante destilada.

La contribución de esta publicación es exclusivamente la cuantización a 4 bits en MLX, con la torre de visión preservada. La precisión mixta mantiene capas sensibles a mayor número de bits, lo que según el autor permite conservar la fidelidad visual: la comprobación de lectura de pose sobre una imagen real de un juego de movimiento devolvió una descripción correcta del número de extremidades, la translucidez del avatar superpuesto y la postura de rodillas flexionadas. El autor señala que ciertos rasgos (posición baja de los brazos) se mantienen también en bf16 y 8 bits, por lo que son propios del modelo y no artefactos de la cuantización.

## Capacidades

- Generación de texto y razonamiento general en un modelo de 9,4B parámetros.
- Generación de código y resolución de tareas de ingeniería de software, con resultados medidos en SWE-bench Verified.
- Comprensión de imágenes: descripción de contenido visual, lectura de figuras y verificación de poses.
- Generación de alt-text para imágenes de producto e interfaces.
- Conversión de capturas de pantalla a código (screenshots a código).
- Capacidades agénticas y de razonamiento multi-paso orientadas a tareas de agente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Entrada multimodal image-text-to-text mediante pipeline de mlx-vlm.

## Casos de uso

- Asistencia de programación en local: el modelo puede integrarse en un flujo de trabajo de desarrollo sobre Mac para resolver issues reales de repositorios, dado su rendimiento de 61,1 en SWE-bench Verified y su naturaleza agéntica.
- Generación de alt-text accesible: a partir de imágenes de producto o de interfaz, el modelo produce descripciones textuales que se pueden inyectar en pipelines de accesibilidad web.
- Conversión de capturas a código: útil para reproducir interfaces a partir de screenshots en tareas de prototipado rápido o migración de diseños.
- Control de calidad visual en aplicaciones de movimiento: la comprobación de pose descrita en la model card muestra su uso para validar si una figura dibujada corresponde a una pose humana plausible, con detección de extremidades extra o faltantes.
- Desarrollo asistido en portátiles de 8 GB: al ocupar 6,0 GB en disco y emplear MLX, permite ejecutar un modelo multimodal agéntico sin GPU dedicada en equipos Apple con memoria unificada limitada.
- Procesamiento de documentación técnica con imágenes: lectura de diagramas, capturas de error o interfaces para generar explicaciones o parches de código asociados.
- Tareas de ciberseguridad asistida: el entrenamiento original incluye datos de ciberseguridad, por lo que puede emplearse en revisión de código y análisis de configuraciones, siempre con supervisión humana.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe técnico de MiMo-V2.6 citado en la model card. El autor advierte que otras métricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluación internos de los autores y no leaderboards externos. La cuantización a 4 bits puede desplazar ligeramente las puntuaciones exactas. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria estimada: 6,0 GB de peso en disco; en MLX se carga en memoria unificada, por lo que se recomienda al menos 8 GB de memoria unificada, tal como indica el autor para esta build de 4 bits.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y superiores) con memoria unificada suficiente; el modelo está empaquetado para mlx-vlm y no para CUDA.
- Cabe en GPU de consumo: sí, en equipos Apple con 8 GB o más de memoria unificada. No está orientado a GPU NVIDIA consumer por el formato MLX.
- Opciones de despliegue: mlx-vlm (librería oficial de carga e inferencia); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.
- Alternativas de calidad: builds bf16 (calidad completa) y 8 bits (intermedia) publicadas por el mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-4bit (esta ficha) | 9,4B | no disponible | 61,1 (heredado del checkpoint fuente) | MIT | Hugging Face, formato MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | 61,1 (avg@3) | MIT | Hugging Face, checkpoint original |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60,0 | no disponible en la información | Hugging Face, checkpoint base |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | 9,4B | no disponible | no disponible | MIT | Hugging Face, formato MLX |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | no disponible | MIT | Hugging Face, formato MLX |

## Limitaciones y advertencias

- La cuantización a 4 bits introduce pérdida de precisión; el autor reconoce que las puntuaciones exactas pueden variar respecto al checkpoint fuente.
- El modelo puede alucinar contenido, especialmente en descripciones visuales ambiguas; en la propia model card se señala que la alineación exacta de articulaciones resultó ambigua en la prueba de pose.
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen3.5-9B y de datos generados por MiMo, puede heredar sesgos de ambos.
- Idiomas soportados no especificados; no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- Longitud de contexto no documentada; conviene verificarla empíricamente antes de usarla en producción con documentos largos.
- Restricciones de licencia: MIT permite uso comercial, pero el autor no ofrece garantías y la responsabilidad del uso recae en el integrador.
- Dependencia de Apple Silicon y mlx-vlm: no es desplegable directamente en CUDA, vLLM ni llama.cpp sin conversión adicional.
- El repositorio pertenece a un tercero (divinetribe) y no al equipo original de Xiaomi; la trazabilidad de la cuantización depende de la verificación del autor.
- El modelo está vinculado al proyecto "Claude Code Local" del mismo autor; revisar si ello implica dependencias o expectativas de uso concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Checkpoint fuente: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organización Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Build bf16 del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Build 8 bits del mismo autor: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Librería mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- SWE-bench: https://www.swebench.com/
