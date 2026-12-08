# barozp/Qwen4-33B-A3B-Pruned-GGUF

## Resumen

Qwen4-33B-A3B-Pruned-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp, en la que se han eliminado 26 de los 256 expertos enrutados de cada capa (un 10,2 % del total de expertos) para reducir el peso del modelo hasta los 32.540 millones de parametros. El resultado es un modelo de arquitectura MoE (mixture of experts) con unos 3.000 millones de parametros activos por token, pensado para ejecutarse en GPUs de consumo de 10, 12 y 16 GB de VRAM mediante llama.cpp.

La propuesta del autor no es un reentrenamiento ni un ajuste fino: los tensores conservados mantienen exactamente el tipo de cuantizacion y los bytes del cuantizado dinamico original de Unsloth, y el router se recorta para que coincida con los expertos supervivientes. La seleccion de expertos se valido con metricas de divergencia (KLD) contra el modelo original sobre un conjunto sellado de GovReport, y con evaluaciones de MMLU-Pro sobre 3.000 y 12.032 items.

El interes practico es claro: ofrece una via para ejecutar un modelo de 35B con activacion de 3B en tarjetas graficas modestas, con cuantizaciones tan agresivas como IQ1_M e IQ2_XXS, manteniendo una calidad estadisticamente comparable a los cuantizados sin podar de Unsloth del mismo tamano. La licencia Apache 2.0 y la compatibilidad con endpoints y llama.cpp facilitan su despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 256 expertos enrutados por capa, 230 conservados tras la poda |
| Parametros totales | 32.540.702.592 (32,54 B) |
| Parametros activos | Aproximadamente 3 B (denominacion A3B del modelo base) |
| Longitud de contexto | 16k y 32k verificados en las mediciones del autor (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (heredados de los cuantizados dinamicos de Unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con tabla n-gram/engram separada en IQ4_NL o Q2_0 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo mixture of experts con 256 expertos enrutados por capa y unos 3.000 millones de parametros activos por token. Esta version podada conserva 230 de esos 256 expertos en cada capa, lo que supone eliminar el 10,2 % de los expertos y dejar el total en 32,54 B de parametros. No hay reentrenamiento, fusion ni recuantizacion: cada tensor conservado mantiene el tipo de cuantizacion y los bytes del cuantizado dinamico de Unsloth, y el router se recorta para alinear sus dimensiones con los expertos que sobreviven.

La innovacion tecnica principal es el procedimiento de poda de expertos guiado por evaluacion: el autor selecciono que expertos eliminar y midio el impacto con KLD (divergencia de Kullback-Leibler) frente al modelo original sobre un conjunto sellado de GovReport, ademas de MMLU-Pro sobre 3.000 y 12.032 items. El modelo requiere ademas una tabla n-gram (denominada engram en la nomenclatura del autor) que se carga aparte, se mapea en memoria desde disco y no consume VRAM; se activa con la opcion `--ple` de llama.cpp. Los detalles de composicion del dataset de entrenamiento original, numero de tokens y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y de proposito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta multi-turno con contexto de 16k a 32k tokens verificado.
- Soporte de tool calling y function calling: la model card incluye la etiqueta `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia tipo API.
- Capacidades multilingues: no disponible en detalle; el modelo base Qwen suele ser multilingue, pero la informacion proporcionada no lo confirma.
- Ejecucion local en llama.cpp con cuantizaciones de 1 a 2 bits por peso.
- Modo de carga de tabla n-gram/engram fuera de la GPU para reducir el consumo de VRAM.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Asistente conversacional local en GPU de 12 GB: con IQ2_XXS (10,88 GB, pico de 10.818 MiB a 16k de contexto con KV q8_0) el modelo cabe en una tarjeta de 12 GB dejando 1.470 MiB libres, lo que permite desplegar un chatbot multi-turno con contexto amplio sin depender de la nube.
- Procesamiento de documentos largos en equipos modestos: la ventana de 32k tokens verificada permite resumir o extraer informacion de informes y articulos extensos en una GPU de 16 GB usando IQ2_S (12,80 GB, pico de 12.654 MiB).
- Generacion de codigo y asistencia en IDE en estaciones de trabajo con GPU de consumo: el modelo puede integrarse en un servidor local compatible con la API de endpoints y consumirse desde plugins de editor, con la ventaja de que los datos no salen del equipo.
- Prototipado e investigacion de tecnicas de poda de expertos: el repositorio incluye comparativas de KLD y MMLu-Pro frente a cuantizados sin podar, lo que lo convierte en una referencia util para estudiar el impacto de eliminar expertos en modelos MoE.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse con llama.cpp de forma totalmente local y con licencia Apache 2.0, es apto para sectores regulados que no pueden enviar datos a APIs externas.
- Evaluacion comparativa de cuantizaciones: los ficheros IQ1_M, IQ2_XXS, IQ2_XS e IQ2_S permiten medir en la misma maquina el equilibrio entre VRAM, latencia y calidad, gracias a las metricas publicadas de KLD y MMLU-Pro.
- Fine-tuning ligero o experimentacion con LoRA sobre el modelo podado: al ser un GGUF derivado de un modelo Apache 2.0, sirve como base para explorar si la poda de expertos preserva la capacidad de adaptacion, aunque no se documenta soporte oficial de entrenamiento en este formato.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan sus ficheros podados con los cuantizados de Unsloth del mismo tamano. MMLU-Pro se mide sobre 3.000 items (salvo donde se indica), con puntuaciones sobre 100; el modelo completo en Q8_0 de ggml-org obtiene 79,33 en esos mismos items. KLD se mide sobre un conjunto sellado de GovReport (menor es mejor).

| Comparacion | Tamano | MMLU-Pro (podado vs Unsloth) | Diferencia (IC 95 %) | KLD (podado vs Unsloth) |
|---|---|---|---|---|
| 10 GB: 29B IQ1_M vs UD-IQ1_S | 9,0 vs 9,7 GB | 71,40 vs 72,37 | −0,97 [−2,50, +0,53] | 0,1968 vs 0,1905 |
| 12 GB: 33B IQ2_XXS vs UD-IQ1_M | 10,88 vs aprox. 10,7 GB | 74,37 vs 75,70 | −1,33 [−2,67, +0,00] | 0,1380 vs 0,1490 |
| 16 GB: 33B IQ2_S vs UD-IQ2_XS | 12,80 vs 12,95 GB | 76,33 vs 78,10 | −1,77 [−3,07, −0,50] | 0,1020 vs 0,0959 |
| 31B IQ2_XXS vs UD-IQ1_M | no disponible | no disponible | −1,40 [−2,77, −0,07] | 0,1547 vs 0,1490 |
| 31B IQ2_XS vs UD-IQ2_XXS | no disponible | no disponible | −1,47 [−2,80, −0,17] | 0,1363 vs 0,1189 |

Ademas, el autor reporta que IQ1_M de 33B obtiene una victoria medida en MMLU-Pro sobre UD-IQ1_S de Unsloth en el conjunto de 12.032 items (modelo completo 79,01; GSM8K empatado), y que IQ1_M tiene un 9,6 % menos de KLD que Unsloth al mismo tamano (10,5 sigma), mientras que IQ2_XXS tiene un 6,4 % menos de KLD. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K completos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun fichero (pico medido en Colab CUDA, contexto 16k con KV q8_0):
  - IQ1_M: 9,91 GB de pesos, pico de 9.904 MiB; cabe en 12 GB dejando 2.384 MiB libres.
  - IQ2_XXS: 10,88 GB, pico de 10.818 MiB; cabe en 12 GB dejando 1.470 MiB libres.
  - IQ2_XS: 11,87 GB, pico de 11.760 MiB; cabe en 16 GB dejando 4.624 MiB libres.
  - IQ2_S: 12,80 GB, pico de 12.654 MiB; cabe en 16 GB dejando 3.730 MiB libres.
- La tabla n-gram/engram (11,5 GB en IQ4_NL o 5,8 GB en Q2_0) no consume VRAM: se mapea desde disco y se lee bajo demanda con `--ple`.
- GPUs recomendadas: tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070, RTX 5070) para IQ1_M e IQ2_XXS; tarjetas de 16 GB (RTX 4060 Ti 16 GB, RTX 4070 Ti Super, RTX 4080, RTX 5080) para IQ2_XS e IQ2_S. En gama profesional, A100 y H100 pueden ejecutar cualquier fichero con holgura y contexto mayor.
- Cabe en GPU de consumo: si, en las tarjetas indicadas. No se ha probado en las tarjetas reales, solo en Colab CUDA.
- Opciones de despliegue: llama.cpp (libreria principal), Ollama y servidores compatibles con endpoints. El autor no documenta vLLM ni TGI para este formato GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (3.000 items) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-33B-A3B-Pruned (este) | 32,54 B (3 B activos) | 16k-32k verificado | 74,37 (IQ2_XXS) / 76,33 (IQ2_S) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B-GGUF de Unsloth | 35 B aprox. (3 B activos) | no disponible | 75,70 (UD-IQ1_M) / 78,10 (UD-IQ2_XS) | Apache 2.0 | GGUF |
| Qwen4-35B-A3B original (Q8_0 de ggml-org) | 35 B aprox. (3 B activos) | no disponible | 79,33 | Apache 2.0 | GGUF |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de otros modelos MoE de tamano similar. En terminos generales, el podado reduce el tamano en aproximadamente un 7 % respecto al original y queda ligeramente por detras de los cuantizados sin podar de Unsloth en MMLU-Pro, con KLD comparable o mejor en algunos tamanos.

## Limitaciones y advertencias

- La poda de expertos elimina el 10,2 % de los expertos enrutados; aunque las metricas agregadas son cercanas a las de Unsloth, puede degradar capacidades especializadas que no se reflejan en MMLU-Pro ni en KLD.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en cuantizaciones de 1-2 bits por peso (IQ1_M, IQ2_XXS).
- Las mediciones de VRAM se hicieron en Colab CUDA y no en las tarjetas objetivo; el rendimiento real puede variar.
- La tabla n-gram/engram debe descargarse aparte y cargarse con `--ple`; sin ella el modelo no funciona como se espera.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue homogeneo.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los cuantizados de Unsloth deben respetar sus propias condiciones.
- El repositorio tiene 1 solo like y 13.176 descargas, lo que indica una validacion comunitaria limitada.
- No se documentan resultados de benchmarks completos (HumanEval, GSM8K, MMLU estandar) ni latencia o throughput en produccion.
- El autor advierte que la seleccion de niveles de cuantizacion publicados se hizo a partir de los resultados de KLD, lo que puede introducir un sesgo de seleccion en las metricas reportadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizados de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Repositorio hermano 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repositorio hermano 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Version uncensored 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-Uncensored-GGUF
- Fichero IQ1_M (29B): https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF/blob/main/Qwen4-29B-A3B-Pruned-IQ1_M.gguf
- Fichero IQ2_XXS (33B): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF/blob/main/Qwen4-33B-A3B-Pruned-IQ2_XXS.gguf
- Fichero IQ2_S (33B): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF/blob/main/Qwen4-33B-A3B-Pruned-IQ2_S.gguf
