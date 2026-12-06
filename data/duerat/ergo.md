# Duerat/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos orientado a tareas complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M). Su arquitectura MoE permite un equilibrio entre capacidad y eficiencia computacional, activando solo una fraccion de los parametros en cada paso de inferencia.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), lo que facilita su despliegue en distintos entornos de hardware. Ergo esta disponible en Amazon Bedrock con un precio de 1 USD por millon de tokens de entrada y 3 USD por millon de tokens de salida, y soporta despliegue propio mediante SGLang y vLLM desde el primer dia. La version BF16 es la recomendada para inferencia y fine-tuning con Hugging Face Transformers.

La relevancia de Ergo radica en su enfoque en tareas de ingenieria de software de horizonte largo, con resultados destacados en benchmarks como DeepSWE (74,2%), FrontierSWE v2 (31,5%) y Terminal-Bench 4.0 (46,2%). Su licencia open-weight de Amazon y su integracion con el ecosistema AWS lo convierten en una opcion a considerar para equipos que necesitan un modelo de gran contexto y alto rendimiento en codigo y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers), MXFP4, MXFP8, BF16 |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura mixture-of-experts (MoE) de 1,1 billones de parametros totales y 55 mil millones de parametros activos por token. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifican innovaciones tecnicas concretas como decodificacion especulativa o mecanismos de atencion lineal. La informacion disponible se limita a la arquitectura MoE, el contexto de 1M tokens y los formatos de cuantizacion disponibles (MXFP4, MXFP8 y BF16).

El modelo se distribuye como una cuantizacion del checkpoint base `Amazon-FMR/Ergo-bf16`, con relacion `quantized` respecto a dicho modelo base. La model card menciona que Ergo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. No se detallan los datos de entrenamiento ni el proceso de alineacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software y tareas de codigo.
- Capacidades agenticas para tareas de larga duracion y multi-step reasoning, segun los benchmarks reportados (Ultra Long Horizon, Terminal-Bench).
- Soporte de tool calling y function calling: la model card menciona integracion con flujos agenticos y despliegue en Bedrock, aunque no se detalla el mecanismo exacto.
- Contexto extendido de 1M tokens, adecuado para repositorios de codigo y conversaciones largas.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Ingenieria de software asistida: el modelo puede analizar repositorios completos y generar parches o refactorizaciones gracias a su ventana de 1M tokens, adecuado para tareas de mantenimiento de codigo en produccion.
- Agentes autonomos de resolucion de incidencias: con su rendimiento en Terminal-Bench 4.0 (46,2%) y Ultra Long Horizon (20,5%), puede gestionar tareas de depuracion y ejecucion de comandos en entornos de terminal de forma iterativa.
- Revision de codigo en pipelines de CI/CD: su capacidad de contexto largo permite evaluar diffs extensos y multiples archivos en una sola pasada, integrandose en flujos de integracion continua.
- Migracion y modernizacion de bases de codigo: el contexto de 1M tokens facilita el analisis de proyectos grandes y la generacion de cambios coherentes entre modulos.
- Asistencia conversacional tecnica: atencion a desarrolladores con conversaciones multi-turno que requieren mantener el estado de un problema durante muchas interacciones.
- Generacion de pruebas y documentacion: el modelo puede producir tests y documentacion tecnica a partir de codigo fuente extenso, aprovechando su ventana de contexto.
- Despliegue en Bedrock para cargas de produccion: con mas de 400 tokens de salida por segundo y precio de 1 USD por millon de tokens de entrada, es adecuado para aplicaciones de alta concurrencia sin gestion de infraestructura.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo incluye la tabla comparativa parcial para FMR-Bench, Ultra Long Horizon y Code Quality; los valores de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 se citan en los highlights sin comparativa completa. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: MXFP4 requiere aproximadamente 626 GB de almacenamiento y VRAM equivalente para cargar los pesos; MXFP8 alrededor de 1,17 TB; BF16 alrededor de 2,22 TB. Estas cifras implican multiples GPU en todos los casos.
- GPU recomendadas: para MXFP4 se necesitan al menos 8 GPU de 80 GB (A100/H100) o configuraciones equivalentes; para BF16 se requieren del orden de 28 GPU de 80 GB o 16 H100 de 141 GB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU.
- Opciones de despliegue: SGLang y vLLM soportan Ergo desde el primer dia; para Transformers se recomienda el checkpoint BF16. Tambien disponible en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en preview limitada, con precio pendiente de anuncio.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 billones | 55 mil millones | 1M | amazon-ergo-open-weight-license | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye comparativas de rendimiento con Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra, pero no proporciona sus especificaciones tecnicas (parametros, contexto, licencia). Por tanto, la comparativa detallada de parametros y contexto no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la model card; el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion.
- Alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones de fidelidad; como modelo generativo, existe riesgo de generar codigo o contenido incorrecto.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos especificos; es necesario revisar el archivo LICENSE.md antes de uso comercial.
- Contexto: aunque la ventana es de 1M tokens, el maximo de tokens de salida recomendado es de 131.072 (128K), lo que limita la generacion en tareas de contexto muy largo.
- Produccion: el modo Turbo (2.200 tokens/s) esta en preview limitada y su precio no se ha anunciado; el despliegue propio requiere infraestructura multi-GPU de gran escala.
- El modelo es una cuantizacion del checkpoint base BF16; para fine-tuning se recomienda usar el BF16 original.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/Duerat/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Version MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Documentacion en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Perfil de X de Amazon FMR: https://x.com/AmazonFMR
