# gostar77/qwen4-35b-a3b-iq6r-df2

## Resumen

Qwen4-35B-A3B IQ6R es una cuantización de 6 bits de los expertos enrutados del modelo Qwen4-35B-A3B, publicada por el usuario gostar77 para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 35 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token, desarrollado por el equipo Qwen, y esta ficha distribuye cuatro variantes de pesos calibradas para distintos compromisos de calidad, velocidad y consumo de RAM.

La relevancia de esta publicación radica en que demuestra una ruta de despliegue de un MoE grande sobre hardware AMD de consumo mediante cuantización agresiva de los expertos enrutados (6 bits con códigos trellis y GPTQ) manteniendo el trunk en int8 rotado y la tabla PLE en BF16 o E4M3. Incluye además un cabezal de decodificación especulativa nativo (MTP) y una variante con el drafter DFlash2 de RadixArk, lo que permite acelerar la generación en contextos de hasta 1M de tokens.

El repositorio ocupa 269,3 GB y contiene ficheros `.rad` de entre 48,45 y 67,53 GiB, con licencia Apache 2.0 heredada del modelo base. Es una publicación de nicho, con 10 descargas y 7 likes en el momento de la consulta, pensada para usuarios del motor radiance más que para despliegues genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GatedDeltaNet, hiper-conexiones y torre de visión; cuantización radiance (trellis TCQ-16 + GPTQ para expertos, int8 rotado para trunk) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | ~3B (MoE, según nomenclatura A3B) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ6R (6 bits expertos enrutados + int8 trunk); variante low-RAM con tabla PLE en E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedores nativos del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE que combina capas de atención con GatedDeltaNet (atención lineal de estado), hiper-conexiones y una torre de visión, lo que explica su pipeline `image-text-to-text`. La cuantización IQ6R de este repositorio aplica códigos trellis TCQ-16 con codebook `mad`, transformada FWHT-128, escalas de fila en f32 y GPTQ contra Hessianos por experto para los expertos enrutados, dejando 38 expertos atípicos en BF16. El trunk (atención, GatedDeltaNet, experto compartido y lm_head) se almacena como int8 rotado con GPTQ donde hay Hessiano y RTN con búsqueda de escala en el resto, con activaciones int8.

La calibración se realizó sobre las propias generaciones del modelo: la variante corta usa un corpus de 2,44M tokens (máximo 20,8K tokens) y la variante larga usa 4,45M tokens mezclando 907 documentos cortos con tres trazas agénticas de 563K, 660K y 787K tokens. El bloque MTP nativo de Qwen (commit del 7 de diciembre de 2026) actúa como drafter especulativo; la variante `-df2` incorpora el drafter DFlash2 de RadixArk con `block_size=8` y 7 tokens por pasada. La tabla PLE n-gram se mantiene en BF16 (38,15 GiB) en tres ficheros y en E4M3 (19,07 GiB) en la variante low-RAM.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de contexto de hasta 262.144 tokens (entrenado a 1M).
- Procesamiento de imagen y texto (`image-text-to-text`) gracias a la torre de visión incluida en BF16.
- Decodificación especulativa mediante MTP nativo o drafter DFlash2, con aceleración medida en 1 y 8 streams desde 8K hasta 256K de contexto.
- Capacidades de agente y trazas largas, evidenciadas por el corpus de calibración con trazas agénticas de hasta 787K tokens.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en GPUs AMD RDNA4: el formato `.rad` y la pila ROCm permiten ejecutar el MoE en tarjetas de consumo con 29 GiB en GPU (variantes de 67 GiB) o menos en la variante low-RAM, usando el motor radiance 2.6.0.
- Procesamiento de documentos largos: con 262K+ tokens de contexto y calibración sobre trazas de hasta 787K tokens, es adecuado para resumir o analizar expedientes, contratos o bases de código extensas en una sola pasada.
- Agentes autónomos de múltiples pasos: el drafter MTP y el soporte de trazas agénticas lo hacen apto para bucles de razonamiento con herramientas donde la latencia de decodificación importa.
- Análisis de imágenes con texto asociado: la torre de visión permite tareas de captioning, extracción de información de capturas o documentos escaneados combinadas con razonamiento textual.
- Estaciones de trabajo con 64 GB de RAM: la variante `-ple8` (48,45 GiB, tabla PLE en E4M3 y ~20 GiB de RAM de host) encaja en máquinas de 64 GB sin GPU de gama alta.
- Evaluación comparativa de cuantizaciones: los ficheros publicados permiten reproducir las métricas KL frente a BF16 y comparar IQ6R con IQ5R, IQ8R o GGUF UD-Q8_K_XL en el mismo motor.
- Investigación sobre decodificación especulativa: las variantes `-mtp` y `-df2` permiten medir el impacto del drafter nativo frente al de RadixArk en throughput y latencia.

## Benchmarks y rendimiento

Calidad medida como KL frente a BF16 sobre 223 documentos retenidos y 651.762 posiciones (contexto corto):

| Run | Tamano | Mean KL | Median KL | p99 | p99.9 | Top-1 agree | PPL vs BF16 |
|---|---|---|---|---|---|---|---|
| IQ6R (este repo) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 1,000x |
| IQ6R-long (este repo) | 67,5 GiB | 0,1577 | 0,00408 | 3,27 | 11,52 | 91,10 % | 0,995x |
| IQ6R E4M3 PLE (`-ple8`) | 48,4 GiB | 0,1593 | 0,00412 | 3,33 | 11,79 | 91,03 % | 1,001x |
| IQ5R | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 1,002x |
| IQ8R-v4 | 54,5 GiB | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,988x |
| GGUF UD-Q8_K_XL (Unsloth) | 58,0 GiB (75,3 GiB en `.rad`) | 0,1518 | no disponible | no disponible | no disponible | mejor top-1 | no disponible |

En contexto de 1M, el autor indica que IQ6R e IQ6R-long quedan dentro del rango que BF16 muestra contra sí mismo al variar el tamaño de chunk de prefill, por lo que la medición no los separa. El GGUF UD-Q8_K_XL obtiene KL de 0,757 a 1M y su NLL a 1M queda ligeramente por encima del rango de BF16 en la mayoría de bandas de profundidad. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM en GPU: 29,0 GiB por fichero para las variantes de 67 GiB (el resto, 38,15 GiB de tabla PLE, reside en RAM de host); la variante `-ple8` reduce la tabla a 19,07 GiB y el total a 48,45 GiB.
- RAM de host: ~40 GiB para la tabla PLE en BF16 y ~20 GiB en la variante `-ple8`, que encaja en máquinas de 64 GB.
- GPU objetivo: AMD RDNA4 con ROCm; el motor radiance 2.6.0 es el soportado oficialmente. No se documentan GPU NVIDIA ni CUDA en la información proporcionada.
- Cabe en GPU de consumo RDNA4 con 32 GB o más de VRAM para las variantes de 67 GiB; la variante low-RAM reduce el requisito de host.
- Opciones de despliegue: motor radiance (Codeberg, StillDeadcode); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.rad`.
- Latencia y throughput: el autor afirma que la variante `-mtp` es más rápida que DFlash2 en todas las mediciones, a 1 y 8 streams y de 8K a 256K de contexto, pero no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (mean KL) | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| IQ6R (este repo) | 35B MoE (~3B activos) | 262K+ (1M entrenado) | 0,1566 | 67,2 GiB | Apache 2.0 | radiance, AMD RDNA4 |
| IQ8R-v4 (StillDeadcode) | 35B MoE (~3B activos) | 262K+ | 0,1570 | 54,5 GiB | Apache 2.0 | radiance, AMD RDNA4 |
| IQ5R (gostar77) | 35B MoE (~3B activos) | 262K+ | 0,1648 | 63,3 GiB | Apache 2.0 | radiance, AMD RDNA4 |
| GGUF UD-Q8_K_XL (Unsloth) | 35B MoE (~3B activos) | 262K+ | 0,1518 | 58,0 GiB (75,3 GiB en `.rad`) | Apache 2.0 | GGUF, multiplataforma |

IQ6R ofrece la mejor relación calidad/tamano entre las cuantizaciones radiance nativas según el autor (menor KL medio y p99), con un rendimiento de decodificación superior a IQ8R-v4 (13-15 % más rápido) y un tamano 3,9 GiB mayor que IQ5R pero con mejor KL. El GGUF de Unsloth logra la mejor KL pero no incluye MTP y requiere conversión a `.rad`.

## Limitaciones y advertencias

- La cuantización IQ6R introduce desviación frente a BF16 (mean KL 0,1566; p99 de 3,23), con un 8,85 % de desacuerdo en top-1; no es equivalente al modelo original en producción sensible.
- La tabla PLE en BF16 exige ~40 GiB de RAM de host; sin ella, la variante `-ple8` degrada ligeramente la calidad (mean KL 0,1593).
- El formato `.rad` está atado al motor radiance y a ROCm/RDNA4; no hay soporte documentado para CUDA, vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluaciones de sesgo o alucinación en la información disponible.
- Los idiomas soportados no están documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las limitaciones y sesgos del modelo base Qwen4-35B-A3B, no evaluados aquí.
- El repositorio tiene muy poca adopción (10 descargas, 7 likes) y fue creado en diciembre de 2026; la validación comunitaria es escasa.
- La calibración se hizo sobre generaciones del propio modelo, lo que puede favorecer dominios representados en ese corpus y penalizar otros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-df2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización IQ5R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Cuantización IQ8R-v4 de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- GGUF UD-Q8_K_XL de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
