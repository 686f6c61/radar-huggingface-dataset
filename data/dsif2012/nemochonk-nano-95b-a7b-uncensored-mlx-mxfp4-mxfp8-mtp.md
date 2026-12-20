# dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP es una conversión a formato MLX (Apple Silicon) de un checkpoint abliterado derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`. El modelo es un MoE híbrido de 95.000 millones de parámetros totales con 7.000 millones activos por token, pensado para ejecutarse en Macs con memoria unificada de 96 GB o superior. La conversión preserva de forma bit-exacta los 14.336 expertos enrutados en MXFP4 nativo, cuantiza las proyecciones densas a MXFP8 y conserva la cabeza MTP de profundidad 3 para decodificación especulativa.

Lo relevante de esta ficha es que combina tres cosas poco habituales: una arquitectura híbrida GDP + DSA con MoE latente, una cuantización nativa OCP MXFP4 sin pérdida en los expertos, y una edición direccional de abliteración sobre 72 tensores residuales densos (bloques 8–35) que elimina el comportamiento de rechazo del modelo original. El resultado es un checkpoint de 51,9 GiB en disco que requiere soporte específico de arquitectura en `mlx-lm` (PR #2203) u `oMLX` (PR #6564), no siendo compatible con runtimes genéricos.

Es una build de nicho orientada a inferencia de texto en Apple Silicon; los tensores del codificador de visión fueron omitidos deliberadamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida MoE: 32 capas GDP (`num_householder=3`) + 8 capas DSA (`topk=2048`, NoPE, MQA 16:1), 3-stream Wide Residual, 4 FFN densas squared-ReLU, 30 capas Latent MoE |
| Parámetros totales | 95B (etiqueta del modelo; recuento sin verificar) |
| Parámetros activos | 7B (etiqueta del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | MXFP4 nativo (expertos enrutados, group_size=32, 4 bits), MXFP8 (proyecciones densas, group_size=32, 8 bits, UE8M0), BF16 (embeddings y routers de gate) |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido con dos tipos de capas de atención: 32 capas GDP (Gated Delta Product) con `num_householder=3` y 8 capas DSA (Deep Sparse Attention) con `topk=2048`, NoPE y MQA con ratio 16:1. El bloque incluye un 3-stream Wide Residual, 4 FFN densas con activación squared-ReLU y 30 capas Latent MoE con 512 expertos enrutados por capa, top-10 y dimensión latente de 768. La cabeza MTP (Multi-Token Prediction) tiene profundidad 3 y se conserva bajo el prefijo `mtp.*` con DSA + MoE latente de 512 expertos en MXFP4.

La conversión desde `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored` (58,98 GiB, 60.861 tensores) es sin pérdida en los expertos: repack bit-exacto de OCP MXFP4 (`uint8` E2M1 + `uint8` UE8M0) a `QuantizedSwitchLinear(..., mode="mxfp4", group_size=32, bits=4)` con diferencia máxima absoluta de 0.0 frente a la referencia FP32. Las proyecciones densas, GDP, DSA y LM-head se cuantizan con `mx.quantize(..., group_size=32, bits=8, mode='mxfp8')`; `embed_tokens` y los routers de gate MoE se mantienen en BF16. La abliteración del modelo base se aplica como edición direccional sobre 72 tensores residual-writer densos en los bloques 8–35, dejando intactos los 14.336 expertos enrutados y los 2.081 tensores MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no confirmados en la ficha).
- Razonamiento multi-paso y cadena de pensamiento (heredado del modelo base; no se documenta modo thinking explícito).
- Capacidad de decodificación especulativa mediante la cabeza MTP de profundidad 3, con rollback de estado GDP sin recómputo en `oMLX`.
- Atención dispersa DSA con `topk=2048`, que reduce el crecimiento del KV cache en contextos largos.
- Comportamiento sin rechazo (abliterated): responde a peticiones que el modelo original declina.
- No incluye visión: los tensores `vision_encoder.*`, `patch_merger.*` y `vision_language_adapter.*` (~3,11 GiB) fueron omitidos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac de alta gama: el modelo está diseñado para ejecutarse en Apple Silicon con 96 GB o más de memoria unificada (128 GB ideal), aprovechando MLX y la cuantización MXFP4/MXFP8 para caber en el límite de memoria GPU cableada (~75% de la RAM del sistema).
- Decodificación especulativa con MTP en `oMLX`: la cabeza MTP de profundidad 3 permite generar varios tokens por paso de verificación, acelerando el decode en tareas de generación larga con el PR #6564 de `oMLX`.
- Procesamiento de documentos extensos: las 8 capas DSA con `topk=2048` y MQA 16:1 mantienen un KV cache pequeño, adecuado para resúmenes y análisis de textos largos (longitud de contexto exacta no disponible).
- Investigación sobre abliteración y seguridad: el checkpoint permite estudiar el efecto de la edición direccional sobre 72 tensores residuales sin alterar los expertos enrutados, comparando contra la build Preview del mismo autor.
- Generación de código y matemáticas en local: al ser un MoE de 7B activos con 95B totales, ofrece capacidad de un modelo grande con coste de inferencia de uno pequeño, aunque no hay benchmarks publicados que lo confirmen.
- Evaluación de cuantización MXFP4 vs BF16: el autor publica builds paralelas (MXFP4+MXFP8 y MXFP4+BF16) desde el mismo pipeline, lo que permite comparar fidelidad y velocidad en el mismo hardware.
- Prototipado de asistentes conversacionales sin filtros en entornos controlados: útil para investigación interna donde se requiere que el modelo no rechace peticiones, siempre con las salvaguardas de despliegue adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 51,9 GiB en disco para esta build (MXFP4 + MXFP8); 55,7 GiB para la build MXFP4 + BF16. Se asume el límite de memoria GPU cableada por defecto de macOS (~75% de la RAM): 96 GB de RAM dan ~72 GB utilizables, 128 GB dan ~96 GB.
- GPU recomendadas: Apple Silicon con 96 GB o más de memoria unificada (M2/M3/M4 Ultra); 128 GB es el objetivo ideal según el autor. No está pensado para GPUs NVIDIA.
- Cabe en consumer GPU: no en el sentido habitual; requiere un Mac de gama alta con memoria unificada. No cabe en RTX 4090 (24 GB) ni en A100/H100 de 80 GB por el formato MLX y el tamaño.
- Opciones de despliegue: `mlx-lm` (PR ml-explore/mlx-lm#2203, modelo de texto + kernel Metal GDP Householder fusionado + atención dispersa DSA) y `oMLX` (PR jundot/omlx#6564, con decodificación especulativa MTP nativa de profundidad 3 y rollback de estado GDP sin recómputo). No compatible con vLLM, llama.cpp, Ollama ni TGI por el formato MLX y la arquitectura `nemochonk`.
- Latencia y throughput: no disponibles en la información proporcionada. El autor indica que la build MXFP4 + MXFP8 "acelera el decode con pérdida casi nula" frente a MXFP4 + BF16, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP (esta build) | 95B totales / 7B activos | no disponible | MXFP4 expertos + MXFP8 denso | Mistral 5 Ecosystem Open-Weight | MLX (`mlx-lm` PR #2203, `oMLX` PR #6564) |
| NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP | 95B / 7B | no disponible | MXFP4 expertos + BF16 denso | Mistral 5 Ecosystem Open-Weight | MLX; 55,7 GiB en disco |
| NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP | 95B / 7B | no disponible | MXFP4 expertos + MXFP8 denso | Mistral 5 Ecosystem Open-Weight | MLX; versión sin abliterar |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored (base) | 95B / 7B | no disponible | pesos originales (58,98 GiB) | Mistral 5 Ecosystem Open-Weight | Checkpoint fuente de esta conversión |

Las cuatro builds del autor comparten pipeline de conversión sin pérdida y la cabeza MTP nativa; la diferencia está en la variante (Uncensored vs Preview) y en la precisión de las capas densas (MXFP8 vs BF16). El autor recomienda MXFP4 + MXFP8 como opción equilibrada (~51,9 GiB, decode más rápido, pérdida casi nula). No se dispone de comparativas con modelos de otras familias (Llama, Qwen, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Modelo abliterado: el comportamiento de rechazo fue eliminado mediante edición direccional sobre 72 tensores residuales. Responderá a peticiones que el modelo original declina; el usuario es responsable del uso y del cumplimiento legal.
- No desplegar sin filtros a usuarios finales no confiables, según advierte el propio autor.
- Licencia Mistral 5 Ecosystem Open-Weight: restricciones de uso comercial no detalladas en la información disponible; consultar `LICENSE.md` del repositorio.
- Compatibilidad restringida: requiere `mlx-lm` con el PR #2203 o `oMLX` con el PR #6564. `mlx-lm` estándar ignora `mtp.*` en `sanitize()`, por lo que la decodificación especulativa solo funciona en `oMLX`.
- Solo texto: el codificador de visión fue omitido (~3,11 GiB), por lo que no hay capacidades multimodales en esta build.
- Idiomas soportados no confirmados; el tokenizer es `tekken.json` con Mistral V15 (información truncada en la model card).
- Riesgo de alucinación: no se han publicado benchmarks que permitan estimarlo.
- Longitud de contexto no disponible; el KV cache crece poco gracias a DSA 16:1 MQA, pero el límite efectivo no se documenta.
- Sesgos conocidos: no documentados en la información proporcionada.
- Recuento de parámetros sin verificar: el tamaño de pesos y la VRAM no deben inferirse del recuento de parámetros de los tags.

## Enlaces

- Hugging Face (esta build): https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-MXFP8-MTP
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo original de Mistral (Preview): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build MXFP4 + BF16: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Uncensored-MLX-MXFP4-BF16-MTP
- Build Preview MXFP4 + MXFP8: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-MXFP8-MTP
- Build Preview MXFP4 + BF16: https://huggingface.co/dsif2012/NemoChonk-Nano-95B-A7B-Preview-MLX-MXFP4-BF16-MTP
- Colección de oMLX builds (oQ4e, oQ3e, oQ2e con visión + MTP): https://huggingface.co/collections/dsif2012/nemochonk-nano-95b-a7b-mlx-mtp-6b24355420354b8287418de9
- PR de `mlx-lm` para soporte NemoChonk: https://github.com/ml-explore/mlx-lm/pull/2203
- PR de `oMLX` con MTP especulativo nativo: https://github.com/jundot/omlx/pull/6564
- Repositorio `oMLX`: https://github.com/jundot/omlx
