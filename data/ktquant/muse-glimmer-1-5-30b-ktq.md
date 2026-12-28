# ktquant/muse-glimmer-1.5-30b-ktq

## Resumen

Muse-Glimmer-1.5-30B en formato KTQ-v1 es una cuantización mixta de precisión del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `ktquant` para el runtime Radiance sobre GPU AMD RDNA 4 (RX 9070 de 16 GiB y R9700 de 32 GiB). El paquete reduce el peso del modelo desde los 55,46 GiB del checkpoint BF16 de referencia hasta un rango de 18,99-29,85 GiB según el nivel de calidad elegido, manteniendo intactos los 609 tensores BF16 de las torres de visión y vídeo, el `token_embd` y las 104 proyecciones GQA `attn_k`/`attn_v`.

La cuantización emplea KTQ-v1 (Knapsack Trellis Quant), una retícula híbrida `cub` + `mad` con pasos fraccionarios de 1/8 bpw y códecs continuos en FP16, e incluye el borrador especulativo DFlash-2 (1,94 GiB) para acelerar la decodificación. Es relevante ahora porque permite ejecutar un modelo multimodal de 30B con ventanas de contexto de hasta 1M tokens en hardware AMD de consumo y gama profesional (24-32 GiB), algo que el checkpoint BF16 no permite, con una degradación medida en perplejidad de WikiText-2 inferior al 1,6 % en el nivel recomendado (`m595`).

La librería soportada es Radiance (no llama.cpp, vLLM ni Ollama), por lo que el modelo está orientado a un ecosistema de inferencia muy específico: el plugin `ktquant/radiance-ktq` sobre ROCm en RDNA 4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con torres de visión y vídeo BF16, atención GQA y borrador especulativo DFlash-2; arquitectura interna del modelo base no disponible en detalle |
| Parámetros totales | 30B (según el nombre del modelo base `Muse-Glimmer-1.5-30B`); desglose exacto no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M tokens en BF16 KV (`m695` en 2x 32 GiB TP2); rangos prácticos de 245K-600K tokens según tier y tipo de KV |
| Tipos de cuantización | KTQ-v1 (Knapsack Trellis Quant), retícula híbrida `cub` (K4.5..K8.0, FP16 continuo) + `mad` (K ≤ 4.375), pasos fraccionarios de 1/8 bpw; KV en BF16 o `i8`; activaciones `f16` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Contenedores Radiance `.rad` (no safetensors ni GGUF); recetas por tier en `recipes/` y checksums en `SHA256SUMS` |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento del modelo base `meta-models/Muse-Glimmer-1.5-30B`: no se indican número de tokens, composición del dataset ni si hubo RLHF o DPO. Lo que sí detalla la model card es la arquitectura de la cuantización: KTQ-v1 combina una retícula `cub` en FP16 continua (K4.5..K8.0) para las capas de mayor sensibilidad y una retícula `mad` (K ≤ 4.375) para el resto, lo que elimina el techo de saturación de la búsqueda INT8 de ~6,7 bits que lastraba la variante anterior `h750-iq8r`.

Se preservan en BF16 los 609 tensores de las torres de visión y vídeo, el `token_embd` y las 104 proyecciones GQA `attn_k`/`attn_v`, de modo que la degradación se concentra en las matrices de proyección de las capas del decoder. La cabeza de salida (LM head) usa un Trellis `cub + hout` con relleno en orden natural (`pad=202240`), lo que reduce hasta 10,6x la distorsión de la cabeza y permite sharding por filas en TP1, TP2 y TP4 sin `all_gather` entre rangos. El decode se mantiene en FP16 exacto y, opcionalmente, con `RADIANCE_KTQ_PREFILL=i8g128` se acelera el prefill en WMMA de RDNA 4 (+18 % a +19 % en prompts TP2, 188,7 TFLOP/s) manteniendo la verificación especulativa en FP16. El borrador DFlash-2 (1,94 GiB) se incluye en todos los builds para decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal a partir de imagen y texto (pipeline `image-text-to-text`).
- Comprensión de vídeo: la torre de vídeo se mantiene íntegra en BF16.
- Modo de razonamiento conmutables: los gates de silicona TP2 verifican `thinking_on_off`, es decir, activación y desactivación del modo de pensamiento.
- Tool calling / function calling: el gate `tool_call` pasa en los 6/6 checks de silicona.
- Capacidad de recuperación en contexto largo: gate `needle_32k` superado; ventanas de hasta 1M tokens en BF16 KV según tier.
- Decodificación especulativa nativa mediante el borrador DFlash-2 con paridad greedy 3/3 frente al modelo de referencia.
- Capacidades multilingües: no disponible (la model card no declara idiomas).
- Prefill acelerado opcional en RDNA 4 con `RADIANCE_KTQ_PREFILL=i8g128`.

## Casos de uso

- Despliegue de un VLM de 30B en estación de trabajo AMD con una R9700 de 32 GiB: el tier `m595` (26,68 GiB) cabe entero en VRAM con ~475K tokens de KV en `i8`, lo que permite asistencia multimodal interactiva con historial largo sin offloading a RAM.
- Análisis de documentos e imágenes con contexto extenso: el tier `m650` en 1x 32 GiB soporta ~310K tokens en BF16 KV o ~600K en `i8`, adecuado para ingerir informes, capturas y transcripciones en una sola ventana.
- Procesamiento de vídeo en batch: la torre de vídeo BF16 intacta y los 609 tensores preservados permiten tareas de descripción, resumen y Q&A sobre clips sin degradación en la codificación visual, ejecutando en 2x RX 9070 de 16 GiB con el tier `m470`.
- Agentes con tool calling: el gate `tool_call` superado y la decodificación especulativa DFlash-2 reducen la latencia en bucles multi-paso de invocación de herramientas.
- Asistente con modo de razonamiento conmutable: el gate `thinking_on_off` permite activar razonamiento extendido en consultas complejas y desactivarlo para respuestas rápidas en producción.
- Servicio multiusuario con tensor parallelism: las recetas TP2 y TP4 con sharding de la LM head sin `all_gather` permiten escalar a 2x o 4x R9700 de 32 GiB manteniendo 1M tokens de contexto en BF16 KV.
- Evaluación comparativa de cuantizaciones: la escalera de 7 tiers con KL, Top-1 y PPL sobre WikiText-2 sirve para medir el compromiso fidelidad/VRAM antes de fijar un despliegue.

## Benchmarks y rendimiento

Datos de la model card sobre `wikitext-2-raw-v1` (488 chunks, 287.883 posiciones, top-512 + tail, KV BF16, 0 tokens especulativos; referencia Radiance BF16 con PPL 7,7910):

| Tier | Tamaño | KL media | Delta KLD vs BF16 | Top-1 | Delta Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|
| Radiance BF16 | 55,46 GiB | 0,00000 | +0,00000 | 100,00 % | +0,00 pp | 7,7910 |
| m695 | 29,85 GiB | 0,00056 | +0,00056 | 99,06 % | -0,94 pp | 7,7903 |
| m650 | 28,38 GiB | 0,00076 | +0,00076 | 98,88 % | -1,12 pp | 7,7921 |
| m595 | 26,68 GiB | 0,00121 | +0,00121 | 98,58 % | -1,42 pp | 7,7960 |
| m545 | 25,25 GiB | no disponible | +0,00201 | 98,19 % | no disponible | 7,7976 |
| m470 | 22,99 GiB | no disponible | +0,00481 | 97,22 % | no disponible | 7,8177 |
| m405 | 21,02 GiB | no disponible | +0,01080 | 95,85 % | no disponible | 7,8438 |
| m335 | 18,99 GiB | no disponible | +0,02710 | 93,50 % | no disponible | 7,9186 |

Otros datos de rendimiento declarados: prefill TP2 con `RADIANCE_KTQ_PREFILL=i8g128` a 188,7 TFLOP/s (+18 % a +19 %); `m650 + i8 KV` supera a `m595 + bf16 KV` en `0..465K` tokens con -1,62 GiB de VRAM. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: de 18,99 GiB (tier `m335`) a 29,85 GiB (tier `m695`), más el borrador DFlash-2 (1,94 GiB) incluido en cada build.
- GPU recomendadas: AMD RX 9070 (16 GiB, RDNA 4) y R9700 (32 GiB, RDNA 4). El runtime Radiance está orientado a ROCm sobre RDNA 4; no se menciona soporte en NVIDIA.
- Configuraciones validadas: 1x 16 GiB con `m335` (embed/vision en RAM); 2x 16 GiB TP2 con `m470`; 1x 24 GiB con `m405`, `m470` y `m545` (vision en RAM en este último); 1x 32 GiB con `m595` y `m650` (embed en RAM); 2x 32 GiB TP2 con `m625`/`m695` para 1M de contexto en BF16 KV; TP4 también contemplado.
- Capacidad de contexto según configuración: ~475K tokens (`i8` KV) en `m595` sobre 1x 32 GiB; 1M tokens (BF16 KV) en `m695` sobre 2x 32 GiB TP2.
- Opciones de despliegue: exclusivamente Radiance, con imagen `stilldeadcode/radiance:2.13.0` (o superior) y plugin `ktquant/radiance-ktq` (mínimo `ktq-2.13.0-r0.7.9` para el codebook `cub` y `RADIANCE_KTQ_PREFILL=i8g128`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 188,7 TFLOP/s en prefill TP2 con `i8g128`; latencia de decode no disponible (cuantificada como paridad 3/3 greedy con DFlash-2).

## Comparativa con modelos similares

No hay en la información proporcionada modelos comparables de un solo bloque. La comparación natural es la escalera de cuantizaciones del propio modelo:

| Alternativa | Tipo | Tamaño | Licencia | Contexto | Observaciones |
|---|---|---:|---|---|---|
| Radiance BF16 (modelo base) | Checkpoint BF16 | 55,46 GiB | Apache-2.0 | Hasta 1M tokens | Requiere 2x 32 GiB como mínimo; referencia sin pérdida |
| KTQ-v1 `m695` (esta ficha) | Cuantización KD | 29,85 GiB | Apache-2.0 | 1M BF16 KV en 2x 32 GiB TP2 | +0,00056 KLD, 99,06 % Top-1 |
| KTQ-v1 `m335` | Cuantización KD | 18,99 GiB | Apache-2.0 | Umbral de contexto no disponible | +0,02710 KLD, 93,50 % Top-1; único tier para 1x 16 GiB |
| `h750-iq8r` (variante anterior) | Cuantización KTQ previa | Aprox. 1,47 GiB mayor que `m695` | Apache-2.0 | No disponible | Retirada por el techo de saturación INT8 de ~6,7 bits |

## Limitaciones y advertencias

- Dependencia exclusiva del runtime Radiance: los contenedores `.rad` no son cargables por llama.cpp, vLLM, Ollama ni TGI, y el plugin requiere versión mínima `ktq-2.13.0-r0.7.9`.
- Restricción de hardware: solo se documenta soporte en AMD RDNA 4 vía ROCm; el uso en otra generación o en NVIDIA no está verificado.
- Licencia Apache-2.0: permite uso comercial, pero la model card no aclara la licencia del modelo base `Muse-Glimmer-1.5-30B`; conviene verificarla antes de un despliegue en producción.
- Idiomas soportados no disponibles: no hay garantía documentada de rendimiento multilingüe.
- Umbral de alucinación y sesgos: no disponibles; son riesgos aplicables a todo modelo generativo y deberán validarse con evaluaciones propias.
- Riesgo de degradación en `m335` y `m405`: la caída de Top-1 (93,50 % y 95,85 %) y el aumento de PPL son notablemente mayores que en los tiers altos; no conviene usarlos en tareas sensibles a fidelidad.
- La cuantización no altera las torres de visión y vídeo (BF16), pero sí el decoder; las métricas publicadas se miden sobre texto (WikiText-2), no sobre tareas multimodales.
- Algunas configuraciones mueven `embed` o `vision` a RAM, lo que implica tráfico host-device adicional y latencia extra no cuantificada.
- Los gates de calidad son checks funcionales (6/6 en TP2) y no equivalen a una evaluación exhaustiva en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ktquant/muse-glimmer-1.5-30b-ktq
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Releases del plugin Radiance KTQ: https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/releases
- YAML TP1 de ejemplo (`1x 32 GiB`, `i8` KV): https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp1.yaml
- YAML TP2/TP4 de ejemplo (`2x/4x 32 GiB`, `bf16` KV): https://git.radiance.stilldeadco.de/ktquant/radiance-ktq/src/branch/main/examples/museglimmer-1.5-30b-tp2.yaml
- Recetas por tier: repositorio de Hugging Face, carpeta `recipes/`
- Checksums: repositorio de Hugging Face, archivo `SHA256SUMS`
- Papers, blog y demos adicionales: no disponibles en la información proporcionada
