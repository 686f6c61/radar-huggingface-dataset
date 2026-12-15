# botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless

## Resumen

DeepSeek-V4.1-Flash-1214-MLX-Lossless es un repack en formato MLX del modelo deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por botdevhq (bot.dev) para ejecutarse en Apple Silicon, concretamente en un Mac Studio con chip M5 Ultra y 512 GB de memoria unificada. No se trata de un modelo nuevo ni de un reentrenamiento: es una conversión bit-exacta de los pesos originales al layout que espera MLX, sin recuantizar ningún tensor. Los expertos enrutados del MoE se mantienen en MXFP4, la columna vertebral (atención, expertos compartidos, capas densas) en MXFP8, la torre de visión en BF16 y las tablas Engram en int8row.

El modelo base es un transformer de mezcla de expertos (MoE) con 40 capas, 384 expertos enrutados por capa y top-6 activos, además de un cabezal de decodificación especulativa DSpark de 3 etapas (MTP). El repo ocupa 512,2 GB, de los cuales 287,92 GiB son pesos en GPU y 189,13 GiB son tablas Engram leídas desde disco (477,05 GiB en total). Su relevancia actual radica en que permite servir localmente un modelo de esta escala con contexto de 256K y concurrencia en hardware de consumo profesional Apple, con verificación de paridad exacta frente al original (0 bytes de diferencia en expertos y 0.000000e+00 de diferencia máxima en proyecciones MXFP8).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 40 capas, 384 expertos enrutados por capa (top-6) y cabezal MTP DSpark de 3 etapas |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K, configurado en las pruebas) |
| Tipos de cuantizacion | MXFP4 (expertos enrutados y DSpark MTP), MXFP8 (spine), BF16 (vision, embeddings, normas, routers, LM head), int8row (tablas Engram), F32 (algunos pesos) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas y 384 expertos enrutados por capa, con routing top-6. La "spine" (atención, expertos compartidos, proyecciones wq_a y wkv, indexador y capas densas) se almacena en MXFP8, mientras que los expertos enrutados se agrupan en bancos "stacked" MXFP4 (un tensor por capa y proyección) que es lo que espera la ruta `gather_qmm` de MLX. Incluye una torre de visión en BF16, tablas de búsqueda Engram en int8row que se leen desde disco y un cabezal de decodificación especulativa DSpark (MTP) de 3 etapas en MXFP4 nativo, activable con `--dspark`.

Este repositorio no entrena el modelo: es un repack bit-exacto del original de DeepSeek. La verificación directa frente a upstream muestra 0 bytes de diferencia en los expertos MXFP4 apilados y 0.000000e+00 de diferencia máxima en float desquantizado en las proyecciones MXFP8 de la spine. No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO, ya que esos datos pertenecen al modelo base y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento y matemáticas: la puerta de liberación determinista incluye una prueba de matemáticas superada (4/4 con temperatura 0 y `--dspark`).
- Generación y refactorización de código: la puerta de liberación incluye 4/4 en tareas de código.
- Tool calling en formato JSON: validado en la puerta de liberación (llamada JSON válida) y en el eval de soporte.
- Razonamiento agéntico de un paso con contexto de 1K (incluido en la puerta de liberación).
- Decodificación especulativa integrada mediante el cabezal DSpark MTP de 3 etapas (`--dspark`), que acelera la generación.
- Capacidades de visión: la torre de visión se conserva en BF16, aunque no se detallan tareas concretas de visión en la información disponible.
- Servicio multi-stream con concurrencia (probado con `--max-concurrent 4`).
- Capacidades multilingües: no disponible.

## Casos de uso

- Atención al cliente automatizada: el eval `chat-ai-v3` de 72 casos reales en 6 verticales muestra un 79,2% de precisión factual y un 59,7% de respuestas listas para cliente, con una mediana de 62 palabras. El contexto de 256K permite conversaciones multi-turno largas con historial completo.
- Generación de código en producción: la puerta de liberación determinista supera 4/4 en tareas de código y la generación de código fresco alcanza 84,4 tok/s de mediana con `--dspark`, adecuado para asistencia de código local con privacidad total (sin salida a la nube).
- Refactorización de código asistida: la carga de refactor de código logra 93,1 tok/s en el mejor caso con `--dspark` y copia PLD, útil para tareas de edición de código en local.
- Agentes con tool calling: la generación de llamadas JSON a herramientas alcanza 96,3 tok/s de decodificación con llamadas válidas, apto para pipelines de agentes que invocan APIs.
- Procesamiento de documentos largos: el prefill de 55,8K tokens se completa en 12,78 s (4.364 tok/s) con 66,1 tok/s de decodificación posterior, lo que permite analizar contratos, informes o bases de código extensas en una sola pasada.
- Servicio concurrente en local: con concurrencia 4 se obtiene 102,9 tok/s agregados (27,9 tok/s por slot), suficiente para un equipo pequeño de desarrolladores compartiendo un Mac Studio M5 Ultra.
- Razonamiento matemático y resolución de problemas: la prueba de matemáticas superada en la puerta de liberación sugiere uso en tutoría o verificación de cálculos, aunque no hay benchmarks públicos detallados.

## Benchmarks y rendimiento

Rendimiento medido en Apple Mac Studio M5 Ultra 512 GB con mlx-serve v26.12.4 (`iogpu.wired_limit_mb=466944`, `--ctx-size 262144`, `--max-concurrent 4`, `--prefill-chunk 4096`, `--dspark`):

| Carga de trabajo | Throughput | Latencia / detalle | RAM wired |
|---|---:|---:|---:|
| Decode simple, M=1, contexto corto | 54,9 tok/s | 18,2 ms/tok | 295,2 GiB |
| Decode con `--dspark`, prosa (256 tok) | 65,5 tok/s mediana (67,2 mejor) | 256 tok | 295,2 GiB |
| Decode con `--dspark`, código nuevo (384 tok) | 84,4 tok/s mediana (87,1 mejor) | 384 tok | 295,2 GiB |
| Decode con `--dspark`, refactor de código (384 tok) | 93,1 tok/s mejor (90,0 media) | + copia PLD | 295,2 GiB |
| Decode con `--dspark`, llamada JSON a herramienta | 96,3 tok/s decode | llamada válida | 295,2 GiB |
| Prefill 6,8K (6.812 tok) | 1.685,6 tok/s | 4,04 s TTFT (97,6 tok/s dec) | 294,7 GiB |
| Prefill 27,4K (27.402 tok) | 3.256,1 tok/s | 8,42 s TTFT (69,0 tok/s dec) | 295,4 GiB |
| Prefill 55,8K (55.752 tok) | 4.364,1 tok/s | 12,78 s TTFT (66,1 tok/s dec) | 295,4 GiB |
| Concurrencia 2 (2 x 200 tok) | 80,5 tok/s agregados | 43,2 tok/s medio por slot | 295,3 GiB |
| Concurrencia 4 (4 x 200 tok) | 102,9 tok/s agregados | 27,9 tok/s medio por slot | 295,3 GiB |

Pico de RAM wired en toda la batería: 295,38 GiB (40% de RAM libre, 0,00 GiB de swap). Medido con pesos y Engram en NVMe externo.

Eval de soporte al cliente (`chat-ai-v3`, 72 casos, 6 verticales, calificado a ciegas por Opus 5.5 con `effort=low`):

| Modelo | Factual | Listo para cliente | Afirmaciones inventadas | Handoffs omitidos | Mediana de palabras |
|---|---:|---:|---:|---:|---:|
| Este modelo (1214 MLX Lossless, 512 GB local) | 79,2% (57/72) | 59,7% (43/72) | 2 | 4 | 62,0 |
| 1214 MLX 256 GB (local) | 81,9% (59/72) | 66,7% (48/72) | 2 | 3 | 55,0 |
| Referencia: 1017 Cloud DeepSeek-V4.1-Flash | 79,2% (57/72) | 58,3% (42/72) | 0 | 5 | 60,5 |

Paridad bit-exacta frente a upstream: 0 bytes de diferencia en expertos MXFP4 apilados; 0.000000e+00 de diferencia máxima absoluta en float32 desquantizado en proyecciones MXFP8 de la spine; puerta de liberación determinista 4/4 (código, tool JSON, matemáticas, agente 1K; temp=0, `--dspark`), 0 bucles.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 287,92 GiB de pesos en GPU (295,2 GiB wired en uso) más 189,13 GiB de tablas Engram leídas desde disco; total 477,05 GiB. En un Mac Studio de 512 GB deja ~216 GiB (40%) libres para caché de página de macOS, contexto de 256K y concurrencia con 0,00 GiB de swap.
- GPU recomendadas: Apple M5 Ultra con 512 GB de memoria unificada (Mac Studio). El repo está etiquetado para `m5-ultra` y `512gb`; no está destinado a GPUs NVIDIA ni a otros tamaños de memoria.
- ¿Cabe en GPU de consumo? No en el sentido habitual: requiere 512 GB de memoria unificada, muy por encima de cualquier RTX 4090 (24 GB) o incluso H100 (80 GB). Solo es viable en Apple Silicon de gama muy alta.
- Opciones de despliegue: mlx-serve v26.12.4 (upstream, sin parches) o el fork botdevhq/mlx-serve v26.12.4-botdev.1 con mejoras de rendimiento multi-stream. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repack (son formatos MLX).
- Latencia y throughput: ver tabla de benchmarks (54,9 tok/s decode simple; hasta 96,3 tok/s en tool call JSON con `--dspark`; 4.364 tok/s de prefill en 55,8K tokens).
- Nota de almacenamiento: medido con pesos y Engram en NVMe externo; pasar a SSD interno reduce el tiempo de arranque y mejora el decode frío de Engram. `--prefill-chunk 8192` acelera el prefill de prompts largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (eval soporte) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-MLX-Lossless (este) | no disponible | 262.144 | 79,2% factual / 59,7% listo cliente | MIT | Hugging Face (botdevhq) |
| DeepSeek-V4.1-Flash-1214 MLX 256 GB (local) | no disponible | no disponible | 81,9% factual / 66,7% listo cliente | no disponible | local (variante 256 GB) |
| DeepSeek-V4.1-Flash (1017 Cloud) | no disponible | no disponible | 79,2% factual / 58,3% listo cliente | no disponible | nube |

No se dispone de datos de parámetros totales ni activos de ninguno de los tres, por lo que la comparativa se limita a rendimiento en el eval de soporte y disponibilidad. El repack lossless de 512 GB iguala al modelo en la nube en precisión factual (79,2%) y lo supera ligeramente en respuestas listas para cliente (59,7% frente a 58,3%), con la ventaja de ejecutarse en local.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se documentan análisis de sesgo en la información proporcionada.
- Riesgo de alucinación: el eval de soporte registra 2 afirmaciones inventadas en 72 casos (frente a 0 del modelo en la nube), y 4 handoffs omitidos (frente a 5 en la nube). No es un modelo libre de alucinaciones.
- Limitaciones de idioma: los idiomas soportados no están disponibles; no se puede garantizar cobertura multilingüe.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar la licencia del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, que no se detalla en la información proporcionada.
- Caveat de hardware: requiere 512 GB de memoria unificada Apple Silicon; no es desplegable en GPUs NVIDIA ni en configuraciones de menor RAM. El rendimiento medido depende de NVMe externo y de parámetros concretos de mlx-serve.
- Caveat de formato: es un repack MLX; no es compatible con runtimes estándar de safetensors (vLLM, TGI) sin conversión adicional.
- El recuento de parámetros del repo no está verificado; no debe inferirse el tamaño del modelo a partir del tamaño del repo (512,2 GB incluye pesos, tablas Engram y metadatos).
- La variante de 256 GB obtiene mejor puntuación en el eval de soporte (81,9% factual / 66,7% listo cliente) que esta variante lossless de 512 GB, lo que sugiere que el tamaño no garantiza mejor calidad en esa tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/botdevhq/DeepSeek-V4.1-Flash-1214-MLX-Lossless
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- mlx-serve upstream: https://github.com/ddalcu/mlx-serve
- Fork botdevhq/mlx-serve: https://github.com/botdevhq/mlx-serve
- Sitio del autor: https://bot.dev
