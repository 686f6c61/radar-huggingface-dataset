# minpeter/koasr-stream-0.6b

## Resumen

KoASR-Stream-0.6B es un modelo de reconocimiento automático del habla (ASR) en coreano, especializado en streaming de baja latencia, desarrollado por el usuario minpeter como parte de la suite KoASR Commercial-Safe Korean ASR Suite. Se trata de un fine-tuning del modelo `nvidia/nemotron-3.5-asr-streaming-0.6b`, una arquitectura Cache-Aware FastConformer con aproximadamente 638 millones de parámetros, orientado a transcripción en tiempo real con puntuación nativa en coreano.

La relevancia del modelo radica en tres aspectos: ofrece latencia configurable en tiempo de ejecución (lookahead de 80 ms, 320 ms o 1120 ms), incorpora puntuación coreana nativa (punto, coma e interrogación) con un salto sustancial en F1 respecto a la versión sin puntuar, y distribuye pesos GGUF Q8_0 listos para ejecutar en CPU mediante transcribe.cpp, voxtype o Hex. Todo ello con datos de entrenamiento declarados como 100% commercial-safe, sin dependencia de AI Hub ni de material CC-BY-NC.

El modelo está pensado para aplicaciones de dictado en vivo, subtitulado y asistentes de voz en coreano, donde el compromiso entre latencia y precisión es crítico. La versión actual es `v3.1-punct` (diciembre de 2026) y mantiene los pesos previos sin puntuación accesibles mediante la etiqueta git `v2-r2-nopunct` para rollback.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-Aware FastConformer (NeMo), encoder con atención cache-aware para streaming |
| Parametros totales | 637.991.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Configurable en streaming: `att_context_size` `[56,13]` (1120 ms), `[56,3]` (320 ms), `[56,0]` (80 ms, sin lookahead) |
| Tipos de cuantizacion | Q8_0 (GGUF verificado); pesos safetensors en precisión original |
| Idiomas soportados | Coreano (ko) |
| Licencia | OpenMDW-1.1 (etiquetada como `other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (NeMo) y GGUF (Q8_0 y Q8_0-hex) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura FastConformer con atención cache-aware, heredada de `nvidia/nemotron-3.5-asr-streaming-0.6b`. Esta variante permite procesar audio de forma incremental manteniendo una caché de estados de atención, lo que habilita streaming real con distintos niveles de lookahead configurables en tiempo de ejecución sin reentrenar. El encoder consta de capas conformes con atención por bloques y el decoder es de tipo CTC/RNNT según la implementación NeMo subyacente.

El fine-tuning hacia coreano se realizó sobre datos declarados como 100% commercial-safe (0% AI Hub, 0% CC-BY-NC). La versión `v3.1-punct` introdujo la puntuación nativa mediante regularización L2-SP congelando 22 de las 24 capas del encoder, lo que permitió añadir puntuación con una deriva mínima de precisión (de 4.948% a 5.059% KoCER en el conjunto Gold de 16 kHz). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Reconocimiento automático del habla en coreano con streaming de baja latencia y lookahead configurable (80 ms, 320 ms, 1120 ms).
- Puntuación nativa en coreano: punto, coma e interrogación, con F1 de puntuación de hasta 83.99% en FLEURS.
- Ejecución en CPU mediante GGUF Q8_0 (751 MB) con velocidades de 5x a 10x en tiempo real según el clip.
- Compatibilidad con transcribe.cpp, voxtype y Hex (incluye variante Q8_0-hex con parche de código de idioma corto).
- Robustez ante ruido real (Google SVQ) y audio telefónico 8 kHz G.711 μ-law.
- No se documenta soporte de tool calling, agentes ni multimodalidad; es un modelo puramente ASR.
- Capacidad monolingüe: solo coreano.

## Casos de uso

- Subtitulado en vivo de reuniones y eventos en coreano: el modo de 320 ms permite generar subtítulos con latencia baja manteniendo una tasa de error de 5.383% en el conjunto Gold de 16 kHz, adecuada para lectura en tiempo real.
- Dictado por voz en aplicaciones de escritorio: los pesos GGUF Q8_0 ejecutables en CPU (5x-10x tiempo real) permiten integrar dictado coreano sin GPU dedicada, con puntuación automática que mejora la legibilidad del texto generado.
- Transcripción de llamadas telefónicas: el modelo mantiene 5.934% KoCER en audio telefónico 8 kHz μ-law, lo que lo hace apto para centros de contacto y análisis de calidad de conversaciones.
- Asistentes de voz embebidos: el modo de 80 ms sin lookahead posibilita respuestas casi instantáneas en dispositivos con recursos limitados, a costa de un ligero aumento del error (5.720% en Gold 16k).
- Anotación y accesibilidad: generación de transcripciones puntuadas para vídeos y pódcasts coreanos, con la ventaja de que la puntuación nativa reduce el post-procesado necesario.
- Investigación en ASR de streaming: la licencia OpenMDW-1.1 y los datos commercial-safe permiten usar el modelo como base para experimentos académicos y comerciales sin restricciones de procedencia de datos.

## Benchmarks y rendimiento

Resultados verificados sobre `TeamUNIVA/ko_asr_benchmarks` (1.395 clips) con métrica KoCER (menor es mejor) y F1 de puntuación FLEURS:

| Modelo y contexto | zeroth | common_voice_ko | fleurs_ko | Gold 16k | Gold 8k Tel | SVQ ruido real | F1 punt. (coma%) |
|---|---|---|---|---|---|---|---|
| koasr-stream-0.6b v3.1 (1120 ms) | 3.325% | 10.119% | 3.657% | 5.059% | 5.934% | 9.730% | 83.29% (13.35%) |
| koasr-stream-0.6b v3.1 (320 ms) | 3.542% | 10.884% | 3.812% | 5.383% | 6.316% | 10.753% | 83.99% (13.61%) |
| koasr-stream-0.6b v3.1 (80 ms) | 3.754% | 11.390% | 4.175% | 5.720% | 6.777% | 12.021% | 82.82% (13.87%) |
| koasr-stream-0.6b R2 sin puntuar (1120 ms) | 3.230% | 9.962% | 3.558% | 4.948% | 5.733% | 9.903% | 0.91% (0.26%) |
| nemotron-3.5-asr-streaming-0.6b base (1120 ms) | 13.702% | 29.391% | 14.195% | 17.606% | 17.986% | — | — |
| nemotron-3.5-asr-streaming-0.6b base (80 ms) | 14.525% | 34.132% | 15.229% | 19.436% | 20.619% | — | — |
| koasr-1.7b offline (referencia, Apache-2.0) | 1.478% | 6.525% | 1.559% | 2.705% | 3.884% | — | — |

Verificación en CPU con GGUF Q8_0: `voxtype` reporta `load=712 ms / run=528 ms` para un clip de 6,14 s y `load=706 ms / run=373 ms` para uno de 4,85 s.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 751 MB; en FP16 el modelo de 638 M parámetros requiere aproximadamente 1,3 GB. En GPU, la VRAM necesaria es modesta (2-4 GB incluyendo buffers de streaming).
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060/4060 en adelante ofrecen holgura. A100/H100 no son necesarias salvo para despliegues de alta concurrencia.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más, e incluso en CPU pura.
- Despliegue: transcribe.cpp (v0.5.2 verificado), voxtype, Hex; también es compatible con el ecosistema NeMo para pesos safetensors. No se documenta soporte de vLLM o TGI (no aplica a ASR).
- Latencia y throughput: 5x-10x tiempo real en CPU con 12 hilos según los clips verificados; en GPU se espera mucho mayor throughput, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto streaming | Gold 16k KoCER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| koasr-stream-0.6b v3.1 | 638 M | 80/320/1120 ms | 5.059% | OpenMDW-1.1 | HF + GGUF |
| nemotron-3.5-asr-streaming-0.6b base | 638 M | 80/320/1120 ms | 17.606% | según NVIDIA | HF |
| koasr-1.7b (offline) | ~1.700 M | no streaming | 2.705% | Apache-2.0 | HF |
| koasr-0.6b (offline) | ~600 M | no streaming | 3.88% (Gold) | no disponible en la información | HF |

El modelo ofrece un compromiso claro: mejor que su base NVIDIA en streaming (17.606% a 5.059% en Gold 16k), pero por detrás de las variantes offline de mayor tamaño en precisión pura. Su ventaja diferencial es la puntuación nativa y la ejecución en CPU.

## Limitaciones y advertencias

- Evaluación de interrogación limitada: el conjunto FLEURS coreano contiene solo una frase interrogativa de referencia, por lo que la métrica de `?` se basa en n=1 y no es representativa.
- Sesgo hacia el punto declarativo: en finales retóricos el modelo tiende a emitir `.` en lugar de `?`, más conservador de lo deseable.
- Solo coreano: no soporta code-switching coreano-inglés (para ello el autor recomienda `koasr-1.7b`).
- Alucinación en silencio: la model card no reporta la tasa de alucinación en silencio de esta variante; la versión offline 1.7B se promociona con 0.0%, pero no se confirma para este modelo.
- Deriva de precisión por la puntuación: la incorporación de puntuación añade +0.111 puntos porcentuales de KoCER respecto a la versión sin puntuar.
- Licencia OpenMDW-1.1: aunque se etiqueta como commercial-safe, conviene revisar los términos exactos antes de uso comercial en producción.
- Dependencia de herramientas específicas: los GGUF verificados están pensados para transcribe.cpp, voxtype y Hex; la variante `-hex` corrige un parche de código de idioma corto necesario en ese ecosistema.
- Sin datos de benchmarks en tareas distintas de ASR (no aplica a MMLU, HumanEval, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/minpeter/koasr-stream-0.6b
- Colección KoASR Commercial-Safe Korean ASR Suite: https://huggingface.co/collections/minpeter/koasr-commercial-safe-korean-asr-suite
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Modelo offline recomendado (mayor precisión): https://huggingface.co/minpeter/koasr-1.7b
- Modelo offline 0.6b: https://huggingface.co/minpeter/koasr-0.6b
- Pesos previos sin puntuación (rollback): https://huggingface.co/minpeter/koasr-stream-0.6b/tree/v2-r2-nopunct
- Dataset de benchmarks: https://huggingface.co/datasets/TeamUNIVA/ko_asr_benchmarks
