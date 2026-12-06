# keptn/ornith-1.5-122b-fp8

## Resumen

Ornith 1.5 122B FP8 es una cuantización en FP8 del modelo multimodal de razonamiento Ornith 1.5 122B, desarrollado por el equipo Ornith y construido sobre Qwen3.5 (licencia Apache 2.0). Se trata de un modelo de mezcla de expertos (MoE) con 122.000 millones de parámetros totales y 10.000 millones activos, capaz de procesar texto e imágenes y de mantener razonamiento multi-paso con una ventana de contexto de 262.144 tokens. La versión que nos ocupa no es un checkpoint genérico de Hugging Face, sino un empaquetado específico de 118,00 GiB en un único fichero `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4.

La relevancia de este artefacto es doble. Por un lado, demuestra que es posible servir un MoE de 122B en FP8 sobre hardware AMD de consumo profesional mediante cuatro tarjetas de 32 GB (probado en Radeon AI PRO R9700), algo que hasta hace poco quedaba restringido a clústeres NVIDIA. Por otro, incorpora decodificación especulativa nativa aprovechando la propia cabeza MTP del modelo con 3 tokens de borrador, lo que eleva el throughput de decodificación a 165,1 tokens por segundo en un solo stream y 241 tokens por segundo agregados con 4 streams.

El modelo está pensado para desarrolladores que ya operan infraestructura AMD y necesitan un modelo de razonamiento y visión de gran tamaño con contexto largo, sin renunciar a la fidelidad respecto al original en bf16: la divergencia medida en MT-Bench es de 0,0118 de KL medio y un 97,2% de coincidencia en el token top-1 respecto al checkpoint bf16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, base Qwen3.5, con cabeza MTP para decodificación especulativa y torre de visión |
| Parametros totales | 122.000 millones (122B) |
| Parametros activos | 10.000 millones (10B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (E4M3) con una escala bf16 por bloque de 128×128; activaciones FP8; lm_head FP8 con bloques 128×128; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada del modelo base Ornith 1.5 122B) |
| Formato de pesos | Fichero único `.rad` de 118,00 GiB para el motor radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Ornith 1.5 122B es un transformer de mezcla de expertos construido sobre Qwen3.5, con 122B parámetros totales de los que 10B se activan por token. Incorpora una cabeza MTP (multi-token prediction) que el motor radiance explota para decodificación especulativa con 3 tokens de borrador, y una torre de visión que permite entrada image-text-to-text. El contexto nativo alcanza 262.144 tokens, gestionado con KV cache en FP8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en la información proporcionada. La model card únicamente indica que el modelo base es de ornith-ai, que se construye sobre Qwen3.5 (Apache 2.0) y que esta variante FP8 aplica una segunda ronda de redondeo de los pesos de release en bloques de 128×128. La cuantización mantiene activaciones en FP8 y una escala bf16 por bloque, lo que limita la pérdida de calidad: el KL medio frente al bf16 original es de 0,0118 en MT-Bench.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo "thinking" activado por defecto y desactivable por petición mediante `chat_template_kwargs`.
- Procesamiento de imágenes (pipeline image-text-to-text), con torre de visión que puede ubicarse en RAM del host mediante `--vision-tower-placement ram`.
- Razonamiento sobre documentos e infografías: evaluado en DocVQA y AI2D con 16 de 20 respuestas idénticas al bf16 original.
- Decodificación especulativa nativa mediante la cabeza MTP del propio modelo (3 tokens de borrador).
- Soporte de contexto largo de hasta 262.144 tokens, útil para conversaciones multi-turno y análisis de documentos extensos.
- Configuración de sampling específica para código (`--temp 0.6 --presence-penalty 0`), lo que sugiere capacidades de generación de código.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Razonamiento sobre documentos largos con imágenes: el modelo acepta texto e imagen y mantiene 262.144 tokens de contexto, lo que permite analizar informes escaneados, contratos con anexos gráficos o documentación técnica completa en una sola pasada.
- Asistente de análisis de infografías y diagramas: gracias a la torre de visión y a su rendimiento en AI2D (16 de 20 respuestas idénticas al bf16), es adecuado para extraer conclusiones de gráficos y esquemas en flujos de investigación.
- Generación de código asistida con sampling ajustado: la configuración recomendada para código (`--temp 0.6 --presence-penalty 0`) permite integrarlo en asistentes de desarrollo que requieran respuestas deterministas y precisas.
- Despliegue on-premise sobre hardware AMD: al ejecutarse en cuatro Radeon AI PRO R9700 con radiance, encaja en entornos que ya han invertido en infraestructura RDNA4 y necesitan un modelo de 122B sin depender de NVIDIA.
- Servicio de inferencia multi-stream: con 241 tokens/s agregados en 4 streams y 8 secuencias máximas, es viable como backend de un servicio interno de chat con varios usuarios concurrentes.
- Razonamiento profundo con thinking mode: para tareas que requieren cadenas de razonamiento largas (más de 32k tokens de salida en casos difíciles), el modo thinking por defecto permite abordar problemas complejos de matemáticas o lógica.
- Evaluación comparativa de cuantizaciones: el fichero incluye métricas KL frente al bf16, lo que lo convierte en una referencia útil para equipos que estudien el impacto de FP8 frente a W4A8 en modelos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona métricas de fidelidad y velocidad:

| Metrica | Resultado |
|---|---|
| KL medio vs bf16 (MT-Bench, 42.305 tokens) | 0,0118 |
| KL percentil 99 vs bf16 | 0,139 |
| Coincidencia token top-1 | 97,2% |
| Ratio de perplejidad vs bf16 | ×1,003 |
| Casos idénticos en visión (DocVQA + AI2D, 20 casos) | 16/20 |
| KL medio en visión | 0,0328 |
| Coincidencia token top-1 en visión | 91/95 |

| Rendimiento (Radeon AI PRO R9700, 215 W, radiance 1.9.0) | 4 tarjetas |
|---|---|
| Decodificación, un stream (tokens/s) | 165,1 |
| Prefill a 24k tokens (tokens/s) | 7.020 |
| 4 streams, total (tokens/s) | 241 |

## Requisitos de hardware

- VRAM: el fichero de pesos ocupa 118,00 GiB, por lo que requiere cuatro tarjetas de 32 GB (probado en Radeon AI PRO R9700). No cabe en una ni en dos tarjetas con radiance 1.9.0.
- Pool de host: 3 GiB por tarjeta fijados en memoria del host (`--host-pool-mib 3072`), además de los pesos que llenan las tarjetas.
- GPUs recomendadas: cuatro AMD Radeon AI PRO R9700 (RDNA4). No se documenta soporte para A100, H100 ni RTX 4090 en esta información.
- Consumer GPU: no cabe en ninguna GPU de consumo individual; requiere cuatro tarjetas de 32 GB.
- Despliegue: exclusivamente mediante el motor radiance (versiones 1.9.0 a 1.17.0; radiance 2.0 no lee este fichero), con imagen Docker `stilldeadcode/radiance:1.17.0`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Memoria de contexto: con `--max-model-len 262144` y KV FP8, el pool soporta 524.352 tokens con 2 secuencias, 1.048.720 con 4 secuencias y 614.208 con 8 secuencias (siempre en 4 tarjetas).
- Latencia y throughput: 165,1 tokens/s en decodificación de un stream, 7.020 tokens/s de prefill a 24k y 241 tokens/s agregados con 4 streams.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| keptn/ornith-1.5-122b-fp8 (este) | 122B totales / 10B activos | 262.144 | `.rad` FP8 | MIT | 4× AMD 32 GB |
| keptn/ornith-1.5-122b-fp8-dflash2 | 122B totales / 10B activos | 262.144 | `.rad` FP8 | MIT | 4× AMD 32 GB |
| keptn/ornith-1.5-122b-w4a8 | 122B totales / 10B activos | 262.144 | `.rad` W4A8 | MIT | 4× AMD 32 GB |
| keptn/ornith-1.5-122b-w4a8-dflash2 | 122B totales / 10B activos | 262.144 | `.rad` W4A8 | MIT | 4× AMD 32 GB |
| ornith-ai/Ornith-1.5-122B (bf16) | 122B totales / 10B activos | 262.144 | safetensors bf16 | MIT | no disponible |

Las variantes `dflash2` presentan idénticas métricas de fidelidad (KL 0,0118, 97,2% top-1) que este fichero, mientras que las W4A8 empeoran ligeramente (KL 0,0174, 96,4% top-1). No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Requiere cuatro tarjetas de 32 GB: en dos tarjetas radiance 1.9.0 no dispone de kernel de atención para este modelo (16 cabezas de query por cabeza KV).
- El fichero solo es legible por radiance 1.9.0 a 1.17.0; radiance 2.0 no lo lee.
- Los pesos FP8 de release se redondean una segunda vez en bloques, lo que introduce una pérdida adicional respecto al bf16 original.
- Con thinking activado, las tareas difíciles pueden necesitar más de 32k tokens de salida, lo que consume contexto y aumenta la latencia.
- La torre de visión, si se mantiene en GPU, compite por VRAM; la configuración probada la ubica en RAM del host.
- No se han publicado datos sobre sesgos, tasas de alucinación ni cobertura idiomática; la lista de idiomas no está disponible.
- La licencia MIT permite uso comercial, pero conviene verificar el fichero `LICENSE` del repositorio ornith-ai/Ornith-1 por si hubiera condiciones adicionales del modelo base.
- Al ser un empaquetado específico para un motor propietario (radiance), no es portable a otros runtimes sin reconversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/ornith-1.5-122b-fp8
- Modelo base bf16: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Modelo base FP8 de ornith-ai: https://huggingface.co/ornith-ai/Ornith-1.5-122B-FP8
- Variante dflash2: https://huggingface.co/keptn/ornith-1.5-122b-fp8-dflash2
- Variante W4A8: https://huggingface.co/keptn/ornith-1.5-122b-w4a8
- Variante W4A8 dflash2: https://huggingface.co/keptn/ornith-1.5-122b-w4a8-dflash2
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance 1.17.0: https://codeberg.org/StillDeadcode/radiance/src/tag/v1.17.0/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
