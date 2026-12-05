# keptn/ornith-1.5-122b-fp8-dflash2

## Resumen

Ornith 1.5 122B es un modelo de lenguaje multimodal (texto e imagen) de tipo Mixture of Experts desarrollado por el equipo Ornith, construido sobre la arquitectura Qwen3.5. Esta ficha concreta, publicada por el usuario keptn, no es el modelo original en transformers, sino una empaquetadura optimizada para el motor de inferencia radiance sobre GPUs AMD RDNA4: combina los pesos del modelo base en FP8 con el drafter DFlash2 de decodificación especulativa en un único fichero `.rad` de 116,30 GiB.

La relevancia de esta variante es doble. Por un lado, demuestra un flujo de decodificación especulativa funcional en hardware AMD consumer y profesional (Radeon AI PRO R9700), un terreno tradicionalmente dominado por CUDA. Por otro, mantiene una fidelidad muy alta respecto al original en bf16: un KL medio de 0,0118 sobre MT-Bench y un 97,2% de coincidencia en el token top, con una penalización de perplejidad de solo ×1,003.

El modelo soporta 262.144 tokens de contexto, entradas de texto e imagen, modo de razonamiento (thinking) activable por petición y decodificación especulativa con 15 tokens de borrador por pasada. Requiere cuatro tarjetas de 32 GB, lo que lo sitúa en el segmento de despliegue multi-GPU más que en el de estación de trabajo única.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (base Qwen3.5), con torre de visión y drafter especulativo DFlash2 |
| Parametros totales | 122B (denominación del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Pesos FP8 (E4M3) con escala bf16 por bloque 128×128; activaciones FP8; lm_head FP8 con bloques 128×128; drafter en MXFP4 con cabeza de borrador de 2 bits; KV cache en FP8 |
| Idiomas soportados | no disponible |
| Licencia | MIT (pesos del modelo); Apache 2.0 (pesos del drafter DFlash2) |
| Formato de pesos | `.rad` (formato propietario del motor radiance), 116,30 GiB en un único fichero |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture of Experts heredado de Qwen3.5 (licencia Apache 2.0), al que el equipo Ornith añade una torre de visión para entradas image-text-to-text. El modelo incorpora un modo de razonamiento (thinking) que viene activado por defecto y puede desactivarse por petición mediante `chat_template_kwargs`. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica principal de este artefacto es la integración del drafter DFlash2 de incoai (método z-lab/dflash) dentro del mismo fichero que los pesos del modelo. El drafter consta de 6 capas y propone 15 tokens en una sola pasada, que el modelo principal verifica. Esta decodificación especulativa se configura automáticamente por radiance a partir del drafter, sin que el usuario deba fijar `--num-speculative-tokens`. La cuantización FP8 por bloques de 128×128 con escala bf16 preserva la calidad del original con una pérdida mínima, según las métricas de divergencia publicadas.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable o desactivable por petición.
- Comprensión de imágenes (image-text-to-text): la model card reporta evaluación sobre DocVQA y AI2D.
- Razonamiento y generación de código, con ajustes de muestreo recomendados específicos (`--temp 0.6 --presence-penalty 0`).
- Decodificación especulativa integrada mediante el drafter DFlash2, con 15 tokens de borrador por pasada.
- Soporte de contexto largo de hasta 262.144 tokens, compartido entre todas las secuencias.
- Procesamiento concurrente de hasta 8 secuencias (según la configuración de referencia).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de audio o vídeo: la model card menciona mediciones para codificadores de visión y audio, pero solo publica resultados de imagen; el soporte real de audio no está confirmado.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede procesar contratos, informes o expedientes de cientos de páginas combinando texto e imágenes dentro de su ventana de 262.144 tokens, lo que permite preguntas sobre tablas y figuras sin trocear el documento.
- Asistente de razonamiento técnico en modo thinking: para depuración de sistemas complejos o análisis de arquitectura, activando el modo de razonamiento por petición y desactivándolo en consultas simples para ahorrar latencia.
- Generación de código en pipelines internos: con los parámetros de muestreo de codificación (`--temp 0.6 --presence-penalty 0`) y decodificación especulativa, adecuado para autocompletado y revisión en entornos de integración continua.
- Procesamiento por lotes de documentación visual: clasificación y extracción de datos de formularios escaneados o capturas de interfaz, aprovechando la torre de visión y el throughput de 4 streams concurrentes.
- Despliegue soberano sobre hardware AMD: organizaciones que ya operan clústeres con Radeon AI PRO R9700 o GPUs RDNA4 pueden servir un modelo de 122B sin depender de CUDA, usando el contenedor oficial de radiance.
- Evaluación comparativa de cuantizaciones: el fichero incluye métricas de divergencia frente al bf16, útil para equipos que calibran el equilibrio calidad/velocidad antes de fijar una variante en producción.
- Investigación en decodificación especulativa: sirve como referencia reproducible de DFlash2 sobre un modelo grande, con cifras de decode y prefill publicadas.

## Benchmarks y rendimiento

Rendimiento de inferencia (Radeon AI PRO R9700 a 215 W, radiance 1.9.0, KV en FP8, 15 tokens de borrador, thinking desactivado, BetterBench 0.6.1, temperatura 0.7, mediana):

| Metrica | 1 tarjeta | 2 tarjetas | 4 tarjetas |
|---|---|---|---|
| Decode, un stream (tokens/s) | no cabe | no cabe | 183,2 |
| Prefill a 24k tokens (tokens/s) | no cabe | no cabe | 6.782 |
| 4 streams, total (tokens/s) | no cabe | no cabe | 190 |

Fidelidad respecto al original bf16 (80 preguntas MT-Bench, ambos turnos, 42.305 tokens de respuesta):

| Variante | KL medio | KL percentil 99 | Token top coincidente | Ratio de perplejidad |
|---|---|---|---|---|
| Este fichero (FP8 + DFlash2) | 0,0118 | 0,139 | 97,2% | ×1,003 |
| keptn/ornith-1.5-122b-fp8 | 0,0118 | 0,139 | 97,2% | ×1,003 |
| keptn/ornith-1.5-122b-w4a8 | 0,0174 | 0,222 | 96,4% | ×1,002 |
| keptn/ornith-1.5-122b-w4a8-dflash2 | 0,0174 | 0,222 | 96,4% | ×1,002 |

Fidelidad multimodal (greedy, thinking desactivado, 4 tarjetas, radiance 1.15.1):

| Entrada | Casos | Respuesta identica | KL medio | Token top coincidente |
|---|---|---|---|---|
| Imagenes (DocVQA y AI2D, seleccion fija) | 20 | 16/20 | 0,0328 | 91/95 |

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el fichero ocupa 116,30 GiB; requiere cuatro tarjetas de 32 GB (probado en Radeon AI PRO R9700) más un pool de host fijado de 3 GiB por tarjeta.
- No cabe en una ni en dos tarjetas: en dos tarjetas radiance 1.9.0 no dispone de kernel de atención para este modelo (16 cabezas de consulta por cabeza KV).
- GPUs recomendadas: Radeon AI PRO R9700 (RDNA4); no hay soporte documentado para GPUs NVIDIA en esta variante.
- Cabe en GPU consumer: no; requiere cuatro aceleradores de 32 GB.
- Despliegue: exclusivamente mediante el motor radiance, versiones 1.9.0 a 1.17.0 (radiance 2.0 no lee este fichero). Imagen Docker `stilldeadcode/radiance:1.17.0`.
- Configuración de referencia: `--tp 4 --p2p on --placement expert_tiered --host-pool-mib 3072 --vision-tower-placement ram --kv-cache-dtype fp8 --max-model-len 262144 --max-num-seqs 8 --max-num-batched-tokens 2048`.
- Capacidad de contexto total según número de secuencias: 524.320 tokens con 2 secuencias, 604.912 con 4 y 690.992 con 8, siempre en configuración de 4 tarjetas.
- Throughput y latencia: 183,2 tokens/s en decode de un stream y 6.782 tokens/s de prefill a 24k tokens en la configuración probada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| keptn/ornith-1.5-122b-fp8-dflash2 | 122B (MoE) | 262.144 | `.rad`, FP8 + drafter DFlash2 | MIT (modelo) / Apache 2.0 (drafter) | 4× RDNA4 32 GB |
| keptn/ornith-1.5-122b-fp8 | 122B (MoE) | 262.144 | `.rad`, FP8 | MIT | 4× RDNA4 32 GB |
| keptn/ornith-1.5-122b-w4a8 | 122B (MoE) | 262.144 | `.rad`, W4A8 | MIT | 4× RDNA4 32 GB |
| keptn/ornith-1.5-122b-w4a8-dflash2 | 122B (MoE) | 262.144 | `.rad`, W4A8 + drafter DFlash2 | MIT / Apache 2.0 | 4× RDNA4 32 GB |

Las alternativas comparables en la información disponible son las otras variantes de cuantización del mismo modelo publicadas por el mismo autor. La variante W4A8 ocupa presumiblemente menos espacio, pero presenta peor fidelidad (KL medio 0,0174 frente a 0,0118) y menor coincidencia en el token top (96,4% frente a 97,2%). No se dispone de comparación con modelos de otros fabricantes en la documentación proporcionada.

## Limitaciones y advertencias

- Requiere obligatoriamente cuatro tarjetas de 32 GB; no hay ruta de despliegue en una o dos GPUs.
- Dependencia total del motor radiance: no es utilizable con vLLM, llama.cpp, Ollama ni transformers. La horquilla de versiones compatibles es estrecha (1.9.0 a 1.17.0) y radiance 2.0 deja de leer el fichero.
- El formato `.rad` es propietario y no portable a otros runtimes.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de tasas de alucinación en la información disponible.
- Sesgos: no se documentan análisis de sesgo en la model card.
- Idiomas soportados: no especificados; el rendimiento multilingüe más allá del inglés no está verificado.
- La licencia MIT de los pesos del modelo permite uso comercial, pero el drafter se rige por Apache 2.0 y conviene revisar ambos ficheros de licencia (`LICENSE` y `LICENSE-DFlash2`) antes de redistribuir.
- La calidad multimodal está validada solo sobre 20 casos de DocVQA y AI2D, una muestra pequeña; la coincidencia exacta de respuesta fue de 16/20.
- El soporte de audio y vídeo no está confirmado pese a la mención de codificadores en la model card.
- La configuración de muestreo por defecto (`--temp 1.0 --top-p 0.95 --top-k 20 --presence-penalty 1.5`) difiere de la recomendada para código; usar los valores incorrectos degrada la calidad en tareas de programación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/ornith-1.5-122b-fp8-dflash2
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-122B
- Modelo base en FP8: https://huggingface.co/ornith-ai/Ornith-1.5-122B-FP8
- Drafter DFlash2: https://huggingface.co/incoai/Ornith-1.5-122B-DFlash2
- Repositorio del modelo Ornith: https://github.com/ornith-ai/Ornith-1
- Método DFlash: https://github.com/z-lab/dflash
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Guía Docker de radiance 1.17.0: https://codeberg.org/StillDeadcode/radiance/src/tag/v1.17.0/docs/DOCKER.md#run-it
- Dataset MT-Bench: https://huggingface.co/datasets/lmsys/mt_bench_human_judgments
- Variante FP8 sin drafter: https://huggingface.co/keptn/ornith-1.5-122b-fp8
- Variante W4A8: https://huggingface.co/keptn/ornith-1.5-122b-w4a8
- Variante W4A8 con drafter: https://huggingface.co/keptn/ornith-1.5-122b-w4a8-dflash2
