# Jugan1996/DeepSeek-V4.1-Flash-1214-WarpBit-v0.7-T2.0

## Resumen

DeepSeek-V4.1-Flash-1214-WarpBit-v0.7-T2.0 es una cuantización de 2 bits por peso (2,0031 b/w) del modelo base DeepSeek-V4.1-Flash-1214 (763B parámetros, arquitectura MoE de 40 capas y 288 expertos), publicada por el usuario Jugan1996 sobre el runtime WarpBit v0.7 de Lishu-Technologies. El objetivo es reducir el peso del backbone en GPU de 276,1 GiB (formato nativo MXFP4+MXFP8) a 134,80 GiB, y trasladar la memoria Engram de 204B de 188,8 GiB a 97,28 GiB en INT4-G64 mapeada en `/dev/shm` de CPU, sin ocupar VRAM.

La cuantización es data-free y el checkpoint se distribuye en safetensors con licencia MIT, aunque el runtime necesario (WarpBit v0.7) tiene licencia AGPL-3.0 con opción comercial. La relevancia práctica es que permite ejecutar un modelo MoE de 763B en clústeres multi-GPU moderados (2x80/96 GiB, 4x48 GiB u 8x64 GiB) y en aceleradores domésticos (Hygon DCU, Huawei Ascend, MetaX, Iluvatar, Moore Threads, Enflame), algo inviable con el formato nativo.

El checkpoint tiene un problema conocido: falta el tensor `layers.29.ffn.experts.w3.f2_sc_row` (1,77 MiB de 232,09 GiB), omitido en un límite de reanudación durante la conversión; el runtime aplica un fallback determinista de escala de fila por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), 40 capas, 288 expertos |
| Parametros totales | 763B (backbone) + 204B (Engram) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | WarpBit v0.7 T2.0: 2,0031 b/w @ K=5120, 2,0104 b/w @ K=1536; Engram en INT4-G64 |
| Idiomas soportados | no disponible (la model card muestra salidas en inglés, chino y Python) |
| Licencia | MIT (pesos); runtime AGPL-3.0 / comercial |
| Formato de pesos | safetensors (249,2 GB de repo) |
| Modelo base | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
| Huella GPU | 134,80 GiB (sin KV cache ni activaciones) |
| Huella CPU (Engram) | 97,28 GiB en `/dev/shm` mmap, 0 GiB VRAM |
| RAM de host requerida | >= 110 GiB para `/dev/shm` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 288 expertos y un módulo Engram de 204B parámetros. La cuantización WarpBit v0.7 T2.0 es data-free (no requiere calibración con dataset) y comprime el backbone a ~2 bits por peso, mientras que el Engram se almacena en INT4 con grupo de 64 y se mapea en memoria de CPU vía `/dev/shm`, liberando por completo la VRAM para esa parte.

El runtime WarpBit v0.7 implementa kernels de expert parallelism (`warpbit.v7_ep`) con soporte para CUDA, ROCm/HIP y pilas nativas de aceleradores domésticos (Ascend C, MACA, MUSA, Triton-GCU). Los checkpoints son agnósticos al hardware: los mismos pesos cuantizados se ejecutan sin recuantizar en distintas plataformas (verificado con Qwen3-8B WT2, delta de PPL < 0,003 entre MetaX, Moore Threads, Enflame y NVIDIA). No se dispone de información sobre datos de entrenamiento, RLHF/DPO ni innovaciones del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`).
- Generación de código: la model card muestra una implementación correcta de Fibonacci en Python.
- Razonamiento técnico en inglés y chino (ejemplos de explicación de MoE en ambos idiomas).
- Salidas coherentes verificadas en 8x Hygon DCU con 0 NaN.
- Capacidades multilingües: no disponibles de forma explícita; solo se evidencian inglés y chino.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Inferencia de un MoE de 763B en clústeres pequeños: con 134,80 GiB de pesos, el modelo cabe en 2x80/96 GiB o 4x48 GiB, permitiendo servir un modelo de frontera sin acceso a nodos de 8xH100.
- Despliegue en aceleradores domésticos: los checkpoints WarpBit son agnósticos al hardware, por lo que el mismo checkpoint se ejecuta en Hygon DCU, Huawei Ascend 910B2, MetaX C550, Iluvatar BI-V150, Moore Threads MTT S4000 o Enflame S60 sin recuantizar.
- Servicio de alta concurrencia: en 8x DCU con `EP=8`, el decode escala de 16,89 tok/s (B=1) a 160,82 tok/s (B=128), lo que lo hace apto para cargas batch con muchas peticiones simultáneas.
- Co-servicio de dos modelos de frontera: con topología `DP2xEP4` se ejecutan dos réplicas de 763B (1,526T en total) o se co-sirve DeepSeek-V4.1-Flash junto con GLM-5.3 328B en el mismo nodo de 8 DCU.
- Investigación en cuantización de bajo bit: el checkpoint sirve como referencia reproducible de cuantización data-free a ~2 b/w con métricas publicadas (PPL WikiText-2 = 4,5309).
- Generación de código y asistencia técnica en entornos con restricciones de hardware: el modelo produce código Python y explicaciones técnicas coherentes con 0 NaN en pruebas en vivo.

## Benchmarks y rendimiento

| Metrica | Upstream nativo (MXFP4+MXFP8) | WarpBit v0.7 T2.0 |
|---|---|---|
| WikiText-2 Test PPL (no estándar: 16.352 tok, ctx=512) | No medido localmente (>480 GiB requeridos) | 4,5309 (0 NaN, 8x DCU EP=8) |
| Pesos backbone en GPU | 276,1 GiB | 134,80 GiB |
| Engram (204B) | 188,8 GiB | 97,28 GiB INT4-G64 en CPU (0 GiB VRAM) |
| Decode 8x DCU EP=8, B=1 | — | 16,89 tok/s GPU / 15,72 E2E (IQR 0,06) |
| Decode 8x DCU EP=8, B=32 | — | 114,29 tok/s (+76,6%) |
| Decode 8x DCU EP=8, B=128 | — | 160,82 tok/s GPU / 157,87 E2E |
| Decode 8x DCU DP2xEP4, B=1/réplica | — | 15,57 tok/s GPU / 15,19 E2E (IQR 0,01) |
| Decode 8x DCU DP2xEP4, 128 usuarios | — | 212,73 tok/s GPU / 210,30 E2E |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 134,80 GiB para pesos GPU, más KV cache y activaciones. Una GPU de 141 GB solo ofrece ~131,3 GiB utilizables, por lo que no cabe en una sola tarjeta.
- Configuraciones mínimas: 2x80 GiB (160 GiB+), 2x96 GiB, 4x48 GiB u 8x64 GiB.
- RAM de host: >= 110 GiB para el mmap de `/dev/shm` del Engram en CPU.
- GPU recomendadas: NVIDIA A100/H100 80 GiB en pares, AMD MI300X o similares de 96 GiB, Hygon DCU BW de 64 GiB en nodos de 8.
- Consumer GPU: no cabe en tarjetas de consumo (RTX 4090 de 24 GiB).
- Despliegue: runtime WarpBit v0.7 con kernels EP (`warpbit.v7_ep`) para CUDA, ROCm/HIP y pilas nativas domésticas. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 15,72–157,87 tok/s E2E en 8x DCU según batch y topología (ver tabla de benchmarks).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Huella GPU | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (nativo) | 763B + 204B Engram | no disponible | 276,1 GiB + 188,8 GiB Engram | MIT | Requiere >480 GiB para medir PPL localmente |
| DeepSeek-V4.1-Flash-1214-WarpBit v0.7 T2.0 | 763B + 204B Engram | no disponible | 134,80 GiB + 97,28 GiB CPU | MIT (pesos) / AGPL-3.0 (runtime) | Cuantización 2 b/w data-free |
| Qwen3-8B (referencia de compatibilidad WarpBit) | 8B | no disponible | no disponible | no disponible | Usado para validar delta de PPL < 0,003 entre plataformas |
| GLM-5.3 328B | 328B | no disponible | no disponible | no disponible | Co-sirve junto a DeepSeek-V4.1 en 8x DCU |

## Limitaciones y advertencias

- Checkpoint incompleto: falta `layers.29.ffn.experts.w3.f2_sc_row` (1,77 MiB de 232,09 GiB); el runtime aplica un fallback determinista de mediana por experto, pero el shard se corregirá en una actualización posterior.
- No cabe en una sola GPU de 141 GB (134,80 GiB > 131,3 GiB utilizables); requiere sharding multi-GPU.
- Requiere >= 110 GiB de RAM de host para el Engram en `/dev/shm`.
- El runtime completo de 40 capas para GPUs NVIDIA/AMD en la edición open source necesita un loader personalizado; el pipeline E2E completo está verificado en la edición comercial de clúster (8x Hygon DCU).
- Licencia dual: pesos MIT, pero el runtime WarpBit es AGPL-3.0 con licencia comercial separada; el uso en producción puede requerir la edición comercial.
- La PPL publicada (4,5309) se midió con una configuración no estándar (16.352 tokens, contexto 512), por lo que no es directamente comparable con evaluaciones estándar.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Idiomas soportados no declarados; solo se evidencian inglés y chino.
- Longitud de contexto no disponible.
- Solo 75 descargas y 0 likes en el momento de la consulta; el modelo es reciente (creado el 16-12-2026) y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/DeepSeek-V4.1-Flash-1214-WarpBit-v0.7-T2.0
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial del runtime: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría v0.7: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.7/README.md
- Kernel EP: https://github.com/Lishu-Technologies/WarpBit/blob/main/warpbit/v7_ep.py
- Documentación multi-GPU EP: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/MULTI_GPU_EP.md
- Matriz de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Mirror en ModelScope: https://modelscope.cn/models/jugan96/DeepSeek-V4.1-Flash-1214-WarpBit-v0.7-T2.0
