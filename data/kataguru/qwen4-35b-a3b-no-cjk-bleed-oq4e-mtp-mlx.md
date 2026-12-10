# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX es una cuantización MLX de 4 bits (formato `oQ4e-mtp`) del modelo Qwen4-35B-A3B, publicada por el usuario kataguru bajo licencia Apache 2.0. Se trata de un modelo MoE (mixture of experts) con 256 expertos enrutados y aproximadamente 3 mil millones de parámetros activos por token, derivado quirúrgicamente del checkpoint BF16 canónico del mismo autor, que a su vez parte de Qwen4-35B-A3B y aplica una corrección del "script bleed" entre escrituras CJK y latinas, además de un ajuste específico para finés (norma Kotus) y un amortiguamiento de la matriz `lm_head` sobre filas Han.

El problema que aborda es concreto: los modelos multilingües de origen chino tienden a filtrar caracteres chinos, japoneses o coreanos en respuestas en lenguajes latinos, especialmente en contextos largos. Esta variante elimina ese sangrado mediante un dampening selectivo de las filas Han del `lm_head` (factor γ = 0,55 sobre 55.328 filas) y reentrena o ajusta el resto del vocabulario sin degradar las filas no Han, que permanecen bit-idénticas al modelo original. El resultado es un modelo pensado para usuarios europeos de Apple Silicon que necesitan generación de texto, visión y tool calling sin contaminación de escrituras.

La relevancia actual reside en su empaquetado para Apple Silicon: el formato `oQ4e-mtp` con descarga de la tabla N-gram a SSD permite ejecutar un modelo de 56.823.261.843 parámetros totales en Macs de 36-48 GB de memoria unificada, con un consumo de unos 20,9 GiB en RAM en modo offload, manteniendo visión ViT completa y cabezal MTP-40. El repositorio ocupa 35,2 GB y requiere Trust Remote Code por los ficheros personalizados de tokenizer y chat rendering.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 256 expertos enrutados, atención híbrida con capas GDN, cabezal MTP-40 y encoder ViT para visión |
| Parametros totales | 56.823.261.843 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3B (denominación A3B) |
| Longitud de contexto | No disponible de forma explícita; la model card menciona configuraciones de 65K-128K en `oMLX` |
| Tipos de cuantizacion | `oQ4e-mtp`: 4 bits grupo 64 en expertos enrutados, 8 bits en tronco (52 matrices), 6 bits grupo 64 en `lm_head`, BF16 en ViT y MTP-40 |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (7 shards), biblioteca `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 256 expertos enrutados y aproximadamente 3B de parámetros activos por token, sobre un total de 56.823.261.843 parámetros. Incorpora capas de atención híbrida con GDN (gated delta network), un encoder ViT de visión (0,89 GB en BF16) y un cabezal MTP-40 (multi-token prediction, 0,51 GB) para decodificación especulativa. La tabla N-gram PLE ocupa 12,8 GB en cuantización 4-bit grupo 32.

El entrenamiento parte del checkpoint BF16 canónico `kataguru/Qwen4-35B-A3B-No-CJK-Bleed` (versión v1.2-a050), que aplica ajuste Kotus para finés, desbloqueo selectivo y amortiguamiento Han sobre `lm_head` con factor 0,55. La cuantización MLX se realizó con `mlx 0.32.5` mediante `mx.quantize`, preservando bit a bit la cuantización WLS/imatrix original de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` en todos los tensores no modificados: 7.133 de 10.240 expertos enrutados (69,66%), las 192.992 filas no Han del `lm_head`, el ViT completo y el cabezal MTP-40. Solo se recuantizaron quirúrgicamente las 55.328 filas Han del `lm_head`, 52 matrices del tronco (capas L08-L33, `out_proj`/`o_proj` y `shared_expert.down_proj`) y 3.107 slices de expertos enrutados modificados. La verificación reporta paridad coseno superior a 0,995 en expertos de 4 bits y superior a 0,999 en tronco de 8 bits y `lm_head` de 6 bits.

## Capacidades

- Generación de texto multilingüe en once idiomas europeos (en, fi, de, fr, it, sv, cs, hu, et, pl, es).
- Razonamiento y matemáticas (el modelo padre reporta MATH-500 de 85,30% y GPQA de 74,24%).
- Generación de código, con soporte de tool calling y function calling (BFCL v4 de 82,25% en el padre).
- Capacidades de visión: pipeline `image-text-to-text` con encoder ViT completo, OCR (OCRBench-1000 de 88,10% en el padre).
- Modo thinking (razonamiento extendido) soportado en `oMLX`.
- Decodificación especulativa mediante cabezal MTP-40.
- Corrección de sangrado de escrituras CJK en salidas latinas, con dampening selectivo del 55,3% de filas Han del `lm_head`.
- Soporte específico de finés con norma Kotus (Kotus-Unseen-200 de 68,5% en el padre).
- Compatibilidad drop-in con `oMLX`, `mlx-lm` y `mlx-vlm`.
- Descarga de tabla N-gram a SSD para reducir la huella en memoria unificada.

## Casos de uso

- Asistencia multilingüe en finés para administración pública o servicios al ciudadano: el ajuste Kotus y la eliminación del sangrado CJK permiten respuestas en finés formal sin contaminación de caracteres Han, con contexto largo de 65K-128K en Macs de 48 GB.
- Atención al cliente automatizada en mercados europeos (alemán, francés, italiano, sueco, checo, húngaro, estonio, polaco, español): el modelo gestiona conversaciones multi-turno con contexto largo y evita filtraciones de escrituras no latinas.
- Procesamiento de documentos escaneados con OCR: el encoder ViT completo y el rendimiento OCRBench del padre (88,10%) permiten extraer texto de facturas, formularios y PDFs en pipelines de digitalización.
- Generación de código en producción con tool calling: el soporte BFCL v4 (82,25% en el padre) y el modo thinking permiten integrar el modelo en agentes que invocan APIs y ejecutan pasos múltiples.
- Razonamiento matemático y análisis técnico: el rendimiento MATH-500 de 85,30% y GPQA de 74,24% del padre lo hacen adecuado para asistencia en investigación y resolución de problemas cuantitativos.
- Despliegue local en Apple Silicon para desarrolladores: con 20,9 GiB en RAM en modo offload, cabe en Mac mini M5 Pro de 48 GB y permite trabajar con datos sensibles sin salir del dispositivo.
- Traducción y localización entre los once idiomas soportados, con especial atención a pares que incluyen finés y lenguas bálticas o eslavas, donde el sangrado CJK suele ser más problemático.
- Agentes autónomos con razonamiento multi-paso y visión: la combinación de MTP-40, thinking y ViT permite construir agentes que leen pantallas, razonan y ejecutan acciones en entornos de escritorio.

## Benchmarks y rendimiento

Los benchmarks publicados corresponden al modelo padre `kataguru/Qwen4-35B-A3B-No-CJK-Bleed` (BF16), no a esta cuantización MLX concreta. Se presentan como referencia.

| Benchmark | Resultado (modelo padre) |
|---|---|
| Euro-120 | 26,50% (frente a 0/120 en el modelo base sin corregir) |
| MultiIFEval-fi | 8,37% (frente a 0/495 en el modelo base) |
| Σ₁₅ (agregado) | 70,79% |
| GPQA | 74,24% |
| MATH-500 | 85,30% |
| BFCL v4 | 82,25% |
| OCRBench-1000 | 88,10% |
| Kotus-Unseen-200 | 68,5% |
| CCP+Harm | 12/12 |

No se han publicado resultados de benchmarks específicos para esta cuantización `oQ4e-mtp` en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20,9 GiB (22,4 GB) con descarga de tabla N-gram a SSD activada; 32,8 GiB (35,2 GB) con la tabla N-gram en memoria.
- Hardware objetivo: Apple Silicon con 36-64+ GB de memoria unificada (Mac mini M5 Pro 48 GB, Mac Studio, MacBook Pro de gama alta).
- No está pensado para GPUs NVIDIA ni para consumer GPU de PC; para ese entorno existen las variantes NVFP4 (RTX 5090/Blackwell 32 GB+) y GGUF (20-32 GB de VRAM) del mismo autor.
- Motor de despliegue: `oMLX` (recomendado), con compatibilidad con `mlx-lm` y `mlx-vlm`.
- Requiere activar Trust Remote Code en `oMLX` por los ficheros personalizados `encoding_qwen4.py`, `tokenization_qwen4.py` y `processing_qwen4.py`.
- Latencia y throughput: no disponibles en la información proporcionada.
- El autor indica que las pruebas en Metal real son verificadas por la comunidad, ya que su laboratorio usa GPUs Linux/Blackwell sin hardware Apple Silicon local.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX (este) | 56,8B totales / ~3B activos | 65K-128K (según configuración) | oQ4e-mtp (4/6/8 bits) | Apache 2.0 | Apple Silicon 36-64+ GB |
| Qwen4-35B-A3B-No-CJK-Bleed (padre BF16) | 56,8B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | Multi-GPU BF16 |
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | 56,8B totales / ~3B activos | No disponible | NVFP4 | Apache 2.0 | RTX 5090 / Blackwell 32 GB+ |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF | 56,8B totales / ~3B activos | No disponible | GGUF (APEX-Small/Medium/Good) | Apache 2.0 | GPU 20-32 GB / Mac 36-64 GB |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF | 208 expertos (29B-A3B) | No disponible | GGUF (IQ3_S, Q4_K_M, Q5_K_M) | Apache 2.0 | GPU 16-24 GB |

Las variantes REAP208 y REAP224 del mismo autor reducen el número de expertos (208 y 224 respectivamente) para bajar requisitos de memoria a costa de capacidad. La variante NVFP4 reporta GPQA 74,24%, BFCL v4 82,25% y OCRBench 88,1%, coincidiendo con el padre BF16. No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La corrección "No-CJK-Bleed" amortigua el 55,3% de filas Han del `lm_head` con factor 0,55; esto puede degradar la calidad en chino, japonés y coreano, idiomas que no figuran entre los soportados oficialmente.
- El modelo solo declara soporte para once idiomas europeos; el rendimiento en otros idiomas no está verificado.
- La cuantización de 4 bits en expertos enrutados y 6 bits en `lm_head` introduce pérdida de precisión respecto al padre BF16; la paridad coseno reportada es superior a 0,995 en expertos, pero no equivale a equivalencia funcional exacta.
- Las pruebas en Metal real no han sido realizadas por el autor (laboratorio Linux/Blackwell); la verificación en Apple Silicon es comunitaria y puede presentar problemas de carga en `oMLX`.
- Requiere Trust Remote Code, lo que implica ejecutar código Python del repositorio; debe revisarse antes de desplegar en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad para esta cuantización.
- El rendimiento en benchmarks corresponde al padre BF16; no hay datos publicados de esta cuantización MLX concreta.
- La decodificación especulativa MTP-40 y la descarga de tabla N-gram a SSD dependen del soporte de `oMLX`; en otros motores el comportamiento puede diferir.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales que conviene verificar en el repositorio original de Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es aún muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX
- Modelo padre BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante REAP208: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Cuantización MLX de referencia de la comunidad: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Paper en Zenodo: https://doi.org/10.5281/zenodo.25027680
