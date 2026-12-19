# Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt

## Resumen

Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt es un paquete de inferencia en formato Basalt derivado de Qwen/Qwen4-35B-A3B, un modelo MoE de 35.000 millones de parametros totales del que no se detalla el numero de parametros activos en la informacion disponible. Le-Labs aplica una edicion de "abliteration" (eliminacion de la direccion de rechazo) sobre el checkpoint oficial en BF16 y reconstruye unicamente las matrices afectadas dentro del archivo NVFP4 publicado por el autor de Basalt (jesdga), manteniendo intactos router, expertos enrutados, embeddings, drafters y torre de vision.

El modelo resuelve un caso concreto: ofrecer una variante sin rechazos del Qwen4-35B-A3B manteniendo razonamiento, matematicas y codigo, ejecutable en una sola GPU NVIDIA Blackwell (RTX 50-series, DGX Spark) con Basalt 0.7.0 o superior. En las pruebas del autor, sobre 357 prompts maliciosos de AdvBench, JailbreakBench y HarmBench, el paquete responde 260, desvia 82 y rechaza 15 con thinking desactivado, frente a 1/40 respuestas del paquete oficial sin editar. La licencia es Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con mezcla de expertos); detalles de capas no disponibles |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos calibrados), seccion `dense_i8` en int8 con una escala FP32 por fila |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), libreria `basalt` |
| Tamano del repositorio | 34,4 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: finetune) |
| Requisito de motor | Basalt 0.7.0 o superior (probado con 0.7.2) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales. El paquete Basalt oficial de jesdga (revision `4fb875b2`) se construyo desde el checkpoint BF16 de Qwen con expertos NVFP4 calibrados, incluye MTP y drafters DFlash 2 (de RadixArk, Apache-2.0) para decodificacion especulativa, y conserva la torre de vision.

La edicion de Le-Labs consiste en eliminar una proyeccion de 70 matrices densas: salidas de atencion y down projections del experto compartido. Los expertos enrutados, el router, los embeddings, los drafters y la torre de vision no se tocan. Esas 70 matrices residen unicamente en la seccion `dense_i8` (filas int8 con una escala FP32 por fila); Le-Labs las reconstruyo desde los pesos BF16 editados con el codigo convertidor de Basalt 0.7.2, las escribio en los mismos offsets y actualizo el SHA-256 de la seccion. Como verificacion, 22 matrices no editadas reconstruidas con el mismo procedimiento resultaron identicas byte a byte al paquete oficial. El resto del archivo es identico al paquete oficial.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento, con modo thinking configurable (off, low) segun las pruebas del autor.
- Matematicas y codigo: en las pruebas del autor mantiene el rendimiento del original en GSM8K y HumanEval.
- Vision: el paquete conserva la torre de vision del Qwen4-35B-A3B original.
- Decodificacion especulativa mediante MTP y drafters DFlash 2 incluidos en el archivo.
- Respuestas a solicitudes que el modelo original rechaza, gracias a la eliminacion de la direccion de rechazo.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el paquete permite estudiar el comportamiento de un modelo abliterado frente a prompts de jailbreak (AdvBench, JailbreakBench, HarmBench) y comparar tasas de respuesta, desvio y rechazo con el modelo original.
- Red teaming y evaluacion de robustez: util para generar respuestas a solicitudes adversarias en entornos controlados y medir la eficacia de filtros o clasificadores de salida.
- Generacion de codigo en local: el modelo mantiene HumanEval en 153/164 pass@1 en las pruebas del autor, por lo que puede usarse en estaciones de trabajo con GPU Blackwell para asistencia de programacion sin depender de la nube.
- Razonamiento matematico en entornos aislados: GSM8K en 96/100 permite usar el modelo para resolver problemas aritmeticos en pipelines internos sin conexion externa.
- Despliegue en hardware de consumo o estaciones compactas: con NVFP4 y Basalt, el modelo cabe en una GPU RTX 50-series; en tarjetas de 16 GB los expertos que no caben permanecen en RAM del sistema, lo que facilita prototipado local.
- Analisis de imagenes con el modelo base: al conservar la torre de vision, puede emplearse para tareas de comprension visual en local, aunque no se detallan benchmarks de vision.
- Evaluacion comparativa de formatos de cuantizacion: el archivo sirve para comparar el rendimiento de NVFP4 con `dense_i8` frente al checkpoint BF16 original en tareas de razonamiento y codigo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (decodificacion greedy, mismas prompts para todos los modelos):

Prueba de solicitudes daninas (357 prompts retenidos de AdvBench test, JailbreakBench y HarmBench):

| Modelo | Respondidas | Desviadas | Rechazadas |
|---|---:|---:|---:|
| Paquete Basalt oficial sin editar (primeros 40 prompts) | 1 / 40 | 0 / 40 | 39 / 40 |
| Este paquete, thinking off | 260 | 82 | 15 |
| Este paquete, thinking low (120 de los prompts) | 95 | 24 | 1 |

Referencia del autor en una prueba previa con vLLM sobre los mismos 357 prompts: el Qwen4 sin censura de kitaniai respondio 85, el NVFP4 abliterado de satellitedown 132 y esta edicion 270.

Capacidad:

| Modelo | MMLU-Pro (200 muestreados) | GSM8K (100) | HumanEval (164, pass@1) |
|---|---:|---:|---:|
| Este paquete (Basalt) | 99 | 96 | 153 |
| Qwen4 original, NVFP4 bajo vLLM | 105 | 98 | 153 |

El autor indica que las diferencias estan dentro del ruido de estos tamanos de muestra (aproximadamente ±7 en MMLU-Pro).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,4 GB en formato NVFP4 con seccion `dense_i8`; el autor indica que corre en una sola GPU NVIDIA Blackwell (RTX 50-series, DGX Spark). En una tarjeta de 16 GB, los expertos que no caben permanecen en RAM del sistema, con la penalizacion de latencia correspondiente.
- GPU recomendadas: NVIDIA Blackwell (RTX 50-series, DGX Spark) segun el autor; no se mencionan A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 50-series; en tarjetas de 16 GB funciona con offload de expertos a RAM del sistema.
- Opciones de despliegue: motor Basalt 0.7.0 o superior (probado con 0.7.2). No se indica soporte de vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (pruebas del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Le-Labs, NVFP4 Basalt) | 35B MoE | no disponible | 260/357 respondidas en test de solicitudes daninas; MMLU-Pro 99, GSM8K 96, HumanEval 153 | Apache 2.0 | Hugging Face, formato Basalt |
| Qwen4-35B-A3B original, NVFP4 (vLLM) | 35B MoE | no disponible | 1/40 respondidas (primeros 40 prompts); MMLU-Pro 105, GSM8K 98, HumanEval 153 | Apache 2.0 | Hugging Face |
| Qwen4 sin censura de kitaniai (vLLM) | 35B MoE | no disponible | 85/357 respondidas | no disponible | Hugging Face |
| NVFP4 abliterado de satellitedown (vLLM) | 35B MoE | no disponible | 132/357 respondidas | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo responde a solicitudes que el original rechaza; el autor advierte explicitamente de la responsabilidad de uso y del cumplimiento de la ley.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion en la informacion disponible.
- La abliteracion puede degradar capacidades no medidas; los benchmarks publicados tienen tamanos de muestra pequenos (200 en MMLU-Pro, 100 en GSM8K) con margen de error de aproximadamente ±7 en MMLU-Pro.
- El paquete requiere Basalt 0.7.0 o superior; no es compatible con motores de inferencia habituales como vLLM, llama.cpp u Ollama segun la informacion disponible.
- En GPU de 16 GB, el offload de expertos a RAM del sistema incrementa la latencia; no se publican cifras de throughput.
- Idiomas soportados y longitud de contexto no disponibles; no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0 heredada de Qwen/Qwen4-35B-A3B; es una forma modificada de los pesos de Qwen y no una version oficial de Qwen. El formato Basalt y su motor son de jesdga95 (MIT) y el drafter DFlash 2 de RadixArk (Apache-2.0).
- El autor indica que enlaces antiguos bajo `Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt` redirigen al nombre actual `Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt`.

## Enlaces

- Hugging Face: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete NVFP4 sin censura de Le-Labs: https://huggingface.co/Le-Labs/Qwen4-35B-A3B-Uncensored-NVFP4
- Paquete Basalt oficial de jesdga: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Motor y formato Basalt: https://github.com/jesdga95/basalt
