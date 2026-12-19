# Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4

## Resumen

Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4 es un empaquetado de inferencia del modelo multimodal Muse-Glimmer-1.5-30B de Meta Superintelligence Labs, publicado por Atlas3D bajo licencia Apache 2.0. El repositorio no contiene pesos nuevos: redistribuye el backbone de texto cuantizado en NVFP4 (ModelOpt, grupo de escala 16, escalas de bloque FP8 E4M3FN y escala global FP32) junto con el codificador de visión ViT-G/14 de 50 capas y un borrador especulativo DFlash-2, todo dentro de un contenedor plano INGPACK1 alineado a 2 MiB y pensado para mmap directo.

La propuesta técnica es un invariante de "cero recuantización": el contenedor preserva bit a bit la rejilla de cuantización QAD de Meta en lugar de recuantizar desde pesos descomprimidos, evitando la regresión de perplejidad de entre +3,1 % y +3,7 % documentada en el `qat_quantization_spec.json` upstream. El paquete se distribuye como una única pieza de 16,93 GiB (más 1,78 GiB del asistente DFlash-2), con un total de repositorio de 20,1 GB.

Su relevancia es acotada pero clara: sirve como artefacto de despliegue reproducible para el motor `atlas-ingine` en GPUs sin soporte nativo de FP4 (V100 sm_70, RTX 4090 sm_89), con telemetría de verificación medida publicada y paridad exacta en el primer token frente a la decodificación plana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone de texto + codificador de visión ViT-G/14 de 50 capas) con decodificación especulativa DFlash-2 |
| Parámetros totales | 30B (según el nombre del modelo base; no se detalla desglose en la model card) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (ModelOpt, group size 16, escalas de bloque FP8 E4M3FN + escala global FP32); cuantización híbrida de KV: `global_q4_local_bf16`, `global_q4_local_q4`, `local_q4_global_bf16`, `dense_bf16` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (sujeta además a `USAGE_POLICY.md` upstream) |
| Formato de pesos | INGPACK1 (contenedor plano mmap alineado a 2 MiB); el asistente DFlash-2 en `assistant/model.ingpack`; existe un GGUF Q4_K companion para RTX 4090 |

## Arquitectura y entrenamiento

El modelo base es un modelo image-text-to-text de Meta Superintelligence Labs con un backbone de texto de 30B parámetros y un codificador visual ViT-G/14 de 50 capas. La cuantización upstream emplea QAD (quantization-aware distillation) con NVFP4 y group size 16, con escalas de bloque en FP8 E4M3FN y una escala global FP32. Atlas3D no reentrena ni recuantiza: empaqueta los artefactos en un contenedor INGPACK1 que conserva exactamente la rejilla de cuantización original, y añade un borrador especulativo DFlash-2 (revisión `29586efd3008`) para acelerar la decodificación.

La innovación destacable del paquete es doble. Por un lado, el invariante de cero recuantización evita la pérdida de calidad asociada a descomprimir y volver a cuantizar. Por otro, el motor `atlas-ingine` implementa una política híbrida de caché KV que cuantiza selectivamente capas globales o locales a 4 bits manteniendo el resto en BF16, con impacto medido en VRAM y divergencia KL frente a la caché densa. El paquete también expone ganchos LoRA/PLATO (6 taps) verificados con diferencias máximas de 0,0 en el caso de LoRA nula.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `image-text-to-text`).
- Comprensión de imágenes mediante el codificador ViT-G/14 de 50 capas.
- Decodificación especulativa con el asistente DFlash-2 incluido, con paridad exacta en el token 0 frente a la decodificación plana.
- Políticas de cuantización híbrida de KV cache para reducir huella de memoria en contexto largo.
- Presupuesto de razonamiento configurable (`--reasoning-budget 2048` en el ejemplo de despliegue).
- Ganchos LoRA/PLATO para adaptación ligera en inferencia.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue de inferencia multimodal en GPUs de generación anterior: el paquete incluye un kernel de dequantización NVFP4 por software que permite ejecutar el modelo en V100 (sm_70) con 14.947 MiB de VRAM para el backbone y 96,7 MiB de KV, a 9,76 tok/s en decodificación plana y 13,77 tok/s con DFlash-2 (aceleración de 1,41x).
- Servicio de chat con imágenes en una RTX 4090 de 24 GB: con el GGUF Q4_K companion se miden 34,83 tok/s en decodificación plana y 63,89 tok/s con DFlash-2 (1,83x), con carga en 3,54 s y prefill de 0,137 s.
- Reducción de memoria en contextos largos: las políticas híbridas de KV permiten bajar de 132,44 MiB (BF16 denso) a 41,39 MiB (q4 global y local) con coincidencia top-1 frente a la caché densa y KL de 0,0062, útil en despliegues con presupuesto de VRAM ajustado.
- Integración en pipelines de CI/CD para validación de cuantización: los ficheros `verified_benchmarks.json`, `preflight_telemetry.json` y `SHA256SUMS.txt` permiten verificar integridad y paridad numérica de forma automatizada antes de promover un artefacto a producción.
- Investigación en decodificación especulativa: el borrador DFlash-2 incluido facilita experimentos de aceptación especulativa (34,38 % en V100, 40,82 % en RTX 4090) sin necesidad de entrenar un drafter propio.
- Adaptación con LoRA en producción: los ganchos PLATO (6 taps) permiten cargar adaptadores ligeros y restaurarlos sin deriva numérica (diferencia máxima 0,0 al restaurar).
- Auditoría de kernels CUDA: el paquete documenta resultados de Compute Sanitizer (memcheck, initcheck, synccheck, racecheck) con 0 errores en sm_70 y sm_89, lo que facilita su uso como referencia en pruebas de regresión de kernels.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos medidos son de rendimiento de inferencia:

| Escenario | Dispositivo | Carga (ms) | Prefill (s) | Decode plano (tok/s) | Decode DFlash-2 (tok/s) | Aceleración | Aceptación |
|---|---|---|---|---|---|---|---|
| INGPACK1, kernel fallback | V100 sm_70 | 13.742,4 | 0,528 | 9,76 | 13,77 | 1,41x | 34,38 % |
| Safetensors sharded, kernel fallback | V100 sm_70 | 10.278,1 | 0,541 | 9,73 | 13,63 | 1,40x | 34,38 % |
| GGUF Q4_K companion | RTX 4090 sm_89 (24 GB) | 3.540,3 | 0,137 | 34,83 | 63,89 | 1,83x | 40,82 % |

Políticas de KV medidas en RTX 4090 (4-arm PVFT):

| Política | KV VRAM (MiB) | Top-1 coincide con denso | KL vs denso |
|---|---|---|---|
| dense_bf16 | 132,44 | sí | 0,0 |
| global_q4_local_bf16 | 96,69 | sí | 0,0045976 |
| global_q4_local_q4 | 41,39 | sí | 0,0061574 |
| local_q4_global_bf16 | 77,14 | sí | 0,0027415 |

Todas las mediciones en V100 corresponden al kernel de dequantización NVFP4 por software; el benchmark de throughput nativo en hardware FP4 Blackwell (sm_120a) está pendiente según la model card.

## Requisitos de hardware

- VRAM para el backbone: 14.947,1 MiB (aproximadamente 14,6 GiB) según las mediciones publicadas, tanto en V100 como en RTX 4090.
- VRAM de KV cache: 96,7 MiB con la política `global_q4_local_bf16`; entre 41,39 y 132,44 MiB según la política elegida en la prueba de 4 brazos.
- Tamaño en disco: 16,93 GiB para `model.ingpack` y 1,78 GiB para `assistant/model.ingpack`; repositorio completo de 20,1 GB.
- GPU compatibles verificadas: V100 (sm_70) mediante kernel fallback por software y RTX 4090 (sm_89) de 24 GB con el GGUF Q4_K companion.
- GPU recomendadas: no disponible para A100, H100 u otras; el benchmark nativo en Blackwell sm_120a está pendiente.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con el companion GGUF Q4_K.
- Opciones de despliegue: `atlas-ingine` (`ingine-serve --engine --model-dir ./ --kv-hybrid-policy global_q4_local_bf16 --draft-speculative-dflash2 ./assistant --reasoning-budget 2048 --port 8003`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 0,528 s en V100 y 0,137 s en RTX 4090; decodificación de 9,76 tok/s (V100, plano) y 63,89 tok/s (RTX 4090, con DFlash-2).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4 | 30B | No disponible | 63,89 tok/s en RTX 4090 con DFlash-2 | Apache 2.0 | Hugging Face, formato INGPACK1 |
| meta-models/Muse-Glimmer-1.5-30B (upstream) | 30B | No disponible | No disponible | Apache 2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (upstream) | 30B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de calidad ni de modelos comparables de otros autores en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se documenta; el modelo es de propósito general y no incluye mecanismos de verificación.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están especificados en la model card.
- Restricciones de licencia: Apache 2.0, pero los artefactos del modelo siguen sujetos al `USAGE_POLICY.md` upstream de Meta, que debe revisarse antes de uso comercial.
- Formato propietario: los pesos están en INGPACK1, un contenedor específico de `atlas-ingine`; no son cargables directamente por vLLM, llama.cpp, Ollama o TGI sin conversión.
- Dependencia de motor: el despliegue documentado requiere `atlas-ingine`; no se garantiza compatibilidad con otros runtimes.
- Rendimiento en V100 limitado: las cifras de sm_70 usan un kernel de dequantización NVFP4 por software, con 9,76 tok/s en decodificación plana, insuficiente para cargas interactivas de alta concurrencia.
- Sin benchmark nativo en Blackwell: el rendimiento en hardware FP4 (sm_120a) no está medido.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación comunitaria independiente.
- Decodificación especulativa con aceptación moderada: 34,38 % en V100 y 40,82 % en RTX 4090, por lo que la aceleración real es de 1,4x a 1,83x, no superior.
- La cuantización NVFP4 puede degradar tareas sensibles a precisión numérica; no se publican evaluaciones de calidad que lo confirmen o descarten.

## Enlaces

- Hugging Face: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base cuantizado: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Motor de inferencia atlas-ingine: https://github.com/Atlas3DSS/atlas-ingine
- Sumas de verificación: https://huggingface.co/Atlas3D/Muse-Glimmer-1.5-30B-INGPACK-NVFP4/blob/main/SHA256SUMS.txt
