# jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202

## Resumen

WARMIND NemoChonk Flash-422B DUO es un checkpoint derivado del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`: una arquitectura Mixture of Experts (MoE) multimodal de 422 000 millones de parámetros totales con 24 000 millones activos por token, ventana de contexto de 1 millón de tokens y visión nativa Pixtral. El autor del finetune es `jcartu`, que lo publica dentro de su colección WARMIND de núcleos optimizados para GPUs Blackwell SM120.

El modelo no es un ajuste de pesos al uso: se distribuye como un "core" compilado para la librería Flare, con despliegue tensorial-paralelo `TP=4` sobre cuatro GPUs de 96 GB, pesos en BF16 nativo, expertos enrutados en MXFP4 y cabezas de decodificación especulativa cuantizadas en MXFP8. Incluye un interruptor de *steering* por petición (`steering_scale`) que alterna entre el comportamiento original del modelo base y el modo WARMIND sin recargar pesos.

Su relevancia es acotada pero específica: sirve como referencia para evaluar despliegues de MoE de gran escala sobre hardware Blackwell, con métricas documentadas de prefill, decodificación y capacidad de KV cache, y como ejemplo de integración de *steering* y decodificación especulativa en un servidor de inferencia propio. El número de descargas y de "likes" en el momento de la consulta es 0, y las métricas de rendimiento publicadas provienen únicamente del autor, sin validación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (mistral5 / NemoChonk) con visión nativa Pixtral |
| Parámetros totales | 422B (422 000 millones) |
| Parámetros activos | 24B (24 000 millones) por token |
| Longitud de contexto | 1M (1 millón de tokens) |
| Tipos de cuantización | BF16 nativo (núcleo publicado); expertos enrutados en MXFP4; cabezas draft en MXFP8; variante Online MXFP8 disponible |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (categoría "other") |
| Formato de pesos | safetensors (núcleo Flare compilado, 256,94 GiB) |
| Expertos enrutados | 512 expertos MXFP4 |
| Paralelismo | TP=4 sobre 4 GPUs de 96 GB (`gb202-tp4`) |
| Tamaño del repositorio | 275,9 GB |
| Biblioteca | Flare v0.7.7 o superior |

## Arquitectura y entrenamiento

El modelo base es una mezcla de expertos de mistral5 con 512 expertos enrutados y 24B de parámetros activos sobre 422B totales, con atención nativa de contexto largo (1M tokens) y torre de visión Pixtral. El checkpoint WARMIND conserva esa estructura y no modifica ningún peso de experto MXFP4 enrutado, según indica la model card. El *core* publicado está compilado con `max_concurrency = 16`, `prefill_chunk_size = 4096`, `image_concurrency = 4`, `mtp_draft_tokens = 3` y `speculative_token_capacity = 64`, lo que induce la apariencia de un pipeline de decodificación especulativa con cabezas draft cuantizadas en MXFP8.

Los detalles de entrenamiento del base (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada. La contribución específica del checkpoint es de infraestructura: kernels de router MoE 4-CTA DSMEM para Blackwell SM120, indexador DSA para lotes pequeños, kernels MXFP8 fusionados, absorción de MTP solo sobre KV y un interruptor de *steering* inline por token de rango 1 (megakernel). La model card reporta que el modo `steering_scale = 1.0` reduce los rechazos de 85/100 a 0/100 manteniendo intacta la capacidad de visión Pixtral en 12/12 pruebas, sin pérdida de velocidad y con aislamiento de sesión entre peticiones con y sin *steering*. Estos datos proceden del propio autor y no cuentan con revisión independiente.

## Capacidades

- Generación de texto y contexto largo de hasta 1M tokens.
- Visión nativa Pixtral con concurrencia de imagen configurada en 4.
- Interruptor DUO de *steering* por petición: comportamiento original del modelo base (`steering_scale = 0.0`) o modo WARMIND completo (`steering_scale = 1.0`).
- Decodificación especulativa con tres tokens borrador y capacidad especulativa de 64, con aceptación preservada al cuantizar las cabezas en MXFP8.
- Despliegue en servidor compatible con la CLI de Flare (`flare run ... --deployment gb202-tp4`).
- Firma Ed25519 del core con verificación mediante `--publisher-keys`.
- Capacidad de *tool calling*, agentes y multilingüismo: no documentada de forma explícita en la información disponible; debe verificarse en el modelo base.

## Casos de uso

- Investigación de despliegue de MoE a gran escala: el checkpoint ofrece métricas de prefill y decodificación reproducible sobre `4x 96 GB` Blackwell, útil como banco de pruebas de kernels y configuraciones de paralelismo.
- Evaluación de *steering* seguro frente al base original: el interruptor DUO permite comparar en el mismo servidor y sin recarga de pesos las respuestas del modelo original y del modo WARMIND, con aislamiento por sesión.
- Inferencia multimodal de contexto largo: la combinación de visión Pixtral y 1M de contexto permite procesar documentos extensos con figuras y tablas en una sola llamada.
- Comparativa de precisión frente a velocidad: la variante BF16 nativo (256,94 GiB) y la Online MXFP8 (245,45 GiB, un 21 % más rápida con concurrencia 1 y 346 000 tokens adicionales de KV) permiten elegir el compromiso según el caso de uso.
- Servicio de atención con alta concurrencia: los valores publicados de 1 570 tokens/s de decodificación pico a concurrencia 16 convierten el checkpoint en candidato para cargas de servidor con varios usuarios simultáneos.
- Verificación de integridad de artefactos: la firma Ed25519 y las claves de editor permiten validar que el core compilado no ha sido manipulado antes de ponerlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. Las métricas siguientes son de rendimiento de inferencia y las aporta el autor:

| Métrica | BF16 nativo | Online MXFP8 |
|---|---|---|
| Tamaño cargado | 256,9 GiB (68,58 GiB/GPU) | 245,5 GiB (65,64 GiB/GPU) |
| Arranque | 36,7 s | 29,6 s |
| Capacidad de KV residente | 2,99M (102,3 GiB) | 3,34M (114,0 GiB) |
| Prefill 32K (tok/s) | 9 672 | 10 273 |
| Prefill 128K (tok/s) | 9 295 | 9 848 |
| Decode C=1 (0K / 64K / 128K) | 238,4 / 234,7 / 233,7 tok/s | 288,6 / 278,4 / 269,7 tok/s |
| Decode pico C=16 | 1 570 tok/s | 1 748 tok/s |

| Verificación DUO | Resultado |
|---|---|
| Modo original (`0.0 == omit`) | Deriva máxima de logprob 0,000000 (BF16) / 0,0000 (MXFP8) |
| Modo WARMIND (`steering_scale = 1.0`) | Rechazos 85/100 a 0/100; visión Pixtral 12/12 intacta |

## Requisitos de hardware

- VRAM: el núcleo BF16 requiere 256,94 GiB en total (68,58 GiB por GPU en TP=4). La versión MXFP8 requiere 245,45 GiB (65,64 GiB por GPU).
- GPUs: cuatro GPU Blackwell de 96 GB con SM120 (gb202). No cabe en soluciones de memoria menor ni en GPU de consumo: la carga por dispositivo ya supera los 68 GiB.
- No existe, según la información disponible, variante cuantizada a GGUF ni despliegue en una sola GPU.
- Para equipos menores el autor remite a los checkpoints `WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202` (1 o 2 GPU de 96 GB) y `WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202` (2 RTX 5090 de 32 GB).
- Despliegue con Flare v0.7.7 o superior, `--deployment gb202-tp4`, `--gpus 0,1,2,3`, y `CUDA_DEVICE_MAX_CONNECTIONS=32` para el arranque.
- Rendimiento aproximado según el autor: 233 a 238 tokens/s de decodificación con concurrencia 1 en BF16 (269 a 288 tokens/s en MXFP8) y hasta 1 570 o 1 748 tokens/s de pico a concurrencia 16.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND NemoChonk Flash-422B DUO BF16 (este) | 422B totales / 24B activos | 1M | Decode C=1 233-238 tok/s; pico 1 570 tok/s | mistral-5-ecosystem-open-weight-license | Hugging Face, core Flare |
| WARMIND NemoChonk Flash-422B MXFP8 | 422B / 24B activos | 1M + 346K KV | Decode C=1 270-289 tok/s; pico 1 748 tok/s | misma licencia | Hugging Face, core Flare |
| WARMIND NemoChonk Nano-95B | no disponible | no disponible | no disponible | no disponible | Hugging Face (1-2 GPU de 96 GB) |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B / 24B activos | 1M | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

Los tres primeros comparten arquitectura y difieren en cuantización, tamaño de despliegue y rendimiento. El checkpoint base es la referencia sin *steering* ni núcleos compilados para SM120.

## Limitaciones y advertencias

- El modelo es un *finetune* de terceros: el modo WARMIND elimina el comportamiento de rechazo del base, con lo que las salvaguardas del modelo original dejan de actuar. El uso en producción exige filtrado propio y revisión regulatoria.
- El autor informa de 0 rechazos y de una reducción de 85/100 a 0/100: ese dato debe interpretarse como un cambio de comportamiento de seguridad, no como una mejora de calidad.
- Todas las cifras de rendimiento provienen del autor y no están verificadas de forma independiente.
- Idiomas soportados no disponibles en la información proporcionada.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint.
- Licencia `mistral-5-ecosystem-open-weight-license`: las condiciones comerciales están en el LICENSE del modelo base y no se detallan en la ficha; deben revisarse antes de uso comercial.
- Requiere cuatro GPU Blackwell de 96 GB; no es desplegable en GPU de consumo ni en configuraciones con menos de 69 GiB por dispositivo.
- El repositorio ocupa 275,9 GB y requiere la librería Flare v0.7.7 o superior; no hay soporte documentado en vLLM, llama.cpp o Ollama.
- Riesgo de alucinación: no cuantificado en la información disponible.
- El recuento de parámetros del modelo base está marcado como no verificado en la información de Hugging Face.

## Enlaces

- Repositorio: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-DUO-FLARE-gb202
- Variante MXFP8: https://huggingface.co/jcartu/WARMIND-NemoChonk-Flash-422B-MXFP8-DUO-FLARE-gb202
- Variante Nano 95B: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-DUO-FLARE-gb202
- Variante Nano 95B para RTX 5090: https://huggingface.co/jcartu/WARMIND-NemoChonk-Nano-95B-5090-DUO-FLARE-gb202
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
- Colección WARMIND: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Repositorio GitHub: https://github.com/jcartu/WARMIND
