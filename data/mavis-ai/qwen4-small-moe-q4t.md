# mavis-ai/Qwen4-Small-MoE-Q4T

## Resumen

Qwen4-Small-MoE-Q4T es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B, publicada por mavis-ai como derivado sin entrenamiento (data-free) del checkpoint oficial de Qwen Team (Alibaba Group). El modelo base es un mixture-of-experts multimodal con 35.000 millones de parámetros totales y 3.000 millones activos por token, que además incorpora una tabla de embeddings de n-gramas de 20.000 millones de parámetros (bigramas y trigramas, leída en la capa 2) y un módulo MTP de 2.000 millones para decodificación especulativa.

La particularidad de esta build es su formato Q4T: los 256 expertos enrutados de cada una de las 40 capas se almacenan como tensores con codificación trellis a 4 bits por peso, mientras que el resto de matrices lineales del modelo de texto (416 matrices, incluidas embeddings y LM head) usan cuantización afín de 8 bits con group size 64. El resultado ocupa 20,20 GB (18,8 GiB) en disco, lo que permite ejecutar un MoE de 35B con contexto nativo de 1.048.576 tokens en Apple Silicon.

Es relevante ahora porque demuestra una vía de compresión agresiva para MoE multimodales de contexto largo orientada a hardware de consumo (Mac), aunque con una contrapartida importante: requiere un motor de inferencia específico (R.E.V.I.S. v1.3.5 o superior en macOS 27+) y un repositorio NGram externo obligatorio, por lo que no es ejecutable en mlx-lm, transformers ni vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal híbrida: 40 capas (30 Gated DeltaNet + 10 Qwen Sparse Attention), cada una seguida de mezcla de expertos; hidden size 2048; 256 expertos enrutados con 8 activos por token + 1 experto compartido; expert intermediate size 512 |
| Parametros totales | 35B en el modelo base (3B activos), más 20B de tabla de embeddings de n-gramas y 2B del módulo MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (nativo) |
| Tipos de cuantizacion | Q4T: expertos enrutados en trellis 4 bits; resto de lineales en afín 8 bits (group size 64); router, gates, proyecciones Gated DeltaNet, indexer, normas y tensores de estado en BF16; vision tower en BF16; KV cache en 8 bits en runtime |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-core-00001-of-00001 + 8 ficheros de expertos); librería `trellis` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina dos mecanismos de atención en una pila de 40 capas: 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention, cada una seguida de un bloque de mezcla de expertos con 256 expertos enrutados (8 activos por token más 1 compartido) y tamaño intermedio de 512. El vocabulario es de 248.320 tokens. A esta pila se añade una tabla de embeddings de n-gramas de 20B parámetros (160.003.584 filas de 128 valores) leída en la capa 2, y un módulo MTP de 2B parámetros que actúa como drafter para decodificación especulativa.

Esta build Q4T no aplica ningún tipo de entrenamiento ni ajuste: es una cuantización data-free del checkpoint BF16 oficial (revisión `c06f0c19d9411aba77f8d5948f69ae825c7161cb`). Los expertos enrutados se codifican con trellis a 4 bits por peso, que exige un kernel de decodificación trellis específico; el resto de matrices lineales se cuantizan en afín de 8 bits con group size 64, con escala y sesgo reajustados por mínimos cuadrados. El paquete incluye además el drafter MTP `Qwen4-35B-A3B-Draft-Q8` junto con un `ProposalHead` (1,14 GB en total) para acelerar la generación mediante decodificación especulativa.

## Capacidades

- Entrada multimodal: texto, imágenes y vídeo (pipeline `image-text-to-text`).
- Generación de texto y razonamiento con contexto nativo de más de un millón de tokens.
- Decodificación especulativa mediante el módulo MTP incluido en el paquete.
- Uso de tabla de n-gramas (bigramas y trigramas) como mecanismo adicional de modelado del lenguaje.
- Soporte de cuantización trellis para expertos y afín 8 bits para el resto.
- Capacidades de tool calling, agentes o multi-step reasoning: no disponibles en la información proporcionada.
- Capacidades multilingües específicas: no disponibles.

## Casos de uso

- Agentes locales en Mac: el paquete está diseñado para R.E.V.I.S., un sistema operativo cognitivo local para IA multiagente en macOS, de modo que encaja en flujos de agentes que deben ejecutarse íntegramente en el dispositivo sin salida a la nube.
- Análisis de documentos e imágenes de gran extensión: con 1.048.576 tokens de contexto nativo y entrada de imagen, permite procesar expedientes, informes o repositorios completos en una sola pasada.
- Procesamiento de vídeo con preguntas abiertas: la entrada de vídeo combinada con contexto largo sirve para resumir o consultar grabaciones extensas sin trocear el material.
- Asistencia de programación en local: un MoE de 3B activos con contexto de un millón de tokens es adecuado para trabajar sobre repositorios completos en un equipo de sobremesa Apple Silicon.
- Investigación sobre cuantización trellis: el paquete sirve como referencia reproducible de cuantización data-free a 4 bits de un MoE de 35B, con métricas KLD y de velocidad publicadas por el autor.
- Evaluación de decodificación especulativa: el drafter MTP incluido permite medir el impacto del speculative decoding en latencia sobre hardware de consumo.
- Despliegue de demostraciones privadas: al ser Apache 2.0 y ejecutarse en local, es apto para prototipos con datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que las cifras de KLD y velocidad se midieron con la tabla NGram de 8 bits (`mavis-ai/Qwen4-Small-NGram-Q8`), pero no se incluyen los valores en la información proporcionada.

## Requisitos de hardware

- VRAM/almacenamiento: pesos del paquete 20,20 GB (18,8 GiB); tabla NGram obligatoria adicional de 23,04 GB (21,5 GiB) en versión Q8 o 40,96 GB (38,1 GiB) en versión de bits completos; drafter MTP 1,14 GB.
- Memoria total mínima razonable: alrededor de 45 GB en disco con la tabla Q8, más el espacio de la KV cache en 8 bits en runtime.
- GPU recomendadas: no disponible. El paquete está orientado explícitamente a Apple Silicon (tag `apple-silicon`) y a macOS 27 o superior.
- Cabe en GPU de consumo: no está diseñado para GPU NVIDIA; no se indica compatibilidad con CUDA.
- Opciones de despliegue: únicamente R.E.V.I.S. v1.3.5 o superior, que aporta los kernels trellis y lee la tabla NGram desde un directorio hermano. No funciona en mlx-lm, mlx-vlm, transformers ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad / motor |
|---|---|---|---|---|
| mavis-ai/Qwen4-Small-MoE-Q4T | 35B totales (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Solo R.E.V.I.S. v1.3.5+ en macOS 27+; requiere repositorio NGram externo |
| Qwen/Qwen4-35B-A3B (base, BF16) | 35B totales (3B activos) + 20B n-gram + 2B MTP | 1.048.576 | Apache 2.0 | Checkpoint oficial; ejecutable en motores estándar compatibles con Qwen4 |
| mavis-ai/Qwen4-Small-NGram-Q8 | Tabla de n-gramas de 20B | no aplica | Apache 2.0 | Repositorio auxiliar obligatorio para esta build (23,04 GB) |
| mavis-ai/Qwen4-Small-NGram | Tabla de n-gramas de 20B en BF16 | no aplica | Apache 2.0 | Repositorio auxiliar alternativo (40,96 GB) |

## Limitaciones y advertencias

- Compatibilidad muy restringida: no funciona en mlx-lm, mlx-vlm, transformers ni vLLM; requiere R.E.V.I.S. v1.3.5 o superior y macOS 27 o posterior.
- Dependencia externa obligatoria: sin una carpeta NGram hermana (`Qwen4-Small-NGram-Q8` o `Qwen4-Small-NGram`) la carga se rechaza con el código `unsupportedProfile`. Una carpeta NGram colocada dentro del directorio del paquete tampoco se lee.
- No es un fine-tune: es una cuantización data-free, por lo que conserva los sesgos y limitaciones del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no se documenta ninguna mitigación específica en la información disponible.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara no tener derechos sobre el modelo subyacente, cuyos derechos permanecen en Qwen Team.
- Almacenamiento elevado: entre 45 y 63 GB en disco contando la tabla NGram en su versión estándar o de bits completos.
- Sin métricas publicadas de calidad (KLD, benchmarks) en la información disponible, lo que dificulta evaluar la pérdida de precisión frente al BF16.
- La tabla de parámetros del repositorio no está verificada y no debe usarse para inferir el tamaño de los pesos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/mavis-ai/Qwen4-Small-MoE-Q4T
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tabla NGram 8 bits: https://huggingface.co/mavis-ai/Qwen4-Small-NGram-Q8
- Tabla NGram bits completos: https://huggingface.co/mavis-ai/Qwen4-Small-NGram
- Web oficial de R.E.V.I.S.: https://mavis-ai.co.jp/revis/
- Cuenta de X del autor: https://x.com/mavis_ai_jp
