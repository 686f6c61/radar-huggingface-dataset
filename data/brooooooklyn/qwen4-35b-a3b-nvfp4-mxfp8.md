# Brooooooklyn/Qwen4-35B-A3B-NVFP4-MXFP8

## Resumen

Qwen4-35B-A3B-NVFP4-MXFP8 es una cuantización dinámica híbrida NVFP4 + MXFP8 del modelo Qwen4-35B-A3B, publicada por el usuario Brooooooklyn y derivada de nvidia/Qwen4-35B-A3B-NVFP4. Está optimizada específicamente para sistemas NVIDIA Blackwell de memoria unificada (DGX Spark y RTX Spark, arquitectura sm_121) y se ejecuta mediante mlx-node / Portato. El modelo es multimodal de tipo image-text-to-text y emplea una arquitectura MoE con 35B parámetros totales y 3B activos, según la nomenclatura del modelo base.

La propuesta técnica consiste en mantener los expertos MoE enrutados en NVFP4 (bit-exactos respecto a la versión de NVIDIA), cuantizar las proyecciones densas de atención, proyecciones GDN, expertos compartidos y lm_head a MXFP8 con group_size=32 (E4M3 con escalas UE8M0), y dejar en BF16/FP32 las capas sensibles (torre de visión, routers, embed_tokens, normas, hyper-connections, conv y MTP inline). El resultado es un checkpoint de 45,1 GB en disco (4 shards safetensors) con un working set activo de aproximadamente 23 GB en GPU cuando la tabla PLE en FP8 se sirve desde la caché de página del sistema operativo.

Es relevante porque demuestra una receta reproducible para llevar un modelo MoE grande a hardware Blackwell de memoria unificada con requisitos de VRAM muy contenidos, preservando la precisión de las capas críticas y habilitando decodificación especulativa mediante emparejamiento con RadixArk/Qwen4-35B-A3B-Dflash2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atención QSA y capas GDN (Gated DeltaNet); multimodal image-text-to-text |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen/Qwen4-35B-A3B; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (E2M1 + escalas E4M3) en expertos MoE enrutados; MXFP8 (E4M3 + UE8M0, group_size=32) en proyecciones densas, experto compartido y lm_head; FP8 E4M3 en Per-Layer Embeddings (PLE); BF16/FP32 en capas sensibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 45,1 GB en disco) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas de expertos enrutados (256 expertos por capa según la receta de cuantización), proyecciones de atención QSA (q/k/v/o), capas GDN con proyecciones in_proj_qkv/z, out_proj y parámetros a/b/conv, hyper-connections, Per-Layer Embeddings (PLE / Engram), un experto compartido, torre de visión y un módulo MTP (multi-token prediction) inline. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La innovación de esta publicación es la receta de cuantización dinámica: 251 capas lineales densas se convierten de BF16 a MXFP8 con group_size=32, mientras que los expertos MoE enrutados se conservan bit-exactos en NVFP4 procedentes de nvidia/Qwen4-35B-A3B-NVFP4. La tabla PLE se aísla en FP8 E4M3 en el shard 1 (20,48 GB) y se sirve en streaming desde SSD o caché de página del sistema operativo, lo que reduce el working set activo en GPU a unos 23 GB. Las capas sensibles a precisión (torre de visión, routers, embed_tokens, normas, hyper-connections, GDN a/b/conv y MTP inline) permanecen sin cuantizar para preservar exactitud y la tasa de aceptación de la decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes mediante torre de visión en BF16.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think) heredado del modelo base Qwen4.
- Capacidades de código y matemáticas propias de la familia Qwen4 (no se detallan métricas específicas en la información disponible).
- Soporte de decodificación especulativa mediante MTP inline y emparejamiento con RadixArk/Qwen4-35B-A3B-Dflash2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en DGX Spark o RTX Spark: el modelo está optimizado para sm_121 con memoria unificada; el working set activo de ~23 GB permite ejecutar un MoE de 35B en estos sistemas con la tabla PLE en streaming desde SSD.
- Asistentes multimodales en estación de trabajo: al aceptar image-text-to-text, puede usarse para descripción de imágenes, respuesta a preguntas visuales y análisis de documentos con capturas, ejecutándose en mlx-node / Portato.
- Decodificación especulativa de baja latencia: emparejado con RadixArk/Qwen4-35B-A3B-Dflash2, el MTP inline en BF16 permite acelerar la generación manteniendo la tasa de aceptación.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento (etiquetas think) del modelo base facilita cadenas de razonamiento antes de la respuesta final en tareas de planificación.
- Evaluación de recetas de cuantización: sirve como referencia reproducible para comparar NVFP4 + MXFP8 frente a BF16 en capas densas y expertos MoE en hardware Blackwell.
- Despliegue con presupuesto de memoria ajustado: la separación entre pesos residentes en GPU (~23 GB) y PLE en FP8 streamed permite servir el modelo en equipos con menos VRAM que la requerida por el checkpoint completo (45,1 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Working set activo en GPU: aproximadamente 23 GB en mlx-node con la tabla PLE en FP8 servida desde la caché de página del sistema operativo.
- Checkpoint completo en disco: 45,1 GB (41,97 GiB) en 4 shards safetensors; el shard 1 con la PLE ocupa 20,48 GB.
- GPU objetivo: NVIDIA Blackwell de memoria unificada, específicamente DGX Spark y RTX Spark (sm_121).
- Compatibilidad con GPU consumer: no disponible; la receta NVFP4/MXFP8 está orientada a Blackwell y no se documenta soporte en RTX 4090 u otras arquitecturas.
- Opciones de despliegue: mlx-node / Portato (runtime documentado); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Brooooooklyn/Qwen4-35B-A3B-NVFP4-MXFP8 | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 + MXFP8 + FP8 PLE | apache-2.0 | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (no verificado) | no disponible | NVFP4 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (no verificado) | no disponible | BF16 (base) | no disponible | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (borrador especulativo) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no se documenta una evaluación específica tras la cuantización; la cuantización MXFP8 de capas densas y lm_head puede introducir degradación leve frente a BF16.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles en la ficha.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B y de nvidia/Qwen4-35B-A3B-NVFP4.
- Dependencia de hardware: la receta está pensada para Blackwell sm_121 con memoria unificada; no hay garantía de funcionamiento en otras GPU.
- Dependencia de almacenamiento: el rendimiento depende de que la PLE en FP8 (20,48 GB) se sirva desde SSD o caché de página; un almacenamiento lento degradará la latencia.
- Recuento de parámetros no verificado: el tamaño de 35B/3B proviene de la nomenclatura del modelo base y no de un recuento confirmado.
- Adopción muy baja: 51 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Brooooooklyn/Qwen4-35B-A3B-NVFP4-MXFP8
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Borrador especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime mlx-node: https://github.com/mlx-node/mlx-node
