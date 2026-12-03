# aptp/DaisyRose-Qwen3.6-27B-2to1-GGUF

## Resumen

DaisyRose-Qwen3.6-27B-2to1-GGUF es la distribucion en formato GGUF del modelo fusionado DaisyRose-Qwen3.6-27B-2to1, publicado por el usuario aptp en Hugging Face. Se trata de un merge compuesto por dos tercios de RadixArk/DaisyRose-27B y un tercio de Qwen/Qwen3.6-27B, cuyo objetivo declarado es conservar los resultados de DaisyRose reduciendo de forma notable la cantidad de razonamiento (thinking) que genera el modelo antes de responder. El modelo base cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache-2.0.

El repositorio incluye siete cuantizaciones GGUF que van desde Q8_0 (29,0 GB) hasta IQ3_M (12,8 GB), todas generadas con una importance matrix (imatrix) calculada sobre texto de sesiones de agente (razonamiento, tool calls y codigo) combinado con wikitext-2 de entrenamiento. Cada fichero conserva la cabeza de prediccion multi-token (MTP) del modelo original, lo que permite a llama.cpp emplearla para decodificacion especulativa sin necesidad de un modelo draft separado.

La relevancia practica del modelo reside en su orientacion a flujos de agentes: la model card recomienda enviar `reasoning_effort: low` en despliegues de agente y documenta un rendimiento de aproximadamente 52 tokens por segundo en una unica sesion sobre una GPU AMD Radeon AI PRO R9700 con ROCm, usando Q4_K_M y MTP con una tasa de aceptacion del 83 % de los drafts en una prueba corta. El repositorio ocupa 129,4 GB e incluye unicamente pesos de texto: la torre de vision presente en el checkpoint BF16 no se ha convertido a GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.6; detalles completos no disponibles en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens en el ejemplo de ejecucion de la model card (`-c 65536`); contexto nativo no confirmado |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_M |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); BF16 de referencia no subido (54,7 GB) |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero: combina dos tercios de RadixArk/DaisyRose-27B con un tercio de Qwen/Qwen3.6-27B. La model card no detalla la receta exacta de fusion ni los hiperparametros del merge, remitiendo a la ficha del checkpoint BF16 para los resultados de benchmarks y el procedimiento. La arquitectura subyacente es la de Qwen3.6, un transformer de 27,3 mil millones de parametros, e incorpora una cabeza de prediccion multi-token (MTP) que se conserva intacta en todas las cuantizaciones GGUF.

La innovacion tecnica mas destacable es el uso de esa cabeza MTP para decodificacion especulativa nativa en llama.cpp (`--spec-type draft-mtp --spec-draft-n-max 3`), sin modelo draft externo. Las cuantizaciones por debajo de Q8_0 se generaron con una imatrix calculada sobre Q8_0 a partir de texto de sesiones de agente (razonamiento, tool calls, codigo) y wikitext-2 de entrenamiento, lo que sesga la calibracion hacia cargas de trabajo agenticas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en los modelos de origen.

## Capacidades

- Generacion de texto conversacional y razonamiento, heredadas de los modelos base DaisyRose-27B y Qwen3.6-27B.
- Modo de razonamiento (thinking) con control de esfuerzo mediante `reasoning_effort`, incluyendo el valor `low` recomendado para agentes.
- Soporte de tool calling / function calling, evidenciado por el uso de texto de tool calls en la imatrix y la plantilla `--jinja` en el ejemplo de ejecucion.
- Capacidades de agente y razonamiento multi-paso, con formato de razonamiento compatible con `--reasoning-format deepseek`.
- Decodificacion especulativa integrada mediante cabeza MTP, que acelera la generacion en llama.cpp.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: la torre de vision existe en el checkpoint BF16, pero no esta incluida en estos ficheros GGUF.

## Casos de uso

- Despliegue de agentes autonomos en local: el modelo acepta `reasoning_effort: low` y tool calling, por lo que encaja en bucles de agente multi-paso donde se prioriza latencia sobre profundidad de razonamiento; la imatrix calibrada con trazas de agente refuerza este perfil.
- Inferencia en hardware de consumo o estaciones de trabajo con una sola GPU: la cuantizacion Q4_K_M (16,8 GB) permite ejecutar los 27,3 B parametros en GPUs con 24 GB de VRAM, con una perplexidad de 5,524 frente a 5,497 del BF16.
- Servicio de generacion de codigo y asistencia en IDE: el modelo conserva capacidades de codigo del base y soporta plantillas Jinja; puede servirse con `llama-server` y consumirse mediante API compatible con endpoints.
- Aceleracion de pipelines de inferencia: el uso de la cabeza MTP para decodificacion especulativa reduce el coste por token sin desplegar un draft model adicional, util en entornos con presupuesto de VRAM ajustado.
- Procesamiento de documentos largos: con contexto de 65.536 tokens configurado, admite resumen y extraccion sobre contratos, informes o transcripciones extensas en una sola pasada.
- Despliegue en GPUs AMD con ROCm: la model card documenta ejecucion en Radeon AI PRO R9700 con aproximadamente 52 tok/s y 83 % de aceptacion de drafts, lo que lo hace adecuado para estaciones AMD sin CUDA.
- Escenarios de multiples agentes en paralelo: el autor remite a una variante especifica (ninfer-R9700-LQ4) para muchas sesiones concurrentes en R9700, lo que indica que este GGUF esta pensado para una o pocas sesiones simultaneas.

## Benchmarks y rendimiento

La model card solo publica metricas de calidad de cuantizacion (perplexidad en wikitext-2 test con contexto 4096 y 40 chunks, divergencia KL y coincidencia de token superior frente al BF16). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Fichero | Tamano | Perplexidad | KLD vs BF16 | Mismo token superior que BF16 |
|---|---:|---:|---:|---:|
| BF16 (referencia, no subido) | 54,7 GB | 5,497 | - | - |
| Q8_0 | 29,0 GB | 5,494 | 0,0023 | 99,0 % |
| Q6_K | 22,4 GB | 5,505 | 0,0031 | 98,3 % |
| Q5_K_M | 19,5 GB | 5,489 | 0,0056 | 97,5 % |
| Q4_K_M | 16,8 GB | 5,524 | 0,0130 | 95,8 % |
| IQ4_XS | 15,3 GB | 5,504 | 0,0166 | 95,1 % |
| Q3_K_M | 13,5 GB | 5,648 | 0,0459 | 91,8 % |
| IQ3_M | 12,8 GB | 5,838 | 0,0650 | 90,8 % |

Rendimiento de inferencia documentado: aproximadamente 52 tok/s en una sesion sobre AMD Radeon AI PRO R9700 (ROCm) con Q4_K_M y MTP, con 83 % de aceptacion de drafts en una prueba corta.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 12,8 GB (IQ3_M) y 29,0 GB (Q8_0) solo para pesos; anadir entre 2 y 8 GB para cache KV segun contexto (65.536 tokens requiere reserva adicional significativa).
- GPU recomendadas: AMD Radeon AI PRO R9700 (documentada por el autor con ROCm), NVIDIA A100/H100 para despliegues de mayor concurrencia, RTX 4090 (24 GB) para Q4_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, Q4_K_M (16,8 GB) e IQ4_XS (15,3 GB) en RTX 4090, RTX 4080 Super o equivalentes con 24 GB; Q3_K_M e IQ3_M en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on --jinja --spec-type draft-mtp`), y la variante ninfer del autor para multiples agentes en R9700.
- Latencia y throughput: ~52 tok/s en una sesion sobre R9700 con Q4_K_M y MTP; no se documentan cifras para otras GPUs ni para despliegues concurrentes.
- Parametros de muestreo recomendados: `--temp 1.0 --top-k 20 --top-p 0.95`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DaisyRose-Qwen3.6-27B-2to1 (este) | 27,3 B | 65.536 configurado | Apache-2.0 | GGUF | Merge 2/3 DaisyRose-27B + 1/3 Qwen3.6-27B, MTP para decodificacion especulativa |
| RadixArk/DaisyRose-27B | no disponible | no disponible | no disponible | no disponible | Modelo de origen (2/3 del merge) |
| Qwen/Qwen3.6-27B | no disponible | no disponible | no disponible | no disponible | Modelo de origen (1/3 del merge) |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos de origen en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser un merge de pesos, puede heredar sesgos y comportamientos no documentados de DaisyRose-27B y Qwen3.6-27B; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinacion propio de los modelos generativos de 27 B; la reduccion de thinking buscada por el merge puede disminuir la verificacion interna antes de responder.
- Solo texto: la torre de vision del BF16 no esta incluida en los GGUF, por lo que no admite entradas de imagen.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue mas alla de la de los modelos base.
- El contexto de 65.536 tokens aparece como configuracion de ejemplo, no como limite nativo confirmado; contextos mayores pueden degradar la calidad o exceder la VRAM.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos de origen (RadixArk/DaisyRose-27B y Qwen/Qwen3.6-27B) antes de un despliegue en produccion.
- El rendimiento documentado (~52 tok/s) corresponde a una unica sesion en R9700; para multiples agentes concurrentes el autor remite a una variante distinta (ninfer-R9700-LQ4).
- Los tags incluyen `qwen3.8`, lo que puede generar confusion sobre la version base real (la model card indica Qwen3.6).

## Enlaces

- Repositorio GGUF: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-GGUF
- Checkpoint BF16 (resultados de benchmarks y receta del merge): https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1
- Variante para multiples agentes en R9700: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-ninfer-R9700-LQ4
- Modelo draft DFlash2 para este merge: https://huggingface.co/aptp/DaisyRose-Qwen3.6-27B-2to1-DFlash2
- Modelo de origen: https://huggingface.co/RadixArk/DaisyRose-27B
- Modelo de origen: https://huggingface.co/Qwen/Qwen3.6-27B
