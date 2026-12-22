# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversion a formato MLX en precision completa (bf16) del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original es un modelo agente de 9.400 millones de parametros desarrollado por el equipo MiMo de Xiaomi mediante ajuste supervisado (SFT) sobre Qwen3.5-9B, con datos generados por MiMo que cubren codigo, tareas generales de agente, codificacion visual y ciberseguridad.

La relevancia de esta ficha concreta es que preserva la torre de vision intacta, de modo que el modelo puede tanto leer imagenes como escribir codigo de forma nativa en Apple Silicon a traves de la libreria mlx-vlm. No hay cuantizacion: los 760 tensores se mantienen en el bf16 original, con un peso total de 18,8 GB repartidos en cuatro shards. Existen variantes cuantizadas a 8 bits y 4 bits del mismo autor para equipos con 16 GB y 8 GB de memoria unificada respectivamente.

La arquitectura es Qwen3_5ForConditionalGeneration, un decodificador de texto qwen3_5_text alimentado por una torre de vision qwen3_5_vision, con licencia MIT heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; el autor publica variantes 8-bit y 4-bit en repos separados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (760 tensores, 4 shards, 18,8 GB) |
| Libreria de inferencia | mlx-vlm |
| Modelo base | XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (a su vez derivado de Qwen/Qwen3.5-9B) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura multimodal de Qwen3.5: un codificador de vision (qwen3_5_vision) que proyecta las imagenes al espacio de embeddings del decodificador de texto (qwen3_5_text). El checkpoint original de Xiaomi se obtuvo mediante ajuste supervisado de Qwen3.5-9B sobre datos generados por MiMo, orientados a tareas de agente: programacion, tareas generales de agente, codificacion visual y ciberseguridad. La model card cita el informe tecnico "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026) como fuente del proceso de entrenamiento.

Esta conversion concreta no reentrena ni modifica los pesos: es unicamente una conversion a MLX en bf16 con la torre de vision conservada. El autor indica que se trata del build de maxima calidad, y que las variantes de 8 y 4 bits pasaron la misma comprobacion de vision. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni detalles de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multimodal: entrada de imagen y texto con salida de texto (pipeline image-text-to-text).
- Comprension de imagenes: lectura de figuras, conteo de elementos, descripcion de escenas y control de calidad visual (la model card muestra un ejemplo de verificacion de pose en un fotograma de videojuego de movimiento).
- Generacion de codigo: el modelo esta orientado a tareas de programacion y agentes de codigo.
- Tareas de agente: etiquetado como agentic, con soporte para tareas de varios pasos en el modelo base.
- Codificacion visual: descripcion de imagenes de producto e interfaz (alt-text) y lectura de capturas de pantalla para convertirlas en codigo.
- Ciberseguridad: el conjunto de datos de SFT del modelo original incluye esta area.
- Conversacion multi-turno: etiquetado como conversational.
- Modo solo texto: funciona con num_images=0 y sin argumento image en mlx-vlm.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agente de codigo en local sobre Apple Silicon: el modelo puede ejecutarse integrado en Claude Code Local (proyecto del mismo autor, servidor MLX nativo con API compatible con Anthropic) para resolver incidencias de repositorio sin enviar codigo a la nube, gracias a su orientacion agentic y a su puntuacion en SWE-bench Verified.
- Control de calidad visual en tiempo real: analisis de fotogramas de camara para verificar poses, contar extremidades o detectar artefactos anatomicos, como demuestra el ejemplo de pose-match QC de la model card; adecuado por su torre de vision intacta en bf16.
- Generacion de texto alternativo para imagenes de producto e interfaz: descripcion automatica de imagenes en catalogos o pipelines de accesibilidad, aprovechando la ruta de vision del modelo.
- Conversion de capturas de pantalla a codigo: lectura de mockups y capturas de UI para generar esqueletos de interfaz, un caso que la model card menciona explicitamente.
- Asistente de desarrollo multimodal: revision de diagramas, capturas de errores o documentacion visual junto con preguntas de codigo en una misma conversacion, usando la entrada combinada imagen-texto.
- Despliegue de privacidad en portatiles Mac: inferencia 100% local en equipos con memoria unificada suficiente (18,8 GB en bf16), evitando el envio de datos sensibles a APIs externas en tareas de analisis de codigo o ciberseguridad.
- Prototipado rapido de agentes multimodales: uso de la API de mlx-vlm para experimentar con un modelo de 9,4B que combina vision y codigo sin necesidad de infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

La model card cita unicamente SWE-bench Verified como benchmark publico externo, con los valores anteriores procedentes del informe tecnico de MiMo-V2.6. Otras metricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluacion internos de los autores y no se presentan como resultados de leaderboard externo. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de vision para esta conversion MLX.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 18,8 GB para los pesos en bf16, mas overhead de activaciones y KV cache; en la practica requiere un Mac con al menos 24-32 GB de memoria unificada.
- Variantes del mismo autor para equipos menores: 8-bit (aproximadamente la mitad de tamano, para maquinas de 16 GB) y 4-bit (la mas pequena, para maquinas de 8 GB).
- GPU recomendadas: exclusivamente Apple Silicon (serie M) mediante MLX; no es un formato para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con chip de la serie M y memoria unificada suficiente; no aplica a RTX 4090 ni similares por el formato MLX.
- Opciones de despliegue: mlx-vlm (libreria indicada en la model card); el autor lo integra en Claude Code Local, un servidor local compatible con la API de Anthropic. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta ficha) | 9,4B | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | MLX bf16, solo Apple Silicon |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | Checkpoint original de Xiaomi |
| Qwen/Qwen3.5-9B | no disponible | no disponible | SWE-bench Verified 60,0 (avg@3) | no disponible | Base de Qwen |
| MiMo-V2.6-9B-MLX-8bit / 4bit | 9,4B | no disponible | misma comprobacion de vision segun el autor | MIT | MLX cuantizado, 16 GB / 8 GB |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce errores reales de percepcion: en el ejemplo de pose-match QC el modelo situo los brazos abajo en lugar de en guardia alta, por lo que la lectura visual es imperfecta y debe validarse en produccion.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; al ser un modelo de 9,4B orientado a agentes, conviene verificar sus salidas en tareas de codigo y vision.
- Longitud de contexto e idiomas soportados no disponibles: no se puede garantizar el comportamiento en contextos largos ni en idiomas distintos de los evaluados por el autor.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el usuario debe cumplir tambien las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la informacion proporcionada.
- Dependencia de plataforma: el formato MLX solo es utilizable en Apple Silicon; no es portable a CUDA sin reconversion.
- Requisito de memoria: el build bf16 (18,8 GB) no cabe en Mac de 16 GB; para esos equipos hay que usar las variantes 8-bit o 4-bit, con posible perdida de calidad no cuantificada en la informacion disponible.
- El modelo es una conversion de terceros: la calidad depende integramente del checkpoint original de Xiaomi; el autor declara que la conversion es el unico trabajo realizado.
- No hay datos publicados de tool calling ni de rendimiento en produccion (latencia, throughput) para esta conversion.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Modelo original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion XiaomiMiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard de agentes locales Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
