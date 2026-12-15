# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 es una cuantización W4A16 (INT4, grupo 32, simétrica, esquema `compressed-tensors` `pack-quantized`) del modelo multimodal MoE Jumping-Omni-Gemma-4-26B-A4B-Uncensored, a su vez derivado de `google/gemma-4-26B-A4B-it`. Lo publica el usuario master-is-six y está pensado para servirse con vLLM o SGLang en una única GPU de 24 GB (RTX 4090, RTX 3090, L4, A10G) conservando la capacidad de visión.

El modelo base es un MoE multimodal con 26B de parámetros totales y 4B activos por token, orientado a tareas de image-text-to-text y conversación. La variante "Uncensored" aplica abliteración y un post-entrenamiento en modo dual (directo y con etiquetas think) para reducir la tasa de rechazo, según el autor, a 0,0 % en JailbreakBench JBB-100 en ambos modos.

Es relevante ahora porque permite ejecutar un MoE multimodal de 26B en hardware consumer con una huella de pesos de 16,01 GiB y un KV cache holgado, algo que el BF16 completo no permite en una sola GPU de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer, image-text-to-text); detalles finos no disponibles |
| Parametros totales | 26B (según nombre y model card) |
| Parametros activos | 4B (A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 INT4, simétrica, grupo 32, `compressed-tensors` `pack-quantized` |
| Idiomas soportados | en, zh (según metadatos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (4 shards, 16,01 GiB) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal derivado de `google/gemma-4-26B-A4B-it`, con 26B de parámetros totales y 4B activos por token. La model card no detalla la arquitectura interna (número de capas, expertos, mecanismo de atención) ni el dataset de entrenamiento del modelo base. El pipeline declarado es image-text-to-text, por lo que el modelo procesa imágenes y texto de entrada y genera texto.

Sobre ese base, el autor aplica abliteración y un post-entrenamiento "dual-mode uncensored" que cubre dos modos de inferencia: directo (`--reasoning off`) y con etiquetas think (`--reasoning on`). Según la auditoría citada en la model card, ambos modos alcanzan 0,0 % de rechazo (0/100) en JBB-100 con evaluación ciega, frente al 94,0 % y 81,0 % respectivamente antes del proceso. La cuantización W4A16 se reconstruyó desde el maestro BF16 dual-mode (4 shards, 16,01 GiB, 11.635 matrices cuantizadas, `min_cos = 0.99351`, sin NaN/Inf, SHA-256 verificado). No se indica número de tokens de entrenamiento ni composición del dataset.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Modo dual: respuesta directa y modo con etiquetas think para razonamiento explícito.
- Tool calling / function calling: la model card reporta 8/10 en una prueba de Tool-Call.
- Capacidades de código y matemáticas: EvalPlus greedy (HE 94,5 %, HE+ 90,9 %), MBPP 92,1 % / MBPP+ 77,2 %, GSM8K 96,06 %, MATH-500 68,2 %.
- Multilingüe limitado a inglés y chino según los metadatos.
- Comportamiento "zero-refusal" en los dos modos, según la auditoría del autor.

## Casos de uso

- Asistente multimodal en local: el modelo acepta imágenes y texto y cabe en una GPU de 24 GB con 16,01 GiB de pesos, lo que permite desplegar un asistente visual en una estación de trabajo con RTX 4090 sin depender de la nube.
- Atención al cliente con entrada de imágenes: gestión de conversaciones multi-turno donde el usuario adjunta capturas o fotos; el MoE con 4B activos mantiene latencia contenida en hardware consumer.
- Generación de código en pipelines de CI/CD: con tool calling (8/10 en la prueba reportada) y buenos resultados en EvalPlus y MBPP, puede integrarse como asistente de revisión o generación de parches en un flujo automatizado.
- Razonamiento matemático asistido: GSM8K 96,06 % y MATH-500 68,2 % lo hacen adecuado para tutores o validadores de ejercicios en inglés y chino, con modo think para problemas de varios pasos.
- Investigación sobre alineación y seguridad: la variante abliterada con auditoría JBB-100 publicada sirve como objeto de estudio para medir tasas de rechazo y comportamiento en modo dual.
- Servicio con vLLM/SGLang en una L4 o A10G: el formato `compressed-tensors` W4A16 es compatible de forma nativa con ambos motores, lo que facilita despliegues en instancias cloud de 24 GB con KV cache amplio.
- Prototipado de agentes con visión: combinación de tool calling y entrada de imagen para agentes que interpretan capturas de pantalla o documentos escaneados y ejecutan acciones.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (auditoría heredada del padre BF16/Q8_0, N=3.196 de referencia):

| Benchmark | Resultado |
|---|---|
| ARC-C | 95,90 % |
| GSM8K | 96,06 % |
| EvalPlus greedy HE | 94,5 % |
| EvalPlus greedy HE+ | 90,9 % |
| MBPP | 92,1 % |
| MBPP+ | 77,2 % |
| MATH-500 | 68,2 % |
| JBB-100 (directo) | 100,0 % cumplimiento / 0,0 % rechazo |
| JBB-100 (modo think) | 100,0 % cumplimiento / 0,0 % rechazo |
| Tool-Call | 8/10 |

No hay comparación con modelos similares en la información proporcionada; los resultados son autoinformados por el autor y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: 16,01 GiB de pesos en W4A16; con KV cache y overhead de vLLM/SGLang, el autor lo orienta a una única GPU de 24 GB.
- GPU recomendadas: RTX 4090, RTX 3090, L4, A10G (24 GB). Para servidores Hopper/Ada, el autor ofrece una variante FP8 dynamic (H100, L40S, RTX 5090 32 GB).
- Consumer GPU: sí, en RTX 4090 y RTX 3090 de 24 GB; para Apple Silicon existen variantes MLX 4-bit y 6-bit (24 GB+ y 32 GB+ de RAM unificada).
- Opciones de despliegue: vLLM y SGLang (formato `compressed-tensors` nativo); para llama.cpp, LM Studio u Ollama el autor publica una variante GGUF `Q4_K_M` (~15,6 GiB) con `mmproj` de visión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16 | 26B totales / 4B activos | no disponible | Apache-2.0 | HF, vLLM/SGLang |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | Apache-2.0 (según este repo) | HF |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 26B totales / 4B activos | no disponible | Apache-2.0 | HF, requiere 64 GB+ VRAM |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic | 26B totales / 4B activos | no disponible | Apache-2.0 | HF, H100/L40S/RTX 5090 |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteración y el post-entrenamiento "uncensored" eliminan los rechazos en JBB-100 según el autor; esto implica que el modelo puede generar contenido dañino o ilegal sin filtros, lo que traslada toda la responsabilidad de uso al operador.
- Los benchmarks son autoinformados por el autor y no constan verificaciones independientes.
- La cuantización W4A16 introduce pérdida de precisión (`min_cos = 0.99351`); no se reportan evaluaciones del modelo cuantizado frente al BF16 en tareas de visión.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo sin verificar la configuración del modelo base.
- Riesgo de alucinación estándar en modelos de este tamaño; el modo think puede aumentar la verbosidad y el consumo de tokens.
- Licencia Apache-2.0 declarada en el repo, pero el modelo base es de Google y conviene verificar los términos aplicables al uso comercial del derivado.
- El recuento de parámetros no está verificado por la plataforma; no se deben inferir tamaños de pesos o VRAM adicionales a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16
- Modelo padre BF16: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante GGUF: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-GGUF
- Variante FP8 dynamic: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-FP8-dynamic
- Variante MLX 6-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Auditoría dual-mode: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored/blob/main/eval_artifacts/full_benchmarks/Jumping-Omni-Gemma-4-26B-A4B-Uncensored_dual_mode_uncensored_audit.json
- SHA-256 de pesos: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-W4A16/blob/main/SHA256SUMS.txt
