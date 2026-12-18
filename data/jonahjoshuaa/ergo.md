# jonahjoshuaa/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales, de los cuales 55.000 millones estan activos por token, y una ventana de contexto de 1.048.576 tokens (1M). Su proposito es abordar tareas complejas y de larga duracion manteniendo velocidad y eficiencia de coste.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La ficha que nos ocupa, `jonahjoshuaa/Ergo`, es una cuantizacion en 8 bits (mxfp4/8-bit segun los tags) derivada del checkpoint BF16 `Amazon-FMR/Ergo-bf16`. Esta disponible en Amazon Bedrock a 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida, con mas de 400 tokens de salida por segundo.

Su relevancia actual radica en que combina un contexto de 1M tokens con un rendimiento destacado en benchmarks de ingenieria de software (74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0), lo que lo posiciona como una alternativa de pesos abiertos para agentes de codigo de largo horizonte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 (8-bit en esta ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo emplea una arquitectura de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite escalar la capacidad del modelo sin incrementar proporcionalmente el coste computacional por inferencia. La ventana de contexto alcanza 1.048.576 tokens, orientada a tareas de ingenieria de software de largo horizonte donde el modelo debe mantener el estado de repositorios, trazas de ejecucion y conversaciones multi-turno extensas.

Los detalles sobre el numero de tokens de entrenamiento, la composicion del dataset y si se aplicaron tecnicas de RLHF o DPO no estan disponibles en la informacion proporcionada. El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, y se anuncia un informe de seguridad (Ergo Frontier Model Safety Report) pendiente de publicacion. La model card menciona un "Turbo mode" que alcanza 2.200 tokens de salida por segundo en vista previa limitada, aunque sin detalles tecnicos sobre su implementacion.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo de largo horizonte, con resultados destacados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Flujos de trabajo agenticos y razonamiento multi-paso para tareas complejas y prolongadas.
- Contexto extendido de 1M tokens para mantener estado a lo largo de sesiones largas.
- Compatible con endpoints (tag `endpoints_compatible`) y con las librerias SGLang y vLLM desde el primer dia.
- No se dispone de informacion sobre soporte de tool calling, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion y desarrollo de codigo de largo horizonte (FrontierSWE v2, Terminal-Bench 4.0) manteniendo el contexto de repositorios completos gracias a su ventana de 1M tokens.
- Asistentes de programacion en IDE: integracion via SGLang o vLLM para autocompletado y refactorizacion con contexto de proyecto extenso, aprovechando los 55B parametros activos para baja latencia.
- Automatizacion de tareas de terminal y DevOps: el rendimiento en Terminal-Bench 4.0 (46,2%) lo hace adecuado para agentes que ejecutan comandos y diagnostican entornos.
- Revision de codigo y evaluacion de calidad: su puntuacion en FMR-Bench Code Quality (32,1 en escala de rubrica) permite usarlo como revisor automatizado en pipelines de CI/CD.
- Despliegue en produccion via Amazon Bedrock: con precio de 1 USD/M tokens de entrada y 3 USD/M de salida, y mas de 400 tokens/s, es viable para servicios de asistencia tecnica con requisitos de privacidad (zero data retention, AWS Nitro System).
- Investigacion en agentes de largo horizonte: la combinacion de contexto de 1M tokens y buen rendimiento en Ultra Long Horizon (20,5% pass@1) lo hace util para experimentos de planificacion multi-paso.
- Fine-tuning sobre el checkpoint BF16: la model card indica usar `Amazon-FMR/Ergo-bf16` para inferencia o ajuste fino con Hugging Face Transformers.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: FMR-Bench es un benchmark interno de Amazon; los datos de la tabla comparativa de la model card estan parcialmente truncados en la informacion disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere un despliegue multi-GPU de gran escala; no es viable en una unica GPU consumer.
- GPU recomendadas: nodos multi-GPU de clase datacenter (A100, H100 o superiores); no se especifican configuraciones exactas en la informacion disponible.
- Cabe en GPU consumer: no, dado el tamano del checkpoint (626 GB en MXFP4) y los 1,1T parametros totales.
- Opciones de despliegue: SGLang, vLLM, Hugging Face Transformers (con el checkpoint BF16 para inferencia o fine-tuning) y Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; Turbo mode alcanza 2.200 tokens/s en vista previa limitada.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.99, max_tokens hasta 131.072 (128K).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1T totales / 55B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos (MXFP4/MXFP8/BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus puntuaciones en FMR-Bench.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones especificas; como modelo generativo de codigo, existe riesgo en tareas de largo horizonte (Ultra Long Horizon pass@1 de 20,5%).
- Limitaciones de contexto o idioma: el modelo solo soporta ingles (en) segun la model card; no se declara soporte multilingue.
- Restricciones de licencia: la licencia amazon-ergo-open-weight-license es de tipo "other"; deben revisarse sus terminos en el enlace de licencia antes de uso comercial.
- Caveats para produccion: el checkpoint MXFP4 requiere 626 GB de almacenamiento y despliegue multi-GPU; el Turbo mode esta en vista previa limitada y su precio no se ha anunciado. La model card advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Esta ficha corresponde a una cuantizacion de terceros (`jonahjoshuaa/Ergo`) derivada del checkpoint BF16 oficial; para inferencia o fine-tuning con Transformers se recomienda el BF16 original.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/jonahjoshuaa/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
