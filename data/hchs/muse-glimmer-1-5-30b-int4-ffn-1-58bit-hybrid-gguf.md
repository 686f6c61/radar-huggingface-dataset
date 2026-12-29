# HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF

## Resumen

Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF es una cuantización híbrida de tipo "quality-oriented" del modelo multimodal Muse Glimmer 1.5 30B INT4 de meta-models, publicada por el usuario HCHs en Hugging Face el 23 de diciembre de 2026. El repositorio combina pesos ternarios de 1,58 bits en las proyecciones FFN `gate_proj` y `up_proj` (104 matrices, todas las 52 capas) con pesos Q4_1 en `down_proj`, atención, embeddings, LM head y visión.

El modelo resuelve un problema clásico de despliegue: reducir hasta ~11,6 GB (variante solo texto) o ~13,3 GB (variante visión-lenguaje) un modelo de casi 30.000 millones de parámetros manteniendo una calidad utilizable. Para ello emplea un proceso de cuantización con entrenamiento (QAT v6) que ajusta escalas FP16 de las FFN, normas FP32 y parámetros `(d, m)` Q4_1 mediante destilación de KLD de logits contra el modelo Q4_K oficial.

Su relevancia actual es doble: demuestra que las representaciones ternarias {-1, 0, +1} resultan viables en modelos de casi 30B cuando se acompañan de entrenamiento de escalas, y proporciona dos familias de archivos GGUF listos para `llama.cpp` (fork del autor y repacks de compatibilidad TQ1_0 para el upstream), además de variantes VL para entrada imagen-texto. La licencia Apache 2.0 y su disponibilidad abierta lo convierten en una opción interesante para experimentación e inferencia en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (capas FFN con gate/up ternarios) |
| Parametros totales | 29.776.640.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TQ1_58 (ternaria, 1,65625 bits/peso) en gate/up; Q4_1 (5 bits/peso) en down_proj, atencion, embeddings, LM head y vision; KV cache FP4 (E2M1) opcional; repacks TQ1_0 de compatibilidad |
| Idiomas soportados | no disponibles (el README menciona sondeos EN/KO coherentes) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Otros metadatos: repositorio de 50,0 GB con dos GGUF principales (texto: 11.649.811.616 bytes; VL: 13.314.105.344 bytes) y dos repacks en `compat/` (TQ1_0). Librería `gguf`, pipeline `image-text-to-text`, `file type` `LLAMA_FTYPE_MOSTLY_TQ1_58_HYBRID` (145), y tipo tensor `GGML_TYPE_TQ1_58` (144).

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de ~29,8 mil millones de parámetros con soporte multimodal (pipeline `image-text-to-text`). La cuantización se aplica en las 52 capas de la red: las matrices `gate_proj` y `up_proj` (52 × 2 = 104 tensores, 13.822.328.832 pesos) se representan en ternario {-1, 0, +1} con tamaño de grupo 256 y bloques de 53 bytes (base 3 + escala FP16), lo que supone 1,65625 bits/peso. Las 52 matrices `down_proj` (6.911.164.416 pesos) se convierten a Q4_1 grupo 32 (5 bits/peso), al igual que atención, embeddings, LM head y el codificador de visión. El peso total de las matrices ternarias es de 13.822.328.832 parámetros, de modo que el balanceo entre ternario y Q4_1 explica el tamaño final (el GGUF texto ocupa ~11,65 GB frente a ~9,75 GB en la variante todo-ternario).

El entrenamiento de cuantización (QAT v6) parte de los checkpoints v5 con los trits congelados (empaquetados en 2 bits en GPU) y optimiza conjuntamente 53.993.472 grupos de escalas FFN en FP16, 1.391.104 elementos de normas FP32 (`attn_norm`, `post_attention_norm`, `ffn_norm`, `post_ffw_norm`, `output_norm`) y 313 tensores Q4_1 `(d, m)` de atención, `down_proj` y `output.weight`. Se emplean 160 fragmentos de profesor nunca vistos (81.920 tokens nuevos), acumulación de gradiente 4, 40 pasos de optimizador y warmup 5, destilando contra los logits Top-64 y la cola residual del modelo Q4_K oficial con weight decay anclado desacoplado y `lm_head` troceado. La versión v5 se entrenó a partir de v4 sobre 65.536 tokens únicos y 64 pasos. Los trits TQ1_58 son bit a bit idénticos entre v5 y v6, por lo que el tamaño y el coste de inferencia no cambian pese a la mejora.

## Capacidades

- Generación de texto y chat conversacional en inglés y coreano (según la model card); no se documentan más idiomas.
- Entrada multimodal imagen-texto en la variante `-VL.gguf` (integración de codificador de visión en Q4_1).
- Generación autoregresiva con decodificación estándar; no se documenta decodificación especulativa.
- Uso como servidor compatible con OpenAI (`llama-server`) y como línea de comandos en `llama.cpp`.
- Cuantización ternaria en las FFN con escalas por grupo; KV cache opcional en FP4 (E2M1, 4,25 bits/peso) nativa en CPU, CUDA/HIP y Vulkan según el fork.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso.
- No se documenta modo de razonamiento con etiquetas think ni soporte de audio.

## Casos de uso

- Asistente conversacional autoalojado en estación de trabajo: el GGUF texto ocupa ~11,65 GB, por lo que cabe en una GPU de 24 GB y se puede servir con `llama-server` ofreciendo una API compatible con OpenAI; adecuado para equipos que quieren evitar costes de API.
- Despliegue en GPU de consumo con cuantización agresiva: el modelo conserva el 29,8B de parámetros en un archivo reducido, de modo que resulta viable probar un modelo de casi 30B en placas como RTX 4090 o Radeon 8060S sin recurrir a offloading completo.
- Evaluación de técnicas de cuantización ternaria en investigación: la model card publica PPL y KLD frente al Q4_K oficial, y el repositorio incluye `quantization_report.json` y el script `qat_e2e_kld.py`, lo que permite reproducir y comparar experimentos de QAT.
- Procesamiento de documentos con imágenes en local: la variante VL integra visión y lenguaje en 13,3 GB, útil para transcripción de capturas, descripción de diagramas o asistencia sobre pantallas en entornos con datos sensibles.
- Servidor interno de chat para equipos pequeños: el fork `muse-glimmer-ffn-1.58bit` añade kernels TQ1_58 y KV FP4, de modo que se puede desplegar un backend compatible con OpenAI y probar el modelo con clientes existentes.
- Investigación de despliegues heterogéneos: la disponibilidad de repacks TQ1_0 de compatibilidad permite ejecutar el mismo modelo en el `llama.cpp` upstream sin perder calidad, útil para comparar rendimiento entre el fork y la versión estándar.
- Prototipado de asistentes con imagen en entornos offline: combinar el GGUF VL con `llama.cpp` en una máquina sin GPU dedicada (usando backend CPU) permite iterar sobre prototipos sin exponer datos a servicios externos.

## Benchmarks y rendimiento

La model card publica evaluaciones de perplejidad y divergencia KL sobre WikiText-2 (32 fragmentos × 512 tokens, Radeon 8060S gfx1151, FlashAttention activado). No se han publicado resultados de benchmarks de evaluación estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | FFN | KV | PPL | KLD vs oficial |
|---|---|---:|---:|---:|
| Q4_K oficial | Q4_K | FP4 | 6,305 +/- 0,180 | 0 |
| Q4_K oficial | Q4_K | F16 | 6,241 +/- 0,178 | - |
| Hybrid QAT v6 (este repo) | gate/up ternario QAT v6, down Q4_1 | FP4 | 7,68 +/- 0,22 | 0,287 |
| Hybrid QAT v5 (previo) | gate/up ternario QAT v5, down Q4_1 | FP4 | 7,86 +/- 0,23 | 0,310 |
| Hybrid QAT v4 (previo) | gate/up ternario QAT v4, down Q4_1 | FP4 | 8,35 +/- 0,24 | 0,382 |
| Pure QAT v6 | todo ternario QAT v6 | FP4 | 9,27 +/- 0,28 | 0,505 |
| Pure QAT v5 (previo) | todo ternario QAT v5 | FP4 | 9,69 +/- 0,29 | 0,546 |
| Pure QAT v4 (previo) | todo ternario QAT v4 | FP4 | 13,14 +/- 0,39 | 0,904 |

Mejoras de v5 a v6 en la variante híbrida: PPL de 7,86 a 7,68 (−2,3%), KLD de 0,310 a 0,287 (−7,3%), con `top-1` de 78,68% a 79,65%; cierra ~11,7% de la brecha restante de PPL frente al Q4_K oficial (6,30) sin aumento de bytes ni coste de inferencia.

## Requisitos de hardware

- Tamaño de archivo: 11,65 GB (texto) y 13,31 GB (VL) en GGUF v6; repacks TQ1_0 de 11,70 GB y 13,37 GB.
- VRAM estimada: aproximadamente 12 GB para la variante texto y 13,5–14 GB para la VL, más el KV cache (FP4 reducido).
- GPU recomendadas: RTX 4090 (24 GB), Radeon 8060S (memoria compartida) o GPUs con 16 GB o más. Caben la variante texto y la VL en GPUs de consumo de 24 GB; en 12 GB la variante híbrida texto puede quedar justa.
- Despliegue: `llama-server` y CLI del fork `hanchangha1127/llama.cpp` (branch `muse-glimmer-ffn-1.58bit`); los repacks `TQ1_0` permiten su uso con `llama.cpp` upstream (siempre que soporte tipo TQ1_0). No se documenta soporte con vLLM, TGI u Ollama.
- Rendimiento: la model card reporta que v6 no añade coste de inferencia respecto a v5; no se publican números de tokens por segundo ni latencias concretas.
- Aceleración: el fork incorpora kernels GGML_TYPE_TQ1_58 y GGML_TYPE_FP4, MMQ Stream-K para RDNA3.5, MMVQ multi-warp, fusión de atención/proyección, fusión residual/norm de 5 nodos y shaders Vulkan de TQ1_58 y FP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF (este) | 29,8B | no disponible | 7,68 +/- 0,22 | apache-2.0 | GGUF en HF (21.416 descargas) |
| Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF (todo ternario) | 29,8B | no disponible | 9,27 +/- 0,28 (QAT v6) | apache-2.0 | GGUF en HF |
| Muse Glimmer 1.5 30B INT4 base | 29,8B | no disponible | no publicado | apache-2.0 | no disponible |
| Q4_K oficial del modelo base | 29,8B | no disponible | 6,305 +/- 0,180 | apache-2.0 | GGUF oficial |

Nota: los datos de la variante todo ternaria y del Q4_K oficial provienen de la misma model card; no se incluyen comparativas con otros modelos de fuera del ecosistema Muse Glimmer porque no figuran en la información disponible.

## Limitaciones y advertencias

- La cuantización ternaria de FFN introduce una degradación medible: PPL 7,68 frente a 6,30 del Q4_K oficial y KLD 0,287 frente al logits de referencia, por lo que no es equivalente al modelo sin cuantizar.
- Requiere un fork específico de `llama.cpp` para los GGUF híbridos v6; los repacks TQ1_0 del directorio `compat/` son necesarios para usar el upstream y no admiten el KV FP4 nativo del fork.
- Los idiomas soportados no están documentados en la model card; solo se mencionan sondeos en inglés y coreano, por lo que el rendimiento en español no está verificado.
- No se documenta longitud de contexto, capacidades de tool calling ni modo de razonamiento, por lo que no conviene asumir su disponibilidad en producción sin probar.
- El modelo base es multimodal (pipeline `image-text-to-text`); el GGUF texto descarta el codificador de visión, y no debe confundirse con la variante VL.
- No se han publicado evaluaciones de seguridad ni de sesgo para el modelo base ni para esta cuantización.
- El repositorio incluye `USAGE_POLICY.md` adicional al `LICENSE` Apache 2.0; conviene revisarlo antes de un uso comercial.
- El autor (HCHs) no es el desarrollador del modelo base (meta-models); la validez técnica del cuantizado depende de las pruebas publicadas en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-Hybrid-GGUF
- Variante todo ternaria: https://huggingface.co/HCHs/Muse-Glimmer-1.5-30B-INT4-FFN-1.58bit-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Fork de llama.cpp: https://github.com/hanchangha1127/llama.cpp (rama `muse-glimmer-ffn-1.58bit`)
- Documentación técnica incluida en el repo: `docs/muse-glimmer-tq1_58.md`, `quantization_report.json`, `USAGE_POLICY.md`
