# hermitdave/Qwen4-35B-A3B-RCO-6.5bpw

## Resumen

Qwen4-35B-A3B-RCO-6.5bpw es una cuantización mixta de precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario hermitdave. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con capacidades de visión (pipeline image-text-to-text), cuantizado mediante el método RCO (mixed-precision affine, group_size 64, imatrix-weighted LSQ refit) con un ancho de bits medio nominal de 6,5 bpw. El checkpoint está empaquetado en formato MLX para Apple Silicon y se distribuye en layout de runtime oMLX (VLM), cargable en oMLX 0.8.5+ como modelo visión-lenguaje con Lightning MTP, y en mlx-lm (línea PR #2140) como modelo de texto.

El modelo base cuenta con 35B parámetros totales y aproximadamente 3B activos por token, con 256 expertos enrutados (top-8), 40 capas más una capa MTP, y hidden size de 2048. La cuantización mantiene un mínimo de 6 bits en todas las asignaciones (expertos uniformes a 6 bits, MTP a 6 bits, PLE a 6 bits, lm_head y atención a 8 bits, normas en BF16), lo que lo hace relevante para despliegues en Apple Silicon con memoria unificada limitada, ofreciendo opciones de offload de tablas PLE y expertos a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_exp VLM (qwen4_moe conditional generation), MoE con 256 expertos enrutados top-8, 40 capas + 1 capa MTP |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible (las estimaciones de RAM asumen ≤32k) |
| Tipos de cuantizacion | RCO mixed-precision affine, group_size 64 (PLE shards group 32), imatrix-weighted LSQ refit, mínimo 6-bit; media nominal 6,5 bpw (media de bits de peso 6,182) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX packed affine, layout de runtime oMLX (safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados (top-8 por token), 40 capas más una capa MTP (multi-token prediction) y hidden size de 2048. La variante cuantizada conserva la arquitectura del modelo base y añade un head MTP de 1 capa para decodificación especulativa (Lightning MTP, profundidad fija 1). El checkpoint incluye además un vision tower para tareas image-text-to-text, con el procesador Qwen4VLProcessor incluido en el repositorio.

La cuantización RCO se realizó en layout de texto mlx-lm y posteriormente se convirtió al layout de runtime oMLX (renombrado de capas y correcciones de configuración, más almacenamiento de escalas en BF16). Se requantizaron las proyecciones de atención a 8 bits/g64 (205 tensores, ponderados por imatrix), se almacenan las escalas y sesgos en BF16 nativo, y las tablas PLE (n-gram embedding) se dividen en 384 tensores. El checkpoint tiene un tamaño en disco de 48,72 GB, compuesto por 17,9 GB de tablas PLE, 26,8 GB de expertos enrutados y 4,0 GB del resto (atención, embeddings, hyper-connectors, visión, MTP). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen4-35B-A3B (capacidades heredadas del modelo original).
- Capacidades de visión (image-text-to-text) mediante el vision tower y el procesador Qwen4VLProcessor incluido.
- Decodificación especulativa mediante Lightning MTP (profundidad fija 1) en oMLX.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en Apple Silicon con memoria unificada de 64 GB: el checkpoint completo (48,7 GB) cabe residente en un Mac con 64 GB de RAM unificada, permitiendo inferencia de un MoE de 35B parámetros con ~3B activos sin GPU dedicada.
- Despliegue en Apple Silicon con 48 GB mediante offload de PLE a SSD: las tablas PLE (17,9 GB) se mapean en memoria desde disco, reduciendo los pesos residentes a 30,8 GB y permitiendo ejecutar el modelo en equipos de 48 GB con una penalización estimada de decodificación inferior al 10-20% con caché de página caliente.
- Despliegue en Apple Silicon con 24 GB mediante offload de PLE y expertos: manteniendo solo el 25% de los expertos residentes (10,7 GB residentes), el modelo puede ejecutarse en equipos de 24 GB, aunque la decodificación queda limitada por el almacenamiento (estimación de un dígito a low-teens tok/s en NVMe interno).
- Aplicaciones de visión-lenguaje en local: el modelo puede procesar peticiones de imagen a través de la API compatible con OpenAI (`/v1/chat/completions` con partes `image_url`) usando el procesador Qwen4VLProcessor incluido, adecuado para tareas de descripción de imágenes, VQA o extracción de información de documentos en entornos locales.
- Inferencia de texto con mlx-lm: el checkpoint puede cargarse en mlx-lm (línea PR #2140) como modelo de texto para generación, resumen o clasificación, con la ventaja de la cuantización de 6,5 bpw que reduce el tamaño frente al BF16 original.
- Prototipado y evaluación de cuantizaciones MoE: el repositorio incluye tablas comparativas de KL, top-1 y PPL frente al profesor BF16 para distintos anchos de bits (3,5 / 4,5 / 5,5 / 6,5 bpw), lo que lo convierte en una referencia útil para investigadores que estudian el impacto de la cuantización mixta en modelos MoE.
- Decodificación especulativa con MTP: en oMLX con `mtp_enabled: true`, el head MTP permite acelerar la generación mediante borrador de tokens, útil en aplicaciones interactivas de chat o generación de código en local.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa de cuantizaciones frente al profesor BF16 (sondas de 4×511 tokens, n=2040; la fila 3.5 es una remedición sobre 8×510 tokens, n=4080, no directamente comparable):

| Modelo (bpw) | KL / top-1 / PPL (nuevo) | KL / top-1 / PPL (antiguo) | Resultado |
|---|---|---|---|
| 3.5 | 0.2785 / 79.24% / 9.6815 | 0.2959 / 77.67% / 9.8167 | KL -5.9%, top-1 +1.57pt, PPL -1.38%; PPL corpus completo 7.6748 vs 7.7366 |
| 4.5 | no disponible (tabla truncada en la información) | no disponible | no disponible |
| 5.5 | no disponible (tabla truncada en la información) | no disponible | no disponible |
| 6.5 | no disponible (tabla truncada en la información) | no disponible | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia (Apple Silicon, memoria unificada): 64 GB para pesos completamente residentes (48,7 GB de pesos + ~6 GB de headroom para KV cache ≤32k y workspace); 48 GB con offload de PLE a SSD (30,8 GB residentes); 24 GB con offload de PLE y expertos al 25% residente (10,7 GB residentes).
- GPU recomendadas: el checkpoint está en formato MLX, orientado a Apple Silicon (M-series con memoria unificada de 24, 48 o 64 GB según el modo de offload). No está diseñado para GPU NVIDIA/AMD en su formato actual.
- Cabe en consumer GPU: no aplica directamente (formato MLX para Apple Silicon); en Apple Silicon cabe en equipos de 64 GB sin offload, 48 GB con offload de PLE y 24 GB con offload de PLE y expertos.
- Opciones de despliegue: oMLX 0.8.5+ (con `model_type_override: vlm`, `trust_remote_code: true`, `mtp_enabled: true`), mlx-lm (línea PR #2140 con soporte Qwen4 MoE y carga por shards indexados, requiriendo `trust_remote_code=True` para modelo y tokenizador).
- Latencia y throughput estimados: con offload de PLE, penalización de decodificación estimada <10-20% con caché de página caliente; con offload de expertos, decodificación limitada por almacenamiento, estimada en single-digit a low-teens tok/s en NVMe interno (no medido); throughput completamente residente no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-RCO-6.5bpw (este) | 35B totales, ~3B activos | no disponible | KL 0.2785 / top-1 79.24% / PPL 9.6815 (fila 3.5); 6.5 no disponible en la información | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible | Profesor BF16 de referencia | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-MLX-RCO-4.5bpw | 35B totales, ~3B activos | no disponible | no disponible (tabla truncada) | Apache 2.0 | Hugging Face (misma familia de cuantizaciones) |
| Qwen4-35B-A3B-MLX-RCO-5.5bpw | 35B totales, ~3B activos | no disponible | no disponible (tabla truncada) | Apache 2.0 | Hugging Face (misma familia de cuantizaciones) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada (heredados del modelo base Qwen4-35B-A3B).
- Riesgo de alucinación: no cuantificado en la información disponible; el modelo base es un LLM de 35B con riesgo inherente de alucinación.
- Limitaciones de contexto o idioma: la longitud de contexto no está especificada; las estimaciones de RAM asumen ≤32k tokens. Los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft.
- Caveats para producción: el checkpoint requiere oMLX 0.8.5+ o una build de mlx-lm con soporte Qwen4 MoE (PR #2140) y `trust_remote_code=True` para modelo y tokenizador; el código de procesador personalizado debe ser auditado antes de producción. El offload de expertos hace la decodificación dependiente del almacenamiento (estimación no medida). Las cifras de throughput son anteriores a la actualización del head MTP (2026-12-07), que no afecta a PPL/zero-shot pero sí al rendimiento de decodificación especulativa. El recuento de parámetros no está verificado y no debe usarse para inferir VRAM.
- El tamaño del repo es de 59,1 GB, superior al tamaño en disco del checkpoint (48,72 GB), probablemente por ficheros adicionales o duplicados.

## Enlaces

- Hugging Face: https://huggingface.co/hermitdave/Qwen4-35B-A3B-RCO-6.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm (PR #2140, soporte Qwen4 MoE): no disponible como URL directa en la información proporcionada
- Repositorio oMLX: no disponible como URL directa en la información proporcionada
- Paper del método RCO: no disponible
- Demo: no disponible
