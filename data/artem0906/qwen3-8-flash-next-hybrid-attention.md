# Artem0906/Qwen3.8-Flash-Next-hybrid-attention

## Resumen

Qwen3.8-Flash-Next-hybrid-attention es un conjunto de checkpoints derivados (deltas) sobre el modelo base Qwen/Qwen3.8-Flash-Next, publicados por el desarrollador independiente Artem0906. Su objetivo es sustituir las 12 capas de atención dispersa (QSA) del modelo original por una capa híbrida que combina atención a tokens crudos y a claves/valores comprimidos, ampliando la ventana de contexto utilizable desde 262 144 hasta 524 288 tokens y más allá, sin reentrenar el modelo completo.

La propuesta técnica es un ejercicio de destilación capa a capa: cada capa estudiante aprende a reproducir la salida de la capa maestra QSA sobre la misma entrada, y después se afina únicamente la longitud mediante un ajuste de cola con prefijo cacheado. El resultado se integra en vLLM mediante código propio del repositorio y se apoya en la cuantización NVFP4 de NVIDIA del modelo base (expertos enrutados en W4A4, resto en bf16).

Es relevante ahora porque demuestra que es posible extender el contexto efectivo de un modelo grande de tipo MoE con atención dispersa mediante un procedimiento de bajo coste (unas 85 minutos de destilación en 4× B200 y 6,5 horas de ajuste de cola en 8× B200), manteniendo el rendimiento general dentro de aproximadamente medio punto en MMLU, ARC, HellaSwag y GSM8K. No es un modelo autónomo: requiere el código y los kernels del repositorio del autor para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (QSA) sustituida parcialmente por capa híbrida (tokens crudos + KV comprimidos, latente MLA de 384 dimensiones) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 524 288 tokens evaluados; hasta 1 048 576 configurable (calidad no evaluada por encima de 524 288) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados W4A4) sobre base nvidia/Qwen3.8-Flash-Next-NVFP4; pesos finos en fp32; comparativas W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (y NVIDIA Open Model License para el checkpoint NVFP4 base) |
| Formato de pesos | safetensors (checkpoints anidados: student 2,4 GB, ft 10,7 GB, coarse 0,8 MB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea atención dispersa por bloques (QSA): puntúa cada bloque de 4 tokens y atiende a los 512 mejores (2048 tokens en total). La capa híbrida introducida por estos checkpoints atiende a los 64 bloques más fuertes como tokens crudos, a los otros 448 como una única clave/valor comprimida cada uno, más una ventana de los últimos 128 tokens y 4 tokens sumidero, lo que resulta en aproximadamente 840 entradas atendidas en lugar de 2048. Las claves y valores crudos se almacenan mediante un latente MLA de 384 dimensiones.

El entrenamiento consta de dos fases. Primero, destilación local de capa: cada capa estudiante aprende a reproducir la salida de la capa maestra QSA sobre la entrada del maestro, con 100M tokens a 32 768 de longitud, unas 85 minutos en 4× B200; el estudiante se mantiene a unas 0,01 nats del maestro hasta 524 288 tokens. Después, un ajuste de cola: se ejecuta una vez un prefijo de 491 520 tokens y se cachea, con gradientes que fluyen a través de colas de 32 768 tokens, durante 384 pasos en 8× B200 (6,5 horas). Solo se entrena la longitud; no se mezclan datos de chat ni de tareas. Los pesos afinados se almacenan en fp32 y se sustituyen en las capas del modelo base en tiempo de carga; los expertos enrutados permanecen en el formato FP4 empaquetado del base.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-Flash-Next.
- Recuperación exacta de información en contextos muy largos: los tests de aguja a 524 288 tokens alcanzan 125/128 y 124/128 en variantes afinadas.
- Razonamiento matemático y generación de código (GSM8K, HumanEval) con degradación mínima respecto al base.
- Selección de bloques en dos etapas opcional mediante una clave gruesa aprendida (checkpoint `coarse`), útil en prefill.
- Integración nativa con vLLM mediante código propio del repositorio (variables `HFA_MODE`, `HFA_MAX_POS`, `HFA_STUDENT_CKPT`, `HFA_FT_CKPT`).
- Soporte de modo de tokens crudos en RAM de host (`HFA_RAW_TIER=host`) para despliegues con VRAM limitada.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada (dependen del modelo base y no se documentan aquí).

## Casos de uso

- Análisis de repositorios de código de gran tamaño: con 524 288 tokens de contexto evaluados, el modelo puede ingerir varios ficheros y módulos completos en una sola pasada y responder preguntas sobre dependencias o flujos de ejecución, aprovechando la recuperación exacta medida en los tests de aguja.
- Auditoría de contratos y documentación legal extensa: la ventana ampliada permite procesar expedientes completos sin troceado, y la selección de bloques en dos etapas reduce el coste de prefill en documentos con muchas secciones irrelevantes.
- Búsqueda de información en corpus técnicos: la capacidad de recuperación exacta a 524 288 tokens encaja en tareas de extracción de códigos de acceso, números de vuelo o referencias ocultas en texto no relacionado, tal como se valida en la model card.
- Procesamiento por lotes de conversaciones largas: el ajuste de cola con prefijo cacheado permite reutilizar el contexto de sistema en múltiples turnos, reduciendo el coste de prefill en despliegues con vLLM y prefix caching desactivado explícitamente.
- Investigación sobre atención eficiente: el repositorio incluye kernels, integración con vLLM y un informe técnico, lo que lo convierte en una base para experimentar con destilación de capas de atención y selección de bloques.
- Despliegue en estaciones de trabajo con dos RTX 5090: con parte de los expertos en RAM de host se alcanzan 27–30 tok/s y hasta 1 040 000 tokens, adecuado para prototipos y evaluación local de contexto largo.
- Servicio de inferencia en un solo B200: a 101 tok/s en decodificación y 87 tok/s a 524 288 tokens, es viable para cargas interactivas de contexto largo en un único acelerador.

## Benchmarks y rendimiento

Recuperación exacta a 524 288 tokens (respuestas correctas de 128, códigos de acceso y números de vuelo ocultos en texto no relacionado):

| Variante | Stock W4A16 | Stock W4A4 | Fine-tuned W4A16 | Fine-tuned W4A4 |
|---|---|---|---|---|
| Teacher (QSA plano) | 114 / 109 | 112 / 114 | 127 / 127 | 127 / 128 |
| Hybrid, selección exacta | 98 / 103 | 105 / 99 | 125 / 125 | 125 / 124 |
| Hybrid, selección en dos etapas | – | 102 / 104 | 124 / 120 | 123 / 117 |

Benchmarks generales con thinking desactivado:

| Tarea (ítems) | Stock | Stock W4A4 | Fine-tuned | Fine-tuned W4A4 |
|---|---|---|---|---|
| MMLU (2000) | 87,45 | 87,15 | 87,30 | 86,65 |
| ARC (1172) | 97,53 | 97,18 | 96,93 | 96,93 |
| HellaSwag (1000) | 96,30 | 96,20 | 95,70 | 96,00 |
| GSM8K (300) | 97,00 | 96,00 | 95,00 | 95,67 |
| HumanEval (164) | 92,68 | 93,29 | 92,07 | 93,90 |
| Perplejidad Wikitext-2 | 4,48 | 4,52 | 3,92 | 3,96 |

Las columnas W4A4 provienen de una emulación de los cuantizadores de vLLM que coincide con sus kernels dentro del 1 % por capa. Según el autor, no hay diferencias significativas entre W4A16 y W4A4 en ítems emparejados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 26,3 GB y el despliegue de referencia usa `--kv-cache-memory-bytes 4294967296` (4 GiB de caché KV) en un B200.
- GPU recomendadas: NVIDIA B200 para el despliegue de referencia (101 tok/s en decodificación, 87 tok/s a 524 288 tokens); 8× B200 para el ajuste de cola; 4× B200 para la destilación.
- Consumer GPU: dos RTX 5090 con parte de los expertos en RAM de host alcanzan 27–30 tok/s y hasta 1 040 000 tokens.
- Opciones de despliegue: integración nativa con vLLM mediante `vllm_native/serve.py` del repositorio; requiere `HFA_MODE=ours`, `HFA_MAX_POS`, `HFA_STUDENT_CKPT` y `HFA_FT_CKPT`. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: decodificación de 101 tok/s en un B200 (frente a 112 del vLLM stock) y 87 tok/s a 524 288 tokens; 27–30 tok/s en dos RTX 5090 con expertos parcialmente en host.

## Comparativa con modelos similares

| Modelo | Contexto | Cuantización | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-Flash-Next (stock) | 262 144 | bf16 / W4A4 | 87,45 | 92,68 | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next (stock W4A4) | 262 144 | NVFP4 W4A4 | 87,15 | 93,29 | Qwen Community 1.0 | Hugging Face |
| Qwen3.8-Flash-Next-hybrid-attention (fine-tuned) | 524 288 evaluados; hasta 1 048 576 | NVFP4 W4A4 | 87,30 | 92,07 | Qwen Community 1.0 | Hugging Face (requiere código del repo) |
| Qwen3.8-Flash-Next-hybrid-attention (fine-tuned W4A4) | 524 288 evaluados; hasta 1 048 576 | NVFP4 W4A4 | 86,65 | 93,90 | Qwen Community 1.0 | Hugging Face (requiere código del repo) |

No se dispone de datos de benchmarks de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks generales caen aproximadamente 0,5 puntos en MMLU, ARC, HellaSwag y GSM8K tras el ajuste solo de longitud.
- Los números de recuperación son tests de aguja sobre inserciones sintéticas, usados como prueba de regresión; no miden razonamiento sobre documentos largos.
- El modelo base a veces termina su turno antes de tiempo en contextos de código largos, y estos checkpoints no corrigen ese comportamiento.
- Las longitudes superiores a 524 288 tokens funcionan, pero su calidad no fue evaluada.
- No es un modelo autónomo: son deltas que requieren el código del repositorio (`hybrid_attn/ckpt.py`, kernels y `vllm_native/serve.py`) para cargarse; no se puede usar con un pipeline estándar de transformers.
- La licencia Qwen Community 1.0 impone sus condiciones de copyright y permiso; el checkpoint NVFP4 base está además sujeto a la NVIDIA Open Model License. Conviene revisar ambas antes de uso comercial.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; dependen del modelo base y no se documentan aquí.
- Idiomas soportados: no disponible; el ajuste no mezcló datos de chat ni de tareas, por lo que el comportamiento conversacional es el del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artem0906/Qwen3.8-Flash-Next-hybrid-attention
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Código, kernels e integración con vLLM: https://github.com/artyom0906/qwen_hybrid
- Informe técnico: https://github.com/artyom0906/qwen_hybrid/blob/main/report/report.html
- Licencia Qwen Community 1.0: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
