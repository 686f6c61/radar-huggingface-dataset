# MyEcoria/olala-VL

## Resumen
Olala-VL v4 (`Olala-v1.0-mini-7A1B-VL-v4-naflex`) es un modelo vision-language (VLM) multimodal multilingüe de tipo MoE, publicado por MyEcoria en Hugging Face el 10 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Deriva mediante fine-tuning de `OVHaiLLM/Olala-v1.0-mini-7A1B` (7.380.323.312 parámetros totales, aproximadamente 1.000 millones activos) combinado con el codificador visual `google/siglip2-so400m-patch16-naflex`.

Resuelve tareas de razonamiento sobre imagen y texto en ocho idiomas, con énfasis en documentos de alta resolución (OCR de página completa, gráficos y tablas), razonamiento espacial, matemáticas y código. A diferencia de otros VLM de tamaño similar, separa los tokens de imagen de los expertos de texto: los 256 expertos enrutados en las 36 capas MoE mantienen los pesos congelados (`max_abs_diff = 0.0`) y las decisiones se injertan en bloques `VisionFFN` específicos para tokens visuales. Es relevante porque se entrenó de extremo a extremo en una única GPU de consumo (AMD Radeon RX 9070 de 16 GB con kernels Triton para ROCm RDNA 4) y la cuantización GGUF está publicada aparte en 23 formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 MIMO + Diff-TPA Attention con MoE (36 capas MoE), más encoder SigLIP2 NaFlex y `VisionFFN` por capa |
| Parametros totales | 7.380.323.312 (~7,38B) |
| Parametros activos | ~1B (enalties activos; los tokens de texto no atraviesan `VisionFFN`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (23 formatos, de 1-bit a BF16) + `mmproj` visual en BF16, F16 y Q8_0 |
| Idiomas soportados | en, fr, es, de, it, pt, zh, ja (8 idiomas; tags de Hub solo en/fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 38,4 GB, BF16; `custom_code` en transformers) |

## Arquitectura y entrenamiento
El backbone de lenguaje es una mezcla híbrida de 36 capas con 29 capas Mamba-3 MIMO y 7 capas de atención Diff-TPA, más 36 capas MoE con 256 expertos enrutados ReLU². La parte visual usa `google/siglip2-so400m-patch16-naflex` (427,0M parámetros, con soporte nativo de relación de aspecto y tiling HD) y un proyector de 2×2 Pixel-Unshuffle + RMSNorm + SwiGLU MLP + `image_newline` aprendido (9,4M parámetros). Se añaden 36 bloques densos `VisionFFN` (169,9M parámetros) que solo se activan con tokens de imagen, y se entrenan 813,9M parámetros del LLM (mixers Mamba-3, atención Diff-TPA, routers y expertos compartidos).

El entrenamiento se hizo completo en BF16 en una sola AMD Radeon RX 9070 (16 GB, `gfx1201`/RDNA 4) con 15 GiB de RAM de host, usando kernels propios Triton: Flash-Mamba3 SSD Wave32, decodificación Mamba-3 11,6× más rápida, FlashAttention-2 Wave32 con `softcap=150`, AdamW híbrido CPU y una pérdida combinada con entropía cruzada del LM-head congelado en trozos y Dr.GRPO. Las fases de SFT (2 y 2b, 2.000 pasos) usaron exclusivamente datasets con licencias permisivas (Apache-2.0, ODC-BY, CC-BY-4.0, MIT, dominio público; sin datos CC-BY-NC) descontaminados frente a 27.071 embeddings de imagen de 49 benchmarks (similitud coseno SigLIP2 + dHash de 64 bits) y 13.827 6-gramas de código / 527 firmas de funciones de HumanEval+ y MBPP+. Las fases posteriores y la lista completa de datasets quedan truncadas en la model card.

## Capacidades
- Descripción y问答 de imagen (`image-text-to-text`), con respuestas en frase completa y formato bare numérico/booleano cuando se solicita explícitamente.
- OCR de documentos, páginas completas, gráficos, tablas e infográficos de alta resolución (con tiling HD vía NaFlex).
- Razonamiento visual espacial y comparativo (CV-Bench, BLINK, RealWorldQA).
- Modo "Visual Thinking" con razonamiento previo a la respuesta (etiquetas think / `analysis` implícitas) y soporte de multi-turno con imagen.
- Matemáticas y código: GSM8K, MATH-500, GSM-Symbolic, HumanEval+, LiveCodeBench v6.
- Conversación multilingüe en 8 idiomas entrenados, con generalización zero-shot a nl, ko, ar y pl.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcial (thinking y multi-turno); no se documentan herramientas.

## Casos de uso
- Atención al cliente sobre capturas de pantalla: el modelo entra en modo conversacional multiturno con imagen y responde en el idioma del usuario; el entrenamiento en 8 idiomas y la verificación de compliance de idioma (100% en los 8 entrenados) lo hacen apto para mercados europeos.
- Digitalización de documentos: OCR de páginas completas con 56,2% en páginas de web y artículos, y 70,7% en DocVQA; se usaría como extractor de campos estructurados sobre capturas de factura o formulario antes de validación humana.
- Análisis de gráficos e infográficos: 39,5% en InfographicVQA y 68,0% en MATH-500 permiten responder preguntas cuantitativas sobre plots en un asistente de business intelligence.
- Verificación de UI y QA visual en CI: dado un screenshot de página web, responde preguntas de estado y comparación; el Modo Thinking eleva BLINK en 13,3 puntos, útil para regresiones visuales.
- Asistente de código con contexto visual: descripción de diagramas o errores en pantalla y generación de fragmentos (HumanEval+ 61,0%, LiveCodeBench v6 31,6%); integrable en editores o pipelines de revisión.
- Despliegue en cliente ligero: con GGUF UD-Q4_K_M en `llama-server` sobre ROCm, el modelo ofrece paridad cuantizada (79,7% frente a 76,3% de Q8_0) y puede correr en GPU de consumo para asistentes offline.
- Tutor de matemáticas con imagen: a partir de una foto de un problema, aplica el modo Thinking antes de responder; MATH-500 68,0% y GSM-Symbolic 76,0% lo sitúan por encima de alternativas de 2B según la model card.

## Benchmarks y rendimiento
Datos reportados en la model card (split `final` no visto, comparativa interna):

| Benchmark | Olala-VL v4 | Referencia indicada |
|---|---|---|
| Agregado visual (15 benchmarks) Direct / Think | 48,91% / 48,26% | v3: 47,46% / 46,77% (+1,45 / +1,49 pts) |
| DocVQA | 70,7% | +14,1 pts vs v3 |
| BLINK (Think) | 51,3% | +13,3 pts vs v3 |
| CV-Bench (Think) | 66,0% | +10,0 pts vs v3 |
| OCRBench_v2_En | 37,9% (página completa 56,2%) | +7,6 / +20,4 pts vs v3 |
| RealWorldQA | 56,0% | +7,3 pts vs v3 |
| InfographicVQA | 39,5% | +7,1 pts vs v3 |
| MMMU-Pro | 30,0% | #1 de 3 VLM comparados |
| MathVision | 15,3% | #1 de 3 VLM comparados |
| Agregado matemáticas/código/razonamiento (Think) | 58,35% | Base Olala-7A1B +17,3 pts; LFM3-VL-2B +11,4 pts; Qwen3.5-2B +28,2 pts |
| GSM8K | 80,7% | no disponible |
| MATH-500 | 68,0% | no disponible |
| GSM-Symbolic | 76,0% | no disponible |
| HumanEval+ | 61,0% (164/164) | no disponible |
| LiveCodeBench v6 (2025) | 31,6% | no disponible |
| MMLU-Pro | 40,7% | no disponible |
| AyaVisionBench (idioma de respuesta, 8 idiomas) | 100,0% (480/480) | - |
| AyaVisionBench zero-shot (nl/ko/ar/pl) | 99,2% (238/240) | - |
| Paridad GGUF (Q8_0 vs UD-Q4_K_M) | 76,3% vs 79,7% (n=80 vision) | acuerdo 95,0% |

## Requisitos de hardware
- VRAM orientativa: no disponible en la model card; el entrenamiento se realizó en 16 GB (RX 9070) en BF16 con optimizaciones, y los GGUF de 1-bit a BF16 cubren desde pocos GB hasta ~16 GB para el peso del lenguaje.
- GPU recomendadas: AMD Radeon RX 9070 (16 GB, referencia de entrenamiento; paridad verificada en `llama-server` ROCm); GPUs NVIDIA A100/H100/RTX 4090 son compatibles vía transformers/llama.cpp aunque no se publican cifras concretas.
- Consumer GPU: sí, el diseño apunta a GPU de consumo única con cuantización Q4/Q5/Q8.
- Despliegue: `llama-server` (llama.cpp) con parche de visión y `mmproj-{BF16,F16,Q8_0}`; transformers con `trust_remote_code` dado el `custom_code`; vLLM/TGI no documentados.
- Latencia y throughput: no disponible (el autor cita 11,6× en decodificación Mamba-3 con su kernel Triton, sin valores absolutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Olala-VL v4 | 7,38B totales / ~1B activos | no disponible | 58,35% agregado Think (math/code/reasoning); DocVQA 70,7% | Apache-2.0 | HF + GGUF (23 formatos) |
| Olala-VL v3 | mismas base | no disponible | 46,77% agregado Think; inferior en todos los benchmarks listados | Apache-2.0 | disponibilidad no indicada |
| LFM3-VL-2B | 2B (según nombre) | no disponible | -11,4 pts en agregado Think | no disponible | no disponible |
| Qwen3.5-2B | 2B (según nombre) | no disponible | -28,2 pts en agregado Think | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinación inherente en tareas visuales y de OCR de texto pequeño; los propios valores absolutos (OCRBench 37,9%, MathVision 15,3%) indican margen de error alto en razonamiento complejo.
- Cumplimiento de idioma medido en benchmarks concretos, no garantizado en dominios o prompts fuera de distribución; los tags del Hub solo listan en/fr aunque la card declara 8 idiomas.
- La longitud de contexto no está documentada; planificar producción sin asumir ventanas amplias.
- Licencia Apache-2.0: uso comercial permitido con obligaciones de atribución; los datasets de entrenamiento citados son permisivos, pero la card está truncada en la lista de fases, por lo que conviene verificar el inventario completo antes de uso empresarial.
- Requiere `trust_remote_code` en transformers por el `custom_code`; revisar el código remoto antes de desplegar en entornos sensibles.
- El modo Thinking consume más tokens y aumenta la latencia; los benchmarks "Think" y "Direct" difieren y no son intercambiables.
- Las métricas provienen exclusivamente del autor; no hay validación independiente.
- Modelo base con fechas de diciembre de 2026 y pocas descargas (179) y likes (4): ecosistema y soporte limitados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/MyEcoria/olala-VL
- Cuantizaciones GGUF: https://huggingface.co/MyEcoria/olala-VL-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Encoder visual: https://huggingface.co/google/siglip2-so400m-patch16-naflex
- Otros enlaces (paper, blog, demo): no disponible
