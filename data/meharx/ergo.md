# meharx/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (bajo el identificador Amazon-FMR) y orientado específicamente a ingeniería de software y flujos de trabajo agénticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos por token, lo que le permite ofrecer una capacidad de cómputo muy elevada manteniendo un coste de inferencia contenido. Su ventana de contexto alcanza 1.048.576 tokens (1M), pensada para tareas de larga duración que requieren manejar grandes bases de código y trayectorias de agente extensas.

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y está disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La versión de esta ficha es una cuantización MXFP4 (8 bits) derivada del checkpoint BF16 `Amazon-FMR/Ergo-bf16`, con un tamaño de repositorio de 626 GB.

Su relevancia actual radica en que compite directamente con otros modelos frontera de pesos abiertos en benchmarks de ingeniería de software y agentes, con resultados destacados en DeepSWE, Terminal-Bench y pruebas internas de tareas de ingeniería reales, además de una velocidad de generación superior a 400 tokens por segundo en Bedrock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8 bits), MXFP8, BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |
| Tokens maximos de salida | 131.072 (128K) |
| Parametros de muestreo recomendados | temperature 1.0, top_p 0.99 |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura de mezcla de expertos (MoE) de 1,1 billones de parámetros totales, de los cuales 55.000 millones se activan por token. Esta configuración permite un coste de inferencia muy inferior al de un modelo denso del mismo tamaño total, manteniendo una capacidad de representación propia de un modelo frontera. La ventana de contexto de 1M tokens está diseñada para tareas de ingeniería de software de largo horizonte, donde el modelo debe mantener el estado de un repositorio completo o de una trayectoria agéntica extensa.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado para su publicación bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicación. Tampoco se especifican innovaciones técnicas concretas como decodificación especulativa o mecanismos de atención lineal; lo que sí se documenta es el soporte nativo en SGLang y vLLM desde el primer día, lo que sugiere optimizaciones de serving para la arquitectura MoE.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Razonamiento orientado a ingeniería de software: resolución de tareas de código, parcheo de repositorios y depuración.
- Ejecución de tareas agénticas de largo horizonte, incluyendo trayectorias multi-paso con contexto de hasta 1M tokens.
- Flujos de trabajo en terminal y entornos de línea de comandos (evaluado en Terminal-Bench 4.0).
- Razonamiento de largo alcance evaluado en pruebas de horizonte ultra largo (Ultra Long Horizon).
- Generación de código con evaluación de calidad mediante rúbrica (Code Quality).
- Capacidad de servir como backend en pipelines de agentes de ingeniería (evaluado en FMR-Bench AI SWE).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Agentes de ingeniería de software autónomos: el modelo puede abordar tareas de reparación de bugs y desarrollo de features en repositorios reales, manteniendo el estado de múltiples ficheros gracias a su contexto de 1M tokens y a su entrenamiento específico para tareas de SWE.
- Automatización de operaciones en terminal: con resultados del 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Revisión y refactorización de bases de código extensas: la ventana de 1M tokens permite cargar módulos completos o varios ficheros relacionados en una sola pasada, reduciendo la necesidad de trocear el contexto.
- Pipelines de CI/CD con agentes de corrección: integrado mediante SGLang o vLLM, puede generar parches y validarlos en un bucle agéntico antes de proponer una pull request.
- Migración de código entre versiones o frameworks: el modelo puede procesar un repositorio completo y aplicar transformaciones consistentes en múltiples ficheros, aprovechando su capacidad de razonamiento de largo horizonte.
- Asistentes de desarrollo en IDE con contexto de proyecto: desplegado en infraestructura propia con vLLM, puede servir completaciones y explicaciones con conocimiento del repositorio completo, no solo del fichero abierto.
- Evaluación automatizada de calidad de código: su puntuación en rúbricas de calidad (Code Quality) lo hace utilizable como evaluador en pipelines de revisión automática.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indique):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rúbrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de la tabla de comparación provienen de la model card del autor y corresponden a la evaluación interna de Amazon.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB de descarga, por lo que requiere al menos ese volumen de memoria agregada; el MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: no es viable en una sola GPU consumer. Requiere clústeres multi-GPU de clase数据中心 (A100, H100, H200) o instancias equivalentes en cloud; la información no detalla el número mínimo de GPUs.
- GPU consumer: no cabe en ninguna GPU consumer individual (RTX 4090, 3090, etc.) por el tamaño del checkpoint, incluso en MXFP4.
- Opciones de despliegue: SGLang y vLLM con soporte nativo; Hugging Face Transformers para inferencia y fine-tuning usando el checkpoint BF16 `Amazon-FMR/Ergo-bf16`; Amazon Bedrock como opción gestionada.
- Latencia y throughput: más de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada; solo se dispone de sus puntuaciones en los benchmarks de la model card.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés, por lo que su rendimiento en castellano u otros idiomas no está garantizado.
- Sesgos: no se documentan en la información disponible evaluaciones de sesgo; el informe de seguridad de Amazon está pendiente de publicación.
- Alucinación: no se proporcionan tasas de alucinación ni evaluaciones específicas de veracidad; como todo modelo generativo, existe riesgo en tareas de código donde una API inventada puede compilar pero fallar en ejecución.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con términos propios; es imprescindible revisar el fichero LICENSE.md antes de cualquier uso comercial, ya que puede imponer restricciones de uso aceptable o de redistribución.
- Contexto: aunque la ventana es de 1M tokens, el máximo de tokens de salida recomendado es de 128K, lo que limita la longitud de las respuestas individuales.
- Producción: el tamaño del checkpoint (626 GB en MXFP4) exige infraestructura multi-GPU significativa; el despliegue en hardware propio no es viable para equipos pequeños.
- Datos de entrenamiento: no se detalla la composición del dataset ni los tokens de entrenamiento, lo que dificulta evaluar la cobertura de dominios y la contaminación de benchmarks.
- Benchmarks: varios resultados (FMR-Bench AI SWE, Ultra Long Horizon, Code Quality) son de evaluación interna de Amazon, no de terceros independientes.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/meharx/Ergo
- Modelo original MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guía de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
