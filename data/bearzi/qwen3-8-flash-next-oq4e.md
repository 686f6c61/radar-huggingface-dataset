# bearzi/Qwen3.8-Flash-Next-oQ4e

## Resumen

Qwen3.8-Flash-Next-oQ4e es una cuantizacion de 4 bits del modelo base Qwen/Qwen3.8-Flash-Next, publicada por el usuario bearzi bajo el ecosistema oMLX (herramientas de cuantizacion para Apple Silicon). El checkpoint conserva la arquitectura original de Qwen, con aproximadamente 183.600 millones de parametros totales, y aplica un plan de bits mixto: los expertos enrutados (routed experts) quedan a 4 bits mientras que el resto de matrices cuantizadas se mantienen a 8 bits. La tabla PLE (probablemente embedding de posiciones o componente similar del modelo base) se conserva en FP8, tomada de la tabla oficial de Qwen.

El modelo se distribuye en formato MLX (safetensors) y esta pensado para inferencia local en equipos Apple Silicon de gama alta, como un Mac Studio con M3 Ultra y 512 GB de memoria unificada o un M5 Max con 128 GB. Su relevancia actual radica en que demuestra que es posible ejecutar un modelo de ~183.000 millones de parametros en hardware de escritorio de Apple, con velocidades de decodificacion de 70-90 tokens por segundo y tecnicas de decodificacion especulativa (MTP) integradas en el runtime.

La ficha tecnica se centra en la version "release 4" del baseline, que no cambia el checkpoint respecto a releases anteriores pero si el runtime: introduce verificacion por lotes (VFAST), recurrencia GDN con commit parcial, atencion causal corta de 3 filas y una transformada de Hadamard integrada (oQh). Estos cambios buscan mejorar la velocidad y la fidelidad numerica de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y modulo de decodificacion especulativa MTP (segun la model card, familia qwen4_exp) |
| Parametros totales | 183.599.998.739 (~183,6 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos enrutados, 8 bits en el resto de matrices, tabla PLE en FP8 (formato MLX affine) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no detalla los datos de entrenamiento del modelo base, pero si describe la arquitectura a traves de las etiquetas y del runtime: se trata de un modelo de la familia `qwen4_exp` con mezcla de expertos (los "routed experts" se cuantizan a 4 bits de forma separada al resto de capas), atencion causal con soporte de ventanas cortas (3 filas de atencion causal hasta 256 claves) y un modulo MTP (Multi-Token Prediction) que actua como decodificador especulativo. Tambien aparece una componente denominada GDN (recurrencia con commit parcial) y una tabla PLE en FP8.

La innovacion principal de esta publicacion no esta en el entrenamiento sino en la cuantizacion y el runtime: oQ4e usa "oQe rounding refinement" de oMLX, verifica por lotes las filas de atencion mediante `FormatLinear` y `DATA` por chip, aplica una transformada de Hadamard integrada (`OqhFormat`, `OqhAffineFormat`) y fusiona el MLP denso con una lista de permitidos de clases concretas. El objetivo declarado es que todas las matrices cuantizadas sean MLX affine estandar, sin necesidad de plugins, y que la verificacion por lotes mantenga la fidelidad numerica frente a la decodificacion fila a fila.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredadas del modelo base Qwen3.8-Flash-Next.
- Decodificacion especulativa mediante MTP (Multi-Token Prediction), con aceptacion media de 1,63 borradores por ciclo de verificacion en M3 Ultra y 1,64 en M5 Max.
- Verificacion por lotes (VFAST) para multiples flujos concurrentes, con soporte de 1, 2 y 4 streams.
- Atencion causal corta de 3 filas hasta 256 claves, orientada a decodificacion multi-fila.
- Transformada de Hadamard integrada para mejorar la fidelidad de la cuantizacion.
- Soporte de offload de la tabla PLE a SSD en equipos con 128 GB de memoria.
- Capacidades multilingues, de codigo y de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac Studio: el modelo esta disenado para ejecutarse en Apple Silicon de gama alta (M3 Ultra con 512 GB o M5 Max con 128 GB), lo que permite desplegar un modelo de ~183.000 millones de parametros en un equipo de escritorio sin GPU dedicada.
- Servicio de chat concurrente en local: con 2 flujos simultaneos y MTP adaptive alcanza 71,59 tokens/s en M3 Ultra y 68,03 en M5 Max, adecuado para prototipos de asistentes conversacionales.
- Procesamiento por lotes de documentos largos: el prefill de 2.048 y 8.192 tokens alcanza 1.313/1.440 tokens/s en M3 Ultra y 2.165/2.769 en M5 Max, lo que permite ingerir contextos extensos en tiempos razonables.
- Evaluacion de tecnicas de cuantizacion: sirve como baseline stock (sin plugins) para comparar con la variante oQ4eL y medir divergencia KL frente a BF16.
- Desarrollo y depuracion de runtimes MLX: el checkpoint se usa junto al fork oMLX en la etiqueta `oqel-poc-r4`, lo que lo convierte en banco de pruebas para kernels de verificacion y decodificacion especulativa.
- Investigacion sobre decodificacion especulativa: los datos de aceptacion MTP (1,63 borradores por ciclo) permiten estudiar el equilibrio entre velocidad y fidelidad en modelos MoE cuantizados.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de velocidad y fidelidad de la cuantizacion, no benchmarks de calidad tipo MMLU o HumanEval.

| Metrica | oQ4e (este) | oQ4eL |
|---|---|---|
| KL a BF16, codigo / prosa (M5 Max) | 0,01832 / 0,03358 | 0,01576 / 0,02905 |
| Verify vs decode KL (N1/N2, suelo 4,505e-3 / 1,336e-2) | 0,00123 / 0,00243 (M5), 0,00119 / 0,00307 (M3) | dentro del suelo entre chips |
| Borradores MTP aceptados por ciclo (32 prompts, M3 Ultra) | 1,627 | 1,599 |
| Borradores MTP aceptados por ciclo (32 prompts, M5 Max) | 1,638 | 1,581 |
| Decode tok/s, 1/2/4 streams, MTP off, M3 Ultra | 76,14 / 60,68 / 43,77 | 75,76 / 60,31 / 43,32 |
| Decode tok/s, 1/2/4 streams, MTP off, M5 Max | 72,62 / 58,23 / 41,28 | 71,51 / 57,11 / 40,92 |
| Decode tok/s, 1/2/4 streams, MTP adaptive, M3 Ultra | 91,49 / 71,59 / 41,60 | 93,92 / 71,57 / 41,06 |
| Decode tok/s, 1/2/4 streams, MTP adaptive, M5 Max | 91,27 / 68,03 / 37,58 | 90,17 / 67,98 / 37,61 |
| Prefill tok/s 2k / 8k, M3 Ultra | 1.313 / 1.440 | 1.301 / 1.428 |
| Prefill tok/s 2k / 8k, M5 Max | 2.165 / 2.769 | 2.147 / 2.739 |
| Time to first token, frio / caliente, M3 Ultra | 1,78 / 1,57 s | 1,79 / 1,58 s |
| Time to first token, frio / caliente, M5 Max | 1,12 / 0,95 s | 1,13 / 0,96 s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 134,1 GB. En un Mac con 128 GB de memoria unificada es necesario mantener la tabla PLE en SSD mediante `"qwen4_ple_ssd_offload": true` en `model_settings.json`.
- GPU recomendadas: Apple Silicon de gama alta. Las mediciones se hicieron en un Mac Studio M3 Ultra (512 GB) y un Mac Studio M5 Max (128 GB).
- GPU consumer: no aplica en el sentido tradicional; el modelo esta empaquetado para MLX y no se distribuye en GGUF. No hay datos de ejecucion en GPUs NVIDIA.
- Despliegue: runtime oMLX (fork en la etiqueta `oqel-poc-r4`), servido con `omlx serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: time to first token de 0,95-1,78 s; decodificacion de 37,58 a 91,49 tokens/s segun numero de streams y modo MTP; prefill de 1.313 a 2.769 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-oQ4e (este) | ~183,6 mil millones | no disponible | 4/8 bits MLX affine, PLE FP8 | qwen-community-1.0 | safetensors (MLX) |
| Qwen3.8-Flash-Next-oQ4eL | ~183,6 mil millones | no disponible | mismo plan de bits, runtime distinto | qwen-community-1.0 | safetensors (MLX) |
| Qwen/Qwen3.8-Flash-Next (base) | ~183,6 mil millones | no disponible | BF16 (referencia) | qwen-community-1.0 | safetensors |

La unica comparativa con datos medidos es frente a oQ4eL, que comparte fuente, calibracion, plan de bits y tabla PLE FP8; las diferencias estan en el runtime y en la fidelidad KL (oQ4eL obtiene menor KL a BF16 en codigo y prosa). No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modo MTP adaptive acelera la decodificacion a 1 y 2 streams pero es mas lento a 4 streams: 41,60 frente a 43,77 tokens/s en M3 Ultra y 37,58 frente a 41,28 en M5 Max.
- En el M5 Max de 128 GB es obligatorio el offload de la tabla PLE a SSD; sin el, el modelo no cabe en memoria.
- La fidelidad de la cuantizacion es inferior a la variante oQ4eL: KL a BF16 de 0,01832/0,03358 frente a 0,01576/0,02905 en codigo/prosa.
- En el panel C7 de 4 prompts, la release 4 acepta menos borradores que la release 3 (291/482 frente a 359/553) porque el texto greedy diverge bajo el contrato numerico; en el panel pareado de 32 prompts ambas releases estan igualadas.
- La licencia qwen-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el enlace de licencia del modelo base.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni capacidades de tool calling.
- El modelo solo se distribuye en formato MLX y requiere el fork oMLX en la etiqueta `oqel-poc-r4`; no es compatible con stacks de inferencia estandar como vLLM o llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ4e
- Variante oQ4eL: https://huggingface.co/bearzi/Qwen3.8-Flash-Next-oQ4eL
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Repositorio oMLX (fork): https://github.com/yohann-bearzi/omlx
