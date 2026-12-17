# divinetribe/MiMo-V2.6-9B-MLX-8bit

## Resumen

MiMo-V2.6-9B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, publicada por el usuario divinetribe. El modelo original es un checkpoint de 9,4B parametros desarrollado por el equipo MiMo de Xiaomi, obtenido mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo que cubren programacion, tareas de agente generales, programacion visual y ciberseguridad. Esta version concreta preserva intacta la torre de vision y anade pesos MLX de 8 bits (8,864 bits por peso, grupo de cuantizacion de tamano 64) para ejecutarse en Apple Silicon con la libreria mlx-vlm.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal (image-text-to-text) con capacidades agenticas y de codigo en equipos Apple con 16 GB de memoria unificada, a costa de aproximadamente la mitad del tamano del checkpoint bf16. El modelo base declara 61,1 puntos (avg@3) en SWE-bench Verified, por delante de los 60,0 de su base Qwen3.5-9B, lo que lo situa como una opcion competitiva para agentes de programacion locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration: torre de vision qwen3_5_vision + decodificador de texto qwen3_5_text |
| Parametros totales | 9,4B (modelo base); tamano del repo 10,4 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX, 8,864 bits por peso, group size 64, dos shards (9,7 GB) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8-bit); repo de 10,4 GB en dos shards |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3.5 multimodal: un codificador de vision (qwen3_5_vision) que alimenta a un decodificador de texto (qwen3_5_text). El checkpoint original MiMo-V2.6-Distill-Qwen-9B se construye por ajuste supervisado de Qwen3.5-9B sobre datos generados por MiMo, abarcando programacion, tareas de agente generales, programacion visual y ciberseguridad. El informe tecnico de MiMo-V2.6 se titula "MiMo-V2.6: Scaling Reinforcement Learning Towards Self-Improvement" (Xiaomi MiMo Team, 2026).

Esta version concreta no introduce cambios de arquitectura ni de entrenamiento: la unica transformacion es la cuantizacion a 8 bits en MLX con la torre de vision intacta. Segun la model card, la cuantizacion conserva la calidad percibida en la prueba de vision realizada (respuesta identica a la del build bf16). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento general.
- Generacion de codigo y tareas de programacion, con enfasis en tareas agenticas.
- Comprension de imagenes (image-text-to-text): lectura de capturas de pantalla, generacion de texto alternativo para imagenes de producto e interfaz, y control de calidad visual (por ejemplo, verificacion de posturas humanas).
- Soporte de tool calling y function calling segun los tags de la model card ("agentic", "code").
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Audio: no disponible.

## Casos de uso

- Agente de programacion local: el modelo puntua 61,1 en SWE-bench Verified y soporta tool calling, por lo que puede resolver issues reales de GitHub ejecutandose en local con mlx-vlm sobre Apple Silicon, sin enviar codigo a la nube.
- Generacion de texto alternativo para imagenes de producto e interfaz: la torre de vision intacta permite describir imagenes en pipelines de accesibilidad o catalogos de e-commerce.
- Lectura de capturas de pantalla a codigo: el modelo puede convertir una captura de interfaz en codigo fuente, util en prototipado rapido y migracion de disenos.
- Control de calidad visual en tiempo real: la model card documenta un caso de verificacion de posturas humanas en un juego de movimiento (deteccion de extremidades extra o incorrectas), aplicable a sistemas de vision por computador con validacion semantica.
- Asistente de ciberseguridad: el entrenamiento del modelo incluye tareas de ciberseguridad, adecuado para analisis de codigo y revision de configuraciones en entornos locales.
- Automatizacion de tareas de agente en escritorio: integrado en el proyecto Claude Code Local, puede ejecutar tareas de agente 100 % en dispositivo mediante un servidor local compatible con la API de Anthropic.
- Analisis de documentos con imagenes: combinacion de lectura de imagenes y razonamiento de texto para extraer y resumir informacion de capturas o diagramas.

## Benchmarks y rendimiento

| Benchmark | MiMo-V2.6-Distill-Qwen-9B | Qwen3.5-9B (base) |
|---|---|---|
| SWE-bench Verified (avg@3) | 61,1 | 60,0 |

Los datos provienen del informe tecnico de MiMo-V2.6 citado en la model card. Otras metricas del informe (MiMo Code, MiMo Visual Coding) son conjuntos de evaluacion internos de los autores y no se presentan como leaderboards externos. La model card advierte de que estas puntuaciones corresponden al modelo original y que cabe esperar un pequeno efecto de la cuantizacion sobre las puntuaciones exactas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,7 GB de pesos en 8-bit (dos shards); el repo ocupa 10,4 GB. La model card indica que esta pensado para equipos de 16 GB.
- GPU recomendadas: Apple Silicon con MLX (mlx-vlm). No se mencionan GPU NVIDIA en la informacion disponible.
- Cabe en consumer GPU: si, en equipos Apple con 16 GB de memoria unificada; la version bf16 es la de calidad completa y requiere mas memoria.
- Opciones de despliegue: mlx-vlm (libreria principal), servidor local compatible con la API de Anthropic del proyecto Claude Code Local. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SWE-bench Verified | Licencia | Formato |
|---|---|---|---|---|---|
| MiMo-V2.6-9B-MLX-8bit (esta ficha) | 9,4B | no disponible | 61,1 (modelo base, avg@3) | MIT | MLX 8-bit safetensors |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | 61,1 (avg@3) | MIT | safetensors (original) |
| Qwen/Qwen3.5-9B | 9B | no disponible | 60,0 (avg@3) | no disponible en la informacion | safetensors |
| divinetribe/MiMo-V2.6-9B-MLX-bf16 | 9,4B | no disponible | 61,1 (modelo base) | MIT | MLX bf16 safetensors |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta explicitamente; como modelo de lenguaje generativo, existe riesgo en tareas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles; no se recomienda asumir cobertura multilingue sin verificacion.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; el modelo base tambien es MIT.
- Caveat de cuantizacion: la model card advierte de que cabe esperar un pequeno efecto de la cuantizacion 8-bit sobre las puntuaciones exactas; para calidad maxima recomienda el build bf16.
- Plataforma: los pesos son MLX, especificos de Apple Silicon; no son directamente utilizables en GPU NVIDIA u otros entornos sin conversion.
- La model card incluye estadisticas de descargas y estrellas de GitHub del autor; no son datos verificables de rendimiento del modelo.
- El modelo esta disenado para ejecutarse con mlx-vlm; el uso de otras librerias no esta documentado.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-8bit
- Modelo base original: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Organizacion Xiaomi MiMo: https://huggingface.co/XiaomiMiMo
- Base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Version bf16 MLX: https://huggingface.co/divinetribe/MiMo-V2.6-9B-MLX-bf16
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Proyecto Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Leaderboard Agent-12: https://nicedreamzapp.github.io/agent12/
- SWE-bench: https://www.swebench.com/
- GitHub del autor: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
