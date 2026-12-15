# AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark

## Resumen

DeepSeek-V4.1-Flash-1214 IQ2_XXS + Vision + DSpark es una cuantización comunitaria del modelo multimodal `deepseek-ai/DeepSeek-V4.1-Flash-1214`, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance sobre GPUs AMD RDNA4 con ROCm. El autor, AustinM731, aplica cuantización extrema de 2 bits (`IQ2_XXS`) a los expertos enrutados del modelo MoE, manteniendo en BF16 la torre de visión y en `IQ4_NL` el borrador especulativo DSpark y la tabla Engram.

El paquete ocupa 259,46 GiB y está diseñado para servir el modelo en 4× AMD Radeon AI PRO R9700 (128 GiB de VRAM) con tensor parallelism TP4 y decodificación especulativa de 5 tokens. Su relevancia radica en hacer viable un modelo MoE multimodal de gran tamaño en hardware AMD consumer/prosumer mediante cuantización agresiva y offload selectivo de componentes (tabla Engram en disco, torre de visión en RAM).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados) + torre de visión + drafter especulativo DSpark + tabla Engram |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 524.288 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantización | IQ2_XXS (expertos enrutados), IQ4_NL (DSpark y Engram), Q6_K / Q5_K (trunk de atención), BF16/F32 (visión, routers, norms) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | contenedor `.rad` (radiance), 259,46 GiB |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de DeepSeek con 40 capas y 384 expertos enrutados por capa, más un trunk de atención de alta precisión (Q6_K en capas 0–26, Q5_K en 27–39). Esta cuantización conserva en BF16/F32 la torre de visión y el aligner 3×3, los routers (incluidos los 43 `glm_router.correction_vl` para enrutamiento multimodal), las normas y los módulos mHC. Los expertos enrutados se cuantizan de forma uniforme a `IQ2_XXS` con imatrix ponderada (calibrada con `Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF` y fusionada con `imatrix_merge.py` para 160 entradas `gate_up`), lo que supone unos 130,5 GiB.

Incluye dos componentes adicionales: un drafter especulativo DSpark de 5 tokens (capas 40–42, expertos enrutados en `IQ4_NL`, 7,12 GiB) para decodificación especulativa, y una tabla Engram (`per_layer_token_embd.weight`, capas 1 y 14) en `IQ4_NL` de 103 GiB que se transmite desde NVMe mediante `ngram-placement: disk` sin consumir VRAM ni RAM. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Procesamiento de imágenes mediante torre de visión en BF16 con aligner 3×3.
- Decodificación especulativa con DSpark (hasta 5 tokens por paso).
- Soporte de tool calling DSML y razonamiento con etiquetas think (según la plantilla de chat de DeepSeek-V4.1).
- Enrutamiento multimodal específico mediante routers `correction_vl`.
- Memoria de n-gramas (Engram) transmitida desde disco para contexto largo.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas y contexto de hasta 524.288 tokens, adecuado para soporte técnico que requiere interpretar capturas o documentos.
- Generación de código en producción: el soporte de tool calling DSML permite integrarlo en pipelines de CI/CD para revisión, edición de ficheros y generación de JSON estructurado; los benchmarks del autor muestran 105–130 t/s en tareas de código y JSON con DSpark.
- Edición de ficheros automatizada: con 121 t/s en `file_edit` y decodificación especulativa, es viable para agentes que aplican parches sobre repositorios.
- Análisis de documentos extensos con imágenes: la ventana de 524.288 tokens y la torre de visión permiten procesar informes largos con figuras en una sola pasada.
- Razonamiento matemático asistido: 124 t/s en `math` con DSpark lo hace apto para tutores o verificadores de problemas paso a paso.
- Resumen de corpus largos: 111 t/s en `summarization` y prefill de ~2.300 t/s permiten resumir documentos de decenas de miles de tokens con latencia controlada.
- Despliegue en hardware AMD: caso de uso específico para entornos ROCm/RDNA4 donde no hay GPUs NVIDIA disponibles, aprovechando el contenedor `.rad` y el motor radiance.

## Benchmarks y rendimiento

Datos medidos por el autor con BetterBench 0.6.1 en 4× R9700 (TP4, KV en fp8, `max-model-len: 524288`):

| Categoría | Sin especulación (k=0) | DSpark k=5 | Ganancia |
|---|---:|---:|---|
| chat | 71,4 t/s | 96,6 t/s | +34,61% |
| code | 71,4 t/s | 105,1 t/s | +51,15% |
| file_edit | 71,7 t/s | 121,3 t/s | +72,88% |
| json | 71,7 t/s | 130,1 t/s | +81,13% |
| math | 71,7 t/s | 124,2 t/s | +70,88% |
| prose | 72,1 t/s | 76,9 t/s | +15,47% |
| reasoning | 72,2 t/s | 81,1 t/s | +18,04% |
| summarization | 71,5 t/s | 111,4 t/s | +60,05% |
| Combinado | 71,8 t/s | 102,1 t/s | +42,2% |

Concurrencia (48 peticiones por nivel, `max-num-seqs: 4`): a c1 el agregado con DSpark es 95,5 t/s frente a 69,6 sin especulación; a c4 y c8 la versión sin especulación supera en agregado (159,9 y 155,8 t/s frente a 126,7 y 125,9 t/s). Prefill: ~2.684 t/s a 2K y ~2.256 t/s a 64K, con TTFT de 568 ms a 2K y 20,9 s a 64K.

## Requisitos de hardware

- VRAM: el contenedor pesa 259,46 GiB; el despliegue de referencia usa 4× 32 GiB (128 GiB totales) con `expert_tiered`, 107 GiB de RAM de host y la tabla Engram (103 GiB) en disco.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (RDNA4, 32 GiB cada una) con ROCm; no hay datos para GPUs NVIDIA.
- GPU consumer: no cabe en una única GPU consumer; requiere configuración multi-GPU con al menos ~128 GiB de VRAM agregada más offload a RAM/disco.
- Despliegue: exclusivamente mediante el motor radiance (`stilldeadcode/radiance:2.9.0`, imagen `radiance:2.9.0`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; actualización p50 ~29 ms y p99 ~36,5 ms en decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible | Hugging Face |
| Esta cuantización (IQ2_XXS + Vision + DSpark) | no disponible | 524.288 (configurado) | MIT | Hugging Face, motor radiance |
| DeepSeek-V4.1-Flash-1214-GGUF (Xylolabs) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización a 2 bits (`IQ2_XXS`) de los expertos enrutados puede degradar la calidad respecto al modelo base; no se publican evaluaciones de precisión.
- Solo funciona con el motor radiance 2.9.0 sobre ROCm/RDNA4; no es portable a otros runtimes.
- La plantilla de chat original es incompatible con el motor minja de radiance; es necesario montar la plantilla incluida y usar `override-chat-template`.
- La tabla Engram requiere almacenamiento NVMe rápido (103 GiB en disco) y su latencia puede afectar a cargas con mucho uso de n-gramas.
- La decodificación especulativa DSpark reduce el rendimiento agregado en concurrencia alta (c4/c8), por lo que conviene desactivarla en escenarios de muchas peticiones simultáneas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia MIT permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/AustinM731/deepseek-v4.1-flash-1214-iq2xxs-vision-dspark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
- Calibración imatrix: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-GGUF
- BetterBench: https://github.com/GGZ14/BetterBench
