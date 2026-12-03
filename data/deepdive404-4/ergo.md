# DeepDive404-4/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (bajo la organizacion Amazon-FMR) orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, disenado para abordar tareas complejas y de larga duracion manteniendo un coste computacional y economico reducido. Su ventana de contexto alcanza el millon de tokens, lo que lo situa en la categoria de modelos de contexto ultralargo.

La relevancia de Ergo radica en su enfoque: no es un modelo generalista, sino un modelo de proposito especifico para tareas de ingenieria de software y automatizacion agentica, con resultados destacados en benchmarks como DeepSWE (74,2%), Terminal-Bench 4.0 (46,2%) y su benchmark interno FMR-Bench AI SWE (65,4%). Ademas, se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM.

Esta ficha corresponde a la version cuantizada en MXFP4 (8 bits) publicada por el usuario DeepDive404-4, derivada del modelo base Amazon-FMR/Ergo-bf16. El repositorio ocupa 626,1 GB y esta pensado para inferencia eficiente en memoria respecto a la version BF16 (2,22 TB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8 bits), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo emplea una arquitectura de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La ventana de contexto es de 1 millon de tokens, adecuada para tareas de ingenieria de software que requieren manejar repositorios completos o sesiones agenticas prolongadas. El modelo se distribuye en tres formatos de precision: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB).

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en la informacion proporcionada. La model card menciona que el modelo fue evaluado bajo el marco de seguridad de modelos frontera de Amazon (Frontier Model Safety Framework), con un informe de seguridad pendiente de publicacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de programacion complejas y de larga duracion.
- Codigo: generacion, refactorizacion y depuracion en contextos de repositorios extensos gracias a la ventana de 1M tokens.
- Flujos de trabajo agenticos: soporte para tareas multi-paso y ejecucion autonoma prolongada.
- Razonamiento de horizonte ultralargo (evaluado en FMR-Bench Ultra Long Horizon).
- Capacidades de terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- No se especifica soporte explicito de tool calling o function calling en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion proporcionada.
- Capacidades multilingues limitadas al ingles segun la metadata del modelo.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de desarrollo de larga duracion (correccion de bugs, implementacion de funcionalidades) manteniendo el contexto de un repositorio completo gracias a su ventana de 1M tokens y a su rendimiento en DeepSWE (74,2%).
- Asistentes de programacion en IDE: integrable en entornos de desarrollo para autocompletado, refactorizacion y explicacion de codigo, con baja latencia gracias a los 55.000 millones de parametros activos.
- Automatizacion de operaciones en terminal: su resultado en Terminal-Bench 4.0 (46,2%) lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Revision de codigo y control de calidad: el benchmark interno FMR-Bench Code Quality (32,1 en puntuacion por rubrica) sugiere utilidad para evaluar y mejorar la calidad del codigo en pipelines de integracion continua.
- Migracion y modernizacion de bases de codigo legacy: la ventana de contexto permite procesar modulos extensos y razonar sobre dependencias entre archivos en una sola sesion.
- Despliegue en produccion sobre Amazon Bedrock: con precios de 1 USD por millon de tokens de entrada y 3 USD por millon de salida, y mas de 400 tokens de salida por segundo, es viable para cargas de trabajo empresariales con retencion cero de datos.
- Investigacion en agentes de horizonte largo: el resultado en Ultra Long Horizon (20,5%) lo posiciona como objeto de estudio para tareas que requieren mantener coherencia durante muchas iteraciones.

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

Rendimiento de inferencia declarado: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo con 2.200 tokens por segundo en vista previa limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio MXFP4 ocupa 626 GB, por lo que se requiere al menos esa cantidad de memoria agregada; la version MXFP8 necesita 1,17 TB y la BF16, 2,22 TB.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional; requiere despliegues multi-GPU o multi-nodo.
- GPUs recomendadas: no se especifican modelos concretos; por el volumen de pesos, se necesitan nodos con multiples aceleradores de clase A100/H100 o superior.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; tambien disponible como servicio gestionado en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo con 2.200 tokens por segundo en vista previa limitada.
- Precios en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 74,2 | amazon-ergo-open-weight-license | Bedrock, HF (MXFP4/MXFP8/BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de resultados comparativos en los benchmarks internos FMR-Bench (ver tabla de benchmarks); para el resto de modelos de la comparativa no se detallan parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas de alucinacion.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- Esta ficha corresponde a una cuantizacion MXFP4 de terceros (DeepDive404-4) derivada de Amazon-FMR/Ergo-bf16; puede presentar degradacion respecto al modelo base en tareas sensibles a la precision numerica.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento extendido en la informacion disponible.
- Los benchmarks FMR-Bench son internos de Amazon y no son directamente comparables con evaluaciones externas independientes.
- El informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion, por lo que las evaluaciones de seguridad no son verificables de forma independiente.
- El despliegue en hardware propio exige infraestructura de gran escala (cientos de GB a varios TB de memoria), lo que limita su uso a organizaciones con recursos significativos.

## Enlaces

- Repositorio Hugging Face (esta version MXFP4): https://huggingface.co/DeepDive404-4/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Version MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
