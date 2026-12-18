# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-Lossless es un reempaquetado en formato MLX del modelo `deepseek-ai/DeepSeek-V4.1-Flash-1214`, publicado por el usuario `botdevhq` (bot.dev). No es un modelo nuevo ni un reentrenamiento: es una conversión bit-exacta de los pesos originales al layout que MLX espera leer, sin recuantizar ningún tensor. El objetivo es servir el modelo completo en un Mac Studio con Apple Silicon M5 Ultra y 512 GB de memoria unificada.

La relevancia de este repositorio radica en que demuestra que un modelo de arquitectura MoE de gran escala puede ejecutarse de forma local y sin pérdida de precisión en hardware de escritorio con memoria unificada, usando cuantizaciones nativas MXFP4 y MXFP8, decodificación especulativa DSpark (3 etapas MTP) y tablas Engram de búsqueda en disco. El repo ocupa 512,2 GB y declara 958 descargas y 3 likes en el momento de la consulta.

El modelo base pertenece a la familia DeepSeek-V4.1-Flash, orientada a generación de texto conversacional con soporte de tool calling y razonamiento multi-paso. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados (40 capas x 384 expertos, top-6), spine denso, torre de visión y 3 etapas MTP DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado con `--ctx-size 262144` en las pruebas) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y MTP), MXFP8 (spine), BF16/FP32 (embeddings, norms, routers, LM head, visión), int8row (tablas Engram) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (repo de 512,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos (MoE) con 40 capas y 384 expertos enrutados por capa, con enrutamiento top-6. El modelo combina un "spine" denso (atención, expertos compartidos, proyecciones `wq_a`, `wkv`, indexador y capas densas) con bancos de expertos enrutados. Adicionalmente incluye una torre de visión en BF16 y un cabezal de predicción multi-token (MTP) DSpark de 3 etapas en MXFP4 nativo, que habilita decodificación especulativa.

El reempaquetado no modifica los valores de los pesos: los expertos MXFP4 se apilan en un tensor por capa y proyección (layout que MLX `gather_qmm` espera), el spine FP8 se reencoda a MXFP8 con diferencia máxima de 0.000000e+00 en float32 dequantizado, y las tablas Engram int8row se copian literalmente. La verificación directa contra el modelo original reporta 0 bytes de diferencia en los expertos apilados.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo base. Como innovaciones técnicas destacables del despliegue: kernels Metal 4 NAX que ejecutan directamente los bancos MXFP4, reads coalescidos de Engram, atención decode multi-stream en batch y decodificación especulativa DSpark activada con `--dspark`.

## Capacidades

- Generación de texto conversacional en inglés (idiomas no declarados en la ficha).
- Razonamiento multi-paso y resolución de problemas matemáticos (validado en el release gate con 4/4 pruebas).
- Generación y refactorización de código (validado en el release gate: 4/4 coding).
- Tool calling y function calling con salida JSON estructurada (validado con llamada a herramienta JSON).
- Modo agente con contexto largo (prueba de agente de 1K tokens superada).
- Capacidad de visión mediante torre BF16 incluida en el repo.
- Decodificación especulativa DSpark con 3 etapas MTP para acelerar la inferencia.
- Atención con ventana de contexto de hasta 262.144 tokens.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 262K tokens, lo que permite mantener el historial completo de un cliente y documentos de soporte en la misma ventana. El eval `chat-ai-v3` de 72 casos reales reporta 79,2% de precisión factual y 59,7% de respuestas listas para cliente.
- Generación de código en producción: soporta tool calling con salida JSON válida y puede integrarse en pipelines de CI/CD para generar parches, refactorizaciones o tests. En las pruebas de decodificación con DSpark alcanza 84,4 tok/s medianos en codegen fresco y 93,1 tok/s en refactorización.
- Asistentes de desarrollo local sin conexión: al ejecutarse íntegramente en un Mac Studio M5 Ultra de 512 GB, permite trabajar con código propietario sin enviar datos a la nube, con 0,00 GiB de swap y ~216 GiB de RAM libre para caché del sistema.
- Análisis de documentos largos: con 262K tokens de contexto y prefill de 4.364 tok/s en prompts de 55,8K tokens, es adecuado para resumir, extraer información o responder preguntas sobre contratos, informes técnicos o bases de conocimiento extensas.
- Agentes autónomos multi-paso: la combinación de tool calling, razonamiento y contexto largo permite orquestar tareas con múltiples llamadas a herramientas, como consultas a APIs, búsqueda en bases de datos y generación de informes.
- Procesamiento de imágenes con texto asociado: la torre de visión en BF16 permite tareas de descripción de imágenes, extracción de información de capturas o documentos escaneados combinadas con razonamiento textual.
- Evaluación e investigación de modelos MoE: los pesos bit-exactos y la verificación de paridad con el modelo original lo convierten en una referencia para estudiar el comportamiento de cuantizaciones MXFP4/MXFP8 en hardware Apple Silicon.

## Benchmarks y rendimiento

Rendimiento medido en Apple Mac Studio M5 Ultra 512 GB con `mlx-serve` v26.12.4, `--ctx-size 262144`, `--max-concurrent 4`, `--prefill-chunk 4096` y `--dspark`:

| Carga de trabajo | Rendimiento | Latencia / detalle | RAM wired |
|---|---:|---:|---:|
| Decode simple, M=1, contexto corto | 54,9 tok/s | 18,2 ms/tok | 295,2 GiB |
| Decode con `--dspark`, prosa (256 tok) | 65,5 tok/s mediana (67,2 mejor) | 256 tok | 295,2 GiB |
| Decode con `--dspark`, codegen fresco (384 tok) | 84,4 tok/s mediana (87,1 mejor) | 384 tok | 295,2 GiB |
| Decode con `--dspark`, refactor de código (384 tok) | 93,1 tok/s mejor (90,0 media) | + copia PLD | 295,2 GiB |
| Decode con `--dspark`, tool call JSON | 96,3 tok/s decode | tool call válido | 295,2 GiB |
| Prefill de prompt 6,8K (6.812 tok) | 1.685,6 tok/s | 4,04 s TTFT (97,6 tok/s dec) | 294,7 GiB |
| Prefill de prompt 27,4K (27.402 tok) | 3.256,1 tok/s | 8,42 s TTFT (69,0 tok/s dec) | 295,4 GiB |
| Prefill de prompt 55,8K (55.752 tok) | 4.364,1 tok/s | 12,78 s TTFT (66,1 tok/s dec) | 295,4 GiB |
| Concurrencia 2 (2 x 200 tok) | 80,5 tok/s agregado | 43,2 tok/s medio por slot | 295,3 GiB |
| Concurrencia 4 (4 x 200 tok) | 102,9 tok/s agregado | 27,9 tok/s medio por slot | 295,3 GiB |

Pico de RAM wired en todo el barrido: 295,38 GiB (40% de RAM libre, 0,00 GiB de swap).

Con el fork `botdevhq/mlx-serve` v26.12.4-botdev.5 se reportan mejoras bit-exactas (0,0 de diferencia máxima de logprob) en un ABBA en caliente: +5,07% en prefill de 129K (4.811 → 5.055 tok/s), +2,42% en prefill de 9,5K, +1,95% en prefill de 4K/5K y +1,42% con 8 streams concurrentes (153,8 → 156,0 tok/s).

Eval de soporte al cliente (`chat-ai-v3`, 72 casos, evaluado a ciegas por Opus 5.5):

| Modelo | Factual | Listo para cliente | Afirmaciones inventadas | Handoffs perdidos | Palabras mediana |
|---|---:|---:|---:|---:|---:|
| Este modelo (1214 MLX Lossless, 512 GB local) | 79,2% (57/72) | 59,7% (43/72) | 2 | 4 | 62,0 |
| 1214 MLX 256 GB (local) | 81,9% (59/72) | 66,7% (48/72) | 2 | 3 | 55,0 |
| Referencia: 1017 Cloud DeepSeek-V4.1-Flash | 79,2% (57/72) | 58,3% (42/72) | 0 | 5 | 60,5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM / memoria unificada: 287,92 GiB de pesos en GPU (295,2 GiB wired en la práctica) más 189,13 GiB de tablas Engram leídas de disco (477,05 GiB totales). En un Mac Studio de 512 GB quedan ~216 GiB (40%) libres para caché de página de macOS, contexto de 256K y concurrencia con 0,00 GiB de swap.
- GPU recomendada: Apple Mac Studio M5 Ultra con 512 GB de memoria unificada. Es el único hardware validado en la información disponible.
- GPU consumer: no cabe en GPUs consumer convencionales (RTX 4090, etc.) por el tamaño de los pesos.
- Opciones de despliegue: `mlx-serve` v26.12.4 (upstream) o el fork `botdevhq/mlx-serve` v26.12.4-botdev.5. Requiere `iogpu.wired_limit_mb=466944` y flags como `--ctx-size 262144`, `--max-concurrent 4`, `--prefill-chunk 4096` y `--dspark`.
- Latencia y throughput: ver tabla de benchmarks. Decode simple de 54,9 tok/s; con DSpark entre 65,5 y 96,3 tok/s según carga; prefill de 1.685 a 4.364 tok/s según longitud del prompt.
- Almacenamiento: los pesos y las tablas Engram pueden residir en NVMe externo; moverlos a SSD interno reduce el tiempo de arranque y mejora el decode en frío de Engram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval 72 casos, factual) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (1214 MLX Lossless, 512 GB local) | no disponible | 262.144 | 79,2% | MIT | Hugging Face, MLX |
| 1214 MLX 256 GB (local) | no disponible | no disponible | 81,9% | no disponible | Hugging Face, MLX |
| 1017 Cloud DeepSeek-V4.1-Flash | no disponible | no disponible | 79,2% | no disponible | Nube |

Los tres comparten la misma familia DeepSeek-V4.1-Flash. La variante de 256 GB obtiene mejor puntuación factual en el eval de soporte (81,9% frente a 79,2%) y más respuestas listas para cliente (66,7% frente a 59,7%), pero requiere menor huella de memoria. La referencia en la nube (1017 Cloud) iguala en factual (79,2%) y queda ligeramente por debajo en respuestas listas para cliente (58,3%). No se dispone de datos de parámetros ni de contexto de las variantes comparadas.

## Limitaciones y advertencias

- El repositorio es un reempaquetado, no un modelo nuevo: hereda íntegramente los sesgos y limitaciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`.
- Riesgo de alucinación: en el eval de soporte se registraron 2 afirmaciones inventadas sobre 72 casos; en producción conviene validar salidas factuales.
- Idiomas soportados no declarados en la información disponible; no se puede garantizar calidad multilingüe más allá de lo que ofrezca el modelo base.
- La licencia MIT se aplica al reempaquetado; deben verificarse las condiciones de la licencia del modelo base antes de uso comercial.
- Requiere hardware muy específico (Mac Studio M5 Ultra 512 GB); no es desplegable en GPUs consumer ni en servidores x86 convencionales sin conversión adicional.
- Las tablas Engram (189,13 GiB) se leen de disco; el rendimiento en frío depende del almacenamiento y de la caché de página del sistema operativo.
- El recuento de parámetros del repositorio está sin verificar; no se debe inferir el tamaño del modelo a partir de él.
- El fork `botdevhq/mlx-serve` es necesario para las mejoras de rendimiento reportadas; con el `mlx-serve` upstream las cifras son las de la tabla principal.
- El modelo base es de diciembre de 2026; la información sobre su entrenamiento y composición de datos no está disponible en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- `mlx-serve` upstream: https://github.com/ddalcu/mlx-serve
- Fork `botdevhq/mlx-serve`: https://github.com/botdevhq/mlx-serve
- Sitio del autor: https://bot.dev
