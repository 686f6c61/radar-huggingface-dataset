# locailabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en NVFP4 (coma flotante de 4 bits) del modelo Qwen4-35B-A3B de Qwen, realizada por Locai Labs. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token, según la nomenclatura del modelo base; el repo cuantizado ocupa 49,7 GB. No es una versión oficial de Qwen, sino una cuantización independiente.

El objetivo de esta versión es reducir el peso del modelo un 2,3x respecto a BF16 y acelerar la inferencia hasta 1,4x en GPUs NVIDIA Blackwell, manteniendo la fidelidad respecto al modelo original mejor que la cuantización NVFP4 publicada por NVIDIA (12% menos de divergencia KL en texto y 15% en código, a cambio de ser entre un 1% y un 4% más lenta). Es relevante porque permite desplegar un modelo MoE de 35B en hardware Blackwell con vLLM manteniendo una recuperación de puntuación media superior al 98% en los benchmarks evaluados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE); con atención lineal y decodificacion especulativa MTP en el modelo base |
| Parametros totales | 35B (segun nomenclatura del modelo base; no verificado en el repo cuantizado) |
| Parametros activos | 3B (segun nomenclatura del modelo base; no verificado) |
| Longitud de contexto | Hasta 128K (evaluado en rango 99K-128K en la divergencia KL de contexto largo) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados de las 32 primeras capas, pesos y activaciones); FP8 (expertos enrutados de las ultimas 8 capas y embedding n-gram, solo pesos); BF16 (expertos compartidos, atencion, atencion lineal, KV cache, lm_head, routers, embeddings, normas, encoder de vision y drafter MTP) |
| Idiomas soportados | No disponible (la ficha del repo no lista idiomas; los benchmarks reportados son en inglés) |
| Licencia | Apache 2.0 (derivada de Qwen4-35B-A3B, misma licencia) |
| Formato de pesos | Safetensors (biblioteca vllm; tamano del repo 49,7 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer Mixture of Experts con atención lineal, encoder de vision y un drafter MTP (multi-token prediction) para decodificación especulativa. La cuantización de Locai Labs aplica NVFP4 a pesos y activaciones de los expertos enrutados de las primeras 32 capas, deja los expertos enrutados de las últimas 8 capas y el embedding n-gram en FP8 (solo pesos) y conserva en BF16 los componentes críticos para precisión: expertos compartidos, atención, atención lineal, KV cache, lm_head, routers, embeddings de tokens, normas, encoder de vision y drafter MTP. Se realizó con ModelOpt sobre la revisión `c93e56b` del modelo base.

No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que la ficha del repo no los incluye y corresponden al modelo base no cubierto en la información disponible.

## Capacidades

- Generación de texto y razonamiento, con modo de razonamiento configurable vía `--reasoning-parser qwen4`.
- Generación de código y tareas de terminal (evaluado en LiveCodeBench v6, SciCode y Terminal-Bench 2.1).
- Subtareas de matemáticas (AIME 2025) y conocimiento científico (GPQA Diamond).
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`; MMMU evaluado en 83,8).
- Soporte de tool calling / function calling (`--tool-call-parser qwen4`, `--enable-auto-tool-choice`).
- Decodificación especulativa con MTP (3 tokens especulativos) soportada en vLLM.
- Capacidades multilingües: no disponibles en la información del repo.

## Casos de uso

- Asistente de programación en producción: el modelo mantiene 72,8 en LiveCodeBench v6 y 73,5 en Terminal-Bench 2.1 (99,1% de recuperación respecto a BF16), por lo que puede integrarse en pipelines de CI/CD para revisión y generación de código con tool calling.
- Atención al cliente multi-turno: con contexto de hasta 128K tokens y baja divergencia KL en contexto largo (0,037), es adecuado para conversaciones largas con historial extenso.
- Agentes de automatización de terminal: Terminal-Bench 2.1 con 73,5 puntos indica viabilidad para tareas de shell y ejecución de comandos en agentes multi-paso.
- Análisis de documentación técnica larga: la ventana de 128K y la divergencia KL de 0,037 en PG19 lo hacen apto para resumir y consultar libros o bases de código extensas.
- Razonamiento matemático y científico: AIME 2025 con 92,9 y GPQA Diamond con 87,2 lo sitúan para asistentes de investigación y resolución de problemas.
- Análisis de imágenes con texto: el pipeline `image-text-to-text` y MMMU de 83,8 permiten flujos de inspección visual de capturas, diagramas o documentos escaneados.
- Despliegue local en hardware Blackwell: con 49,7 GB y vLLM 0.36.0, es apto para entornos que ya dispongan de GPU B300 o equivalente, con吞吐 de hasta 10.854 tokens/s con 128 peticiones concurrentes.

## Benchmarks y rendimiento

| Benchmark | Original BF16 | Locai NVFP4 | NVIDIA NVFP4 | Recuperacion |
|---|---:|---:|---:|---:|
| Terminal-Bench 2.1 (avg@3) | 74,2 | 73,5 | 71,2 | 99,1% |
| LiveCodeBench v6 (avg@3) | 72,0 | 72,8 | 71,0 | 101,1% |
| SciCode (avg@8) | 42,4 | 41,9 | 42,5 | 98,8% |
| IFBench (avg@5) | 47,3 | 46,8 | 46,5 | 98,9% |
| GPQA Diamond (avg@8) | 86,8 | 87,2 | 87,1 | 100,5% |
| AIME 2025 (avg@16) | 93,8 | 92,9 | 92,5 | 99,0% |
| MMLU-Pro (avg@1) | 85,5 | 85,3 | 85,4 | 99,8% |
| MMMU (avg@3) | 83,8 | 83,8 | 83,4 | 100,0% |
| SimpleQA-Verified (avg@1) | 7,7 | 6,9 | 6,3 | 89,6% |

Puntuaciones en %, a temperatura 1,0, medidas por Locai Labs con los mismos ajustes de muestreo.

Divergencia KL respecto a BF16 (menor es mejor):

| Dominio | Locai NVFP4 | NVIDIA NVFP4 |
|---|---:|---:|
| Texto | 0,054 | 0,061 |
| Codigo | 0,032 | 0,037 |
| Contexto largo (99K-128K) | 0,037 | 0,043 |

Velocidad en una NVIDIA B300 con vLLM 0.36.0 (tokens de salida por segundo):

| Escenario | Original BF16 | Locai NVFP4 | NVIDIA NVFP4 |
|---|---:|---:|---:|
| 1K in / 1K out, 1 peticion | 344 | 364 | 368 |
| 1K in / 1K out, 32 peticiones | 3.519 | 5.003 | 5.152 |
| 1K in / 1K out, 128 peticiones | 7.661 | 10.854 | 11.196 |
| 8K in / 1K out, 32 peticiones | 3.074 | 3.950 | 4.118 |

## Requisitos de hardware

- VRAM estimada: el repo ocupa 49,7 GB en disco; como se trata de pesos cuantizados en NVFP4, el peso en memoria estará en torno a esa cifra más el overhead de la KV cache, los expertos compartidos y los componentes en BF16 y FP8. No se proporciona una cifra de VRAM exacta.
- GPU recomendadas: NVIDIA Blackwell (B300), única plataforma sobre la que se publican mediciones de velocidad.
- Compatibilidad con GPU consumer: no disponible; NVFP4 requiere GPUs Blackwell, no se documenta su ejecución en RTX 4090 ni en GPUs Ampere/Hopper.
- Opciones de despliegue: vLLM (0.36.0 recomendado) con `--trust-remote-code`, `--reasoning-parser qwen4`, `--tool-call-parser qwen4`, `--enable-auto-tool-choice` y decodificación especulativa MTP (`num_speculative_tokens: 3`); o Locai OS (catalogo de modelos locales).
- Latencia y throughput: 364 tokens/s con 1K in/1K out y una petición; 5.003 tokens/s con 32 peticiones concurrentes; 10.854 tokens/s con 128; 3.950 tokens/s con 8K in/1K out y 32 peticiones (B300, vLLM 0.36.0, sin decodificación especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | Hasta 128K | Terminal-Bench 74,2; LiveCodeBench 72,0; GPQA 86,8 | Apache 2.0 | Hugging Face (Qwen) |
| Locai Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | Hasta 128K | Terminal-Bench 73,5; LiveCodeBench 72,8; GPQA 87,2; 49,7 GB | Apache 2.0 | Hugging Face (locailabs) |
| NVIDIA Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | Hasta 128K | Terminal-Bench 71,2; LiveCodeBench 71,0; GPQA 87,1; 1-4% mas rapido | Apache 2.0 | Hugging Face (nvidia) |

## Limitaciones y advertencias

- Fidelidad imperfecta: la divergencia KL respecto a BF16 es de 0,054 en texto y 0,037 en código y contexto largo; la recuperación en SimpleQA-Verified cae al 89,6%, la más baja del conjunto evaluado.
- Verborrea: el número mediano de tokens de salida aumenta hasta un 13% en LiveCodeBench v6, un 12% en GPQA Diamond y un 11% en AIME 2025 respecto a BF16, lo que puede incrementar costes en producción.
- Restricción de hardware: NVFP4 requiere GPUs NVIDIA Blackwell (B300 en las mediciones); no se documenta compatibilidad con Ampere, Hopper ni consumer.
- Licencia Apache 2.0 permite uso comercial, pero al ser una cuantización derivada debe conservarse la atribución a Qwen y el aviso de licencia del modelo base.
- Idiomas soportados no documentados: la ficha no declara cobertura multilingüe, por lo que no debe asumirse.
- Alucinación: el comportamiento del modelo cuantizado en consultas abiertas no está caracterizado más allá de SimpleQA-Verified (6,9 frente a 7,7 en BF16); se recomienda validación en producción.
- Medidas de rendimiento y benchmarks realizados por el propio autor de la cuantización; no hay validación independiente disponible.
- La model card incluye cajas de inferencia en Markdown; el contenido del repo se sirve con `--trust-remote-code`, lo que conlleva ejecutar código del autor.

## Enlaces

- Hugging Face: https://huggingface.co/locailabs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Locai Labs: https://locailabs.com
- Documentación del benchmark de vLLM: https://docs.vllm.ai/en/latest/cli/bench/serve/
- Dataset C4: https://huggingface.co/datasets/allenai/c4
- Dataset github-code-clean: https://huggingface.co/datasets/codeparrot/github-code-clean
- Dataset PG19: https://huggingface.co/datasets/emozilla/pg19-test
