# AmphionLive/AmphionLive-1.0-9B-FP8

## Resumen

AmphionLive-1.0-9B-FP8 es la version cuantizada en FP8 del modelo de interaccion por voz full-duplex AmphionLive-1.0-9B, desarrollado por el equipo AmphionLive. Se trata de un modelo de habla conversacional que procesa audio entrante en tramas de 80 ms mientras sigue hablando, lo que permite interacciones naturales con solapamiento entre escucha y respuesta, a diferencia de los pipelines turn-based clasicos.

El modelo se construye sobre un backbone de 9B (Xiaomi MiMo, con licencia MIT) e integra tres etapas: un encoder de streaming (Perception), un nucleo de razonamiento lingüistico (Thinker, de 8.953.803.264 parametros) y un modulo de sintesis de voz (Talker) con decodificacion ODE. Esta release concreta empaqueta el Thinker en FP8 (E4M3FN), reduciendo los shards de 16,68 GiB en BF16 a 10,23 GiB, con el objetivo de habilitar el servicio en una unica GPU de 24 GiB.

Es relevante ahora porque demuestra que un agente de voz full-duplex de 9B puede servirse en hardware consumer de gama alta (24 GiB) con un pico medido de 22,83 GiB, algo que la version BF16 no consigue sin cuantizacion en carga. La licencia es Apache 2.0 para las contribuciones propias, con la salvedad de que el backbone MiMo conserva su licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone transformer (Xiaomi MiMo) con pipeline de tres etapas: Perception (encoder de streaming), Thinker (LLM) y Talker (sintesis de voz con ODE); tipo de modulo `qwen3_5_text` |
| Parametros totales | 8.953.803.264 (Thinker de 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3FN con una escala FP32 por matriz (248 matrices de proyeccion cuantizadas); embeddings, output head y pesos especificos de habla en precision original; pesos BF16 disponibles en el checkpoint base |
| Idiomas soportados | no disponible (la model card lo describe como multilingue, sin listar idiomas) |
| Licencia | Apache 2.0 (contribuciones AmphionLive); backbone MiMo y plantilla de chat bajo MIT |
| Formato de pesos | safetensors; tamano del repo 11,5 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de agente de voz full-duplex con procesamiento por tramas de 80 ms. La pila se divide en tres etapas que se ejecutan sobre la misma GPU: Perception (encoder de audio en streaming), Thinker (el LLM de 9B que razona y genera la respuesta) y Talker (sintesis de voz con decodificacion ODE, 10 pasos en la prueba reportada). El Thinker se apoya en el backbone Xiaomi MiMo-V2.6-Distill-Qwen-9B, un modelo de la familia Qwen destilado por Xiaomi.

En esta release FP8, las 248 matrices de proyeccion del Thinker se almacenan como E4M3FN con una escala FP32 cada una, mientras que los embeddings, la cabeza de salida y los pesos especificos de habla mantienen su precision de origen. El checkpoint se sirve mediante la integracion de AmphionLive para SGLang-Omni con Marlin weight-only FP8. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset (mas alla de la mencion al dataset EmiliaDuplex) ni si hubo RLHF o DPO.

## Capacidades

- Interaccion por voz full-duplex: procesa audio entrante en tramas de 80 ms mientras genera respuesta hablada, permitiendo solapamiento entre escucha y habla.
- Razonamiento y respuesta conversacional: la prueba reportada resuelve una pregunta aritmetica hablada ("dos mas tres") y devuelve la respuesta hablada correcta.
- Sintesis de voz integrada: genera PCM a 48 kHz mediante el modulo Talker (10 pasos ODE en la configuracion medida).
- Multilingue: la model card lo describe como modelo multilingue de interaccion por voz, aunque no se listan idiomas concretos.
- Servicio en tiempo real: expone `/v1/realtime` y `/health` a traves de SGLang-Omni con `--enable-realtime`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-step: no disponible en la informacion proporcionada.
- Capacidades de vision o audio mas alla del habla: no disponible.

## Casos de uso

- Asistentes de voz en tiempo real: el modelo puede mantener conversaciones habladas con interrupciones y solapamiento gracias al procesamiento en tramas de 80 ms, adecuado para interfaces de voz de baja latencia.
- Atencion al cliente telefonica: el pipeline full-duplex permite gestionar dialogos con turnos solapados y respuestas habladas, con despliegue en una sola GPU de 24 GiB.
- Agentes de voz en dispositivos de borde con GPU consumer: al caber en 24 GiB con pico de 22,83 GiB, es viable en estaciones de trabajo con una RTX 4090 o similar (sujeto a validacion, ya que la prueba se hizo en A100).
- Investigacion en interaccion hablada: el modelo y el dataset EmiliaDuplex permiten experimentar con agentes de voz full-duplex y comparar con pipelines turn-based.
- Prototipado de asistentes conversacionales multilingues: la naturaleza multilingue declarada lo hace util para demos de voz en varios idiomas, aunque los idiomas concretos no estan documentados.
- Servicio de voz en produccion con SGLang-Omni: la integracion con `sgl-omni serve --enable-realtime` y el endpoint `/v1/realtime` facilitan el despliegue como servicio HTTP de voz.
- Evaluacion de cuantizacion FP8 para habla: sirve como referencia para medir el impacto de FP8 en calidad y memoria en pipelines de voz de tres etapas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta mediciones de memoria GPU:

| Configuracion | Memoria pico | Notas |
|---|---|---|
| Este checkpoint FP8, orden de etapas por defecto, 24 GiB disponibles | 22,83 GiB (1.195 MiB libres en el pico) | Una sesion, A100-SXM4-80GB, Marlin weight-only FP8, 10 pasos ODE del Talker |
| Export BF16 cuantizado a FP8 durante la carga, 24 GiB disponibles | Out of memory al cargar el Thinker | Misma prueba |
| Export BF16 cuantizado a FP8 durante la carga, A100 sin restriccion | 28,09 GiB | Misma prueba |

En la prueba FP8, una pregunta aritmetica hablada de 3,33 segundos genero la respuesta "Two plus three equals five"; el servidor devolvio 1,92 segundos de PCM a 48 kHz y completo la respuesta. No se reportan metricas de latencia por token, throughput ni calidad de sintesis.

## Requisitos de hardware

- VRAM estimada: 22,83 GiB de pico en la configuracion medida (una sesion, tres etapas en la misma GPU, 10 pasos ODE del Talker) con 24 GiB disponibles.
- GPU recomendadas: A100-SXM4-80GB es la plataforma validada; el objetivo de diseno es una unica GPU de 24 GiB (por ejemplo, RTX 4090 o L4/A10 de 24 GiB), aunque la model card advierte que el computo FP8 nativo en otras arquitecturas esta pendiente de evaluacion.
- Cabe en GPU consumer: si, en principio en GPUs de 24 GiB, pero la validacion publicada es solo en Ampere (A100). La compilacion Marlin en primer uso requiere un timeout de arranque ampliado (`SGLANG_OMNI_STARTUP_TIMEOUT=2400`).
- Opciones de despliegue: SGLang-Omni con la integracion de AmphionLive (repositorio con acceso controlado, probado en el commit `a48a2b53db40fb77bf0d20a98ff03752a4e71fa3`); el servidor BF16 nativo y el runtime Apple MLX usan cargadores distintos.
- Latencia y throughput: no disponibles de forma sistemica; solo se reporta una respuesta de 1,92 s de PCM a 48 kHz para una pregunta de 3,33 s en una unica llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AmphionLive-1.0-9B-FP8 | 8,95B (Thinker) | no disponible | Si (tramas de 80 ms) | Apache 2.0 + MIT (backbone) | Hugging Face, integracion SGLang-Omni con acceso controlado |
| AmphionLive-1.0-9B (BF16) | 8,95B (Thinker) | no disponible | Si | Apache 2.0 + MIT | Hugging Face |
| AmphionLive-1.0-9B-MLX-4bit | 8,95B (Thinker) | no disponible | Si | Apache 2.0 + MIT | Hugging Face (Apple Silicon) |
| Xiaomi MiMo-V2.6-Distill-Qwen-9B | 9B | no disponible | No (backbone de texto) | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de voz full-duplex en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion de memoria y latencia se limita a una unica llamada en una A100-SXM4-80GB; el computo FP8 nativo en otras arquitecturas, las llamadas concurrentes y los benchmarks de calidad estan pendientes de evaluacion.
- La integracion de AmphionLive para SGLang-Omni usada en la prueba esta en un repositorio con acceso controlado; el despliegue requiere acceso a esa integracion y a un export completo de 9B de SGLang-Omni con encoder, Talker y referencias de voz.
- El script de preparacion reutiliza los assets locales por symlink; ambos directorios deben permanecer disponibles durante toda la vida del servicio.
- El checkpoint FP8 requiere repackaging de pesos y compilacion de kernels en el primer uso, lo que alarga el arranque (timeout recomendado de 2400 s).
- No se documentan sesgos conocidos, riesgo de alucinacion, limitaciones de contexto ni idiomas concretos.
- Licencia: las contribuciones de AmphionLive son Apache 2.0, pero el backbone Xiaomi MiMo y la plantilla de chat conservan MIT; conviene revisar ambos ficheros de licencia antes de uso comercial.
- El modelo esta disenado para interaccion por voz full-duplex; no se documentan capacidades de tool calling ni de agentes multi-step.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-FP8
- Modelo base BF16: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B
- Bundle Apple Silicon: https://huggingface.co/AmphionLive/AmphionLive-1.0-9B-MLX-4bit
- Talker compartido: https://huggingface.co/AmphionLive/AmphionLive-1.0-Talker
- Repositorio y documentacion: https://github.com/AmphionTeam/AmphionLive
- Dataset EmiliaDuplex: https://huggingface.co/datasets/AmphionLive/EmiliaDuplex
- Paper: https://arxiv.org/abs/2612.13684
- Paper en Hugging Face: https://huggingface.co/papers/2612.13684
- Backbone Xiaomi MiMo: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Video demo: https://github.com/user-attachments/assets/015eff0a-51cc-449b-afa2-a86dda7dd1e7?raw=1
