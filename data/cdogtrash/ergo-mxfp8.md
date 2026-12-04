# cdogtrash/Ergo-mxfp8

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo la organizacion Amazon-FMR) y orientado a ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, junto con una ventana de contexto de 1 millon de tokens, lo que lo situa en la categoria de modelos frontera de pesos abiertos para tareas de codigo de larga duracion.

La version aqui documentada, `cdogtrash/Ergo-mxfp8`, es una cuantizacion en formato MXFP8 del checkpoint original en BF16 (`Amazon-FMR/Ergo-bf16`). Su proposito es reducir el peso de descarga de 2,22 TB (BF16) a aproximadamente 1,17 TB manteniendo la compatibilidad con el ecosistema transformers, lo que facilita el despliegue en infraestructura propia sin renunciar a la precision de 8 bits por bloque.

El modelo resulta relevante porque combina un contexto extremadamente largo con un diseno MoE de activacion dispersa (55B activos sobre 1,1T totales), lo que permite abordar tareas de ingenieria de software de multiples pasos y agentes autonomos con un coste computacional por token muy inferior al de un modelo denso de tamano comparable. Amazon lo distribuye tambien como servicio gestionado en Amazon Bedrock y publica recetas de despliegue para SGLang y vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer, segun model card |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (esta version); MXFP4 y BF16 disponibles en repositorios oficiales |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 1.167,3 GB |
| Modelo base | Amazon-FMR/Ergo-bf16 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos, disenado para equilibrar capacidad y eficiencia en inferencia. La model card no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron fases de RLHF o DPO; esa informacion no esta disponible en los materiales proporcionados. La arquitectura se presenta como optimizada para tareas de larga duracion y contexto extenso, con una ventana de 1M tokens que habilita razonamiento sobre repositorios completos y sesiones agenticas prolongadas.

La version MXFP8 es una cuantizacion de bloques en formato de coma flotante de 8 bits (microscaling), que preserva mayor rango dinamico que las cuantizaciones enteras tradicionales y reduce el peso del checkpoint a aproximadamente la mitad del BF16. El modelo base en BF16 es el recomendado por el autor para inferencia y ajuste fino con Hugging Face Transformers, mientras que las versiones cuantizadas estan pensadas para despliegues de produccion con SGLang y vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento agentico de multiples pasos y tareas de horizonte largo (benchmark interno Ultra Long Horizon).
- Ingenieria de software: generacion, refactorizacion y depuracion de codigo, con resultados destacados en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0.
- Ejecucion de tareas en terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Soporte de tool calling y function calling, orientado a agentes que invocan herramientas externas.
- Capacidad de contexto de 1M tokens para trabajar sobre bases de codigo extensas o historiales largos.
- Modo turbo en Amazon Bedrock (hasta 2.200 tokens de salida por segundo, en preview limitada).
- Evaluacion de seguridad bajo el Frontier Model Safety Framework de Amazon.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede planificar y ejecutar tareas de varios pasos sobre un repositorio, gracias a su contexto de 1M tokens y a su rendimiento en benchmarks agenticos como Terminal-Bench 4.0.
- Asistente de codigo en IDE o CI/CD: con soporte de tool calling, puede integrarse en pipelines para generar parches, revisar pull requests y ejecutar pruebas, manteniendo coherencia en sesiones largas.
- Migracion y refactorizacion de bases de codigo grandes: la ventana de 1M tokens permite cargar modulos completos y razonar sobre dependencias cruzadas sin truncar contexto.
- Automatizacion de tareas de terminal y DevOps: su entrenamiento en entornos de linea de comandos lo hace adecuado para agentes que interpretan salidas de shell y corrigen errores de forma iterativa.
- Generacion de codigo en produccion con vLLM o SGLang: el checkpoint MXFP8 reduce el peso a 1,17 TB y permite servir el modelo con recetas oficiales en infraestructura propia.
- Evaluacion y benchmarking interno de agentes: util para equipos que necesitan un modelo frontera de pesos abiertos para comparar pipelines agenticos propios frente a referencias publicas.
- Analisis de documentacion tecnica extensa: con contexto de 1M tokens puede resumir y responder preguntas sobre manuales, especificaciones o historiales de incidencias largos.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los benchmarks FMR-Bench son internos de Amazon; los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se publican para Ergo en la informacion disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en los materiales consultados.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP8 ocupa aproximadamente 1,17 TB en disco, por lo que la inferencia requiere un nodo multi-GPU con al menos ese volumen de memoria agregada; el BF16 requiere unos 2,22 TB y el MXFP4 unos 626 GB.
- GPU recomendadas: nodos con GPU de centro de datos (H100, H200, B200 o A100 de 80 GB en configuraciones multiples) para servir el modelo completo; no es viable en una unica GPU de consumo.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090, 5090) por el tamano del modelo; se requiere agregacion de memoria en varios nodos o GPU profesionales de gran capacidad.
- Opciones de despliegue: SGLang y vLLM con recetas oficiales; Transformers para inferencia y ajuste fino usando el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo turbo hasta 2.200 tokens por segundo en preview limitada. No se publican cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo (esta ficha) | 1,1 T | 55 B | 1M | amazon-ergo-open-weight-license | Pesos abiertos (BF16/MXFP8/MXFP4) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card compara Ergo con Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra en benchmarks de codigo, pero no proporciona especificaciones tecnicas de esos modelos. Los datos de parametros, contexto y licencia de las alternativas no estan disponibles en la informacion consultada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia: la amazon-ergo-open-weight-license no es una licencia open source estandar; es necesario revisar sus terminos antes de uso comercial.
- Riesgo de alucinacion: como todo modelo generativo, puede producir codigo o afirmaciones incorrectas, especialmente en tareas de horizonte largo; se recomienda validacion automatica en produccion.
- Contexto: aunque soporta 1M tokens, el rendimiento efectivo en ventanas extremas puede degradarse y no se documentan pruebas especificas de recuperacion en contexto largo.
- Benchmarks internos: FMR-Bench es una evaluacion propia de Amazon, por lo que sus resultados no son directamente comparables con benchmarks publicos de terceros.
- Despliegue: el tamano del checkpoint (1,17 TB en MXFP8) exige infraestructura multi-GPU de centro de datos; no es apto para entornos con recursos limitados.
- Seguridad: la evaluacion de seguridad se realizo bajo el Frontier Model Safety Framework de Amazon, pero el informe detallado aun no esta publicado en la informacion disponible.
- Modelo derivado: `cdogtrash/Ergo-mxfp8` es una cuantizacion de terceros del checkpoint oficial; conviene validar su equivalencia funcional frente al original.

## Enlaces

- Repositorio Hugging Face de esta version: https://huggingface.co/cdogtrash/Ergo-mxfp8
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
