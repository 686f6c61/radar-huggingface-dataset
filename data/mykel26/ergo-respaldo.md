# Mykel26/Ergo-respaldo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la cuenta Amazon-FMR) y orientado a ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, con una ventana de contexto de 1.048.576 tokens (1M). Esta pensado para tareas largas y complejas que requieren razonamiento sostenido sobre repositorios de codigo, terminales y pipelines de agentes.

El repositorio aqui descrito, Mykel26/Ergo-respaldo, es una copia de respaldo del checkpoint cuantizado en MXFP4 (8 bits) del modelo base Amazon-FMR/Ergo-bf16, publicada por un tercero (Mykel26). No es un modelo original: reproduce los pesos cuantizados del Ergo oficial en formato safetensors para transformers, con un tamano de repositorio de 626,1 GB. Su relevancia practica es servir como espejo del checkpoint MXFP4 original, aunque con cero descargas y cero likes en el momento de la ficha.

La propuesta de valor del modelo original reside en su combinacion de contexto extremadamente largo, rendimiento alto en benchmarks de ingenieria de software y velocidad de inferencia (mas de 400 tokens de salida por segundo en Amazon Bedrock). La licencia es la Amazon Ergo Open Weight License, que no es una licencia open source estandar y debe revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8 bits) en este repo; MXFP8 y BF16 en los repos oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura mixture-of-experts: 1,1 billones de parametros totales de los que se activan 55 mil millones por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La ventana de contexto alcanza 1.048.576 tokens, disenada para tareas de ingenieria de software de horizonte largo (repositorios completos, sesiones de terminal extensas, trayectorias de agentes con muchos pasos). El modelo esta optimizado para decodificacion rapida: la model card reporta mas de 400 tokens de salida por segundo en Amazon Bedrock y un modo Turbo que llega a 2.200 tokens por segundo en vista previa limitada.

No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Los parametros de muestreo recomendados son temperatura 1,0, top_p 0,99 y max_tokens de hasta 131.072.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo en terminales (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0).
- Razonamiento agentico de horizonte largo: tareas que requieren decenas o cientos de pasos con estado persistente.
- Flujos de trabajo con herramientas y ejecucion multi-paso (orientado a agentes de codigo).
- Generacion de codigo de calidad evaluada mediante rubrica (FMR-Bench Code Quality).
- Capacidades multilingues limitadas al ingles segun la model card.
- Integracion con SGLang y vLLM desde el primer dia; soporte de transformers con el checkpoint BF16.
- Modo Turbo de alta velocidad disponible en vista previa limitada en Bedrock.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede mantener el estado de un repositorio completo dentro de su ventana de 1M tokens y ejecutar ciclos de edicion, prueba y correccion sobre tareas de horizonte largo, apoyandose en su rendimiento en Terminal-Bench 4.0 y FrontierSWE v2.
- Migracion y refactorizacion de bases de codigo grandes: con 1M tokens de contexto puede ingerir multiples ficheros y dependencias en una sola pasada y proponer cambios coherentes entre modulos.
- Automatizacion de operaciones en terminal: interpretacion de salidas de shell, diagnostico de fallos y aplicacion de parches en entornos de CI/CD, gracias a su entrenamiento especifico en tareas de terminal.
- Asistencia a revision de codigo en produccion: analisis de pull requests extensos con contexto suficiente para evaluar impacto cruzado entre servicios.
- Investigacion agentica de largo recorrido: tareas de busqueda, planificacion y ejecucion con muchas iteraciones donde la ventana de contexto evita perder informacion entre pasos.
- Despliegue en infraestructura propia con vLLM o SGLang: el checkpoint MXFP4 de 626 GB permite servir el modelo en clusters con GPUs de gran memoria, con la ventaja de los 55B parametros activos para reducir el coste por token.
- Evaluacion comparativa de modelos de codigo: util como referencia de pesos abiertos en experimentos de benchmarking interno (FMR-Bench y similares).

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo original (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: FMR-Bench es un benchmark interno de Amazon, por lo que sus resultados no son directamente comparables con evaluaciones externas. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere un pool de GPUs con al menos esa capacidad agregada mas margen para KV cache. Con contexto de 1M tokens, el KV cache anade una demanda considerable adicional.
- GPUs recomendadas: nodos multi-GPU con H100 (80 GB), H200 o B200; el modelo no cabe en una sola GPU consumer.
- GPU consumer: no es viable en RTX 4090 ni en ninguna GPU consumer individual por el tamano del checkpoint y del KV cache a contexto largo.
- Opciones de despliegue: vLLM y SGLang (soporte oficial desde el primer dia); transformers con el checkpoint BF16 para inferencia o ajuste fino.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo hasta 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput en hardware propio.
- Precio en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1B totales / 55B activos (MoE) | 1M | 65,4 | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de especificaciones de parametros, contexto ni licencia de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo solo en ingles: no se garantiza un rendimiento solido en castellano u otros idiomas.
- Licencia no open source: la Amazon Ergo Open Weight License impone restricciones que deben revisarse antes de uso comercial o redistribucion; el tag license: other lo confirma.
- Este repositorio concreto es una copia de terceros (Mykel26) del checkpoint oficial; no hay garantia de integridad, actualizacion ni soporte, y registra cero descargas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo donde una salida plausible puede no compilar o ser incorrecta.
- El contexto de 1M tokens incrementa el coste de memoria del KV cache y puede degradar la calidad en el extremo de la ventana si no se gestiona adecuadamente.
- Los resultados de FMR-Bench son internos de Amazon y no verificables de forma independiente.
- El informe de seguridad (Ergo Frontier Model Safety Report) estaba pendiente de publicacion en el momento de la model card.
- El modo Turbo (2.200 tokens por segundo) solo esta en vista previa limitada y su precio no se ha anunciado.

## Enlaces

- Repositorio de esta ficha: https://huggingface.co/Mykel26/Ergo-respaldo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
