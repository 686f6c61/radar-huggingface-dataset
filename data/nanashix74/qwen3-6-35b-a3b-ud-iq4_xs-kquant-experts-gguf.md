# nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF

## Resumen

Este repositorio contiene una cuantización GGUF modificada del modelo Qwen3.6-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.505.251.456 parámetros totales publicada originalmente por Qwen. La variante, creada por el usuario nanashix74, parte del fichero `UD-IQ4_XS` de Unsloth y sustituye únicamente los tensores de los expertos enrutados por cuantizaciones K-quant: `ffn_gate_exps` y `ffn_up_exps` (78 tensores) pasan de IQ3_S a Q3_K, y `ffn_down_exps` pasa a Q4_K.

El objetivo es acelerar la decodificación en CPU cuando los expertos MoE se descargan a memoria del sistema mediante `--n-cpu-moe` en llama.cpp. Los formatos IQ dependen de tablas de búsqueda lentas en x86, mientras que los K-quants disponen de kernels AVX2 rápidos. El autor reporta mejoras de aproximadamente un 20 % en `tg128` y de 26,4 a 35,8 tok/s en escritura sobre un portátil con RTX 4060 de 8 GB, con una divergencia KL de 0,046 frente al fichero original.

El resultado es relevante para desarrolladores que quieran ejecutar un modelo MoE de 35B en hardware de consumo con poca VRAM, manteniendo los expertos en RAM y el resto en GPU. El repositorio ocupa 18,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 35.505.251.456 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion recomendada por el autor con `-c 65536`) |
| Tipos de cuantizacion | GGUF híbrido: IQ4_XS base con expertos en Q3_K (gate/up) y Q4_K (down) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.6-35B-A3B, un transformer con mezcla de expertos de 35,5 mil millones de parámetros totales. No se dispone en la información proporcionada de detalles sobre el número de parámetros activos por token, el número de capas, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO.

La innovación de esta variante es exclusivamente de cuantización: se reemplazan los tensores de expertos enrutados por K-quants para aprovechar los kernels AVX2 en CPU. El proceso se realizó en dos pasadas de `llama-quantize --allow-requantize` usando la importance matrix de Unsloth y listas completas de tipos por tensor. El autor también documenta el uso de decodificación especulativa MTP (Multi-Token Prediction) con 2 y 3 tokens, y de n-gram drafting, que elevan el rendimiento hasta 42 tok/s en decodificación y 75,8 tok/s en edición de código en el portátil de pruebas.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational` en el repositorio).
- Razonamiento y escritura de código, según los benchmarks de velocidad del autor sobre tareas de edición de código.
- Capacidad multimodal de visión: el modelo base soporta imágenes mediante un proyector `mmproj` separado (`Qwen3.6-35B-A3B-mmproj-F16.gguf`, 0,9 GB, disponible en el repositorio de Unsloth). El autor reporta 6/6 respuestas correctas en tres capturas de pantalla con `--image-max-tokens 512`.
- Soporte de decodificación especulativa MTP y n-gram drafting en llama.cpp.
- Compatibilidad con `--jinja` para plantillas de chat y tool calling (el flag está en la configuración recomendada; no se detalla el soporte de function calling en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación local en portátil con GPU de 8 GB: el modelo mantiene los expertos en RAM y el resto en GPU, permitiendo editar ficheros de código a 60 tok/s con MTP y n-gram drafting, sin depender de la nube.
- Agente de código multi-turno con contexto largo: la configuración `-np 2 -kvu` con pool KV compartido permite que las peticiones laterales de un agente no expulsen la conversación principal de la caché (retorno en 0,4 s frente a 8,4 s).
- Análisis de capturas de pantalla y documentos visuales: con el proyector `mmproj` y `--image-max-tokens 512` se procesan imágenes en 11-16 s, adecuado para revisión de UI o extracción de información de pantallazos.
- Lectura y resumen de prompts largos: el modelo procesa prompts de 12K tokens a más de 1.200 tok/s con `-ub 3072` y KV en q8_0, útil para resumir documentación técnica o repositorios.
- Servidor de inferencia local para equipos pequeños: con `-np 2` y KV compartido se atienden dos slots concurrentes en un portátil de 24 GB de RAM, suficiente para un equipo de desarrollo.
- Evaluación e investigación de cuantizaciones MoE: el repositorio incluye scripts y listas de tipos por tensor que permiten reproducir y extender el proceso de cuantización selectiva.
- Despliegue en entornos sin GPU dedicada: al mantener los expertos en CPU con `--n-cpu-moe`, el modelo puede ejecutarse en máquinas con CPU x86 moderna y RAM abundante, aunque el autor no reporta cifras para ese escenario.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad y calidad en un portátil con RTX 4060 Laptop (8 GB), i7-13650HX (6P+8E), 24 GB DDR5-4800 y Windows 11, usando llama.cpp.

| Variante | Decodificacion (tok/s) | KL vs original | Mismo top-1 | Perplejidad |
|---|---|---|---|---|
| Q3_K gate/up | 29,3 | 0,042 | 92,9 % | 4,050 vs 4,053 |
| + Q4_K down (este fichero) | 31,1 | 0,046 | 92,5 % | 4,049 |
| + MTP drafting (2 tokens) | 42,0 | igual | igual | igual |

La perplejidad se midió con `llama-perplexity` sobre 16×512 tokens de código y prosa mezclados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

Rendimiento por pasos en el mismo portátil con 64K de contexto y una sesión de `llama-server`:

| Paso | Escritura | Edicion de codigo | Lectura 12K |
|---|---|---|---|
| Unsloth original, defaults | 26,4 tok/s | 26,6 tok/s | 376 tok/s |
| + este fichero (K-quant experts) | 35,8 | 36,6 | 379 |
| + MTP drafting (2 tokens) | 41,5 | 49,3 | 370 |
| + `-ub 2048 -b 2048`, GPU sampling | 45,5 | 54,0 | 980 |
| + CPU MoE balancing (PR #34600) | 49,5 | 60,4 | 970 |
| + `-ub 3072 -b 3072`, q8_0 KV | 50,2 | 60,9 | 1.224 |
| + MTP 3 tokens + n-gram | 44,5 | 75,8 | 1.200 |
| + private memory (`--load-mode none`) | 50,8 | 74,5 | 1.287 |

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF ocupa 18,51 GB (17,24 GiB). Con `--n-cpu-moe 36` el autor lo ejecuta en una GPU de 8 GB manteniendo los expertos en RAM; el resto de capas y la caché KV en q8_0 a 64K caben en esos 8 GB.
- RAM del sistema: el autor usa 24 GB DDR5-4800. Con `--cache-ram 0` evita el crash del servidor con el caché de prompts de 8 GB por defecto.
- GPU recomendadas: RTX 4060 Laptop (8 GB) verificada por el autor. No hay datos para A100, H100 ni otras GPUs en la información disponible.
- Cabe en GPU de consumo de 8 GB con offload de expertos a CPU; el modelo completo no cabe en ninguna GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-bench`, `llama-perplexity`). No se mencionan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: 50,8 tok/s en escritura y 74,5 tok/s en edición de código con la configuración recomendada; lectura de 12K tokens a 1.287 tok/s. Imágenes: 11-16 s por captura con `--image-max-tokens 512`.
- Nota de plataforma: en Windows es necesario `--load-mode none` para evitar page faults (25.000-48.000 por segundo) que ralentizan 3x el trabajo de expertos en CPU.
- El parche de CPU MoE balancing (PR #34600 de llama.cpp) solo aplica a CPU híbridas (Intel 12.ª-14.ª gen y Core Ultra) y no está fusionado todavía.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF | 35,5B totales (MoE) | 65.536 | Apache 2.0 | Hugging Face, GGUF |
| unsloth/Qwen3.6-35B-A3B-GGUF (UD-IQ4_XS) | 35,5B totales (MoE) | 65.536 | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (original) | 35,5B totales (MoE) | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al mismo modelo base en distintas cuantizaciones, ya que no se dispone de información sobre modelos alternativos de la misma categoría en la información proporcionada. Frente a la versión de Unsloth, esta variante es más rápida en CPU (26,4 a 35,8 tok/s en escritura) con una divergencia KL de 0,046 y perplejidad prácticamente idéntica (4,049 frente a 4,053).

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad: 92,5 % de coincidencia en el top-1 token y KL de 0,046 frente al fichero original de Unsloth.
- El rendimiento reportado depende de la configuración concreta de llama.cpp y de la CPU; en CPUs sin AVX2 o sin núcleos híbridos los valores pueden variar.
- El parche de CPU MoE balancing (PR #34600) no está fusionado en llama.cpp; sin él, las cifras por encima de esa fila bajan aproximadamente un 9 % en escritura y un 12 % en edición de código.
- En Windows, sin `--load-mode none`, el rendimiento de los expertos en CPU cae hasta 3x por page faults.
- `--cache-ram 0` es necesario con 24 GB de RAM; el valor por defecto de 8 GB puede provocar un crash del servidor.
- La visión requiere el proyector `mmproj` de Unsloth (0,9 GB) y `--no-mmproj-offload`, lo que añade carga a la CPU.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni restricciones adicionales de la licencia Apache 2.0 más allá de las estándar.
- El modelo base es de diciembre de 2026 según los metadatos del Hub; no se dispone de información sobre su entrenamiento o evaluación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nanashix74/Qwen3.6-35B-A3B-UD-IQ4_XS-Kquant-experts-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Cuantización de referencia de Unsloth: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Repositorio con scripts y listas de tipos: https://github.com/adixg/qwen_laptop_tuning
- PR de llama.cpp para CPU MoE balancing: https://github.com/ggml-org/llama.cpp/pull/34600
- Artículo del autor sobre el proceso: "A 35B Coding Model at 50+ Tokens/s on an 8 GB Laptop GPU" (enlace no disponible en la información proporcionada)
