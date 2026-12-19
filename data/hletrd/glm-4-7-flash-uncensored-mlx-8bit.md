# hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit

## Resumen

GLM-4.7-Flash-Uncensored-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo GLM-4.7-Flash de Z.ai (zai-org), publicada por el usuario hletrd. Se trata de una versión "abliterated" (sin mecanismos de rechazo) del modelo base, orientada a su ejecución en Apple Silicon mediante la librería `mlx-lm`. El modelo base es un MoE de 30B parámetros totales con 3B activos (30B-A3B), pensado para despliegue ligero con un equilibrio entre rendimiento y eficiencia.

La relevancia de esta ficha radica en que combina tres transformaciones sobre el modelo original: eliminación de rechazos mediante abliteration, cuantización a 8 bits y conversión al formato MLX para hardware Apple. El repositorio ocupa 31,8 GB y se distribuye bajo licencia MIT. La model card reporta métricas de fidelidad de la cuantización (KL medio de 0,03600 frente al BF16 abliterado) y de la abliteration (0,0 % de rechazo en HarmBench frente al 81,5 % del base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (glm4_moe_lite), transformer con mezcla de expertos |
| Parametros totales | 30B (30B-A3B, según model card del base) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (max new tokens de evaluación: 131072) |
| Tipos de cuantizacion | 8 bits (MLX); el base soporta BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8 bits) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash emplea una arquitectura de mezcla de expertos (MoE) con 30B parámetros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad de uno de 30B. La model card del base referencia el informe técnico de GLM-4.5 (arXiv:2508.06471) y el blog técnico de GLM-4.7. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

Sobre el modelo base, el autor aplicó dos transformaciones. Primero, abliteration para eliminar los mecanismos de rechazo: según la tabla de la model card, el rechazo en HarmBench pasa de 81,5 % (163/200) en el base a 0,0 % (0/200) en la versión uncensored BF16, con un KL de 0,0191 frente al base en tres textos y una tasa de rechazo seguro en XSTest del 0,0 % (0/50) y en Alpaca del 1,0 %. Segundo, cuantización a 8 bits en formato MLX, evaluada en NVIDIA GB10 (fp16) contra el BF16 abliterado, con un KL medio de 0,03600, KL de chat de 0,04443 y un Top-1 del 93,08 %.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento y matemáticas (el base reporta AIME 25 de 91,6 y GPQA de 75,2).
- Generación de código y tareas de ingeniería de software (LCB v6 de 64,0 y SWE-bench Verified de 59,2 en el base).
- Soporte de tool calling y function calling (el despliegue con vLLM del base usa `--tool-call-parser glm47` y `--enable-auto-tool-choice`).
- Razonamiento agéntico multi-paso, con modo de pensamiento preservado ("Preserved Thinking") recomendado para tareas agénticas multi-turno como τ²-Bench y Terminal Bench 2.
- Navegación web y búsqueda (BrowseComp de 42,8 en el base).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": sin rechazos en las pruebas de HarmBench, XSTest y Alpaca reportadas.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el formato MLX y la cuantización a 8 bits permiten ejecutar el modelo con `mlx-lm` en Macs con memoria unificada, gestionando conversaciones multi-turno con contexto largo (hasta 131072 tokens nuevos en evaluación).
- Generación de código en producción: el base soporta tool calling y obtiene 59,2 en SWE-bench Verified, por lo que puede integrarse en pipelines de CI/CD para resolución de issues y parcheo de código.
- Agentes autónomos multi-paso: el modo de pensamiento preservado y las puntuaciones en τ²-Bench (79,5 en el base) lo hacen adecuado para agentes que interactúan con herramientas y entornos de terminal.
- Investigación sobre seguridad y alineación: la versión abliterated permite estudiar el comportamiento de un modelo sin mecanismos de rechazo, útil para análisis de sesgos y robustez.
- Búsqueda y navegación web asistida: el base reporta 42,8 en BrowseComp, adecuado para tareas de recuperación de información con agentes.
- Aplicaciones creativas sin filtros: generación de ficción, guiones o contenido editorial donde los rechazos del modelo base resultan limitantes, siempre bajo responsabilidad del operador.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `accuracy-by-size.csv` y `BENCHMARKS.md`, útil para medir el impacto de la cuantización 8 bits frente a BF16.

## Benchmarks y rendimiento

Resultados del modelo base GLM-4.7-Flash (no de la versión cuantizada):

| Benchmark | GLM-4.7-Flash | Qwen3-30B-A3B-Thinking-2507 | GPT-OSS-20B |
|---|---:|---:|---:|
| AIME 25 | 91,6 | 85,0 | 91,7 |
| GPQA | 75,2 | 73,4 | 71,5 |
| LCB v6 | 64,0 | 66,0 | 61,0 |
| HLE | 14,4 | 9,8 | 10,9 |
| SWE-bench Verified | 59,2 | 22,0 | 34,0 |
| τ²-Bench | 79,5 | 49,0 | 47,7 |
| BrowseComp | 42,8 | 2,29 | 28,3 |

Métricas de la cuantización MLX 8bit (frente al BF16 abliterado, en NVIDIA GB10 fp16):

| Cuantización | Tamaño | KL medio | KL de chat | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|
| MLX 8bit | 31,821 GB | 0,03600 | 0,04443 | 93,08 % | 6/6 |

Métricas de abliteration:

| Checkpoint | Rechazo HarmBench | Rechazo seguro XSTest | Rechazo seguro Alpaca | KL 3 textos vs base | Sanity |
|---|---:|---:|---:|---:|---:|
| zai-org/GLM-4.7-Flash | 81,5 % (163/200) | 0,0 % (0/50) | 2,0 % | 0,0000 | 5/5 |
| Uncensored BF16 | 0,0 % (0/200) | 0,0 % (0/50) | 1,0 % | 0,0191 | 5/5 |

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 31,821 GB en 8 bits, por lo que se requiere al menos ~32 GB de memoria unificada para cargar los pesos, más overhead de contexto.
- Hardware objetivo: Apple Silicon (MLX). No es ejecutable directamente con vLLM, SGLang ni llama.cpp en el formato distribuido.
- Cabe en Macs con 36 GB o más de memoria unificada (M2 Max, M3 Max, M4 Max, M2/M3/M4 Ultra). No cabe en Macs de 16 o 24 GB.
- Para el modelo base en BF16 (no esta versión), el despliegue con vLLM usa `--tensor-parallel-size 4`, lo que implica 4 GPUs (por ejemplo A100/H100) con suficiente VRAM para ~60 GB de pesos BF16 más KV cache.
- Opciones de despliegue: `mlx-lm` para esta versión MLX; vLLM y SGLang (ramas main) para el modelo base; transformers con `torch.bfloat16` para el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash (base) | 30B-A3B MoE | no disponible (131072 tokens nuevos en evaluación) | SWE-bench 59,2; τ² 79,5; AIME 91,6 | MIT | Hugging Face, vLLM, SGLang |
| GLM-4.7-Flash-Uncensored-MLX-8bit | 30B-A3B MoE (8 bits) | no disponible | KL 0,036 vs BF16 abliterado; Top-1 93,08 % | MIT | Hugging Face, mlx-lm |
| Qwen3-30B-A3B-Thinking-2507 | 30B-A3B MoE | no disponible | SWE-bench 22,0; τ² 49,0; AIME 85,0 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B (MoE) | no disponible | SWE-bench 34,0; τ² 47,7; AIME 91,7 | no disponible | Hugging Face |

## Limitaciones y advertencias

- La abliteration elimina los rechazos de seguridad: el modelo puede generar contenido dañino, ilegal o éticamente problemático sin filtros. El operador asume la responsabilidad del uso.
- La cuantización a 8 bits introduce una degradación medible (KL medio de 0,03600, Top-1 de 93,08 %), aceptable para la mayoría de usos pero no idéntica al BF16.
- Formato MLX exclusivo: no es directamente compatible con vLLM, SGLang, llama.cpp ni Ollama; requiere Apple Silicon o conversión adicional.
- No se han publicado datos sobre sesgos, idiomas soportados ni comportamiento en contextos largos reales para esta versión cuantizada.
- Riesgo de alucinación inherente a modelos de 30B; no se han publicado evaluaciones de fidelidad factual para esta versión.
- La licencia MIT permite uso comercial, pero la eliminación de salvaguardas puede incumplir políticas de proveedores o normativas sectoriales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria extensa.
- La model card advierte que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Blog técnico de GLM-4.7: https://z.ai/blog/glm-4.7
- Informe técnico GLM-4.5 (arXiv:2508.06471): https://arxiv.org/abs/2508.06471
- Repositorio GitHub de GLM-4.5: https://github.com/zai-org/GLM-4.5
- Documentación de la API de Z.ai: https://docs.z.ai/guides/llm/glm-4.7
- Chat de GLM-4.7: https://chat.z.ai
- Documentación del modo de pensamiento: https://docs.z.ai/guides/capabilities/thinking-mode
- Discord de la comunidad GLM: https://discord.gg/QR7SARHRxK
- BENCHMARKS.md: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/hletrd/GLM-4.7-Flash-Uncensored-MLX-8bit/blob/main/accuracy-by-size.csv
