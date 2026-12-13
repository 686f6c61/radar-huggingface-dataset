# AmphionLive/AmphionLive-1.0-9B-FP8

## Resumen

AmphionLive-1.0-9B-FP8 es la version cuantizada en FP8 del modelo de interaccion por voz full-duplex AmphionLive-1.0-9B, desarrollado por el equipo AmphionLive. Se trata de un modelo audio-a-audio que procesa el audio entrante en tramas de 80 ms mientras sigue hablando, lo que permite conversaciones habladas naturales con solapamiento entre turnos, a diferencia de los pipelines clasicos de tipo escucha-espera-responde.

El modelo se apoya en un backbone de 9B parametros (8.953.803.264 parametros reales) derivado del Xiaomi MiMo-V2.6-Distill-Qwen-9B, organizado en tres etapas: Perception (encoder de audio en streaming), Thinker (razonamiento sobre el texto) y Talker (sintesis de voz). Esta release empaqueta unicamente los pesos del Thinker en FP8 E4M3FN, reduciendo los shards de 16,68 GiB en BF16 a 10,23 GiB, con el objetivo de permitir el despliegue en una sola GPU de 24 GiB.

Es relevante ahora porque demuestra que un agente conversacional de voz full-duplex de 9B puede servirse en hardware de gama alta consumer o en una A100 con un pico medido de 22,83 GiB, algo que la version BF16 no consigue en ese presupuesto de memoria. La licencia Apache 2.0 (con el backbone MiMo bajo MIT) facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de tres etapas (Perception encoder de audio en streaming, Thinker de 9B, Talker de sintesis de voz); backbone tipo Qwen (qwen3_5_text) derivado de Xiaomi MiMo-V2.6-Distill-Qwen-9B |
| Parametros totales | 8.953.803.264 (9B, segun safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con una escala FP32 por matriz (248 matrices de proyeccion); embeddings, cabeza de salida y pesos especificos de voz en precision original; existe variante MLX 4-bit del 9B |
| Idiomas soportados | no disponible (la model card lo describe como multilingue sin enumerar idiomas) |
| Licencia | Apache 2.0 (backbone Xiaomi MiMo y chat template bajo MIT) |
| Formato de pesos | safetensors (FP8); repo de 11,5 GB |

## Arquitectura y entrenamiento

AmphionLive-1.0 es un modelo de interaccion por voz full-duplex que procesa audio entrante en tramas de 80 ms mientras genera su propia respuesta hablada. La arquitectura se divide en tres etapas que se ejecutan sobre la misma GPU: Perception, que codifica el audio en streaming; Thinker, el backbone de 9B que razona sobre la representacion textual; y Talker, que sintetiza la voz mediante pasos ODE (10 pasos en la configuracion de prueba) y produce PCM a 48 kHz. El backbone del Thinker procede de Xiaomi MiMo-V2.6-Distill-Qwen-9B, por lo que hereda su plantilla de chat.

Esta release concreta es una cuantizacion post-entrenamiento: 248 matrices de proyeccion del Thinker se almacenan en FP8 E4M3FN con una escala FP32 cada una, mientras que embeddings, cabeza de salida y pesos especificos de voz conservan la precision del modelo fuente BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La model card menciona el dataset EmiliaDuplex como recurso asociado al proyecto. El despliegue se realiza mediante la integracion de AmphionLive en SGLang-Omni, con pesos FP8 weight-only y kernels Marlin en Ampere.

## Capacidades

- Interaccion por voz full-duplex: escucha y habla simultaneamente con tramas de audio de 80 ms, permitiendo solapamiento natural entre turnos.
- Razonamiento sobre preguntas habladas: en la prueba documentada responde correctamente a una pregunta aritmetica hablada ("dos mas tres son cinco").
- Sintesis de voz a 48 kHz como salida del Talker.
- Procesamiento audio-a-audio (pipeline_tag: audio-to-audio) sin necesidad de transcripcion intermedia explicita.
- Multilingue segun la model card (idiomas concretos no disponibles).
- Servicio en tiempo real mediante el endpoint `/v1/realtime` de SGLang-Omni, con endpoint de salud `/health`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente por voz: el modelo puede mantener conversaciones habladas con interrupciones y solapamiento gracias al procesamiento full-duplex en tramas de 80 ms, lo que se acerca mas a una llamada telefonica real que a un bot por turnos.
- Asistentes de voz en tiempo real para dispositivos: al caber en una GPU de 24 GiB, puede desplegarse en servidores con A100 o GPUs consumer de gama alta para asistentes de baja latencia.
- Respuesta a preguntas habladas simples: la prueba documentada (aritmetica hablada con respuesta de 1,92 s de PCM) muestra su idoneidad para consultas cortas con respuesta inmediata.
- Interaccion accesible: conversacion por voz natural para usuarios con dificultades de teclado o pantalla, aprovechando el solapamiento de turnos.
- Prototipado de agentes conversacionales de voz: la licencia Apache 2.0 y la integracion con SGLang-Omni permiten experimentar con un agente full-duplex sin coste de licencia.
- Demos y evaluacion de investigacion: el checkpoint FP8 facilita reproducir el sistema en una sola GPU, util para comparar latencia y calidad frente a la version BF16.
- Despliegue en Apple Silicon: existe un bundle MLX 4-bit del mismo 9B para entornos de desarrollo en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de memoria GPU:

| Configuracion | Memoria pico | Notas |
|---|---|---|
| Este checkpoint FP8, orden de etapas por defecto, 24 GiB disponibles | 22,83 GiB | 1.195 MiB libres en el pico; una sesion; A100-SXM4-80GB; Marlin weight-only FP8; 10 pasos ODE del Talker |
| Export BF16 cuantizado a FP8 durante la carga, 24 GiB disponibles | Out of memory al cargar el Thinker | Misma configuracion |
| Export BF16 cuantizado a FP8 durante la carga, A100 sin restriccion | 28,09 GiB | Misma configuracion |

La prueba prequantizada genero 1,92 s de PCM a 48 kHz para una pregunta aritmetica hablada de 3,33 s. No se han evaluado el computo FP8 nativo en otras arquitecturas, las llamadas concurrentes ni benchmarks de calidad mas amplios.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pico en la configuracion de una sesion con las tres etapas en la misma GPU; el repo pesa 11,5 GB pero el pico incluye encoder, Thinker, Talker y referencias de voz.
- GPU recomendadas: A100-SXM4-80GB (configuracion medida); cualquier GPU con al menos 24 GiB libres para una sesion.
- Cabe en GPU consumer: si, en modelos con 24 GiB o mas (por ejemplo, RTX 4090), siempre que se respete el presupuesto de 24 GiB y una sola sesion.
- Opciones de despliegue: SGLang-Omni con la integracion de AmphionLive (repositorio de acceso controlado, probado en el commit `a48a2b53db40fb77bf0d20a98ff03752a4e71fa3`); runtime Apple MLX para el bundle 4-bit; el servidor BF16 nativo usa otro loader.
- Latencia y throughput: la prueba devolvio 1,92 s de audio para una pregunta de 3,33 s; no hay datos de throughput ni de latencia con llamadas concurrentes.
- Notas de despliegue: `max_sessions: 1`, `quantization: fp8`, las tres etapas en GPU 0, timeout de arranque ampliado (`SGLANG_OMNI_STARTUP_TIMEOUT=2400`) por la compilacion de Marlin en el primer uso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 9B | no disponible | Si (tramas de 80 ms) | Apache 2.0 (backbone MIT) | Hugging Face, requiere integracion SGLang-Omni de acceso controlado |
| AmphionLive-1.0-9B (BF16) | 9B | no disponible | Si | Apache 2.0 (backbone MIT) | Hugging Face |
| AmphionLive-1.0-9B-MLX-4bit | 9B | no disponible | Si | Apache 2.0 (backbone MIT) | Hugging Face, orientado a Apple Silicon |

No se dispone en la informacion proporcionada de datos de benchmarks ni de modelos comparables de otros autores para una comparacion cuantitativa.

## Limitaciones y advertencias

- La evaluacion publicada cubre una sola utterance en Ampere; no hay datos sobre computo FP8 nativo en otras arquitecturas ni sobre llamadas concurrentes.
- La integracion de AmphionLive para SGLang-Omni esta en un repositorio de acceso controlado, lo que limita la reproducibilidad fuera del equipo autorizado.
- El despliegue requiere un export completo previo de SGLang-Omni (encoder en streaming, Talker y referencias de voz); este checkpoint solo contiene los pesos del Thinker.
- Solo se soporta una sesion por defecto (`max_sessions: 1`); no hay datos de escalado a multiples sesiones.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Idiomas soportados no enumerados; la model card solo indica "multilingue".
- La licencia Apache 2.0 aplica a las contribuciones de AmphionLive; el backbone Xiaomi MiMo y la plantilla de chat conservan terminos MIT, que deben respetarse.
- El primer arranque requiere compilacion de kernels Marlin en A100, con timeouts de hasta 2400 s.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Bundle Apple Silicon 4-bit: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Repositorio y documentacion: https://github.com/AmphionTeam/AmphionLive
- Pagina del proyecto: https://amphionlive.github.io/
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Todos los checkpoints: https://huggingface.co/AmphionLive
- Paper (arXiv 2612.13684): https://arxiv.org/abs/2612.13684
- Modelo fuente del backbone: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Demo en video: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
