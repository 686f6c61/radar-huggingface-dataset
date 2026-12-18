# Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave

## Resumen

NemoChonk-Nano-95B-A7B-2.25bpw-Weave es una cuantización de alta fidelidad del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano), publicada por el usuario Grawnch. El modelo base es un Mixture of Experts híbrido de 95.000 millones de parámetros totales con 7.000 millones activos por token, que combina bloques Gated DeltaProduct, atención Sparse MQA y un MoE de 512 expertos con top-10 de enrutado, además de un tronco de visión para tareas image-text-to-text.

El checkpoint aplica el formato propietario Weave `WV-v8.0`, que combina cuantización QTIP-V2 de precisión mixta ponderada por Fisher (2,2507 bits por peso) en los 29 bloques MoE enrutados, NVFP4 en la columna vertebral de atención y FFN compartidas, y SWZ8 en la torre de visión y el `lm_head`. El resultado ocupa 30,44 GiB en disco y se ha medido un pico de VRAM en vivo de 29,16 GiB con contexto de 8192 tokens en KV Q8, lo que lo sitúa en el segmento de GPU de consumo de 32 GB (RTX 5090) y Apple Silicon de 36-48 GB.

Su relevancia radica en hacer viable en hardware de consumo un modelo MoE multimodal de 95B con decodificación especulativa nativa (Multi-Token Prediction de profundidad 3), alcanzando 135,98 tok/s en crudo y 196,31 tok/s con MTP en una RTX PRO 6000 Blackwell, con una degradación media de perplejidad del +8,24 % respecto al profesor original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: Gated DeltaProduct + Sparse MQA + Shortcut MoE (512 expertos, top-10) + Wide Residual (`num_residuals=3`) + torre de visión |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | 8192 tokens (configuración de KV Q8 medida) |
| Tipos de cuantizacion | QTIP-V2 `V2_IRW8x4_S2` (L=16, 2,2507 bpw) en MoE enrutado; NVFP4 en spine; SWZ8_G32 (~8,5 bpw) en visión y `lm_head`; BF16 en embeddings; QTIP-V2 2,00 bpw en MTP drafter |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other`) |
| Formato de pesos | safetensors (43 shards) + `params.json` + `tekken.json` + `wv_manifest.json` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida poco convencional: 29 bloques Shortcut-MoE con 512 expertos y top-10 de enrutado, combinados con capas Gated DeltaProduct de rango 3 con transformación de Householder y atención Sparse MQA. El tronco incluye FFN compartidas y densas, y un mecanismo de Wide Residual con `num_residuals=3` que propaga residuales adicionales entre bloques. Dispone también de un drafter Multi-Token Prediction de profundidad 3 integrado nativamente para decodificación especulativa.

La cuantización se realizó mediante PTQ de precisión mixta ponderada por Fisher en cero pasos, seleccionada directamente mediante validación ciega estricta sobre 10 dominios más 6 dominios OOD. Los pesos se almacenan en el formato propietario Weave `WV-v8.0` con `0 B`-SMEM SWAR, requiriendo el runtime `wv_runtime >= v1.5.33` para su carga. No se proporcionan datos sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto multimodal image-text-to-text: la torre de visión `SWZ8_G32` se carga de forma perezosa en turnos con imagen y se libera tras la codificación.
- Razonamiento, matemáticas y generación de código en múltiples lenguajes (Python, TypeScript, SQL, C++, Rust).
- Soporte de tool calling y salida estructurada JSON, con un dominio JSON/Tool-Call evaluado específicamente.
- Capacidades multilingües en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Decodificación especulativa nativa mediante Multi-Token Prediction de profundidad 3, con 2,60 tokens por paso medidos.
- Compatibilidad con CUDA (`sm_75` a `sm_120a`), Vulkan, Metal y Apple Silicon.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con 8192 tokens de contexto y 12 idiomas, con un coste de VRAM de 29,16 GiB que cabe en una RTX 5090.
- Generación de código en producción: soporta tool calling y JSON estructurado, con una degradación de perplejidad de solo +4,52 % en Python y +5,81 % en TypeScript/SQL respecto al profesor, adecuado para pipelines de CI/CD.
- Asistentes con visión en dispositivo local: la torre de visión de 1,65 GiB se carga solo en turnos con imagen, permitiendo VQA y descripción de imágenes en hardware de consumo.
- Agentes multi-paso: el MTP de profundidad 3 acelera la generación a 196,31 tok/s en Blackwell, reduciendo la latencia en bucles de razonamiento agéntico.
- Traducción y procesamiento multilingüe: cobertura de 12 idiomas con degradación controlada (+11,69 % en prosa multilingüe DE/ES/FR/JA).
- Despliegue en Apple Silicon: el formato soporta Metal y cabe en equipos de 36-48 GB de memoria unificada, útil para desarrollo local en Mac.
- Razonamiento matemático asistido: dominio Math & Reasoning con +8,32 % de degradación de perplejidad y 90,76 % de Top-1 frente al profesor.

## Benchmarks y rendimiento

Evaluación ciega de 10 dominios más OOD contra los logits del profesor nativo sobre 40.920 posiciones de tokens retenidas:

| Dominio | PPL profesor | PPL WV-v8.0 | KLD (ΔPPL%) | Top-1 | Top-5 |
|---|---:|---:|---:|---:|---:|
| Python Code | 3,1577 | 3,3005 | 0,0622 (+4,52 %) | 88,66 % | 98,48 % |
| TypeScript / SQL | 1,9850 | 2,1003 | 0,0625 (+5,81 %) | 93,82 % | 99,58 % |
| Math & Reasoning | 2,0880 | 2,2618 | 0,0976 (+8,32 %) | 90,76 % | 99,34 % |
| Multilingual Prose (DE/ES/FR/JA) | 6,2395 | 6,9691 | 0,1069 (+11,69 %) | 85,26 % | 98,90 % |
| Chinese Prose | 7,6440 | 8,7535 | 0,1194 (+14,52 %) | 84,70 % | 99,10 % |
| WikiText-2 Test | 8,2867 | 9,5156 | 0,1221 (+14,83 %) | 83,58 % | 98,92 % |
| C++ Code | 2,6627 | 2,8664 | 0,1255 (+7,65 %) | 90,18 % | 98,90 % |
| C4 Validation | 10,9274 | 12,4649 | 0,1305 (+14,07 %) | 81,97 % | 98,92 % |
| Rust Code | 2,7574 | 3,1430 | 0,1621 (+13,98 %) | 87,39 % | 98,41 % |
| JSON / Tool-Call | 1,9945 | 1,7878 | 0,3794 (-10,36 %) | 91,37 % | 97,85 % |
| CORE-4 Media | 4,9431 | 5,4549 | 0,1031 (+10,35 %) | 86,24 % | 98,92 % |
| OOD-6 Media | 3,3393 | 3,5681 | 0,1593 (+6,85 %) | 88,79 % | 98,79 % |
| ALL-10 Media | 3,9065 | 4,2284 | 0,1368 (+8,24 %) | 87,77 % | 98,84 % |

Otros datos medidos: acuerdo de cable MTP de profundidad 1 del 76,81 % (53/69), prueba de humo VQA multimodal PASS, velocidad de 135,98 tok/s en crudo con CUDA Graph a B=1 y 196,31 tok/s con MTP de profundidad 3 en RTX PRO 6000 Blackwell, y prefill de 1.698,9 / 1.649,4 tok/s en PF-2048 / PF-8192.

## Requisitos de hardware

- VRAM pico medida en vivo: 29,16 GiB con `n_cold_in_ram=0`, 8192 tokens de KV Q8 y estados GDP, dentro del presupuesto de 29,50 GiB con 0 % de offload de expertos.
- Con la opción `--embed-in-ram`, el pico baja a 27,66 GiB.
- GPU de consumo: cabe en RTX 5090 (32 GB) y en Apple Silicon de 36-48 GB de memoria unificada; la variante hermana de 1,74 bpw está pensada para 24 GB.
- GPU de servidor: RTX PRO 6000 Blackwell (`sm_120a`) verificada; soporte CUDA `sm_75` a `sm_120a`.
- Backends: requiere el runtime propietario `wv_runtime >= v1.5.33`; soporta CUDA, Vulkan y Metal. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 135,98 tok/s en crudo, 196,31 tok/s con MTP, prefill de ~1.650-1.700 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-2.25bpw-Weave | 95B totales / 7B activos | 8192 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato Weave propietario |
| NemoChonk-Nano-95B-A7B-1.74bpw-Weave (hermana) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face, tier de 24 GB |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | Hugging Face, precisión nativa |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario Weave `WV-v8.0`: requiere `wv_runtime >= v1.5.33`; no es cargable con herramientas estándar como llama.cpp, vLLM u Ollama.
- Licencia `mistral-5-ecosystem-open-weight-license` con restricciones no detalladas en la información disponible; revisar el `LICENSE.md` antes de uso comercial.
- Degradación de perplejidad media del +8,24 %, con peor comportamiento en chino (+14,52 %), WikiText-2 (+14,83 %) y C4 (+14,07 %).
- Contexto limitado a 8192 tokens en la configuración medida, insuficiente para documentos extensos o agentes de largo horizonte.
- Riesgo de alucinación no evaluado en la información disponible; los benchmarks miden fidelidad de distribución, no corrección factual.
- El modelo es una cuantización de terceros (autor Grawnch), no una publicación oficial de Mistral; la reproducibilidad depende del runtime propietario.
- La torre de visión es de precisión superior (~8,5 bpw) pero solo se ha validado con una prueba de humo VQA sintética.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad ni soporte verificable.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-2.25bpw-Weave
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante de 24 GB: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-1.74bpw-Weave
