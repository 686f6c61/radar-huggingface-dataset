# ajensenwaud/DeepSeek-V4.1-Flash-1214-TFQ6

## Resumen

DeepSeek-V4.1-Flash-1214-TFQ6 es una cuantizacion del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek), publicada por el usuario ajensenwaud. Se trata de un modelo de mezcla de expertos (MoE) con 384 expertos y seis activos por token, disenado para ejecutarse en tres NVIDIA DGX Spark (GB10) mediante paralelismo tensorial, con una ventana de contexto de 1 millon de tokens y un drafter propio denominado DSpark para decodificacion especulativa.

La cuantizacion emplea el formato TFQ6 de TensorFold para los expertos enrutados, reduciendolos a 2,5 bits con activaciones int8, mientras que las capas de atencion, expertos compartidos y demas capas densas se conservan en FP8 tal como se publicaron. El resultado es un paquete de 190 GB distribuido en 50 archivos, con unos 60 GiB por cada uno de los tres Sparks. El modelo conserva la torre de vision en BF16 y el drafter DSpark (expertos MXFP4, densas FP8).

Su relevancia radica en que permite servir un modelo MoE de gran escala y contexto de 1M tokens en hardware de escritorio de gama alta (DGX Spark), manteniendo calidad competitiva: 96,6 % en GSM8K y 79,8 % en MMLU-Pro con el modo de razonamiento desactivado. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (384 expertos, 6 activos por token) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (6 expertos activos por token) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | TFQ6 (2,5 bits expertos enrutados, int8 activaciones), FP8 (atencion, expertos compartidos, densas), BF16 (cabeza y torre de vision), MXFP4 (drafter DSpark) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato TensorFold `.tffp6` para expertos) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 384 expertos y seis activos por token, segun la model card. Esta cuantizacion mantiene las capas de atencion, los expertos compartidos y las capas densas en FP8 sin modificacion (copiadas byte a byte del release `8108c1f4`), mientras que los expertos enrutados se almacenan en formato TFQ6 de TensorFold a 2,5 bits con activaciones int8, un archivo por capa (`moe_L00` a `moe_L39.tffp6`). La cabeza y la torre de vision se conservan en BF16, y el drafter DSpark (expertos MXFP4, densas FP8) se mantiene tal cual se publico.

Las tablas Engram no estan incluidas en este paquete: se leen de los shards del release original y se empaquetan por Spark mediante la receta del proyecto DeepSpark. La vision se sirve con la torre BF16 y el aligner ejecutandose junto al motor (herramientas `tools/vision/` de la receta). El modelo requiere TensorFold main en el commit `49ed677c` mas los parches `patches-zig/` de la receta para cargar expertos TFQ en tres rangos; el TensorFold publicado solo carga expertos TFQ en una GPU. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1 millon de tokens.
- Razonamiento y matematicas: 96,6 % en GSM8K y 79,8 % en MMLU-Pro con razonamiento desactivado.
- Generacion de codigo: rendimiento medido de 51,8 tok/s en prompts de codigo con el drafter activo.
- Capacidades de agente y razonamiento multi-paso: 43,7 tok/s en prompts de tipo agente.
- Entrada de imagen y texto (pipeline `image-text-to-text`), con torre de vision BF16 servida junto al motor.
- Decodificacion especulativa mediante el drafter DSpark, que aumenta el throughput de 28,0 a 42,4 tok/s en modo greedy.
- Modo de razonamiento (thinking) configurable: las evaluaciones se realizaron con thinking desactivado.
- Soporte de paralelismo tensorial en tres GPU (tres DGX Spark).
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar prompts de hasta 1 millon de tokens y recuperar informacion plantada al final del contexto (3 de 3 hechos encontrados en prompts de 496.907 y 995.465 tokens), lo que lo hace adecuado para revision de contratos, informes o bases de codigo completas.
- Generacion de codigo en produccion: con 51,8 tok/s en prompts de codigo y soporte de contexto largo, puede integrarse en asistentes de programacion que necesitan ver repositorios enteros.
- Agentes autonomos multi-paso: el rendimiento de 43,7 tok/s en prompts de tipo agente y la ventana de 1M tokens permiten mantener el estado de tareas largas con multiples llamadas a herramientas.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y modo thinking desactivable para respuestas rapidas (hasta 65,5 tok/s agregados con cuatro streams concurrentes en modo greedy).
- Procesamiento de imagenes con texto: el pipeline `image-text-to-text` y la torre de vision BF16 permiten tareas de descripcion de imagenes, extraccion de informacion de documentos escaneados o analisis visual asistido.
- Evaluacion de razonamiento matematico: con 96,6 % en GSM8K, es adecuado para tutoria o resolucion automatizada de problemas aritmeticos.
- Despliegue en hardware de escritorio: el empaquetado en 60 GiB por Spark permite servir un MoE de gran escala en tres DGX Spark sin infraestructura de centro de datos.

## Benchmarks y rendimiento

Evaluacion con tres Sparks, thinking desactivado, greedy, cuatro streams, 500 preguntas por tarea:

| Tarea | Resultado |
|---|---|
| GSM8K | 96,6 % (±1,6) |
| MMLU-Pro | 79,8 % (±3,5) |

Velocidad en tres DGX Sparks (conversacion unica, prompts cortos, respuestas de 512 tokens, thinking desactivado):

| Muestreo | Con drafter | Sin drafter |
|---|---|---|
| Greedy | 42,4 tok/s | 28,0 tok/s |
| Temperatura 1.0 | 28,6 tok/s | 23,2 tok/s |

Con drafter, greedy, por tipo de prompt:

| Chat | Codigo | Agente | Informe |
|---|---|---|---|
| 34,3 tok/s | 51,8 tok/s | 43,7 tok/s | 41,5 tok/s |

Cuatro conversaciones concurrentes (prompts cortos, 512 tokens, drafter activo):

| Muestreo | Por stream | Total |
|---|---|---|
| Greedy | 19,4 tok/s | 65,5 tok/s |
| Temperatura 1.0 | 12,2 tok/s | 41,5 tok/s |

Recuperacion en contexto largo (tres hechos plantados en un prompt, preguntados al final):

| Prompt | Encontrados | Lectura en frio |
|---|---|---|
| 496.907 tokens | 3 de 3 | 1.691 tok/s (4,9 min) |
| 995.465 tokens | 3 de 3 | 1.293 tok/s (12,8 min) |

El rendimiento varia en prompts largos en frio.

## Requisitos de hardware

- VRAM estimada: unos 60 GiB por cada uno de tres NVIDIA DGX Spark (GB10), 190 GB totales en 50 archivos.
- GPU recomendadas: tres NVIDIA DGX Spark (GB10) con paralelismo tensorial; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no en una sola; el despliegue documentado requiere tres DGX Spark.
- Opciones de despliegue: proyecto DeepSpark (`ajensenwaud/deepspark-3dgx`) con `scripts/fetch_pack.sh`, `scripts/prepare.sh` y `./start.sh`; requiere TensorFold main en el commit `49ed677c` mas los parches `patches-zig/`.
- Throughput estimado: 42,4 tok/s greedy con drafter en un stream; 65,5 tok/s agregados con cuatro streams concurrentes en greedy; 1.691 tok/s de lectura de prompt en frio con 496.907 tokens.
- Latencia: lectura en frio de 4,9 min para 496.907 tokens y 12,8 min para 995.465 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-TFQ6 | no disponible (MoE 384 expertos, 6 activos) | 1M tokens | GSM8K 96,6 %, MMLU-Pro 79,8 % | MIT | Hugging Face, 16 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1M tokens | no disponible | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento varia en prompts largos en frio; la lectura de 1M tokens puede tardar hasta 12,8 minutos.
- Las tablas Engram no estan incluidas en el paquete y deben leerse de los shards del release original, lo que anade complejidad de despliegue.
- Requiere TensorFold main en un commit concreto (`49ed677c`) mas parches `patches-zig/`; el TensorFold publicado solo carga expertos TFQ en una GPU.
- La cuantizacion a 2,5 bits en expertos enrutados puede degradar la calidad frente al modelo base; no se proporcionan comparativas con el base sin cuantizar.
- No se documentan sesgos conocidos ni riesgo de alucinacion en la informacion disponible.
- No se documentan idiomas soportados.
- La licencia MIT permite uso comercial, pero el modelo base es de DeepSeek y se recomienda verificar terminos adicionales del release original.
- El modelo tiene 16 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- El despliegue esta atado a hardware especifico (tres DGX Spark GB10) y a un proyecto concreto (DeepSpark).

## Enlaces

- Hugging Face: https://huggingface.co/ajensenwaud/DeepSeek-V4.1-Flash-1214-TFQ6
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio DeepSpark: https://github.com/ajensenwaud/deepspark-3dgx
