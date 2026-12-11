# AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0

## Resumen

Qwen4-35B-A3B-AnyuLabsEdition1.0 es un ajuste fino (post-training) del checkpoint oficial Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs. Se trata de un modelo MoE (Mixture of Experts) bilingüe inglés-chino que conserva la torre de visión del modelo base y añade estabilidad conversacional multi-turno, cumplimiento estricto de JSON y razonamiento acotado en modo thinking. El modelo base es de arquitectura Qwen4 MoE con 35B parámetros totales y 3B activos, y el repositorio maestro publica los pesos completos en BF16.

El dato más relevante es el desglose de parámetros: los 56.823 millones reportados en safetensors incluyen el backbone MoE de 35B (3B activos), una tabla de embeddings PLE (Per-Layer N-gram Embeddings) de 20B parámetros (39,1 GiB en BF16) y una cabeza MTP de 2B, además del codificador de visión nativo. Esta estructura explica que el repo ocupe 113,7 GB y que las cuantizaciones separen el PLE del núcleo para poder ejecutarse en GPUs de consumo.

La relevancia práctica está en su familia de despliegue: AnyuLabs publica variantes GGUF, NVFP4 y MLX (4, 3 y 2 bits) con una técnica propia de calibración KL (KLC) que preserva las capas críticas de control, atención y router a mayor precisión. Según la model card, esto permite retener 21/30 en su suite dura con solo 21,59 GiB en MLX 24 GB, frente al colapso a 0/30 de una cuantización uniforme de 2 bits.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con visión nativa, PLE y cabeza MTP |
| Parámetros totales | 56.823.261.843 (35B backbone MoE + 20B PLE + 2B MTP, aprox.) |
| Parámetros activos | 3B (backbone MoE) |
| Longitud de contexto | Validado hasta 164K en evaluación multi-turno del autor; contexto nativo del base no disponible |
| Tipos de cuantización | BF16, GGUF (IQ2_XS, IQ3_S y otros), NVFP4 (W4A16), MLX-KLC 4/3/2 bits |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF, NVFP4, MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen4-35B-A3B, un MoE con 35B parámetros totales y 3B activos por token. A esa base se le suma una tabla de embeddings PLE de 20B parámetros (39,1 GiB en BF16) que se cuantiza por separado en los paquetes GGUF y se mantiene en RAM del host, de modo que las GPUs de 16-24 GB solo cargan el núcleo de 12,8-18,4 GB. También conserva una cabeza MTP (multi-token prediction) de 2B y el codificador de visión del checkpoint original sin modificaciones.

El post-entrenamiento se ejecutó sobre NVIDIA Blackwell y se validó de forma cruzada en Apple GPU Family 9/10 (Metal/MLX). Los objetivos declarados son tres: mantener o mejorar el razonamiento determinista, el código, el cumplimiento estricto de JSON y la recuperación en contexto largo en inglés y chino, evitando bucles de razonamiento no terminantes en modo thinking on/off; eliminar repeticiones de plantilla y deriva entre turnos en conversaciones largas (validado hasta 164K sin presets de sistema externos), usando datos sintéticos de preferencia destilados en parte de un modelo profesor interno privado (Anyu-LLM2.0-Purple); y preservar los circuitos de seguridad del base reduciendo falsos rechazos en prompts técnicos y de ficción. La innovación técnica destacable es la calibración KL (KLC), que mantiene a mayor precisión el ~8% de capas sensibles (control, atención, router y frontera) mientras comprime los expertos MoE enrutados.

## Capacidades

- Generación de texto bilingüe inglés-chino con prosa natural y estabilidad multi-turno validada hasta 164K de contexto.
- Razonamiento y matemáticas de competición, con modo thinking on/off y terminación acotada bajo presupuesto de tokens.
- Generación de código algorítmico y cumplimiento estricto de esquemas JSON.
- Tool calling y function calling (etiqueta tool-use en la model card).
- Capacidades de visión heredadas del codificador nativo del base (pipeline image-text-to-text).
- Recuperación en contexto largo (needle retrieval validado entre 9,5K y 18,3K en la suite del autor).
- Salida estructurada determinista a temperatura 0,0 en modo reasoning off.

## Casos de uso

- Asistentes de código en producción: el modelo soporta tool calling y salida JSON estricta, lo que permite integrarlo en pipelines de CI/CD para generar parches, validar esquemas de configuración y ejecutar tareas de refactorización con formato verificable.
- Atención al cliente multi-turno: la evaluación de continuidad del autor (20/20 en su suite) y la ventana validada de 164K lo hacen adecuado para conversaciones largas con historial extenso y sin deriva repetitiva.
- Extracción de datos estructurados: su cumplimiento de JSON estricto (6/6 en la suite dura) encaja en pipelines ETL que necesitan parsear documentos o respuestas de formularios sin post-procesado frágil.
- Análisis de documentos con imagen: al conservar el codificador de visión, puede procesar capturas, diagramas o PDFs renderizados junto con texto en inglés y chino.
- Razonamiento acotado en agentes: el modo thinking con presupuesto limitado (4096 tokens en la validación) evita bucles infinitos, útil en agentes que encadenan pasos y necesitan terminar dentro de un coste fijo.
- Despliegue en hardware de consumo: las variantes GGUF IQ2_XS (14,02 GB de VRAM) y MLX 2 bits (21,59 GiB) permiten ejecutar el modelo en GPUs de 16-24 GB manteniendo 25/30 y 21/30 respectivamente en la suite del autor, lo que habilita prototipado local sin clúster.
- Recuperación aumentada (RAG) bilingüe: la ventana larga y la recuperación needle validada a 18K lo hacen apto para consultar bases documentales en inglés y chino.

## Benchmarks y rendimiento

Datos publicados por el autor en su model card (suite propia, no benchmarks estándar):

| Modelo (Q8_0 Core + PLE-Q8_0 salvo indicación) | Hard Suite (30) | Eval v2 | Continuidad (20) | Thinking-ON | 164K avg 10-grama | Cortes / fugas de etiquetas think |
|---|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B oficial (BF16 / Q8_0) | 25/30 (23/30 Q8) | 95,00% | baseline | 0/2 (stall de presupuesto) | 0,0710 | 0 / 0 |
| Edition1.0 Final | 27/30 (90,0%) | 97,19% | 20/20 (100%) | 3/3 (0 fugas) | 0,0303 | 0 / 0 |

Resultados de cuantización KLC del autor:

| Variante | Tamaño | Hard Suite (30) | Recuperación 18K | Notas |
|---|---|---:|---:|---|
| MLX-KLC 4 bits | 32,83 GiB (5,07 bpw) | 27/30 (90,0%) | 6/6 | 58,3 tok/s |
| MLX-KLC 3 bits | 25,85 GiB (3,99 bpw) | 22/30 (73,3%) | 6/6 | 59,0 tok/s |
| MLX-KLC 2 bits | 21,59 GiB (3,33 bpw) | 21/30 | 6/6 | 59,1 tok/s, pico 23,93 GiB a 18K |
| GGUF IQ3_S | 18,4 GB | 27/30 | no disponible | — |
| GGUF IQ2_XS | 14,02 GB VRAM | 25/30 | 6/6 | — |
| Uniforme 2 bits (referencia) | — | 0/30 (MLX) / 9/30 (GGUF) | — | Colapso sin KLC |
| NVFP4 W4A16 | 64,90 GiB (~25,8 GiB núcleo) | — | — | ΔKL medio 0,0375, 94,09% top-1 vs BF16 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- BF16 completo: 105,87 GiB de pesos, requiere múltiples GPUs de 80 GB (A100/H100) o un nodo con suficiente memoria agregada.
- NVFP4: 64,90 GiB totales (~25,8 GiB de núcleo), pensado para NVIDIA Blackwell con vLLM.
- GGUF: núcleo de 12,84-38,23 GB según cuantización, más el PLE en RAM del host (11,5-21,8 GB); las GPUs de 16-24 GB cargan solo el núcleo.
- MLX: 2 bits en Apple GPU de 24 GB (21,59 GiB), 3 bits en 36 GB+, 4 bits en 48 GB+.
- GPU de consumo: sí, en las variantes GGUF IQ2_XS/IQ3_S (16-24 GB) y MLX 2/3 bits en Apple Silicon; el BF16 no cabe.
- Opciones de despliegue: transformers (referencia), llama.cpp (GGUF), vLLM (NVFP4), MLX (Apple).
- Rendimiento estimado: 58,3-59,1 tok/s en MLX según la model card; throughput en CUDA no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsEdition1.0 | ~56,8B (incl. PLE/MTP) | 3B | validado 164K | Apache 2.0 | HF (BF16, GGUF, NVFP4, MLX) | Ajuste con KLC y modo thinking acotado |
| Qwen4-35B-A3B (oficial) | 35B backbone | 3B | no disponible | Apache 2.0 | HF | Base; 25/30 en la suite del autor |
| Alternativas MoE de ~30-40B | no disponible | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés y chino de forma declarada; el rendimiento en castellano no está evaluado.
- Los benchmarks son una suite propia del autor (30, 71 y 20 ítems), no estándar y de tamaño reducido; no son comparables directamente con MMLU o HumanEval.
- Riesgo de alucinación inherente a modelos generativos; la evaluación de continuidad del autor mide grounding técnico pero no cubre dominios abiertos.
- El post-training se apoya en datos sintéticos destilados de un modelo profesor privado, lo que puede introducir sesgos no auditables externamente.
- El tamaño real en BF16 (105,87 GiB) y la separación del PLE complican el despliegue estándar en transformers; las cuantizaciones requieren herramientas específicas (llama.cpp, MLX, vLLM con NVFP4).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del checkpoint base Qwen4-35B-A3B.
- Las variantes de 2 bits, aunque retienen 21/30 en la suite del autor, degradan notablemente frente a BF16; no se recomiendan para producción crítica.

## Enlaces

- Repositorio principal: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Variante NVFP4: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-NVFP4
- Variante MLX 4 bits: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-4bit
- Variante MLX 3 bits: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit
- Variante MLX 2 bits: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-2bit-24GB
