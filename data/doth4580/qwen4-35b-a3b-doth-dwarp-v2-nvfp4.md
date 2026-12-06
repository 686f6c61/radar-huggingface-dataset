# doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4

## Resumen

`doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4` es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario doth4580 en Hugging Face. No es un modelo de lenguaje completo: actúa como drafter que propone tokens candidatos que luego verifica el modelo objetivo `Qwen/Qwen4-35B-A3B`. Su función es acelerar la inferencia del modelo grande sin alterar su distribución de salida.

El artefacto es una cuantización NVFP4 (weight-only) del drafter `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2`, empaquetada para su uso directo en hardware NVIDIA Blackwell (sm_121a / DGX Spark GB10) mediante el stack `veloGB10` (`gb10_inference`). La cuantización reduce el tamaño en disco de 765 MiB (BF16) a 448 MiB, manteniendo una garantía de paridad matemática con el modelo objetivo bajo muestreo de rechazo (Leviathan / Pivot-Tree) y en modo greedy.

El modelo es relevante para desarrolladores que despliegan Qwen4-35B-A3B en Blackwell y buscan mejorar el throughput de decodificación sin sacrificar exactitud. La arquitectura del drafter, `Qwen4DWarpV1ForCausalLM` (DWarp-v2), incorpora mecanismos de verificación adaptativa, árboles de especulación y gestión de caché entre sesiones que el stack activa automáticamente al detectar el cuantizado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen4DWarpV1ForCausalLM` (DWarp-v2): 5 capas causales GQA, hidden 2048, 16 cabezas Q / 2 KV (hd=128), NeoX RoPE theta 1e7, SwiGLU inter 6144 |
| Parámetros totales | 159.534.385 (según safetensors del repo); la model card cita 400,71 M para el drafter BF16 de origen |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | sliding_window = 2048 por capa del drafter; el contexto efectivo lo determina el modelo objetivo |
| Tipos de cuantización | NVFP4 weight-only (E2M1 por bloque de 16 + escala F8_E4M3 + escala global FP32); 62 tensores preservados en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`nvfp4.safetensors` + `model.safetensors`) |

## Arquitectura y entrenamiento

El drafter DWarp-v2 es un transformer causal de 5 capas con atención GQA (16 cabezas de consulta, 2 de clave/valor, dimensión de cabeza 128), ventana deslizante de 2048 tokens, SwiGLU con dimensión intermedia 6144 y RoPE NeoX con theta 1e7. Toma lecturas de 5 capas del modelo objetivo (`[19, 23, 27, 31, 35]`, concatenadas de 10240 a 2048) y reutiliza `embed_tokens` y `lm_head` del tronco de Qwen4-35B-A3B (vocabulario 248.320). Incluye componentes auxiliares: `conf_head` (cabecera de confianza calibrada con ECE 0.021), `sampler_cond`, `edit_gate`/`edit_proj`, `commit_embed`, `delta_proj` y tensores de selector (`selector_top_k = 64`, `delta_rank = 256`, `max_block_size = 16`), además del token máscara 248077.

La cuantización `nvfp4-46mse-weight-only` empaqueta 46 proyecciones lineales (138 claves safetensor) en `nvfp4.safetensors` (143,5 MiB) con cuantización óptima 4/6-MSE por bloque de 16 y escalas E4M3 más escala global FP32. Los 62 tensores sensibles (RMSNorms, cabeceras, gates, embeddings de commit, selectores y gemelos de prefill) se conservan en BF16 exacto. La model card no documenta el proceso de entrenamiento del drafter (número de tokens, composición del dataset, RLHF/DPO); esa información corresponde al modelo base DWarp-v2, no incluida en la información proporcionada.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Qwen4-35B-A3B (no es un modelo generativo autónomo).
- Verificación exacta bajo muestreo de rechazo Leviathan / Pivot-Tree de 2 etapas con `T > 0`, y paridad greedy exacta con `T = 0`.
- Verificación adaptativa con profundidad `M ∈ {3, 4, 5, 6, 8, 12, 16}` mediante `conf_head` calibrada y modelo de coste consciente de cuantización/KV.
- Árboles de especulación sin pérdida de 2 ramas (`Tree-6` / `Tree-8`) con rama B real `B=4` en la segunda pasada.
- Bloques dinámicos duales `B=8` / `B=16`, bloque pequeño `B=4` empaquetado y CUDA Graphs condicionales sobre `edit_proj`.
- Edición on-policy con carry-over (`edit_gate` / `edit_proj`) filtrada por shortlist.
- Gestión de prefijos entre sesiones: `PrefixPool` persistente en GPU (`--prefix-pool-gb 32`) con restauración de KV, QSA, GDN, PLE y anillos DWarp en 0,40–0,64 ms.
- Multipista empaquetada concurrente con CUDA Graphs (`b = 2..4`, temperaturas mixtas y `T = 0`).
- Compatibilidad con los 5 packs `Asym-TFQ5-*` (4,00 / 3,33 / 3,00 / 2,67 / 2,33 bpw), con `RadixArk/Qwen4-35B-A3B-NVFP4` y con el objetivo en BF16.

## Casos de uso

- Servicio de chat de baja latencia sobre Qwen4-35B-A3B en DGX Spark GB10: el drafter eleva el throughput macro de 96,7 a 112,6 tok/s en TP=1 con `T=1.0`, lo que se traduce directamente en respuestas más rápidas por sesión.
- Generación de código en producción: en la categoría `code` el drafter alcanza 108,9 tok/s (TP=1) frente a 83,4 del drafter estándar, adecuado para asistentes de autocompletado en IDE.
- Razonamiento matemático interactivo: 139,7 tok/s en `math` (TP=1), útil en herramientas de resolución paso a paso donde el usuario espera respuestas largas.
- Procesamiento de contexto largo: 132,4 tok/s en `long_ctx` (TP=1) frente a 84,6 del stock, gracias a la ventana deslizante de 2048 y a la gestión de prefijos entre turnos.
- Despliegue multiusuario con sesiones intercaladas: el `PrefixPool` de 32 GB restaura estado en 0,40–0,64 ms por slot sin fallbacks MTP, lo que permite atender más sesiones que el tamaño de lote máximo.
- Inferencia en modo determinista para pipelines de evaluación: con `T = 0` el drafter mantiene paridad greedy exacta y alcanza 116,0 tok/s (TP=1), apto para tests de regresión y reproducción de resultados.
- Aceleración de servidores con tensor parallelism: en TP=4 y TP=8 el drafter mejora el throughput agregado (206,2 tok/s en TP=4, y ganancias en TP=8 con `B=16`), útil en despliegues multi-GPU.

## Benchmarks y rendimiento

Datos medidos en NVIDIA GB10 con `veloGB10` / `gb10_inference`, `T = 1.0`, `top_p = 0.95`, `top_k = 20`, comparando contra el drafter estándar `DFlash2-NVFP4` con objetivo `Asym-TFQ5-3.00bpw`:

| Topología y drafter | Macro T=1.0 (pool) | prose | code / math / long_ctx | Concurrente | Macro T=0.0 (pool) |
|---|---|---|---|---|---|
| TP=1 · Stock DFlash2-NVFP4 (B=8) | 96,7 (92,4) tok/s | 64,3 | 83,4 / 130,6 / 84,6 | 134,8 (c=4) | 110,0 (103,1) tok/s |
| TP=1 · DWarp-v2-NVFP4 (auto) | 112,6 (110,4) tok/s | 75,6 | 108,9 / 139,7 / 132,4 | 137,4 (c=4) | 116,0 (110,4) tok/s |
| TP=4 · Stock DFlash2-NVFP4 (B=8) | 196,5 (186,5) tok/s | 113,3 | 187,0 / 248,7 / 246,2 | 256,7 (c=4) | 220,3 (209,4) tok/s |
| TP=4 · DWarp-v2-NVFP4 (auto) | 206,2 (201,9) tok/s | 136,6 | 211,0 / 270,4 / 229,3 | 255,9 (c=4) | 224,3 (216,0) tok/s |
| TP=8 · Stock DFlash2-NVFP4 (B=8) | 210,3 (206,7) tok/s | 138,1 | 220,3 / 252,4 / 202,5 | 479,8 (c=8) | 244,5 (231,7) tok/s |
| TP=8 · DWarp-v2-NVFP4 (B=16, auto) | datos truncados en la información disponible | no disponible | no disponible | no disponible | no disponible |

Las ganancias relativas citadas por el autor son +16,4 % / +19,5 % en macro TP=1, +17,6 % en prose TP=1, +20,6 % en prose TP=4 y +5,5 % / +7,1 % en modo greedy TP=1. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible, ya que el artefacto es un drafter y no un modelo evaluado en esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ocupa 448 MiB en disco; en GPU requiere además el modelo objetivo Qwen4-35B-A3B (en BF16 o en alguno de los packs Asym-TFQ5 de 2,33 a 4,00 bpw) y el `PrefixPool` configurable (32 GB en la configuración de referencia).
- GPU recomendadas: NVIDIA Blackwell sm_121a, en particular DGX Spark GB10; el stack `veloGB10` está diseñado para esta plataforma.
- Cabe en GPU de consumo: no disponible; la información solo documenta despliegue en GB10 y configuraciones TP=1, TP=4 y TP=8.
- Opciones de despliegue: `veloGB10` (`gb10_inference`) con `--draft-dir` apuntando al repo; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,6 tok/s macro en TP=1 (T=1.0) y 116,0 tok/s en T=0.0; restauración de prefijos entre sesiones en 0,40–0,64 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño en disco | Contexto | Throughput documentado (TP=1, macro T=1.0) | Licencia |
|---|---|---|---|---|---|
| `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4` (este) | Drafter NVFP4 para Qwen4-35B-A3B | 448 MiB | ventana 2048 por capa | 112,6 tok/s | apache-2.0 |
| `DFlash2-NVFP4` (stock) | Drafter NVFP4 de referencia | no disponible | no disponible | 96,7 tok/s | no disponible |
| `doth4580/Qwen4-35B-A3B-DotH-DWarp-v2` | Drafter BF16 de origen | 765 MiB | ventana 2048 por capa | no disponible | apache-2.0 |
| `RadixArk/Qwen4-35B-A3B-NVFP4` | Cuantización NVFP4 del modelo objetivo | no disponible | no disponible | no aplica (no es drafter) | no disponible |

La comparación se limita a los artefactos citados en la model card; no se dispone de datos de otros drafters de la misma categoría para ampliar la tabla.

## Limitaciones y advertencias

- No es un modelo de lenguaje autónomo: solo genera tokens candidatos y requiere Qwen4-35B-A3B como verificador; no puede usarse para generación directa.
- Dependencia de hardware: el stack `veloGB10` está orientado a NVIDIA Blackwell sm_121a / GB10; no se documenta funcionamiento en otras arquitecturas.
- Dependencia de software: requiere `gb10_inference` y sus flags (`--df2-adapt`, `--df2-dual-block`, `--df2-tree-adapt`, `--df2-carry`, `--prefix-pool-gb`); no hay integración con ecosistemas estándar como vLLM o llama.cpp.
- El `PrefixPool` de referencia reserva 32 GB de VRAM, lo que condiciona el despliegue en GPUs con memoria limitada.
- Idiomas soportados no documentados; las capacidades multilingües dependen del modelo objetivo.
- Riesgo de alucinación: no aplica al drafter en sí (la verificación exacta garantiza paridad con el objetivo), pero el modelo objetivo puede alucinar como cualquier LLM.
- Sesgos: no documentados en la información disponible.
- La model card contiene datos truncados en la sección de benchmarks TP=8, por lo que las cifras de esa configuración no pueden verificarse.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo objetivo y del stack `veloGB10` por separado.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validación independiente de las cifras de rendimiento reportadas por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2-NVFP4
- Drafter BF16 de origen: https://huggingface.co/doth4580/Qwen4-35B-A3B-DotH-DWarp-v2
- Modelo objetivo: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 del objetivo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Packs Asym-TFQ5 del autor: https://huggingface.co/doth4580
