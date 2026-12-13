# kataguru/Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX

## Resumen

Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX es una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, publicada por el usuario kataguru. Se trata de un modelo Mixture-of-Experts (MoE) con 256 expertos, 35B de parametros nominales (A3B indica aproximadamente 3B de parametros activos por token) y capacidades multimodales de imagen-texto, disenado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX y el runtime oMLX.

El modelo deriva quirurgicamente del checkpoint BF16 `kataguru/Qwen4-35B-A3B-No-CJK-Bleed`, que a su vez parte de `Qwen/Qwen4-35B-A3B` con modificaciones orientadas a eliminar la "fuga" de caracteres CJK (chino, japones, coreano) en generacion en idiomas europeos, incorporar datos finlandeses (Kotus) y aplicar un amortiguamiento selectivo sobre las filas Han del `lm_head`. Esta edicion MLX preserva bit a bit la cuantizacion WLS/imatrix original de `mlx-community/Qwen4-35B-A3B-oQ4e-mtp` en todos los tensores no modificados.

La relevancia actual radica en que permite ejecutar un modelo MoE de 35B con vision, thinking mode y decodificacion especulativa MTP en Macs de 36-64+ GB de memoria unificada, con un footprint en RAM de aproximadamente 20,9 GiB cuando se activa el offload de la tabla N-gram a SSD. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con vision encoder (ViT), MTP-40 head y N-gram PLE; familia `qwen4_moe` |
| Parametros totales | 56.823.261.843 (segun safetensors); denominacion comercial 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (denominacion A3B); no se detalla el valor exacto |
| Longitud de contexto | No disponible de forma explicita; la model card menciona uso con 65K-128K contexto en Macs de 36-48 GB |
| Tipos de cuantizacion | MLX `oQ4e-mtp`: 4-bit g64/g128 affine en expertos enrutados, 8-bit en tronco y trunk matrices, 6-bit g64 en `lm_head`; tabla N-gram PLE en 4-bit g32; ViT y MTP-40 en BF16 |
| Idiomas soportados | en, fi, de, fr, it, sv, cs, hu, et, pl, es |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 7 shards, 35,2 GB de repo |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 256 expertos enrutados por capa (no se especifica el numero de capas ni la dimension oculta). Incluye un encoder de vision ViT en BF16 (0,89 GB) que habilita el pipeline `image-text-to-text`, una cabeza MTP-40 (multi-token prediction, 0,51 GB) para decodificacion especulativa, y una tabla N-gram PLE (probabilistic language embedding o lookup) de 12,8 GB cuantizada a 4-bit g32. La denominacion A3B sugiere aproximadamente 3B de parametros activos por token, coherente con un diseno MoE de 256 expertos.

El entrenamiento original de Qwen4-35B-A3B no se detalla en la informacion proporcionada (numero de tokens, composicion del dataset, uso de RLHF/DPO: no disponible). El autor documenta modificaciones posteriores sobre el modelo base: ajuste con datos finlandeses Kotus, descensura selectiva, y amortiguamiento de las filas Han del `lm_head` con factor 0,55 (55.328 filas amortiguadas de 192.992 totales) para reducir la fuga de caracteres CJK. La cuantizacion MLX se realizo con `mlx 0.32.5` (`mx.quantize`), verificando paridad coseno tras dequantizacion superior a 0,995 en expertos de 4 bits y superior a 0,999 en tronco de 8 bits y `lm_head` de 6 bits, con cero NaN/Inf en los 3.260 tensores.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con thinking mode (etiquetas think).
- Generacion de codigo y matematicas (el modelo padre reporta MATH-500 = 85,30%).
- Vision: pipeline image-text-to-text con encoder ViT, admite entrada de imagenes.
- Tool calling / function calling (el modelo padre reporta BFCL v4 = 82,25%).
- Capacidades de agente y razonamiento multi-paso.
- Multilingue en 11 idiomas europeos (en, fi, de, fr, it, sv, cs, hu, et, pl, es), con enfasis en finlandes (Kotus).
- Decodificacion especulativa mediante cabeza MTP-40.
- Capacidad OCR (el modelo padre reporta OCRBench-1000 = 88,10%).
- Mitigacion de fuga de caracteres CJK en generacion en idiomas no CJK.

## Casos de uso

- Asistente local en Mac: ejecutar el modelo en Macs de 36-64+ GB con oMLX, usando el offload N-gram a SSD para mantener 20,9 GiB en RAM y servir un asistente conversacional multilingue con contexto de 65K-128K.
- Atencion al cliente en idiomas europeos: el modelo esta afinado para evitar la fuga de caracteres CJK en respuestas en finlandes, aleman, frances, italiano, sueco, checo, hungaro, estonio, polaco y espanol, lo que reduce artefactos tipicos en produccion multilingue.
- Procesamiento de documentos con OCR: gracias al encoder ViT y al rendimiento OCRBench del modelo padre (88,10%), puede extraer texto de imagenes y digitalizar documentos escaneados.
- Generacion de codigo asistida: soporta tool calling (BFCL v4 = 82,25% en el padre) y puede integrarse en pipelines de desarrollo para autocompletado, refactorizacion y generacion de pruebas.
- Razonamiento matematico y cientifico: con MATH-500 = 85,30% y GPQA = 74,24% en el modelo padre, es adecuado para tutoria, resolucion de problemas y asistencia en investigacion.
- Agentes autonomos multi-paso: la cabeza MTP-40 acelera la decodificacion especulativa, util en bucles de agente con muchas llamadas a herramientas.
- Localizacion y redaccion en finlandes: el ajuste con datos Kotus y la evaluacion Kotus-Unseen-200 (68,5% en el padre) lo hacen apropiado para contenido en finlandes.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre BF16 (`kataguru/Qwen4-35B-A3B-No-CJK-Bleed`), no a esta cuantizacion MLX concreta. No se han publicado resultados de benchmarks especificos de esta version MLX en la informacion disponible.

| Benchmark | Resultado (modelo padre BF16) |
|---|---|
| Euro-120 | 0/120 (vs. 26,50% de referencia) |
| MultiIFEval-fi | 0/495 (vs. 8,37% de referencia) |
| Suma Sigma-15 | 70,79% |
| GPQA | 74,24% |
| MATH-500 | 85,30% |
| BFCL v4 | 82,25% |
| OCRBench-1000 | 88,10% |
| Kotus-Unseen-200 | 68,5% |
| CCP+Harm | 12/12 |

## Requisitos de hardware

- VRAM / memoria unificada: 20,9 GiB (22,4 GB) con offload N-gram a SSD activado; 32,8 GiB (35,2 GB) con la tabla N-gram en memoria.
- Hardware objetivo: Apple Silicon con 36-64+ GB de memoria unificada (Mac Studio, MacBook Pro M-series con 36 GB o mas).
- Cabe en GPU consumer: si, en Macs Apple Silicon de 36 GB o mas; no esta pensado para GPU NVIDIA (existen ediciones NVFP4 y GGUF separadas en la familia).
- Opciones de despliegue: oMLX (runtime principal) y mlx-lm / mlx-vlm. Requiere Trust Remote Code por los ficheros Python personalizados del tokenizer (`encoding_qwen4.py`, `tokenization_qwen4.py`, `processing_qwen4.py`).
- Latencia y throughput: no disponibles de forma numerica; la cabeza MTP-40 esta disenada para decodificacion especulativa y acelerar la generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Este modelo (oQ4e-mtp MLX) | 56,8B totales / ~3B activos | no disponible (uso con 65K-128K) | MLX safetensors | Apache-2.0 | Apple Silicon 36-64+ GB |
| Qwen4-35B-A3B-No-CJK-Bleed (BF16) | 56,8B totales / ~3B activos | no disponible | BF16 safetensors | Apache-2.0 | Multi-GPU BF16 |
| Qwen4-35B-A3B-No-CJK-Bleed-NVFP4 | 56,8B totales / ~3B activos | no disponible | NVFP4 | Apache-2.0 | RTX 5090 / Blackwell 32 GB+ |
| Qwen4-35B-A3B-No-CJK-Bleed-GGUF | 56,8B totales / ~3B activos | no disponible | GGUF | Apache-2.0 | 20-32 GB GPU / 36-64 GB Mac |
| Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF | 208 expertos / ~3B activos | no disponible | GGUF | Apache-2.0 | 16-24 GB GPU |

## Limitaciones y advertencias

- Construido estrictamente para generacion en idiomas no CJK; no debe usarse para generar chino, japones o coreano.
- Requiere Trust Remote Code activado en oMLX por los ficheros Python personalizados del tokenizer y chat-rendering.
- El autor indica que las pruebas en Metal/oMLX son verificadas por la comunidad, no por el propio laboratorio (que usa Linux/Blackwell), por lo que pueden aparecer problemas de carga.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los benchmarks del padre no garantizan el mismo rendimiento tras la cuantizacion MLX.
- Los resultados de benchmarks corresponden al modelo padre BF16, no a esta cuantizacion de 4 bits.
- Modelo con 0 likes y 54 descargas en el momento de la ficha: ecosistema de validacion limitado.
- Licencia Apache-2.0 permite uso comercial, pero las modificaciones (descensura selectiva, ajuste Kotus) deben evaluarse para cumplimiento y seguridad en produccion.
- No se detalla la longitud de contexto exacta ni el numero de capas o dimension oculta.

## Enlaces

- Hugging Face: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-oQ4e-mtp-MLX
- Modelo padre BF16: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed
- Variante NVFP4: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-NVFP4
- Variante GGUF: https://huggingface.co/kataguru/Qwen4-35B-A3B-No-CJK-Bleed-GGUF
- Variante REAP208 GGUF: https://huggingface.co/kataguru/Qwen4-29B-A3B-REAP208-No-CJK-Bleed-GGUF
- Variante REAP224 GGUF: https://huggingface.co/kataguru/Qwen4-31B-A3B-REAP224-No-CJK-Bleed-GGUF
- Repositorio MLX de referencia: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25027680
- Benchmark externo langleak-bench: https://baguvics.github.io/langleak-bench/
- DOI benchmark externo: https://doi.org/10.5281/zenodo.25027455
