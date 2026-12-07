# maglun/Qwen3.8-27B-MLX-Mixed-4.95bpw

## Resumen

Qwen3.8-27B-MLX-Mixed-4.95bpw es una cuantización de precisión mixta del modelo multimodal Qwen/Qwen3.8-27B, preparada por el usuario maglun para su ejecución sobre Apple Silicon mediante la librería MLX-VLM. El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de 27.356.728.560 parámetros que acepta entradas de imagen y texto y genera texto, con modos de razonamiento explícito (thinking) y soporte de tool calling. Esta conversión concreta reduce el payload de pesos a 16,36 GiB manteniendo la torre de visión en BF16 sin cuantizar.

La relevancia de esta ficha está en que permite ejecutar un modelo de 27B con capacidades de visión y razonamiento en un equipo de consumo con memoria unificada (el autor reporta pruebas en un Apple M5 Pro de 64 GB), algo imposible con los pesos BF16 originales de 51,75 GiB. La receta de cuantización es explícita y granular: 4,5 bits efectivos en embeddings, atención Q/K y MLP gate/up; 5,5 bits en atención V/O, MLP down y las proyecciones del mezclador lineal; y 16 bits en estados, convoluciones y normalizaciones del mezclador.

El modelo base pertenece a la familia Qwen3.8 e incorpora una arquitectura híbrida con mezcladores lineales además de atención clásica, según se deduce de la política de bits publicada por el autor. La licencia Apache 2.0 facilita el uso comercial, aunque esta conversión concreta no incluye los pesos MTP (multi-token prediction) del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcladores lineales (linear-mixer) y atención; torre de visión BF16; conversión MLX-VLM |
| Parametros totales | 27.356.728.560 (26.895.998.464 en la torre de texto) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Afín mixta MLX: 4,5 bits efectivos (embeddings, LM head, Q/K, MLP gate/up), 5,5 bits (V/O, MLP down, in_proj_qkv, in_proj_z, salida del mezclador), 16 bits (estados del mezclador, convoluciones, normas); grupo de 64; visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 1.655 tensores de texto + 333 de visión + 0 MTP |

## Arquitectura y entrenamiento

La información disponible describe la receta de cuantización, no los detalles de entrenamiento del modelo base. Sabemos que el checkpoint original es Qwen/Qwen3.8-27B, revisión 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0, y que la arquitectura incluye una torre de visión separada (convertida a BF16 sin cuantizar) y una torre de lenguaje con atención y mezcladores lineales. La presencia de tensores como `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `A_log` y `dt_bias` confirma componentes de tipo Mamba o linear attention dentro del bloque, lo que sitúa al modelo en la categoría de arquitecturas híbridas. El checkpoint fuente incluye pesos MTP (multi-token prediction), que esta conversión omite deliberadamente porque la generación autoregresiva estándar no los requiere.

El proceso de cuantización aplica una política afín mixta con tamaño de grupo 64, donde los rates de 4,5 y 5,5 bits incluyen el overhead de las escalas y sesgos afines en BF16. El resultado agregado es de 4,9510 BPW sobre los 26.895.998.464 parámetros de texto, con un payload total de 16,36 GiB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con modo de razonamiento explícito (etiquetas think) y control de esfuerzo de razonamiento (`reasoning_effort`).
- Comprensión de imágenes y generación de texto a partir de ellas (pipeline image-text-to-text); la model card menciona también generación de vídeo como capacidad del modelo base.
- Tool calling y function calling, según los tags del repositorio.
- Razonamiento multi-paso y uso en agentes.
- Generación de código: el autor evalúa con HumanEval+ y reporta 75,0 % pass@1 en su muestra de 8 tareas.
- Razonamiento matemático: GSM8K con 100 % de acierto en la muestra de 12 tareas de la evaluación del autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo puede integrarse en editores o terminales para autocompletar y revisar código, aprovechando su rendimiento en HumanEval+ y su soporte de tool calling para invocar linters o ejecutar tests.
- Análisis de documentos con imágenes: al aceptar entradas image-text, sirve para extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en un flujo conversacional.
- Automatización de agentes con funciones: sus capacidades de function calling permiten construir pipelines donde el modelo decide qué herramienta invocar (APIs, scripts, consultas) y encadena varios pasos de razonamiento.
- Razonamiento matemático asistido: útil para tutoría o verificación de cálculos, con la posibilidad de activar el modo thinking para problemas que requieren varios pasos.
- Prototipado e investigación en Apple Silicon: investigadores sin acceso a GPUs de datacenter pueden reproducir experimentos con un modelo de 27B multimodal en un equipo de 64 GB de memoria unificada.
- Chat de atención al cliente con contexto visual: combinación de conversación multi-turno y comprensión de imágenes para soporte técnico donde el usuario adjunta capturas de pantalla.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas de PPL, HumanEval+ y GSM8K que permiten estudiar el impacto de distintas recetas de bits en la calidad del modelo.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión. Muestras pequeñas (n=8 y n=12), decodificación greedy y `reasoning_effort=low`; no son resultados de leaderboard.

| Prueba | BF16 texto | Referencia cuantizada | Esta release (4,95 bpw) |
|---|---:|---:|---:|
| PPL en chat retenido (n=4) | 5,8107 | 5,8806 | 5,9028 / 5,9056 |
| HumanEval+ pass@1 (n=8) | 75,0 % | 75,0 % | 75,0 % |
| GSM8K accuracy (n=12) | 91,7 % | 100,0 % | 100,0 % |

Comparativa entre builds de la misma familia, medida en un Apple M5 Pro de 64 GB con mlx 0.32.3 / mlx-vlm 0.7.6 / mlx-lm 0.32.0:

| Build | GiB | bpw | PPL | HumanEval+ (n=8) | GSM8K (n=12) | decode tok/s |
|---|---:|---:|---:|---:|---:|---:|
| BF16 texto (otro host) | 51,75 | 16 | 5,8107 | 75,0 % | 91,7 % | — |
| Esta release (afín mixta) | 16,36 | 4,95 | 5,9056 | 75,0 % | 100,0 % | 15,96 |
| MXFP4, solo texto | 13,31 | 4,251 | 6,0271 | 75,0 % | 100,0 % | 18,19 |
| MXFP4 + visión BF16 + drafter MTP | 14,17 | 4,251 | 6,0271 | 75,0 % | 100,0 % | 18,17 |
| Hermana afín mixta 3,80 bpw | 12,76 | 3,80 | 6,4916 | 75,0 % | 91,7 % | 19,93 |

El autor advierte que HumanEval+ no discrimina entre builds con n=8 y que GSM8K solo separa el build de 3,80 bpw y BF16. La PPL es la única métrica con resolución suficiente en estas muestras.

## Requisitos de hardware

- Payload de pesos: 16,36 GiB (17,57 GB), de los cuales 15,50 GiB corresponden a la torre de texto y 0,86 GiB a la visión en BF16.
- Memoria unificada recomendada: el autor reporta ejecución en un Apple M5 Pro con 64 GB; con 32 GB el margen para contexto y caché KV sería ajustado.
- GPU: exclusivamente Apple Silicon (MLX); no está pensado para GPUs NVIDIA.
- Cabe en equipos de consumo Apple con memoria unificada suficiente; no aplica a GPUs de consumo tipo RTX 4090 por el formato MLX.
- Despliegue: mlx-vlm (y presumiblemente mlx-lm para la parte de texto); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput de decodificación reportado: 15,96 tok/s en el host de pruebas, con prefill incluido en la medición.
- No se incluyen los pesos MTP, por lo que no se dispone de decodificación especulativa con drafter en esta release.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Esta release (Qwen3.8-27B MLX 4,95 bpw) | 27,36B | no disponible | MLX safetensors, Apple Silicon | Apache 2.0 | 16,36 GiB, PPL 5,9056, 15,96 tok/s |
| Qwen3.8-27B MXFP4 (misma familia) | 27,36B | no disponible | MLX, Apple Silicon | Apache 2.0 | 13,31 GiB solo texto, PPL 6,0271, 18,19 tok/s |
| Qwen3.8-27B afín mixta 3,80 bpw (hermana) | 27,36B | no disponible | MLX, Apple Silicon | Apache 2.0 | 12,76 GiB, PPL 6,4916, 19,93 tok/s |
| Qwen/Qwen3.8-27B BF16 (original) | 27,36B | no disponible | safetensors, multiplataforma | Apache 2.0 | 51,75 GiB, PPL 5,8107 |

No se dispone de datos de benchmarks de modelos de otras familias en la información proporcionada, por lo que la comparación se limita a variantes del mismo modelo base.

## Limitaciones y advertencias

- Las métricas publicadas se basan en muestras muy pequeñas (n=4, n=8, n=12) y el propio autor advierte que no deben interpretarse como ranking ni como ausencia de diferencias.
- La cuantización introduce una degradación medible en PPL (5,9056 frente a 5,8107 en BF16), aunque las pruebas de código y matemáticas no la detecten con esas muestras.
- No se incluyen los pesos MTP, por lo que se pierde la decodificación especulativa del checkpoint original.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a CUDA ni a otros backends sin reconversión.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del modelo base en la documentación disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B por si hubiera términos adicionales.
- El rendimiento de 15,96 tok/s se midió con prefill incluido y longitudes variables, por lo que no es un benchmark de throughput limpio.
- El repositorio tiene pocas descargas (65) y pocos likes (2), lo que reduce la validación comunitaria de la conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/maglun/Qwen3.8-27B-MLX-Mixed-4.95bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Revisión del checkpoint fuente: 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0
- Visualización de asignación de bits: https://tensorlens.dev/maglun/Qwen3.8-27B-MLX-Mixed-4.95bpw
- Librería MLX-VLM: no se proporciona enlace directo en la información disponible.
