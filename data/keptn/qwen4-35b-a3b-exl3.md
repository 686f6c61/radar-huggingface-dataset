# keptn/qwen4-35b-a3b-exl3

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. La ficha que nos ocupa no es el modelo original, sino una cuantización de terceros publicada por el usuario keptn bajo el identificador `keptn/qwen4-35b-a3b-exl3`, construida sobre el checkpoint base `Qwen/Qwen4-35B-A3B` (revisión `849378c8`).

La cuantización emplea el formato KTQ-v1 (Knapsack Trellis Quant) con codebook EXL3-V3 `mad`, un esquema de precisión mixta que combina pasos fraccionarios de 1/8 bpw sobre un solver exacto de mochila (knapsack) para asignar bitrates por capa y por proyección (`gate_up` frente a `down_proj`). El resultado son contenedores híbridos autocontenidos que incluyen el tronco denso en GPTQ int8 rotado, los expertos enmascarados en KTQ, las torres multimodales en BF16 y un drafter de decodificación especulativa DFlash2.

La relevancia de esta publicación es práctica: permite ejecutar un MoE multimodal de 35B con contexto de hasta 1M tokens en configuraciones de una o dos GPU de 32 GiB mediante el motor Radiance, con presupuestos de caché KV en int8 y perfilado de VRAM medido en servidores reales. Está orientada a hardware ROCm/RDNA4 y a usuarios del ecosistema Radiance, no a la inferencia estándar con transformers o llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto, visión y vídeo) con Hyper-Connections y Per-Layer Embeddings |
| Parametros totales | 35B (según nomenclatura del modelo base) |
| Parametros activos | ~3B (nomenclatura A3B del modelo base) |
| Longitud de contexto | Hasta 1M tokens (TP2) y 256k tokens (TP1) según los perfiles medidos; 64k en el perfil m594 TP1 |
| Tipos de cuantizacion | KTQ-v1 (EXL3-V3 `mad`) en expertos MoE con precisión mixta por capa; GPTQ int8 rotado (fwht128, i8a8h) en tronco denso; GPTQ int8 en LM head; FP8 E4M3 o BF16 en PLE; BF16 en torres multimodales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedores `.rad` propietarios del motor Radiance (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 40 capas y 256 expertos enrutados por capa, torres de visión y vídeo, Hyper-Connections (`mix_down`, `mix_up`, `inject_w`) y una tabla de Per-Layer Embeddings (PLE) de tipo n-gram. La cuantización respeta esta estructura: los expertos enrutados se cuantizan con KTQ-v1 en precisión mixta asimétrica (por ejemplo, `+0.75 bpw` en `down_proj` sobre `gate_up` en los perfiles `m594` a `m325`, y `K7.0` uniforme en `m700`), mientras que el tronco denso y los expertos compartidos usan GPTQ int8 rotado con `dyn=1, cd=3` en los perfiles de menor tamaño, y BF16 íntegro en los perfiles `m700`.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO) no están disponibles en la información proporcionada. La innovación técnica destacable de esta publicación es el propio esquema KTQ: un solver de programación dinámica tipo mochila que asigna bitrates por capa a lo largo de la frontera de Pareto calidad-tamaño, con pasos de 1/8 bpw sobre el codebook trellis. Además, todos los contenedores incorporan un drafter DFlash2 en int8 rotado con 7 tokens especulativos, `draft-short-from: 4`, `draft-coupling: on`, `draft-verify: traversal` y ventana adaptativa.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto de hasta 1M tokens en configuraciones TP2.
- Procesamiento multimodal de imagen y vídeo: las torres de visión y vídeo se conservan en BF16 (852 MiB), incluyendo pesos temporales de parches de vídeo, `video_token_id` y `mrope_section`.
- Decodificación especulativa integrada mediante el drafter DFlash2, que acelera la generación sin un modelo separado.
- Soporte de caché KV cuantizada en int8 con presupuestos medidos por perfil (desde 2,84 GiB en m594 TP1 hasta 16,54 GiB por tarjeta en m325 TP2).
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente en la información proporcionada.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un MoE de 35B en una sola GPU de 32 GiB: el perfil `m325` ocupa 16,66 GiB de pesos en TP1 y deja 12,34 GiB para caché KV int8, suficiente para 1,11M tokens de contexto; encaja en tarjetas de 24-32 GiB con ROCm.
- Análisis de documentos largos y codebases completas: con 1M tokens de contexto en TP2 y 2,96M tokens de caché KV por tarjeta en el perfil `m325`, permite ingerir repositorios o expedientes extensos en una sola pasada.
- Procesamiento de vídeo y visión en producción: las torres multimodales en BF16 y los pesos temporales de parches permiten tareas de descripción, indexación o moderación de vídeo sin degradación por cuantización en la parte visual.
- Servicio de chat multi-turno con latencia reducida: el drafter DFlash2 con 7 tokens especulativos y verificación por traversal acelera la decodificación en cargas interactivas con `max-num-seqs: 8`.
- Investigación en cuantización: los siete perfiles publicados (de 3,250 a 7,000 bpw) con recetas reproducibles y métricas KL frente a BF16 permiten estudiar la frontera calidad-tamaño de un MoE multimodal.
- Evaluación de hardware ROCm/RDNA4: los presupuestos de VRAM medidos en servidores reales con TP1 y TP2 sirven para dimensionar clústeres de inferencia sobre GPUs AMD.
- Fine-tuning o destilación sobre el modelo base: la licencia Apache 2.0 y la disponibilidad del checkpoint original `Qwen/Qwen4-35B-A3B` permiten usar estos contenedores como referencia de fidelidad.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (KL divergence y Top-1) sobre el benchmark `eval160_v2` de 155 documentos y 204.288 posiciones, comparadas contra la referencia True-BF16:

| Modelo | Tamano exacto | KV | KL media | Delta vs BF16 | KL mediana | KL p99 | Top-1 | Delta Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Radiance BF16 (sin cuantizar) | 105,85 GiB | bf16 | 0,01364 | +0,00000 | 0,00323 | 0,1533 | 95,65% | +0,00 pp |
| ktq-v1-m700-bf16ple | 70,87 GiB | bf16 | 0,01415 | +0,00052 | 0,00340 | 0,1565 | 95,51% | -0,15 pp |
| ktq-v1-m700-bf16ple | 70,87 GiB | i8 | 0,01424 | +0,00061 | 0,00343 | 0,1583 | 95,54% | -0,11 pp |
| ktq-v1-m700 | 51,79 GiB | bf16 | 0,01468 | +0,00104 | 0,00349 | 0,1650 | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores miden únicamente la degradación por cuantización.

## Requisitos de hardware

- VRAM de pesos por perfil (TP1 / por tarjeta en TP2): m700-bf16ple solo TP2 con 17,02 GiB; m700 solo TP2 con 17,02 GiB; m594 26,95 / 14,59 GiB; m523 24,23 / 13,24 GiB; m464 22,00 / 12,12 GiB; m401 19,56 / 10,90 GiB; m325 16,66 / 9,45 GiB.
- RAM de host: 39,10 GiB para m700-bf16ple y 20,02 GiB para el resto de perfiles (tabla PLE fijada en RAM).
- GPUs recomendadas: tarjetas de 32 GiB por unidad (los perfiles TP2 están medidos con 32 GiB por tarjeta); TP1 viable desde 24 GiB en perfiles pequeños. Entorno objetivo ROCm sobre RDNA4.
- Cabe en GPU de consumo: no hay datos de consumo en la información proporcionada; los perfiles TP1 de 16,66-26,95 GiB de pesos podrían encajar en GPUs de 24-32 GiB, pero no se confirma soporte.
- Despliegue: exclusivamente mediante el motor Radiance v2.6.0 con el plugin `radiance-ktq` (versión `ktq-2.6.0-r0.6.2` o superior). No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica que el drafter DFlash2 está activo y que las mediciones se hicieron con `max-num-seqs: 8`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| keptn/qwen4-35b-a3b-exl3 (m325) | 35B totales, ~3B activos | 1,11M (TP1) | KTQ-v1 + GPTQ int8, 3,250 bpw | Apache 2.0 | Radiance |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | No disponible | BF16 | Apache 2.0 | transformers y otros |
| Radiance BF16 (referencia) | 35B totales, ~3B activos | No disponible | BF16, 105,85 GiB | Apache 2.0 | Radiance |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: los pesos `.rad` solo se cargan con Radiance v2.6.0 y el plugin `radiance-ktq`; no son compatibles con el ecosistema estándar (transformers, vLLM, llama.cpp, GGUF).
- Dependencia de hardware: el soporte está orientado a ROCm/RDNA4; el rendimiento en CUDA no está documentado.
- Repositorio de 1.176,9 GB: el tamaño del repo es enorme porque contiene los siete perfiles completos; la descarga selectiva de un único archivo es imprescindible.
- La cuantización introduce degradación medible: incluso el perfil m700 con PLE en BF16 pierde 0,15 pp de Top-1 frente a BF16 puro, y los perfiles de menor bpw no publican métricas de Top-1 en la información disponible.
- TP2 no equivale a TP1: la réplica del arena de activaciones, contexto de driver, torre de visión, normas y pesos del drafter duplica el consumo por tarjeta.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; se heredan del modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones del modelo base y de las dependencias del motor Radiance deben verificarse por separado.
- El modelo base corresponde a la revisión `849378c8`; cambios posteriores en `Qwen/Qwen4-35B-A3B` no están reflejados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/keptn/qwen4-35b-a3b-exl3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Plugin radiance-ktq: https://codeberg.org/keptn42/radiance-ktq
