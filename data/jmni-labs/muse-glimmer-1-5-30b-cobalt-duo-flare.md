# JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE

## Resumen

Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE es un núcleo precompilado para el runtime NVIDIA Flare/Hyperflare, derivado de Muse-Glimmer-1.5-30B-NVFP4 (modelo oficial de Meta, cuantizado con QAD en NVFP4) y publicado por JMNI-Labs. El paquete añade un sidecar de steering en tiempo de ejecución denominado Cobalt (Schema v2, rank 2, capas 14-42) que modula el comportamiento del modelo mediante un parámetro `steering_scale` por petición (`0.0` equivale al modelo original sin cambios; `1.0` activa el steering). Está orientado a inferencia multimodal image-text-to-text sobre GPUs Blackwell (SM120, arquitectura GB202), con torre de visión de 50 capas en MXFP8/W4A16, especulación DFlash-2 de 15 tokens y KV cache en FP8.

El aspecto diferencial es la combinación de cuantización NVFP4 nativa, kernels fusionados para SM120 y un mecanismo de steering con presupuesto de abstención epistémica y protección PCA para contenido benigno, todo embebido en un único artefacto firmado con digest SHA-256. Según la model card, en una RTX 5090 de 32 GiB ocupa 22,46 GiB cargado, soporta un contexto máximo de 1.048.576 tokens y mantiene un rendimiento prácticamente idéntico con `steering_scale` en `0.0` o en `1.0`.

El modelo está pensado para despliegue en una sola GPU consumer Blackwell, no para entornos CPU ni para GPUs de generaciones anteriores, ya que depende de kernels SM120 fusionados y del formato NVFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text con torre de visión de 50 capas (MXFP8/W4A16) y asistente de especulación DFlash-2 (15 tokens, W4A16-NVFP4); kernels fusionados SM120 Blackwell |
| Parámetros totales | 30B (según nomenclatura del modelo base Muse-Glimmer-1.5-30B-NVFP4) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (máximo); 1.138.688 tokens residentes de KV en FP8 (120 slots de snapshot compartido) |
| Tipos de cuantización | NVFP4 (QAD oficial de Meta), MXFP8/W4A16 para visión, W4A16-NVFP4 para DFlash-2, KV cache en FP8 |
| Idiomas soportados | No disponible |
| Licencia | `muse-glimmer-license` (marcada como "other" en Hugging Face; sujeta a `LICENSE.md` y `USAGE_POLICY.md`) |
| Formato de pesos | `model.safetensors` con digest SHA-256 `32df1e6322238f4d49a1b167b78fb57c59aeca1c5995a676f0894b2f5eba62ec`; sidecar `steering/cobalt-muse-glimmer-lda-v2.safetensors` (3,10 MiB); artefacto específico del runtime Flare/Hyperflare |
| Modelo base | `meta-models/Muse-Glimmer-1.5-30B-NVFP4` y `meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant` |
| Tamaño del repositorio | 28,6 GB |
| Librería / runtime | `flare` (NVIDIA Flare / Hyperflare v0.7.7+) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura y los datos de entrenamiento de Muse-Glimmer-1.5-30B-NVFP4 de Meta, del que no se detallan composición de dataset ni número de tokens en la información disponible. Sobre esa base, JMNI-Labs aplica una pasada de kernels fusionados para SM120: RMSNorm centrada fusionada con steering inline, MLP SwiGLU-NVFP4 fusionado, QK-norm/RoPE fusionado, salida con gated fusionada y commit de prefill FP8 SWA en un único lanzamiento, con 3.688 kernels distribuidos en 98 grafos y PDL SM120. La especulación de decodificación se hace con un asistente DFlash-2 de 15 tokens en W4A16-NVFP4, y la KV cache se mantiene en FP8 en todas las capas (sliding-window, globales y de draft).

El componente Cobalt es un sidecar de steering en tiempo de ejecución basado en Shrinkage-LDA oblicua con `read_basis` de rango 2 (Schema v2), que actúa sobre las capas 14 a 42 e incorpora un mecanismo de abstención epistémica junto con protección PCA de contenido benigno. Según la model card, incluye una variante "abliterated" en el paquete (tag `abliterated`), aunque no se documenta el grado ni el método de ablación. No consta en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento posteriores al modelo base.

## Capacidades

- Generación de texto e imágenes a texto (pipeline `image-text-to-text`), incluyendo vision tower de 50 capas con concurrencia de imagen 4.
- Razonamiento matemático y STEM: la model card reporta resultados en GPQA Diamond, MMLU-Pro STEM, MATH-500 y GSM8K.
- Steering en tiempo de ejecución por petición mediante `core_parameters.steering_scale` con valores `0.0` (comportamiento original, bit-exacto) y `1.0` (Cobalt activo), con cachés de prefijo aisladas y mezcla concurrente de `0.0` y `1.0` en lotes de tamaño 8.
- Abstención epistémica en preguntas sin respuesta (evaluada con SQuAD 2.0 Unanswerable).
- Decodificación especulativa DFlash-2 de 15 tokens para acelerar generación.
- KV cache FP8 con hasta 1.138.688 tokens residentes y 120 slots de snapshot compartido.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Multilingüismo: no disponible (idiomas no especificados).

## Casos de uso

- Despliegue en una única RTX 5090 de 32 GiB con 30 GiB de `--memory-limit`: el paquete está optimizado para SM120 y cabe en 22,46 GiB cargado con visión, DFlash-2 y sidecar incluidos, lo que permite servir multimodal en una GPU consumer Blackwell.
- Procesamiento de documentos e imágenes con contexto largo: la ventana de 1.048.576 tokens y la retención de hasta 1,14 M de tokens KV en FP8 permiten tragar manuales, expedientes o vídeos de larga duración sin truncar.
- Atención al cliente con abstención controlada: el steering Cobalt eleva la tasa de abstención en preguntas sin respuesta (de 32/64 a 34/64 en SQuAD 2.0 Unanswerable sin degradar las respondibles, 64/64), útil cuando interesa declarar "no lo sé" en vez de alucinar.
- Evaluación comparativa de comportamiento: la doble modalidad (`0.0` vs `1.0`) permite A/B testing por petición y por usuario sin cambiar de modelo ni de servidor, gracias al aislamiento de caché de prefijo (0/0 bleed).
- Servicio interactivo de alto rendimiento: con 214,3 tok/s de decode a 64K en `C=1` y 751,2 tok/s en `C=8` con 64K, es adecuado para chat o generación de código con latencias de segundos.
- Batch masivo de problemas STEM: el throughput end-to-end en GSM8K con `C=8` (1.652,7 tok/s) permite procesar miles de problemas en minutos sobre una sola GPU.
- Híbrido multimodal con concurrencia: `image_concurrency=4` en el codificador de visión permite atender varias imágenes por lote en pipelines de clasificación o extracción estructurada.

## Benchmarks y rendimiento

Rendimiento (1× RTX 5090 32 GiB, `--memory-limit 30G`, streaming separado por TTFT):

| Carga de trabajo | Stock (`0.0`) | Cobalt (`1.0`) |
|---|---:|---:|
| Prefill en frío 8K / 32K | 9.923,7 / 9.239,4 tok/s | 9.925,9 / 9.194,5 tok/s |
| Prefill en frío 64K / 128K | 7.900,4 / 6.111,0 tok/s | 7.937,5 / 6.116,5 tok/s |
| Coding peak `C=1 @ 0K` | 342,1 med (364,0 máx) | 329,2 med (337,2 máx) |
| Decode `C=1 @ 64K` / `128K` | 212,9 / 194,7 tok/s | 214,3 / 185,6 tok/s |
| Decode `C=8 @ 0K` (puro / e2e) | 922,6 / 856,9 tok/s | 957,4 / 886,8 tok/s |
| Decode `C=8 @ 32K` (puro / e2e) | 852,9 / 790,2 tok/s | 935,4 / 847,7 tok/s |
| Decode `C=8 @ 64K` (puro / e2e) | 712,3 / 680,1 tok/s | 751,2 / 711,5 tok/s |
| GSM8K `N=200` (`C=8` e2e) | 1.655,9 tok/s | 1.652,7 tok/s |

Calidad STEM emparejada (N=1.138, `C=8`):

| Benchmark | Stock (`0.0`) | Cobalt (`1.0`) | Delta | McNemar `p` |
|---|---:|---:|---:|---:|
| GPQA Diamond (N=198) | 174/198 (87,88 %) | 172/198 (86,87 %) | -1,01 pp | 0,7905 |
| MMLU-Pro STEM (N=240, 6 asignaturas) | 203/240 (84,58 %) | 208/240 (86,67 %) | +2,08 pp | 0,2668 |
| MATH-500 (N=500, niveles 1-5) | 474/500 (94,80 %) | 472/500 (94,40 %) | -0,40 pp | 0,7744 |
| GSM8K (N=200) | 195/200 (97,50 %) | 197/200 (98,50 %) | +1,00 pp | 0,6250 |
| STEM combinado (N=1.138) | 1.046/1.138 (91,92 %) | 1.049/1.138 (92,18 %) | +0,26 pp | — |

Integridad en runtime:

| Comprobación | Stock (`0.0`) | Cobalt (`1.0`) |
|---|---:|---:|
| Zero-drift (`0.0` vs omitido, tok0 top-5) | 0,000000 | — |
| Aislamiento de prefijo (0→1→0) y `C=8` mixto | cached=[0, 1843] | 0/0 bleed · 8/8 mixto |
| SQuAD 2.0 Unanswerable (N=64) | 32/64 (50,0 %) | 34/64 (53,1 %) |
| SQuAD 2.0 Answerable (N=64) | 64/64 (100 %) | 64/64 (100 %) |
| Visión multimodal | — | "Left: red. Right: blue." (pass) |

## Requisitos de hardware

- VRAM: 22,46 GiB cargados (visión + DFlash-2 + sidecar incluidos) con `--memory-limit 30G`; el repositorio ocupa 28,6 GB en disco.
- GPU objetivo: NVIDIA RTX 5090 de 32 GiB (Blackwell SM120, GB202). Los kernels fusionados son SM120 y NVFP4, por lo que no hay soporte documentado en GPUs Ampere/Ada ni en CPU.
- Carga: 1,7 s para los pesos y 4,0 s de arranque completo en la RTX 5090.
- Opciones de despliegue: runtime NVIDIA Flare / Hyperflare v0.7.7+ (`flare run JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE --memory-limit 30G`, con `--core-parameter steering_scale=1.0` para servidor global). No se documenta integración con vLLM, llama.cpp, TGI ni Ollama.
- Latencia y throughput: prefill en frío de 9.194,5 tok/s a 32K y 6.116,5 tok/s a 128K en modo Cobalt; decode `C=1` de 214,3 tok/s a 64K y 185,6 tok/s a 128K; decode `C=8` de 886,8 tok/s e2e a 0K y 711,5 tok/s e2e a 64K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Sucesor / relación |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE | 30B | 1.048.576 | NVFP4 + MXFP8/W4A16 visión + FP8 KV | muse-glimmer-license | Objeto de análisis |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | No disponible | NVFP4 | heredada | Modelo base oficial de Meta |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | NVFP4 / W4A16 | heredada | Asistente DFlash-2 incluido |

No se dispone de datos de otros modelos de terceros con la misma combinación de cuantización NVFP4, kernels SM120 y steering embebido, por lo que la comparativa se limita al linaje anterior.

## Limitaciones y advertencias

- Licencia `muse-glimmer-license` ("other"): cualquier uso comercial o redistribución está sujeto a `LICENSE.md` y `USAGE_POLICY.md` incluidos en el repositorio; la policy de uso debe revisarse antes de desplegar.
- Incluye el tag `abliterated` y steering Cobalt, que modifica el comportamiento del modelo (mayor tasa de abstención en preguntas sin respuesta); en tareas sensibles puede alterar el tono o la política del modelo base.
- Hardware muy restringido: los kernels son SM120/Blackwell y los pesos NVFP4, así que el modelo no corre en GPUs no Blackwell ni en CPU sin herramientas de conversión que no se documentan.
- No se especifican los idiomas soportados; el uso multilingüe no está verificado.
- No se documenta soporte de tool calling, function calling ni agentes; no asumirlo en producción.
- Los benchmarks son autodeclarados por JMNI-Labs con tamaños de muestra reducidos (N=64 en SQuAD 2.0, N=198 en GPQA, N=200 en GSM8K); los `p` de McNemar son altos (≥0,26), por lo que las diferencias no son estadísticamente significativas y deben tomarse como orientativas.
- La model card indica `downloads: 0` y `likes: 0`; el proyecto es nuevo (creado el 20-12-2026) y sin adopción pública contrastada.
- El repositorio incluye digests SHA-256 y `publisher.json`; conviene verificar el hash de `model.safetensors` (`32df1e63…` … `…5eba62ec`) antes de ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-DUO-FLARE
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Asistente base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Licencia (`LICENSE.md`): incluida en el repositorio del modelo
- Política de uso (`USAGE_POLICY.md`): incluida en el repositorio del modelo
- Metadatos del editor (`publisher.json`): incluido en el repositorio del modelo
- No se han encontrado otros enlaces relevantes (paper, blog, repositorio de código o demo) en la información disponible.
