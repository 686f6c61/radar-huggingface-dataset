# keptn/qwen4-35b-a3b-exl3

## Resumen

Qwen4-35B-A3B KTQ-v1 es una cuantización de alta precisión del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario keptn para el motor de inferencia Radiance 2.5.0. Se distribuye en contenedores propietarios `.rad` con el formato EXL3-V3 (codebook `mad`, tasas fraccionarias de 1/4 de paso) y mezcla de bits por capa, optimizada mediante asignación de error coseno por capa (`direct_cos`) sobre una escalera de 10 niveles entre K4.0 y K6.5. El modelo base es un MoE multimodal con visión y vídeo, y esta versión conserva íntegramente la torre de visión y vídeo en BF16 (27 bloques), además de integrar un drafter especulativo DFlash2 en i8.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible comprimir un MoE multimodal de 35B con pérdida mínima de calidad (delta KL de +0.0023 frente a BF16 en el tier de máxima calidad); por otro, permite ejecutar el modelo completo en una única GPU de 32 GiB con contexto de hasta 250 000 tokens, o en 24 GiB en el tier más agresivo. El repositorio ocupa 140.7 GB e incluye tres tiers de cuantización con tamaños de fichero entre 40.86 y 46.48 GiB.

No se dispone de información sobre el número de parámetros activos, la longitud de contexto nativa del modelo base ni los idiomas soportados en la información proporcionada; los datos disponibles se centran en el proceso de cuantización y en las métricas de fidelidad respecto al modelo BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (texto + visión + vídeo) con atención QSA/GDN; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según nomenclatura del modelo base; no confirmado en la información disponible) |
| Parametros activos | no disponible (MoE, A3B sugiere ~3B activos, pero no confirmado) |
| Longitud de contexto | no disponible en la model card; el tier m600 soporta ~250k KV en 32 GiB y 2.5x 1M KV en 2x 32 GiB |
| Tipos de cuantizacion | EXL3-V3 mixed-bit KTQ-v1 (K4.0 a K6.5); tres tiers: m600 (6.000 bpw routed / 6.021 trunk), m525 (5.250 / 5.302), m450 (4.500 / 4.584); PLE en FP8 E4M3; drafter DFlash2 en i8 + u2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` (Radiance 2.5.0, EXL3-V3); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal con soporte de visión y vídeo, según los tags de la model card. Esta cuantización no modifica la arquitectura, sino que comprime los pesos: la torre de visión y vídeo se mantiene en BF16 completa (27 bloques, patch embedding, merger y soporte temporal de vídeo), mientras que el trunk de texto se cuantiza con EXL3-V3 en bits mixtos. La atención QSA/GDN y los expertos compartidos se fijan en K6.5 en las 40 capas, y la capa `output.weight` se mantiene en K8.0 para preservar el rerank en GPU.

La innovación técnica principal es la asignación de bits por capa basada en error coseno (`direct_cos`) sobre una escalera de 10 niveles (K4.0 a K6.5), lo que permite que las capas sensibles conserven más precisión. Además, se integra un drafter especulativo DFlash2 (RadixArk/Qwen4-35B-A3B-Dflash2) con lineales i8 simétricos `fwht128` y cabeza de draft u2, profundidad nativa 7. El embedding por capa (PLE) se almacena en FP8 E4M3 con `scale_value=0.005126953125` (19.07 GiB), diseñado para colocarse en RAM mediante `ngram-placement: ram`. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento multi-dominio (código, matemáticas, ciencia, chat), según los benchmarks de evaluación del autor.
- Procesamiento de imágenes: torre de visión completa en BF16 con 27 bloques, patch embedding y merger.
- Procesamiento de vídeo: soporte temporal de vídeo integrado en la torre de visión.
- Decodificación especulativa nativa mediante el drafter DFlash2 integrado (profundidad 7, lineales i8).
- Soporte de tool calling y function calling (el corpus de evaluación incluye la categoría "tools").
- Capacidades multilingües (el corpus de evaluación incluye la categoría "multilingual"), aunque no se detallan los idiomas.
- Contexto largo: el tier m600 permite hasta ~250k tokens de KV en 32 GiB y 2.5x 1M en 2x 32 GiB.
- Etiquetas think: no se mencionan en la model card; no confirmado.

## Casos de uso

- Asistente multimodal en producción con presupuesto de una sola GPU: el tier m525 (22.14 GiB de trunk) cabe en una RTX 5090 o A6000 de 32 GiB y permite ~480k tokens de KV, suficiente para conversaciones multi-turno con imágenes intercaladas.
- Análisis de vídeo en local: la torre de visión y vídeo en BF16 permite procesar clips con resolución temporal sin degradación por cuantización, adecuado para monitorización o resumen automático de vídeo.
- Generación de código asistida con tool calling: el modelo puede integrarse en pipelines de CI/CD para revisión de parches y generación de tests, aprovechando el formato Radiance y el drafter especulativo para reducir latencia.
- Despliegue en estación de trabajo de 24 GiB: el tier m450 (19.32 GiB de trunk) permite ejecutar el modelo completo en una RTX 4090 con ~780k tokens de KV, útil para prototipado e investigación sin clúster.
- Evaluación de cuantizaciones: los tres tiers con métricas KL y Top-1 publicadas permiten a investigadores comparar el impacto de la compresión en tareas de código, matemáticas y razonamiento.
- Servicio de atención al cliente con contexto largo: el tier m600 en 2x 32 GiB ofrece 2.5x 1M tokens de KV, adecuado para historiales de conversación extensos con documentos adjuntos.
- Investigación en decodificación especulativa: el drafter DFlash2 integrado sirve como banco de pruebas para medir aceleración en MoE multimodales.

## Benchmarks y rendimiento

El autor publica dos evaluaciones comparativas frente a BF16 y cuantizaciones de referencia (IQ8R, IQ4R-v4). Se reproducen los datos principales.

Multi-dominio `eval160_v2` (204 288 posiciones, 155 documentos):

| Modelo | Fichero GiB | Trunk VRAM | KV | KL medio | Delta vs BF16 | Top-1 | Delta Top-1 | PPL ratio |
|---|---:|---:|---|---:|---:|---:|---:|---:|
| BF16 (Radiance) | 105.85 | 59.84 (TP2) | bf16 | 0.01364 | 0.00000 | 95.65% | 0.00% | 0.9996x |
| IQ8R (ref, TP2) | 54.53 | 33.78 (TP2) | bf16 | 0.01507 | +0.00143 | 95.34% | -0.31% | 0.9998x |
| ktq-v1-m600 | 46.48 | 24.95 | i8 | 0.01576 | +0.00212 | 95.24% | -0.41% | 0.9995x |
| ktq-v1-m525 | 43.67 | 22.14 | i8 | 0.01782 | +0.00418 | 94.98% | -0.67% | 0.9992x |
| ktq-v1-m450 | 40.86 | 19.32 | i8 | 0.02205 | +0.00841 | 94.47% | -1.18% | 0.9990x |
| IQ4R-v4 (ref) | 40.50 | ~21.5 | bf16 | 0.02945 | +0.01581 | 93.61% | -2.04% | 1.0000x |

Wikitext-2 (`wiki.test.raw`, 488 chunks, 296 565 posiciones):

| Modelo | Fichero GiB | Trunk VRAM | KV | KL medio | Top-1 | Delta Top-1 | PPL (cand/ref) | PPL ratio |
|---|---:|---:|---|---:|---:|---:|---|---:|
| BF16 (referencia) | 105.85 | 59.84 (TP2) | bf16 | 0.00000 | 100.00% | 0.00% | 8.3837 / 8.3837 | 1.0000x |
| IQ8R (ref, TP2) | 54.53 | 33.78 (TP2) | bf16 | 0.02876 | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla wikitext-2 para los tiers ktq-v1 y para IQ4R-v4 están truncados en la información proporcionada; no se reproducen para no inventar cifras. En la evaluación multi-dominio, los tres tiers ktq-v1 superan a IQ4R-v4 en KL medio y Top-1 con tamaños de fichero comparables o menores.

## Requisitos de hardware

- VRAM de inferencia (solo pesos en GPU, trunk): 24.95 GiB (m600), 22.14 GiB (m525), 19.32 GiB (m450); añadir la torre de visión y el drafter DFlash2 (26.77, 23.98 y 20.79 GiB respectivamente según el autor).
- El PLE en FP8 (19.07 GiB) está diseñado para residir en RAM (`ngram-placement: ram`), no en VRAM.
- GPU recomendadas: 1x 32 GiB (A100 40GB, RTX 5090, A6000 Ada) para m600 y m525; 1x 24 GiB (RTX 4090) para m450 en configuración ajustada; 2x 32 GiB para contextos de 1M–3M tokens de KV.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GiB) con el tier m450; en RTX 5090 (32 GiB) con m525 y m600.
- Opciones de despliegue: exclusivamente Radiance 2.5.0 con el plugin `radiance-exl3-oot` (`exl3-2.5.0-r0.5.1` o superior). No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el drafter DFlash2 integrado está pensado para reducir latencia mediante decodificación especulativa, pero el autor no publica cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktq-v1-m600 (este) | 35B (MoE) | no disponible (KV hasta 250k en 32 GiB) | `.rad` (Radiance) | Apache 2.0 | Hugging Face, 0 descargas |
| IQ8R (referencia del autor) | 35B (MoE) | no disponible | Radiance | no disponible | referencia interna del benchmark |
| IQ4R-v4 (referencia del autor) | 35B (MoE) | no disponible | Radiance | no disponible | referencia interna del benchmark |
| Qwen/Qwen4-35B-A3B (BF16) | 35B (MoE) | no disponible | safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las referencias incluidas por el autor en sus benchmarks, ya que no se dispone de información sobre otros modelos de la misma categoría en el material proporcionado. Frente a IQ8R, el tier m600 ocupa 7.6 GiB menos de VRAM de trunk con un delta KL de +0.0007; frente a IQ4R-v4, ocupa 2.2 GiB menos con un delta KL de -0.0074 (mejor).

## Limitaciones y advertencias

- Formato propietario: los contenedores `.rad` solo funcionan con Radiance 2.5.0 y el plugin `radiance-exl3-oot`; no hay conversión a GGUF ni safetensors documentada.
- Ecosistema muy reducido: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Dependencia de una revisión concreta del modelo base (`849378c8db0d4537b7c6731738147378729d8920`); cambios en el modelo base pueden invalidar la cuantización.
- El PLE requiere 19.07 GiB de RAM adicionales fuera de la VRAM; en sistemas con poca RAM el rendimiento puede degradarse.
- Riesgo de alucinación y sesgos del modelo base: no evaluados en la model card, que solo mide fidelidad de cuantización (KL, Top-1, PPL), no calidad cualitativa.
- Idiomas soportados no documentados; el corpus de evaluación incluye una categoría multilingüe pero sin detalle.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo cuantizado en producción.
- Los benchmarks publicados son de fidelidad respecto a BF16, no de rendimiento absoluto en tareas (MMLU, HumanEval, GSM8K); no se han publicado resultados de benchmarks estándar en la información disponible.
- El tier m450 en 24 GiB se describe como "tight" por el propio autor; puede requerir ajustes de offload.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Radiance 2.5.0: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-exl3-oot: https://codeberg.org/keptn42/radiance-exl3-oot
