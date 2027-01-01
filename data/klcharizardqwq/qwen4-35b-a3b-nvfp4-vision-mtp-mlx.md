# klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX

## Resumen

Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX es una conversión experimental de precisión mixta publicada por el usuario klcharizardqwq, pensada para ejecutar el modelo Qwen4-35B-A3B en Apple Silicon mediante la librería MLX. Toma como base el checkpoint cuantizado en NVFP4 de NVIDIA y el modelo original de Qwen, y lo reempaqueta en un único repositorio que incluye el modelo de lenguaje, la tabla de embeddings de n-gramas, el codificador de visión, el fusionador multimodal y la cabeza nativa de predicción multi-token (MTP). El resultado ocupa 34,5 GB en 20 shards con 2.844 tensores y 32,143 GiB de datos de tensor.

El modelo corresponde a la familia Qwen4-35B-A3B, un Mixture-of-Experts de aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token, con soporte de visión y pipeline image-text-to-text. La conversión es relevante porque conserva byte a byte los expertos enrutados en NVFP4 originales de NVIDIA (E2M1 con escalas E4M3 cada 16 pesos) y convierte selectivamente otros módulos a formatos afines para MLX, reduciendo el tamaño de 113,65 GB en BF16 a 34,51 GB con un incremento de perplejidad en WikiText-2 de solo +0,334% frente a BF16. Se trata de una publicación con 72 descargas y 1 like, de autor individual y con validación limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (qwen4_moe), con codificador de visión, fusionador multimodal y cabeza MTP |
| Parámetros totales | 35B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | 3B (según el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 nativo en expertos enrutados, affine 4-bit en tabla de n-gramas, affine 8-bit en atención, expertos compartidos, embeddings, LM head, proyecciones PLE, visión y MTP; BF16 en hyper-connections, routers, normas, convoluciones y position embeddings de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en 20 shards (MLX), 34,5 GB en disco |
| Pipeline | image-text-to-text |
| Librería | MLX |
| Tamaño del repositorio | 34,5 GB (34,51 GB sumando los shards en GB decimales) |
| Fecha de creación | 2026-12-29 |
| Descargas / likes | 72 / 1 |

Desglose del almacenamiento de tensores según la model card:

| Formato | Almacenamiento de tensores (GiB) |
|---|---|
| BF16 + FP32 + I64 | 0,963 |
| affine 4-bit | 10,729 |
| affine 8-bit | 3,576 |
| NVFP4 nativo | 16,875 |

## Arquitectura y entrenamiento

La conversión parte del checkpoint NVFP4 de NVIDIA (nvidia/Qwen4-35B-A3B-NVFP4), que a su vez deriva del Qwen4-35B-A3B original de Qwen. El modelo es un MoE con expertos enrutados en las 40 capas; esta release conserva esos expertos en NVFP4 byte a byte, incluyendo los códigos E2M1, las escalas E4M3 por cada 16 pesos y los multiplicadores FP32 por proyección de experto. La inferencia usa activaciones en punto flotante (W4A16); las escalas de entrada W4A4 de NVIDIA se archivan aparte solo como referencia.

El resto de los módulos se reconvirtió a formatos afines: los 128 shards de n-gramas en FP8 pasan a affine 4-bit en grupos de 64 con su multiplicador FP32 compartido; atención, expertos compartidos, embeddings de token, LM head, proyecciones PLE, matrices elegibles de visión y proyecciones MTP (incluidos sus expertos) usan affine 8-bit en grupos de 64; y hyper-connections, routers, normas, convoluciones, position embeddings de visión, controles recurrentes y las proyecciones descendentes del FFN de visión de 4.304 anchos permanecen en BF16. La conversión utiliza el checkpoint de NVIDIA directamente, sin calibración ni entrenamiento adicional, y las nuevas magnitudes affine introducen pérdida. El autor no documenta la composición del dataset ni si el modelo base pasó por RLHF o DPO. Incluye la cabeza nativa de predicción multi-token, que habilita decodificación especulativa dentro de oMLX.

## Capacidades

- Generación de texto y comprensión de imágenes mediante pipeline image-text-to-text.
- Razonamiento y generación de código y matemáticas (asumibles por la familia Qwen4-35B-A3B, no verificados en esta release).
- Modo de predicción multi-token (MTP) para decodificación especulativa, activable como "Lightning MTP" en oMLX.
- Tabla de embeddings de n-gramas incluida en el repositorio, con opción de offload a SSD en oMLX si falta memoria.
- Capacidades multilingües: no disponibles, la model card no especifica idiomas.
- Soporte de tool calling y agentes: no disponible, no se documenta en esta release.
- Capacidades especiales: visión (codificador y fusionador incluidos), MTP, hyper-connections, controles recurrentes y proyecciones PLE en el checkpoint.
- Ejecución en Apple Silicon con oMLX usando el motor visión-lenguaje integrado con soporte `qwen4_moe` y NVFP4 escalado.

## Casos de uso

- Comprensión de imágenes en local en un Mac: el repositorio incluye codificador de visión, fusionador multimodal y position embeddings en BF16, de modo que se puede preguntar sobre imágenes sin salir del portátil. La model card advierte que la comprensión de imágenes está sin verificar, así que conviene validarla antes de producción.
- Prototipado de asistentes multimodales en Apple Silicon: oMLX permite arrancar con un prompt corto y MTP desactivado, lo que facilita pruebas rápidas de un modelo de 35B MoE en hardware de sobremesa a cambio de algunas pérdidas de calidad.
- Evaluación de cuantización en investigación: el repositorio incluye `conversion_report.json`, `SHA256SUMS` y una comparación en WikiText-2 frente a BF16 y oQ4e, útil para quien quiera estudiar el impacto de NVFP4 y affine en perplexity y acuerdos top-1 sin rehacer la conversión.
- Generación de texto con contexto largo: el modelo base Qwen4-35B-A3B es apto para tareas de contexto extendido, pero la model card indica que la longitud de contexto y el rendimiento en contexto largo de esta release están sin verificar; úsese como base para pruebas controladas.
- Aceleración de inferencia de auto-regresión: la cabeza MTP y el modo Lightning MTP de oMLX permiten evaluar decodificación especulativa en Mac; la tasa de aceptación de MTP está declarada como no verificada.
- Experimentos de despliegue mixto NVFP4/affine: útil para grupos que quieran medir las diferencias de kernel y precisión de activaciones entre la ejecución NVFP4 de NVIDIA y esta adaptación MLX en W4A16, con expertos idénticos pero redondeos distintos.

## Benchmarks y rendimiento

Comparación en WikiText-2 (8 ventanas no solapadas de 512 predicciones, semilla 1729; NVIDIA L4, Transformers 5.27.1, proyección de salida FP32; solo predicción de texto):

| Checkpoint Qwen4 35B A3B | Tamaño del modelo | Acuerdo top-1 con BF16 ↑ | Perplejidad ↓ | Cambio de PPL frente a BF16 ↓ |
|---|---:|---:|---:|---:|
| Qwen4 BF16 | 113,65 GB | 100,00% | 9,1457 | Referencia |
| NVFP4 (esta release) | 34,51 GB | 89,11% | 9,1763 | +0,334% |
| MLX Community oQ4e MTP | 35,22 GB | 88,94% | 9,2102 | +0,705% |

El intervalo de confianza bootstrap del 95% apareado sobre las ocho ventanas incluyó el cero para ambas diferencias, por lo que las diferencias observadas no son estadísticamente significativas. El autor no publica resultados en benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 34,5 GB en safetensors; con activaciones, contexto, imágenes y buffers de trabajo se necesita bastante más memoria unificada, aunque la model card no da cifras concretas.
- GPU recomendadas: Apple Silicon (requiere MLX). No se admiten A100, H100 o RTX 4090 como destino oficial de esta release; la model card y los criterios de oMLX apuntan a Mac.
- Cabe en GPU de consumo: en Mac con 64 GB de memoria unificada o más debería ser viable con margen (32,143 GiB de datos de tensor más contexto); con 48 GB conviene usar offload de la tabla de n-gramas a SSD. Las cifras exactas no están documentadas.
- Opciones de despliegue: oMLX (recomendado por el autor, con motor visión-lenguaje, `qwen4_moe`, NVFP4 escalado, Lightning MTP y SSD offload) y MLX-VLM con cargador de expertos escalado. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que la velocidad está sin verificar.

## Comparativa con modelos similares

| Modelo | Tamaño | Formato | Acuerdo top-1 WikiText-2 | PPL WikiText-2 | Licencia | Destino |
|---|---:|---|---:|---:|---|---|
| Esta release (NVFP4-Vision-MTP-MLX) | 34,51 GB | MLX safetensors, NVFP4 + affine mixto | 89,11% | 9,1763 | Apache 2.0 | Apple Silicon (MLX) |
| Qwen4-35B-A3B BF16 | 113,65 GB | BF16 | 100,00% | 9,1457 | Apache 2.0 | Genérico |
| mlx-community Qwen4-35B-A3B-oQ4e-mtp | 35,22 GB | MLX oQ4e | 88,94% | 9,2102 | Apache 2.0 | Apple Silicon (MLX) |
| nvidia/Qwen4-35B-A3B-NVFP4 | no disponible | NVFP4 (NVIDIA) | no disponible | no disponible | Apache 2.0 (según cadena de modelos base; verificar) | NVIDIA GPU |

La release objeto de esta ficha gana ligeramente a la variante oQ4e de mlx-community en acuerdo top-1 (0,17 puntos porcentuales) y en perplejidad (9,1763 frente a 9,2102), con 0,70 GB menos de almacenamiento, diferencias pequeñas y no significativas según los intervalos bootstrap del autor.

## Limitaciones y advertencias

- Conversión experimental de autor individual: no hay entrenamiento ni calibración adicionales; las magnitudes affine son pérdidas y la precisión de activaciones y el redondeo de kernels difieren de la inferencia de NVIDIA.
- Validación limitada: la model card declara sin verificar la comprensión de imágenes, el contexto largo, la tasa de aceptación de MTP y la velocidad. Solo se confirma que el modelo arranca en oMLX sobre un Mac.
- Riesgo de alucinación: no evaluado en esta release; al ser una cuantización W4A16 con perdida de precisión en varias capas, conviene validar tareas críticas frente al BF16 de referencia.
- Idiomas: no disponibles; no se puede asumir cobertura multilingüe más allá de lo que declare el modelo base.
- Licencia: Apache 2.0 según la model card, pero deriva de nvidia/Qwen4-35B-A3B-NVFP4 y Qwen/Qwen4-35B-A3B; conviene revisar las condiciones de ambos modelos base antes de uso comercial.
- Ejecución de código remoto: el repositorio incluye archivos Python de tokenizer y processor que pueden requerir ejecución de código remoto; la model card pide revisarlos antes de autorizar. Existe una versión compatible en `tokenizer-compat/`.
- Memoria: con 32,143 GiB de datos de tensor más contexto e imágenes, el margen de memoria en Mac puede ser insuficiente; usar SSD offload para la tabla de n-gramas si va justo.
- Alcance del recuento de parámetros sin verificar: no deben inferirse VRAM exactas a partir del nombre 35B-A3B; usar el tamaño real del repositorio como referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX
- Revisión concreta de esta release en HF: https://huggingface.co/klcharizardqwq/Qwen4-35B-A3B-NVFP4-Vision-MTP-MLX/tree/9d3971b579184f4c18fd08c4fafb7ac658768c09
- Modelo base de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión BF16 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4/tree/00b1f612ea8c24739c2fc38d010d92ce54349e22
- MLX Community oQ4e MTP (comparativa): https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp/tree/d1223e32c3fcd2bcd984824c7ec2f5d7bd55921e
- Implementación oMLX para Qwen4: https://github.com/jundot/omlx/tree/c3cee66a5d9e267cac010d298372d1209747e8db/omlx/patches/mlx_vlm_qwen4_exp_compat
- Cargador de expertos NVFP4 en MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/blob/36494b42c7676081aa3c14878b3175b90c2fedf4/mlx_vlm/quantization/nvfp4.py
- Dataset WikiText-2 usado en la comparativa: https://huggingface.co/datasets/Salesforce/wikitext/tree/b08601e04326c79dfdd32d625aee71d232d685c3/wikitext-2-raw-v1
