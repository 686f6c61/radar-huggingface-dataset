# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF es una cuantizacion experimental post-entrenamiento (PTQ) ternaria de 1,58 bits sobre el modelo Muse Glimmer 1.5 30B INT4, publicada por el usuario HCHs bajo licencia Apache 2.0. Concretamente, sustituye las 156 matrices de proyeccion SwiGLU de las capas FFN (52 capas x `mlp.gate_proj`, `mlp.up_proj` y `mlp.down_proj`) por pesos ternarios en {-1, 0, +1} empaquetados en base 3, mientras que la atencion, los embeddings, la LM head, las normalizaciones y los pesos de vision conservan los valores INT4 originales (GGUF Q4_1).

El modelo base declara 27.854.794.240 parametros en los metadatos del Hub y una arquitectura multimodal texto-imagen (pipeline `image-text-to-text`). El repositorio ofrece cuatro variantes GGUF: solo texto, vision-lenguaje integrada, y sus equivalentes reempaquetados sin perdida en el tipo TQ1_0 para llama.cpp upstream. Los ficheros GGUF principales ocupan entre 8,76 GB (solo texto) y 10,43 GB (vision-lenguaje).

Su relevancia radica en que explora el limite practico de compresion de las capas FFN de un modelo de ~28B mil millones de parametros para ejecucion local en GPU de memoria unificada (Radeon 8060S, gfx1151), a costa de una degradacion sustancial de perplejidad (16,93 frente a 6,305 del Q4_K oficial). Esta pensado para experimentacion e investigacion en cuantizacion ternaria QAT, no para produccion en chat sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal texto-imagen con capas FFN SwiGLU (duplicadas en 52 capas) cuantizadas a 1,58 bits ternarios |
| Parametros totales | 27.854.794.240 (metadatos Hub del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FFN en terna ternaria {-1, 0, +1} empaquetada en base 3 (GGML_TYPE_TQ1_58, type ID 144); atencion, embeddings, LM head, normalizacion y vision en INT4 Q4_1; tambien repack TQ1_0 sin perdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional del modelo base Muse Glimmer 1.5) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del formato ternario: grupo de cuantizacion de 256 pesos, escala en FP16, bloque empaquetado de 53 bytes (51 bytes de entero base-3 en little-endian + 2 bytes de escala FP16), tasa de 1,59375 bits/peso en carga util y 1,65625 bits/peso totales. Afecta a 156 matrices y 20.733.493.248 pesos cuantizados.

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento con calibracion consciente de cuantizacion (QAT) de escala, no un entrenamiento desde cero. Partiendo del modelo Muse Glimmer 1.5 30B INT4, se reemplazan unicamente las proyecciones FFN de las 52 capas por pesos ternarios. La calibracion de escalas arranca de una solucion ternaria de minimos cuadrados ponderada por imatrix, y luego ejecuta 60 pasos por capa de QAT limitado solo a las escalas (learning rate coseno y gradient clipping), minimizando el error cuadratico medio frente a la salida FFN del Q4_K oficial sobre 6144 tokens de entrenamiento de WikiText-2. Los trits permanecen fijos durante el entrenamiento de escalas y solo se recalculan cuando mejora el MSE de validacion.

El repositorio incluye tambien una variante hibrida orientada a calidad (`gate_proj`/`up_proj` ternarios y `down_proj` en Q4_1 original) publicada aparte. Los kernels y el runtime requieren un fork especifico de llama.cpp (rama `muse-glimmer-ffn-1.58bit`, MIT) que anade `GGML_TYPE_TQ1_58`, `GGML_TYPE_FP4` para KV cache E2M1 con escala FP16 (4,25 bits/peso), MMQ Stream-K para RDNA3.5, MMVQ de salida unica Q4_1, fusion Q/gate en atencion, fusion MMQ FFN en base 81, shaders Vulkan nativos para TQ1_58 y fusion de softcap en logits.

## Capacidades

- Generacion de texto en modo completado y conversacional (etiqueta `conversational`).
- Capacidades vision-lenguaje en la variante VL (`image-text-to-text`), con `--mmproj`.
- Cuantizacion ternaria de FFN con kernel nativo en el fork de llama.cpp.
- Compatibilidad con servidor OpenAI-like (`llama-server`) y CLI (`llama-completion`, `llama-mtmd-cli`, `llama-bench`, `llama-perplexity`).
- KV cache FP4 opcional (`-ctk fp4 -ctv fp4 -fa on`).
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Razonamiento multi-paso o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion en cuantizacion ternaria: permite medir el impacto real de 1,58 bits en capas FFN frente a Q4_K (PPL 16,93 frente a 6,305), util para validar metodologias QAT de escalas y kernels TQ1_58.
- Completado de texto en local: el build solo texto (8,76 GB) cabe en GPU de memoria unificada como Radeon 8060S y permite experimentar con inferencia de un 30B en hardware de consumo.
- Despliegue de servidor conversacional experimental: `llama-server` sobre el fichero solo texto o VL para prototipos de baja concurrencia, teniendo en cuenta las limitaciones de perplejidad.
- Analisis de imagenes integrado: la variante VL (10,43 GB) con `llama-mtmd-cli` y `--mmproj` permite probar tareas de descripcion o Q&A sobre imagenes en entornos de desarrollo.
- Benchmark de kernels y rendimiento: `llama-bench` y `llama-perplexity` permiten comparar el fork (shaders Vulkan TQ1_58, MMQ Stream-K) frente a configuraciones Q4_K.
- Validacion de pipelines de cuantizacion: los scripts incluidos y `quantization_report.json` sirven para reproducir la cuantizacion QAT y auditar las metricas de reconstruccion de pesos.

## Benchmarks y rendimiento

WikiText-2 test, 32 chunks x 512 tokens, Radeon 8060S (gfx1151), FlashAttention activado. KLD frente a logits Q4_K oficiales en los mismos chunks:

| Modelo | FFN | KV | PPL | KLD vs oficial |
|---|---|---:|---:|---:|
| Q4_K oficial | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Q4_K oficial | Q4_K | F16 | 6,241 +/- 0,178 | - |
| QAT puro (este repo) | todo ternario QAT | FP4 | 16,93 +/- 0,51 | 1,178 |
| QAT hibrido v2 | gate/up ternario QAT, down Q4_1 | FP4 | 9,25 +/- 0,27 | 0,503 |
| Todo FFN Q4_1 | Q4_1 | FP4 | 6,305 +/- 0,180 | - |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/peso en disco: 8,76 GB (texto, ternario), 8,84 GB (texto TQ1_0), 10,43 GB (VL, ternario) y 10,51 GB (VL TQ1_0), segun los ficheros GGUF del repo; la KV cache FP4 anade 4,25 bits por valor.
- GPU de referencia de pruebas: Radeon 8060S (gfx1151) con memoria unificada; en sistemas de memoria unificada es necesario `--fit off` para que el memory fitter no deje capas fuera de la GPU.
- Cabe en GPU de consumo: si, en GPU de memoria unificada con al menos ~11 GB disponibles y en el repositorio de kernels RDNA3.5; compatibilidad con RTX/consumer discreta no esta documentada en la informacion disponible.
- Opciones de despliegue: fork especifico de llama.cpp (`hanchangha1127/llama.cpp`, rama `muse-glimmer-ffn-1.58bit`), build con `-DGGML_HIP=ON -DGPU_TARGETS=gfx1151`; binarios Windows precompilados en GitHub Releases. No se indica soporte para vLLM ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.
- La variante VL requiere `llama-mtmd-cli` con `--mmproj` y `--jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Notas |
|---|---|---|---|---|---|
| Este repo (QAT puro) | ~27,85B (metadatos) | no disponible | 16,93 | Apache 2.0 | 156 matrices FFN ternarias |
| Hybrid QAT v2 | no disponible | no disponible | 9,25 | Apache 2.0 | Recomendado para chat/servidor |
| Q4_K oficial | no disponible | no disponible | 6,305 | Apache 2.0 (base) | Referencia de calidad |
| Q4_1 FFN | no disponible | no disponible | 6,305 | no disponible | Mismo PPL que Q4_K |

La comparativa se limita a las variantes documentadas en la model card; no se dispone de datos de modelos de terceros con cuantizacion ternaria de este tamano en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion de calidad notable: perplejidad 16,93 frente a 6,305 del Q4_K oficial y KLD de 1,178; el autor indica que el modelo puro es coherente en completado pero puede repetir o romper el formato de canal en algunos prompts de chat.
- Para uso conversacional o en servidor se recomienda explicitamente la variante hibrida, no este build puro.
- Requiere un fork no upstream de llama.cpp; los ficheros TQ1_58 no cargan en llama.cpp upstream (los ficheros TQ1_0 si estan repackeados para upstream, pero verificando kernels).
- Riesgo de alucinacion alto por la degradacion de perplejidad; no se aportan evaluaciones en tareas de seguridad o factualidad.
- Idiomas soportados: no disponible; no se garantiza cobertura multilingue.
- Licencia Apache 2.0, pero el modelo base incluye un USAGE_POLICY.md adicional que puede anadir restricciones; revisar antes de uso comercial.
- Los ligados a GPU incluidos en el fork estan orientados a RDNA3.5 (gfx1151); otras GPUs requieren recompilacion.
- Modelo experimental (PTQ/QAT), no validado para produccion.

## Enlaces

- Repositorio HF: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF
- Variante hibrida: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Fork de llama.cpp: https://github.com/hanchangha1127/llama.cpp (rama `muse-glimmer-ffn-1.58bit`, licencia MIT)
- Releases con binarios Windows gfx1151: https://github.com/hanchangha1127/llama.cpp/releases
