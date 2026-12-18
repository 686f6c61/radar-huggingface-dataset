# FRSilos/Qwen4BF16

## Resumen

FRSilos/Qwen4BF16 es una redistribución del checkpoint multimodal Qwen4-35B-A3B de Qwen (Alibaba) con el adaptador LoRA de AtomicChat (versión "Uncensored 1.8") fusionado a escala 1.8 y serializado en BF16. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con capacidad image-text-to-text, pensado para ejecutar conversaciones multimodales (texto e imagen) en entornos locales o autoalojados.

El checkpoint resultante ocupa 113,7 GB repartidos en 33 shards de safetensors y declara 56.823.261.843 parámetros totales en los metadatos del Hub, lo que refleja el tamaño completo del modelo MoE (incluyendo expertos) en lugar de los parámetros activos por token. La operación de fusión se acumuló en FP32 y se redondeó a BF16, dejando los 1.344 tensores no modificados (torre de visión y tensores MTP incluidos) byte a byte idénticos al original.

Su relevancia radica en ofrecer una variante sin censura del modelo base, con licencia Apache 2.0 y pesos abiertos listos para `transformers`, verificada mediante pruebas de fidelidad de fusión (divergencia KL media de 0,101478 nats frente a la aplicación del adaptador en inferencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) multimodal, con torre de visión y tensores MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub) |
| Parametros activos | no disponible (la nomenclatura del base, 35B-A3B, sugiere ~35B totales y ~3B activos, pero no se detalla en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (este repo); el proyecto AtomicChat publica además FP8 y NVFP4 en GGUF |
| Idiomas soportados | no disponible (las pruebas de validación usan inglés y ruso) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B (revisión 849378c), un transformer MoE multimodal de Qwen con pipeline `image-text-to-text`. Sobre ese checkpoint se aplica el adaptador LoRA de AtomicChat "Qwen4-35B-A3B-Uncensored" (SHA-256 `d9f44af775ba702c6f4ca89febedff25b2823865fab25c85a33622df9ffc9042`) con coeficiente de escala 1.8, acumulando la actualización en FP32 y redondeando el resultado a BF16. No se dispone de datos sobre el número de tokens de entrenamiento del base ni sobre el proceso de alineación (RLHF/DPO) del adaptador.

La verificación publicada cubre la fidelidad de la fusión: en tres prompts cortos en inglés y ruso (98 posiciones con tokens de plantilla), el checkpoint fusionado y el base con el adaptador aplicado en inferencia coinciden en el token top-1 en el 89,8% de las posiciones, con KL media de 0,101478 nats y máxima de 2,19608; la elección del siguiente token al final de cada prompt coincide. Además, aplicar el adaptador en memoria GPU y redondear a BF16 produce logits bit a bit idénticos a cargar el checkpoint serializado en las 98 posiciones. Los 1.344 tensores no tocados son byte a byte idénticos al origen.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto (pipeline `image-text-to-text`).
- Razonamiento y conversación multi-turno mediante plantilla de chat (`apply_chat_template`), con modo de pensamiento opcional controlable mediante `enable_thinking`.
- Capacidad de "uncensoring": el adaptador de AtomicChat relaja las restricciones de contenido del modelo base.
- Soporte de inferencia con `AutoModelForImageTextToText` y `AutoProcessor` de `transformers` (probado con Transformers 5.26.0 y PyTorch 2.7.0).
- Compatibilidad declarada con endpoints (`endpoints_compatible` en los tags del Hub).
- Tool calling, function calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal local: el modelo acepta imágenes y texto y genera respuestas, por lo que puede usarse como asistente de escritorio o servidor interno que responde preguntas sobre capturas, diagramas o fotos sin depender de APIs externas.
- Análisis de documentos con imágenes: extracción de información de facturas, formularios o gráficos combinando la torre de visión con el razonamiento del MoE, en un despliegue autoalojado con licencia Apache 2.0.
- Investigación sobre alineación y censura: al ser una variante "uncensored" verificada contra el base, sirve para estudios comparativos de comportamiento entre el modelo original y el adaptado, con métricas de fidelidad de fusión ya publicadas.
- Generación de código y texto técnico en inglés y ruso: las pruebas de validación del autor usan ambos idiomas, lo que respalda su uso en flujos de trabajo bilingües en esos idiomas.
- Despliegue en clústeres de GPU de gama alta: con 113,7 GB en BF16, encaja en configuraciones de dos H100 80 GB (entorno de pruebas declarado) para servir inferencia por lotes o investigación interna.
- Evaluación de cuantizaciones: el proyecto AtomicChat publica BF16, FP8 y NVFP4, lo que permite comparar precisión y rendimiento de distintas cuantizaciones sobre el mismo checkpoint base en pipelines de evaluación.
- Base para fine-tuning posterior: al estar en safetensors y con licencia Apache 2.0, puede usarse como punto de partida para ajustes específicos de dominio con `transformers` y Accelerate.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son las métricas de verificación de la fusión descritas en la sección de arquitectura (coincidencia top-1 del 89,8%, KL media de 0,101478 nats, KL máxima de 2,19608 en 98 posiciones).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~114 GB de pesos, más overhead de activaciones y KV cache; el autor lo probó en dos NVIDIA H100 80 GB.
- GPU recomendadas: 2x H100 80 GB (configuración verificada); en una sola GPU de 80 GB no cabe en BF16 sin cuantizar.
- Cabe en GPU de consumo: no en BF16; las variantes FP8 y NVFP4 publicadas por AtomicChat reducen el requisito, pero no se detallan sus tamaños exactos en esta ficha.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText`, `device_map="balanced"`, `attn_implementation="eager"` y `experts_implementation="eager"` (configuración de referencia del autor); el proyecto AtomicChat distribuye GGUF en BF16, FP8 y NVFP4 para otros runtimes.
- Dependencias declaradas: Transformers 5.26.0, PyTorch 2.7.0, Accelerate, Torchvision, Pillow, tiktoken, blobfile y xgrammar.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| FRSilos/Qwen4BF16 (este) | 56,8B totales (MoE) | no disponible | Apache 2.0 | safetensors BF16 | Base Qwen4-35B-A3B + LoRA AtomicChat 1.8 |
| Qwen/Qwen4-35B-A3B | ~35B (MoE, A3B) | no disponible | no disponible en esta ficha | safetensors | Modelo base oficial de Qwen |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | no disponible | no disponible | no disponible en esta ficha | GGUF (BF16, FP8, NVFP4) | Mismo adaptador, distribuido en GGUF |

No se dispone de datos de benchmarks ni de contexto para establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- El adaptador "uncensored" relaja las restricciones de contenido del modelo base; en producción implica riesgo de generar contenido inapropiado o no conforme a políticas, y requiere filtros o moderación adicional.
- Riesgo de alucinación inherente a los modelos generativos; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Idiomas soportados no declarados; las únicas pruebas publicadas cubren inglés y ruso, por lo que el rendimiento en castellano no está verificado.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en conversaciones largas.
- Requiere hardware de gama alta (2x H100 80 GB en BF16) y dependencias muy específicas (Transformers 5.26.0, PyTorch 2.7.0); versiones distintas pueden no funcionar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad de usuarios que valide su uso en producción.
- Aunque la licencia es Apache 2.0, el modelo base y el adaptador provienen de terceros; conviene revisar las condiciones de Qwen y de AtomicChat antes de un uso comercial.
- La verificación de fidelidad se limita a 98 posiciones de tres prompts cortos; no cubre capacidades multimodales ni tareas complejas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/FRSilos/Qwen4BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B (revisión 849378c: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920)
- Repositorio GGUF de AtomicChat: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Adaptador LoRA: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF/blob/ba0c5c9d155d34392e68273e50d182deee651f1d/Qwen4-35B-A3B-Uncensored-LoRA.gguf
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Sitio de Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- X (Twitter): https://x.com/atomic_chat_hq
