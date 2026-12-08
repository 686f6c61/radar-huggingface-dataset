# jacksrim/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la organizacion Amazon-FMR) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional contenido por inferencia. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la gama alta de modelos open-weights para tareas de contexto largo.

La ficha que nos ocupa corresponde al repositorio `jacksrim/Ergo`, que es una cuantizacion en MXFP4 (8-bit) del checkpoint base `Amazon-FMR/Ergo-bf16`. El repositorio pesa 626,1 GB y esta etiquetado como compatible con endpoints y con la libreria transformers. El modelo base se distribuye tambien en MXFP8 (1,17 TB) y BF16 (2,22 TB), y esta disponible en Amazon Bedrock con precios de 1 USD por millon de tokens de entrada y 3 USD por millon de tokens de salida.

La relevancia de Ergo radica en su enfoque declarado hacia el software engineering agentico: encabeza benchmarks propios e internos de tareas de ingenieria reales y ofrece velocidades de generacion superiores a 400 tokens por segundo en Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en preview limitada. La licencia es la Amazon Ergo Open Weight License, que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors; compatible con transformers, SGLang y vLLM |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La model card no detalla el numero de capas, la configuracion de expertos ni el mecanismo de atencion, por lo que esos datos figuran como no disponibles. El contexto maximo de entrada y generacion es de 1.048.576 tokens, con un limite de generacion de hasta 131.072 tokens (128K) por respuesta.

No se especifica en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento. La model card menciona que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon y remite a un informe de seguridad aun no publicado. Los parametros de muestreo recomendados son temperature 1.0 y top_p 0.99.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento y resolucion de tareas de ingenieria de software de larga duracion (large horizon tasks).
- Generacion y modificacion de codigo, incluyendo tareas de reparacion y calidad de codigo.
- Flujos agenticos multi-paso: el modelo esta disenado explicitamente para workflows agenticos y tareas de terminal.
- Capacidad de contexto largo (1M tokens) para manejar repositorios y sesiones extensas.
- Compatibilidad con tool calling / function calling segun los tags del repositorio (conversational, coding, moe); el detalle de la interfaz no esta disponible en la informacion proporcionada.
- Modo Turbo de inferencia rapida (2.200 tokens/s) disponible en preview limitada en Bedrock.
- Capacidades multimodales (vision, audio): no disponibles.
- Soporte multilingue: limitado a ingles segun la model card.

## Casos de uso

- Agente de ingenieria de software autonomo: Ergo puede ejecutar tareas de reparacion y desarrollo de codigo de varios pasos gracias a su contexto de 1M tokens y a sus resultados en benchmarks agenticos como DeepSWE (74,2%) y Terminal-Bench 4.0 (46,2%).
- Asistente de terminal y automatizacion de operaciones: su rendimiento en Terminal-Bench 4.0 lo hace adecuado para agentes que interpretan comandos, ejecutan scripts y corrigen errores en entornos de linea de comandos.
- Revision de codigo en repositorios grandes: la ventana de 1M tokens permite cargar ficheros y diffs extensos sin truncar, lo que facilita revisiones de pull requests y auditorias de calidad de codigo.
- Migracion y refactorizacion de bases de codigo: con contexto largo y capacidad agentica, puede planificar y aplicar cambios en multiples ficheros de forma secuencial.
- Atencion al cliente tecnica automatizada: el modelo puede gestionar conversaciones multi-turno con historial extenso, aunque su soporte se limita al ingles.
- Generacion de codigo en pipelines de CI/CD: integrable mediante vLLM o SGLang para tareas de generacion de tests, parches automaticos o documentacion tecnica.
- Despliegue en produccion a gran escala: su naturaleza MoE con 55.000 millones de parametros activos y su disponibilidad en Bedrock con mas de 400 tokens/s lo hacen viable para cargas de alta concurrencia.

## Benchmarks y rendimiento

Los datos proceden de la model card del modelo base y comparan Ergo con modelos contemporaneos. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona ademas una fila de "Code Quality" cuyo valor no aparece completo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626,1 GB en disco; se requiere un pool de GPUs con al menos esa capacidad agregada para cargar los pesos. El checkpoint MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano del modelo se requiere un cluster multi-GPU (por ejemplo, nodos con multiples A100/H100) y no cabe en una unica GPU consumer.
- GPU consumer: no es viable en RTX 4090 ni en ninguna GPU consumer por el volumen de parametros (1,1 billones totales).
- Opciones de despliegue: transformers (recomendado con el checkpoint BF16 para inferencia y fine-tuning), SGLang y vLLM, ambos con soporte desde el primer dia segun la model card. Tambien disponible como servicio gestionado en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en preview limitada. No se dispone de cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B | 55 B | 1M | 65,4 | Amazon Ergo Open Weight License | Hugging Face, Bedrock, vLLM, SGLang |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no figuran en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks de la model card.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, lo que limita su uso en castellano u otros idiomas sin evaluacion adicional.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other" que debe revisarse en detalle antes de cualquier uso comercial; no es una licencia permisiva estandar como Apache 2.0 o MIT.
- Alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fiabilidad factual en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; el informe de seguridad de Amazon aun no se ha publicado.
- Contexto: aunque la ventana es de 1M tokens, el limite de generacion es de 128K tokens, lo que puede ser restrictivo en tareas de salida muy extensa.
- Repositorio: la ficha corresponde a una cuantizacion MXFP4 de terceros (`jacksrim/Ergo`), no al repositorio oficial de Amazon; para produccion conviene usar los checkpoints oficiales de `Amazon-FMR`.
- Despliegue: el tamano del modelo (626 GB en MXFP4) exige infraestructura multi-GPU significativa; no es apto para entornos de un solo acelerador.
- Datos de entrenamiento: no se detalla la composicion del dataset ni el volumen de tokens, lo que dificulta evaluar riesgos de contaminacion o sesgo.

## Enlaces

- Repositorio Hugging Face (cuantizacion MXFP4): https://huggingface.co/jacksrim/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Modelo MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Perfil de X de Amazon FMR: https://x.com/AmazonFMR
