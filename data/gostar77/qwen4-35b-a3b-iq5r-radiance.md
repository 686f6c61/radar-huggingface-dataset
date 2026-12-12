# gostar77/qwen4-35b-a3b-iq5r-radiance

## Resumen

Qwen4-35B-A3B IQ5R es una cuantización de 5 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario gostar77 para el motor de inferencia radiance, orientado a GPUs AMD con arquitectura RDNA4 y stack ROCm. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades de imagen y texto (pipeline image-text-to-text) y un contexto entrenado de hasta 1 millón de tokens.

La aportación de esta ficha no es el modelo base sino el proceso de cuantización: los expertos enrutados se comprimen a unos 5 bits mediante GPTQ combinado con códigos trellis (TCQ-16), mientras que la tabla PLE de n-gramas se mantiene íntegra en BF16. El resultado son dos ficheros de unos 63 GiB que, según el autor, quedan más cerca del modelo BF16 en divergencia KL que la cuantización IQ8R original de StillDeadcode, con la particularidad de que unos 38 GiB de la tabla PLE residen en RAM del host, dejando solo unos 25 GiB en las GPUs.

Es relevante ahora porque demuestra que es posible ejecutar un MoE multimodal de 35B con contexto de 262.000 tokens en hardware AMD de consumo o gama profesional, con una degradación de calidad medida y acotada, y porque incluye dos variantes de decodificación especulativa (MTP nativo de Qwen y DFlash2 de RadixArk) que aceleran la generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención, GatedDeltaNet, hiperconexiones y torre de visión; cuantización trellis/GPTQ |
| Parametros totales | 35.000 millones (aproximado, según nombre del modelo base) |
| Parametros activos | 3.000 millones (aproximado, según nombre del modelo base) |
| Longitud de contexto | 262.144+ tokens (entrenado hasta 1M) |
| Tipos de cuantizacion | IQ5R: expertos enrutados a 5 bits (TCQ-16, 5,375 bits/peso con escalas); tronco en int8 rotado (FWHT-128); router, normas, embeddings, tabla PLE y torre de visión en BF16; sin FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedores del motor radiance) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos, que incorpora atención estándar combinada con capas GatedDeltaNet (un mecanismo de estado recurrente lineal), hiperconexiones en las conexiones residuales y una torre de visión para entrada de imágenes. El contexto de entrenamiento alcanza 1 millón de tokens, aunque la ficha del cuantizador cita 262.144+ como ventana operativa práctica.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF o DPO). Respecto a la cuantización, el autor detalla que los expertos enrutados se calibraron con GPTQ contra matrices de Hessian por experto, usando códigos trellis TCQ-16 con codebook `mad`, transformada FWHT-128, escalas de fila en f32 y un factor tcq_gain de 1,16. El tronco (atención, GatedDeltaNet, experto compartido y lm_head) se cuantiza a int8 rotado con GPTQ donde hay Hessian y RTN con búsqueda de escala en el resto, con activaciones int8. La tabla PLE de n-gramas se mantiene en BF16 completo (38,15 GiB), lo que explica el tamaño total del repositorio (136,4 GB) frente a los 54 GiB de IQ8R. Se ofrecen dos variantes de drafter para decodificación especulativa: el bloque MTP nativo de Qwen (actualizado el 2026-12-07) y el drafter DFlash2 de RadixArk con block_size=8 y 7 tokens por pasada.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto largo de hasta 262.144 tokens.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text), gracias a la torre de visión mantenida en BF16.
- Razonamiento matemático y generación de código, heredado del modelo base Qwen4.
- Decodificación especulativa integrada: variante MTP nativa de Qwen y variante DFlash2, ambas orientadas a reducir latencia.
- Capacidades multilingües: no disponible en la información proporcionada.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en GPUs AMD RDNA4: el modelo está empaquetado específicamente para el motor radiance sobre ROCm, de modo que un equipo con GPUs AMD de gama alta (por ejemplo, RX 7900 XTX o Radeon PRO W7900) puede ejecutar un MoE de 35B con contexto largo, aprovechando que la tabla PLE reside en RAM del host y solo unos 25 GiB quedan en VRAM.
- Procesamiento de documentos largos con imágenes: la ventana de 262.144 tokens y la torre de visión permiten analizar informes, contratos o papers con figuras en una sola pasada, sin trocear el contenido.
- Asistentes de código con contexto de repositorio: el modelo base Qwen4 está orientado a código; con 262.000 tokens se puede inyectar un repositorio mediano completo y mantener conversaciones de refactorización multi-turno.
- Despliegue en estaciones de trabajo con memoria unificada: al separar la tabla PLE a RAM del host, el modelo cabe en configuraciones con 24-32 GiB de VRAM más 64 GiB de RAM, algo inviable para cuantizaciones que mantienen todo en GPU.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas de KL frente a BF16 sobre 651.762 posiciones, lo que lo convierte en un banco de pruebas útil para investigadores que comparan esquemas de cuantización (trellis, GPTQ, RTN, FP8).
- Generación de texto asistida por decodificación especulativa en producción: la variante MTP es más rápida en prosa, 8 streams y decodificación de contexto largo, adecuada para servicios de chat con throughput moderado; la variante DFlash2 sirve para comparar el rendimiento del drafter alternativo.
- Investigación sobre sensibilidad a la cuantización: los controles incluidos (BF16 con KV en int8, cambios de batch en prefill) permiten estudiar cómo pequeñas perturbaciones afectan a la generación en modelos MoE con hiperconexiones.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL frente al modelo BF16 sobre 223 documentos retenidos y 651.762 posiciones puntuadas, con top-128 + cola. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de tarea.

| Ejecución | Tamaño | KL media | KL mediana | p99 | p99.9 | Top-1 acuerdo | KL posiciones estables | PPL vs BF16 |
|---|---|---|---|---|---|---|---|---|
| IQ6R (gostar77) | 67,2 GiB | 0,1566 | 0,00403 | 3,23 | 11,86 | 91,15 % | 0,01386 | 1,000× |
| IQ5R (este repo) | 63,3 GiB | 0,1648 | 0,00470 | 3,38 | 11,83 | 90,75 % | 0,01495 | 1,002× |
| StillDeadcode IQ8R-v4 | 54,5 GiB | 0,1570 | 0,00391 | 3,28 | 11,84 | 91,19 % | 0,01181 | 0,988× |
| StillDeadcode IQ8R | 54,2 GiB | 0,1689 | 0,00448 | 3,52 | 12,21 | 90,77 % | 0,01443 | 0,986× |
| keptn KTQ-v1 m523 | 43,8 GiB | 0,1726 | 0,00504 | 3,55 | 12,07 | 90,52 % | 0,01446 | 0,997× |
| rkcth IQ4.3R-RCO | 41,6 GiB | 0,1848 | 0,00687 | 3,60 | 12,02 | 89,77 % | 0,01886 | 1,010× |
| Control: BF16, KV int8 | — | 0,1366 | 0,00309 | 2,89 | 11,01 | 91,95 % | 0,00146 | — |
| Control: BF16, prefill batch 4096 | — | 0,0023 | 0,00000 | 0,05 | 0,38 | 99,63 % | 0,00031 | — |

El autor advierte de que la KL media está dominada por el efecto cascada (un cambio temprano desplaza tokens posteriores) y recomienda leer la columna de posiciones estables, donde IQ5R (0,01495) queda ligeramente por encima de IQ8R-v4 (0,01181) pero por debajo de IQ8R (0,01443) y de keptn KTQ (0,01446). No se proporcionan datos de throughput ni latencia en tokens por segundo.

## Requisitos de hardware

- VRAM estimada: unos 25 GiB por GPU para los pesos del modelo (el resto, 38,15 GiB de tabla PLE, se lee desde RAM del host). El repositorio completo ocupa 136,4 GB en disco.
- GPUs objetivo: AMD RDNA4 con ROCm (por ejemplo, Radeon RX 9070 XT, Radeon PRO W7900). El motor radiance está diseñado para AMD; no se menciona soporte para CUDA o NVIDIA.
- RAM del host: al menos 64 GiB recomendables para alojar la tabla PLE completa (38,15 GiB) junto con el sistema operativo y el resto del proceso.
- Cabe en GPU de consumo: sí, en GPUs AMD RDNA4 de gama alta con 24 GiB o más de VRAM, siempre que el host tenga RAM suficiente.
- Opciones de despliegue: motor radiance (versión 2.5.0 para construcción, 2.6.0 para medición). No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica comparativamente que la variante MTP es más rápida que DFlash2 en prosa, 8 streams y la mayoría de decodificaciones de contexto largo, y equivalente en código corto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | KL media vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B IQ5R (este repo) | 35B / 3B activos | 262.144+ | 63,3-63,6 GiB | 0,1648 | Apache 2.0 | Hugging Face, motor radiance |
| StillDeadcode IQ8R-v4 | 35B / 3B activos | 262.144+ | 54,5 GiB | 0,1570 | Apache 2.0 | Hugging Face, motor radiance |
| keptn KTQ-v1 m523 | 35B / 3B activos | 262.144+ | 43,8 GiB | 0,1726 | Apache 2.0 | Hugging Face |
| rkcth IQ4.3R-RCO | 35B / 3B activos | 262.144+ | 41,6 GiB | 0,1848 | Apache 2.0 | Hugging Face |
| gostar77 IQ6R | 35B / 3B activos | 262.144+ | 67,2 GiB | 0,1566 | Apache 2.0 | Hugging Face, motor radiance |

Todas las alternativas son cuantizaciones del mismo modelo base Qwen4-35B-A3B, por lo que comparten arquitectura, contexto y licencia. La diferencia está en el esquema de compresión y en el tamaño resultante: IQ5R ocupa más que IQ8R porque mantiene la tabla PLE en BF16, pero deja menos peso en VRAM y ofrece una calidad KL intermedia entre IQ6R y las cuantizaciones de 4-5 bits más agresivas.

## Limitaciones y advertencias

- El modelo está empaquetado exclusivamente para el motor radiance sobre ROCm y GPUs AMD RDNA4; no es utilizable directamente con vLLM, llama.cpp, Ollama, TGI ni con GPUs NVIDIA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y de los pesos originales, así como la del drafter DFlash2 de RadixArk.
- Riesgo de alucinación inherente al modelo base; la cuantización añade una divergencia KL media de 0,1648 frente a BF16, con p99 de 3,38, lo que implica colas de error no despreciables en algunas posiciones.
- El modelo es especialmente sensible a perturbaciones: incluso mantener los pesos en BF16 y solo cuantizar la caché KV a int8 produce una KL media de 0,1366, de modo que parte de la degradación observada no es atribuible a la cuantización de pesos.
- La tabla PLE en RAM del host introduce dependencia de la latencia y el ancho de banda de memoria del sistema; un host con poca RAM o lento degradará el rendimiento.
- Idiomas soportados no documentados; no se puede garantizar un comportamiento multilingüe específico sin evaluación propia.
- No se han publicado benchmarks de tarea (MMLU, HumanEval, GSM8K) ni métricas de throughput o latencia, por lo que la evaluación de capacidad real queda pendiente de pruebas del usuario.
- El repositorio tiene muy poca tracción (8 descargas, 1 like) y fue creado en diciembre de 2026; la madurez y el soporte comunitario son limitados.
- Las cifras de KL de otras cuantizaciones provienen de corpus distintos y no son directamente comparables, según advierte el propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/gostar77/qwen4-35b-a3b-iq5r-radiance
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Cuantización IQ6R del mismo autor: https://huggingface.co/gostar77/qwen4-35b-a3b-iq6r-radiance
- Cuantización IQ8R-v4 de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iqr-v4
- Cuantización IQ8R de StillDeadcode: https://huggingface.co/StillDeadcode/qwen4-35b-a3b-iq8r-rtn
- Cuantización KTQ-v1 de keptn: https://huggingface.co/keptn/qwen4-35b-a3b-ktq
- Cuantización IQ4.3R-RCO de rkcth: https://huggingface.co/rkcth/Qwen4-35B-A3B-Radiance-IQ4.3R-RCO
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
