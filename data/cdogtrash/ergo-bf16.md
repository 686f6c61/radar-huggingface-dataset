# cdogtrash/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el identificador Amazon-FMR) y orientado a ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, lo que lo situa en la categoria de modelos frontera de gran escala pero con un coste de inferencia contenido gracias a su activacion dispersa. Su ventana de contexto alcanza 1 millon de tokens, pensada para tareas largas y sostenidas como refactorizaciones, navegacion de repositorios o pipelines de agentes multi-paso.

El modelo se distribuye en tres formatos de precision: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La variante que nos ocupa, `cdogtrash/Ergo-bf16`, es un espejo del checkpoint BF16 oficial de Amazon, adecuado para inferencia y ajuste fino con Hugging Face Transformers, asi como para despliegue con SGLang y vLLM.

Su relevancia actual radica en que combina un contexto extremadamente largo con un rendimiento destacado en benchmarks de ingenieria de software y agentes, y ademas esta disponible tanto en pesos abiertos como en Amazon Bedrock con precios publicados. La licencia es la Amazon Ergo Open Weight License, de tipo "other", que conviene revisar antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, segun los tags del modelo |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8 y BF16 (checkpoints oficiales) |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (BF16 en este repositorio); MXFP4 y MXFP8 en repositorios separados |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales de los que solo 55 mil millones se activan por token. Esta relacion de activacion, aproximadamente un 5 %, permite servir un modelo de escala frontera con un coste computacional por token muy inferior al de un modelo denso del mismo tamano. La arquitectura se etiqueta como `moe` y la libreria de referencia es `transformers`. El modelo esta diseñado explicitamente para tareas de ingenieria de software de larga duracion y para flujos agenticos, lo que se refleja en su ventana de contexto de 1 millon de tokens.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones de atencion (por ejemplo, atencion lineal o hibrida) mas alla de la naturaleza MoE. Lo que si se documenta es que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad especifico aun pendiente de publicacion. Para inferencia y ajuste fino se recomienda el checkpoint BF16, mientras que SGLang y vLLM dan soporte desde el primer dia.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte multi-turno.
- Razonamiento agentico y resolucion de tareas de multiples pasos gracias a su contexto de 1 millon de tokens.
- Ingenieria de software: el modelo esta optimizado para tareas de codigo, con resultados publicados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y el benchmark interno FMR-Bench AI SWE.
- Calidad de codigo evaluada mediante rubric score en el benchmark interno FMR-Bench.
- Capacidad para tareas de horizonte ultralargo (Ultra Long Horizon), orientada a trabajos que requieren mantener estado durante muchas iteraciones.
- Soporte de despliegue en entornos de agentes y pipelines de codigo, con integracion en SGLang y vLLM.
- Disponibilidad como servicio gestionado en Amazon Bedrock, con modo Turbo de alta velocidad en preview limitada.
- No se documentan capacidades de vision, audio ni otros modos en la informacion proporcionada.

## Casos de uso

- Refactorizacion de repositorios grandes: con 1 millon de tokens de contexto, el modelo puede ingerir varios ficheros y modulos a la vez y proponer cambios coherentes entre ellos, algo inviable con ventanas de contexto cortas.
- Agentes de ingenieria de software autonomos: Ergo esta diseñado para tareas largas y sostenidas, por lo que encaja en bucles de agente que planifican, editan codigo, ejecutan tests y corrigen errores de forma iterativa.
- Automatizacion de tareas de terminal y CLI: su rendimiento en Terminal-Bench 4.0 sugiere que puede emplearse en agentes que operan sobre entornos de linea de comandos para tareas de administracion o despliegue.
- Generacion y revision de codigo en produccion: puede integrarse en pipelines de CI/CD para revision automatica de pull requests, deteccion de regresiones y sugerencias de parches, apoyandose en su soporte para SGLang y vLLM.
- Analisis de bases de codigo completas: la ventana de 1M tokens permite resumir, documentar o auditar proyectos enteros en una sola pasada, reduciendo la perdida de contexto entre fragmentos.
- Despliegue gestionado en Amazon Bedrock: equipos que no quieran operar la infraestructura pueden usar el modelo como API con precios de 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida, con mas de 400 tokens de salida por segundo.
- Ajuste fino sobre dominio propio: al publicarse el checkpoint BF16, es posible adaptar el modelo a bases de codigo o convenciones internas de una organizacion mediante fine-tuning con Transformers.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indique):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se ofrecen para Ergo en la informacion disponible; el resto de modelos comparados no tienen cifras publicadas en la model card para esos benchmarks. Ademas, se reporta un rendimiento de mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en preview limitada.

## Requisitos de hardware

- El checkpoint BF16 ocupa 2,22 TB, por lo que la inferencia en precision completa requiere un nodo multi-GPU de gran capacidad; no cabe en una sola GPU comercial.
- El checkpoint MXFP8 ocupa 1,17 TB y el MXFP4 626 GB, opciones mas realistas para despliegues con memoria limitada, aunque siguen requiriendo agregacion de memoria en varias GPU.
- No cabe en GPU de consumo como RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo habituales; el modelo esta pensado para clústeres con A100, H100 u equivalentes.
- Opciones de despliegue documentadas: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y fine-tuning con el checkpoint BF16.
- En Amazon Bedrock se ofrece como servicio gestionado con mas de 400 tokens de salida por segundo y un modo Turbo de 2.200 tokens por segundo en preview limitada.
- No se dispone de estimaciones de latencia ni throughput para despliegues self-hosted mas alla de las cifras de Bedrock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 mM activos | 1M | 74,2 | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye a Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra como modelos de referencia en los benchmarks internos FMR-Bench, pero no proporciona sus parametros, contexto ni licencia. Por tanto, la comparativa completa solo puede hacerse con los datos de Ergo; para el resto de modelos, los datos de especificaciones figuran como no disponibles.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: la Amazon Ergo Open Weight License es de tipo "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones de veracidad en la informacion disponible.
- Sesgos: no se publican analisis de sesgos en la model card; el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion.
- Contexto: aunque la ventana es de 1M tokens, no se especifica el rendimiento real en tareas que agotan esa longitud mas alla del benchmark Ultra Long Horizon, donde la puntuacion es de 20,5 sobre 100, lo que sugiere margen de mejora en horizontes extremos.
- Despliegue: el tamano del checkpoint (2,22 TB en BF16) hace inviable la inferencia en hardware de consumo y exige infraestructura de clúster o el servicio gestionado de Bedrock.
- Repositorio espejo: este repositorio (`cdogtrash/Ergo-bf16`) es una copia no oficial; el repositorio de referencia es `Amazon-FMR/Ergo-bf16`.

## Enlaces

- Repositorio de este checkpoint: https://huggingface.co/cdogtrash/Ergo-bf16
- Checkpoint BF16 oficial: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
