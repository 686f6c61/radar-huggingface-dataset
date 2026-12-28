# divinetribe/MiMo-V2.6-9B-MLX-bf16

## Resumen

MiMo-V2.6-9B-MLX-bf16 es una conversion a formato MLX en precision completa (bf16) del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. Se trata de un modelo multimodal de 9.409.813.744 parametros (aproximadamente 9,4B) que combina una torre de vision con un decodificador de texto, pensado para ejecutarse de forma nativa en Apple Silicon mediante la libreria mlx-vlm.

El modelo original lo desarrolla el equipo Xiaomi MiMo y se construye mediante ajuste fino supervisado (SFT) sobre Qwen3.5-9B, utilizando datos generados por MiMo que cubren programacion, tareas agenticas generales, programacion visual y ciberseguridad. La conversion mantiene intacta la torre de vision, de modo que el modelo lee imagenes y genera codigo en el mismo entorno local. Se distribuye en cuatro shards con 760 tensores y un total de 18,8 GB en el repositorio.

Su relevancia actual radica en que ofrece una alternativa agentica y multimodal de tamano medio con licencia MIT, ejecutable sin cuantizacion en equipos Apple con memoria unificada suficiente, y con variantes cuantizadas oficiales del mismo autor (8 bits y 4 bits) para maquinas de 16 GB y 8 GB respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta version); existen variantes 8-bit y 4-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 760 tensores en cuatro shards, 18,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3_5ForConditionalGeneration, en la que una torre de vision (qwen3_5_vision) procesa las imagenes de entrada y alimenta un decodificador de texto (qwen3_5_text) de tipo transformer. El checkpoint original de Xiaomi se obtuvo mediante ajuste fino supervisado de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas agenticas generales, programacion visual y ciberseguridad. Segun la model card, el informe tecnico del modelo se titula "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026), aunque no se detallan en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

Esta publicacion concreta no introduce cambios de arquitectura ni de entrenamiento: es una conversion a MLX en bf16 sin cuantizacion, conservando la torre de vision completa. El trabajo realizado por divinetribe se limita a la conversion de formato para mlx-vlm.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline image-text-to-text y etiqueta conversational).
- Comprension de imagenes: descripcion de escenas, conteo de objetos y evaluacion de poses, segun el ejemplo de control de calidad incluido en la model card.
- Generacion de codigo y tareas de programacion agentica, con enfasis en programacion visual.
- Generacion de texto alternativo (alt-text) para imagenes de producto e interfaces.
- Lectura de capturas de pantalla para reconstruir o interpretar codigo.
- Tareas agenticas generales segun los datos de entrenamiento declarados por Xiaomi (agentic, code).
- Modo solo texto disponible ejecutando la carga con num_images=0 y sin argumento de imagen.
- Ciberseguridad como dominio presente en los datos de entrenamiento declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Control de calidad visual en videojuegos de movimiento: el modelo analiza fotogramas con avatares superpuestos y verifica si la pose dibujada es anatomicamente correcta, detectando miembros extra o cruzados, como se documenta en la model card.
- Generacion de alt-text accesible: a partir de imagenes de producto o de interfaz, el modelo produce descripciones textuales que pueden integrarse en pipelines de accesibilidad web.
- Conversion de capturas de pantalla a codigo: el modelo lee una captura de interfaz y ayuda a reconstruir el marcado o los componentes correspondientes en un flujo de desarrollo local.
- Asistente de programacion en local para Apple Silicon: el modelo puede integrarse en herramientas de desarrollo que ejecutan inferencia on-device, sin enviar codigo a servicios externos, aprovechando su naturaleza agentica.
- Evaluacion de tareas de programacion en entornos aislados: gracias a su rendimiento en SWE-bench Verified (61,1 avg@3 segun el informe tecnico citado), es adecuado para experimentos de agentes de codigo sobre repositorios locales.
- Prototipado multimodal en investigacion: investigadores que necesitan un VLM de 9B en bf16 sin cuantizacion para medir el efecto de la precision completa en tareas de vision-lenguaje pueden usar esta version como referencia.
- Analisis de imagenes en flujos de ciberseguridad: el dominio de ciberseguridad presente en el entrenamiento permite tareas de revision de capturas y documentacion tecnica, aunque no se detallan capacidades especificas en la informacion disponible.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B (SFT) | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos proceden del informe tecnico de MiMo-V2.6 citado en la model card. Otras metricas del informe (MiMo Code, MiMo Visual Coding) corresponden a conjuntos de evaluacion internos de los autores y no a leaderboards externos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: en bf16, los pesos ocupan 18,8 GB, por lo que se necesita memoria unificada de al menos 24 GB en Apple Silicon para cargar el modelo con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior (esta version esta pensada para MLX y no para CUDA). No se proporcionan recomendaciones para A100, H100 o RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en equipos Apple con 24 GB o mas de memoria unificada; para maquinas de 16 GB existe la variante 8-bit y para 8 GB la variante 4-bit del mismo autor.
- Opciones de despliegue: mlx-vlm (libreria oficial de esta conversion); tambien existe un servidor local compatible con la API de Anthropic en el proyecto Claude Code Local del mismo autor. Otras opciones como vLLM, llama.cpp, Ollama o TGI no estan indicadas para esta version MLX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-bf16 (esta version) | 9,4B | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | Hugging Face, MLX |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9B (aproximado) | no disponible | SWE-bench Verified 61,1 (avg@3) | MIT | Hugging Face, checkpoint original |
| Qwen/Qwen3.5-9B | 9B (aproximado) | no disponible | SWE-bench Verified 60,0 (avg@3) | no disponible en la informacion | Hugging Face, base del modelo |
| divinetribe/MiMo-V2.6-9B-MLX-8bit | no disponible | no disponible | no disponible | MIT | Hugging Face, MLX, aproximadamente la mitad de tamano |
| divinetribe/MiMo-V2.6-9B-MLX-4bit | no disponible | no disponible | no disponible | MIT | Hugging Face, MLX, la mas pequena |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al derivar de Qwen3.5-9B y de datos generados por MiMo, puede heredar los sesgos de ambos.
- Riesgo de alucinacion: presente como en cualquier modelo de 9B; en el ejemplo de la model card el propio autor senala que la respuesta fue imperfecta (coloco los brazos abajo en lugar de en guardia), lo que ilustra el riesgo en tareas de evaluacion visual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada, por lo que deben verificarse antes de su uso en produccion.
- Restricciones de licencia: licencia MIT, que permite uso comercial; no obstante, conviene revisar las condiciones del checkpoint original y de Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- Dependencia de Apple Silicon: esta conversion esta pensada para MLX; no es directamente ejecutable en CUDA ni en CPU de forma nativa con este formato.
- Los datos de descargas y estrellas incluidos en la model card son cifras generadas dinamicamente por el autor y pueden no estar actualizadas.
- El rendimiento declarado en SWE-bench Verified procede del informe tecnico del modelo original, no de una evaluacion independiente de esta conversion MLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Variante 8-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-4bit
- Checkpoint original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Repositorios del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- Articulo tecnico citado: "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement", Xiaomi MiMo Team, 2026 (sin enlace disponible)
