# barozp/Qwen4-29B-A3B-Pruned-GGUF

## Resumen

Qwen4-29B-A3B-Pruned-GGUF es una cuantizacion GGUF podada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp. Se trata de una variante en la que se han eliminado 51 de los 256 expertos enrutados de cada capa (un 19,9% de los expertos), reduciendo el total de parametros de los 35B originales a 29,31B. Los pesos resultantes son los quants dinamicos GGUF de Unsloth con los expertos eliminados recortados, manteniendo el tipo de cuantizacion y los bytes de cada tensor conservado, sin fine-tuning, fusion ni recuantizacion posterior.

El modelo esta pensado para ejecucion local en GPU de consumo mediante llama.cpp, con especial atencion a tarjetas de 10, 12 y 16 GB de VRAM. La ficha del autor incluye mediciones de VRAM pico y evaluaciones de calidad (KLD y MMLU-Pro) frente a los quants de Unsloth del mismo tamano, lo que permite elegir el fichero segun la GPU disponible.

La relevancia actual del modelo radica en su enfoque de poda de expertos sobre una arquitectura MoE: en lugar de cuantizar mas agresivamente, elimina expertos completos para reducir el backbone y mantener la calidad lo mas cerca posible del original. La licencia es Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) podado, basado en Qwen4-35B-A3B |
| Parametros totales | 29.314.232.192 (29,31B) |
| Parametros activos | 3B (heredado del modelo base A3B) |
| Longitud de contexto | Hasta 32k verificado en las mediciones del autor (16k y 32k con cache KV q8_0) |
| Tipos de cuantizacion | IQ1_M (9,03 GB); repos hermanos con IQ2_XXS, IQ2_S, IQ2_XS, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, con 256 expertos enrutados por capa. Esta variante podada conserva 205 de esos 256 expertos en cada capa, eliminando el 19,9% de los expertos enrutados. El proceso de poda recorta los tensores correspondientes a los expertos eliminados de los quants GGUF dinamicos de Unsloth y ajusta el router para que coincida; no hay fine-tuning, fusion ni recuantizacion, por lo que cada tensor conservado mantiene el tipo de cuantizacion y los bytes originales de Unsloth.

El autor no detalla en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO). La innovacion tecnica destacable es el propio enfoque de poda de expertos como alternativa a la cuantizacion mas agresiva: en lugar de reducir la precision de todos los pesos, se eliminan expertos completos para disminuir el tamano del backbone. Ademas, el modelo se distribuye junto con una tabla n-gram (denominada engram en la convencion de nombres, llamada n-gram embedding en la model card de Qwen) que se carga fuera de la GPU mediante memory-mapping con la opcion `--ple` de llama.cpp, sin consumir VRAM.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y matematicas: el modelo base esta orientado a tareas de razonamiento, aunque no se publican resultados especificos de GSM8K o similares en la informacion disponible.
- Generacion de codigo: capacidad heredada del modelo base, sin datos de HumanEval en la informacion proporcionada.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidad especial: carga de tabla n-gram (engram) fuera de la GPU mediante `--ple` en llama.cpp para mejorar la calidad sin consumir VRAM.
- Variante sin censura disponible en un repositorio hermano (29B-Pruned-Uncensored).

## Casos de uso

- Inferencia local en GPU de 10 GB: el fichero IQ1_M (9,03 GB) permite ejecutar el modelo con contexto de 16k y cache KV q8_0 en tarjetas de 10 GB, con un pico medido de 9.106 MiB y 1.134 MiB libres. Adecuado para asistentes personales y pruebas de concepto en hardware de consumo.
- Despliegue en GPU de 12 GB: el repositorio hermano de 33B con IQ2_XXS (10,9 GB) encaja en tarjetas de 12 GB con 16k y 32k de contexto, ofreciendo mejor KLD que el fichero de 29B. Util para entornos de desarrollo con una sola GPU.
- Despliegue en GPU de 16 GB: el repositorio hermano de 33B con IQ2_S (12,8 GB) cubre contextos de 16k y 32k, adecuado para procesamiento de documentos largos y conversaciones multi-turno.
- Sustitucion de modelos densos de mayor tamano en entornos con VRAM limitada: al ser un MoE con 3B parametros activos, el coste computacional por token es bajo, lo que permite throughput alto en tarjetas modestas.
- Prototipado de aplicaciones conversacionales: la licencia Apache 2.0 y el formato GGUF facilitan la integracion en pipelines locales con llama.cpp sin dependencias de servicios en la nube.
- Evaluacion comparativa de tecnicas de poda: el repositorio incluye mediciones de KLD y MMLU-Pro frente a los quants de Unsloth, lo que lo convierte en un caso de estudio util para investigadores que analizan el compromiso entre tamano y calidad en modelos MoE.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a MMLU-Pro (puntuaciones sobre 100) y KLD (divergencia de Kullback-Leibler, menor es mejor) frente al modelo original. El modelo completo con Q8_0 de ggml-org obtiene 79,33 en el conjunto de 3.000 items usado como cribado.

| Metrica | Este modelo (29B IQ1_M) | Unsloth UD-IQ1_S | Diferencia |
|---|---|---|---|
| Tamano del fichero | 9,03 GB | 9,75 GB (0,72 GB mayor) | - |
| VRAM pico (16k, KV q8_0) | 9.106 MiB | 9.706 MiB | - |
| MMLU-Pro (3.000 items) | 71,40 | 72,37 | -0,97 [-2,50, +0,53] |
| KLD (GovReport) | 0,1968 | 0,1905 | Peor en 0,0063 |

Retencion de calidad respecto al original: 95,50% de la puntuacion MMLU-Pro (todos los items) y 94,41% en items validos en ambos brazos, por debajo del umbral preestablecido del 96,9%. El autor acepto la publicacion pese a ello.

Comparativa interna entre repositorios hermanos (datos del autor):

| Fichero | Tamano | KLD | MMLU-Pro | Notas |
|---|---|---|---|---|
| 29B IQ1_M | 9,03 GB | 0,1968 | 71,40 | El mas pequeno |
| 33B IQ1_M | 9,91 GB | 0,1660 | +0,90 frente a cribado | Mejor KLD y retencion (98,55%) |
| 33B IQ2_XXS | 10,9 GB | 0,1380 | 74,37 | Mejor KLD que UD-IQ1_M (0,1490) |
| 33B IQ2_S | 12,8 GB | 0,1020 | 76,33 | Peor que UD-IQ2_XS (0,0959; 78,10) |

## Requisitos de hardware

- VRAM estimada para inferencia: 9.106 MiB de pico con IQ1_M a 16k de contexto y cache KV q8_0; el modelo cabe en tarjetas de 10 GB con 1.134 MiB libres. A 32k de contexto tambien cabe segun las mediciones del autor (cache KV q8_0).
- GPU recomendadas: tarjetas de 10 GB (para IQ1_M), 12 GB (para el hermano 33B IQ2_XXS) y 16 GB (para el hermano 33B IQ2_S). Mediciones realizadas en Colab CUDA, no en las tarjetas reales.
- Cabe en GPU de consumo: si, en tarjetas de 10 GB o superiores con la cuantizacion IQ1_M. La regla del autor para considerar que cabe es que el pico medido sea como maximo los MiB de la tarjeta menos 768 MiB (reservados para sistema operativo y escritorio).
- Opciones de despliegue: llama.cpp (libreria indicada en el repositorio), con soporte de la opcion `--ple` para cargar la tabla n-gram desde disco mediante memory-mapping. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 3B parametros activos, el coste por token es bajo, pero no se publican cifras concretas.
- La tabla n-gram (engram) no consume VRAM: se mapea desde disco y se lee bajo demanda. Version IQ4_NL de 11,5 GB o Q2_0 de 5,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (3.000 items) | KLD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-29B-A3B-Pruned IQ1_M (este) | 29,31B (3B activos) | 32k | 71,40 | 0,1968 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-IQ1_S | 35B (3B activos) | no disponible | 72,37 | 0,1905 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-IQ1_M | 35B (3B activos) | no disponible | 75,70 | 0,1490 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B UD-IQ2_XS | 35B (3B activos) | no disponible | 78,10 | 0,0959 | Apache 2.0 | GGUF en HF |
| Poindexter-Labs Lite (backbone 10,21 GB) | no disponible | no disponible | no disponible | no disponible | no disponible | Bundle de 15,98 GB con engram Q2_0 propio |

El autor senala que, con el mismo engram IQ4_NL y un backbone de 8,63 GB, ningun fichero medido es mejor que este; Poindexter-Labs Lite es mejor pero con 1,6 GB mas de backbone. El fichero IQ2_XS con este conteo de expertos no se publica porque Poindexter-Labs Lite es mas pequeno y mejor.

## Limitaciones y advertencias

- Perdida de calidad respecto al original: la retencion MMLU-Pro es del 95,50% (todos los items) y 94,41% en items validos en ambos brazos, por debajo del umbral del 96,9% fijado por el autor. El KLD frente al original es de 0,1968, superior al de Unsloth UD-IQ1_S (0,1905).
- La poda de expertos puede afectar de forma desigual a distintas tareas; el autor solo publica evaluaciones de MMLU-Pro y KLD sobre GovReport, sin datos de codigo, matematicas o multilingue.
- El modelo se distribuye como cuantizacion IQ1_M, la mas agresiva del repositorio; para 0,88 GB mas, el hermano de 33B IQ1_M ofrece mejor KLD (0,1660) y mayor retencion (98,55%), por lo que este fichero solo tiene sentido si se necesita el tamano minimo.
- Las mediciones de VRAM se realizaron en Colab CUDA, no en las tarjetas reales de 10, 12 o 16 GB, por lo que pueden variar segun el sistema y los drivers.
- Idiomas soportados no disponibles: no se puede confirmar el comportamiento multilingue del modelo podado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se publican evaluaciones de factualidad ni de tasas de alucinacion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (la informacion disponible no detalla restricciones adicionales del modelo base).
- No se confirma soporte de tool calling ni de agentes multi-paso en la informacion disponible; conviene validarlo antes de usarlo en produccion.
- El repositorio tiene 1 like y 11.163 descargas, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quants de Unsloth del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio hermano 33B (230 expertos): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repositorio hermano 31B (218 expertos): https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Variante sin censura 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-Uncensored-GGUF
- Fichero IQ1_M: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF/blob/main/Qwen4-29B-A3B-Pruned-IQ1_M.gguf
