# Amazon-FMR/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon-FMR, orientado específicamente a ingeniería de software y flujos de trabajo agénticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones de parámetros activos, diseñado para abordar tareas complejas y de larga duración manteniendo una alta eficiencia de coste y velocidad. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo sitúa en la categoría de modelos de contexto ultralargo.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y está disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Su enfoque en tareas de ingeniería de software se refleja en los benchmarks publicados, donde obtiene 74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0 y 65,4% en FMR-Bench AI SWE, su benchmark interno de tareas reales de ingeniería.

La relevancia actual de Ergo radica en su combinación de contexto de 1M tokens, velocidad de más de 400 tokens de salida por segundo en Bedrock (con un modo Turbo que alcanza 2.200) y un rendimiento en tareas de código que supera a alternativas como Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra en los benchmarks publicados por el autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |
| Tokens máximos de salida | 131.072 (128K) |
| Temperatura recomendada | 1.0 |
| Top-p recomendado | 0.99 |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) de tipo transformer con 1,1 billones de parámetros totales y 55.000 millones activos por token. La arquitectura MoE permite que, pese al tamaño total, el coste computacional por token sea el de un modelo de 55B, lo que explica su velocidad de más de 400 tokens por segundo en Bedrock y su viabilidad económica en despliegues propios. El modelo está diseñado para tareas de larga duración, lo que se refleja en su ventana de contexto de 1M tokens y en los benchmarks de horizonte largo publicados (Ultra Long Horizon, con 20,5% pass@1).

No se dispone de información detallada en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado para su lanzamiento bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicación. La cuantización MXFP4 (8-bit) está disponible en el repositorio principal, lo que reduce el tamaño de descarga a 626 GB frente a los 2,22 TB del checkpoint BF16.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1M tokens.
- Ingeniería de software: resolución de tareas de código, parcheo y trabajo en terminales (DeepSWE, Terminal-Bench 4.0, FMR-Bench AI SWE).
- Razonamiento agéntico de horizonte largo: tareas de múltiples pasos con planificación extendida (Ultra Long Horizon).
- Calidad de código evaluada mediante rúbrica (Code Quality, 32,1).
- Soporte de tool calling y function calling (etiqueta "conversational" y orientación a agentes en la model card).
- Capacidades multilingües limitadas al inglés según la model card.
- Modo Turbo de inferencia (2.200 tokens/s) disponible en vista previa limitada en Bedrock.

## Casos de uso

- **Automatización de ingeniería de software en producción**: Ergo puede resolver tareas de parcheo y refactorización sobre repositorios completos gracias a su contexto de 1M tokens, que permite cargar grandes bases de código y mantener el estado de la tarea a lo largo de múltiples pasos. Su rendimiento de 74,2% en DeepSWE lo respalda para este escenario.
- **Agentes autónomos de larga duración**: para tareas que requieren decenas o cientos de pasos (migraciones, auditorías de código, corrección de tests), el benchmark Ultra Long Horizon (20,5% pass@1) indica que el modelo mantiene coherencia en horizontes extendidos, algo crítico en pipelines agénticos.
- **Atención al cliente técnica**: con 1M tokens de contexto, el modelo puede gestionar conversaciones multi-turno con historial extenso, documentación técnica adjunta y trazas de errores, manteniendo coherencia sin truncar el contexto.
- **Generación de código en CI/CD**: integrado mediante vLLM o SGLang, Ergo puede ejecutarse como servicio de generación de parches y revisiones automáticas de código en pipelines, con tool calling para consultar el estado del repositorio o ejecutar tests.
- **Análisis de repositorios completos**: la ventana de 1M tokens permite cargar un repositorio mediano entero para tareas de documentación, detección de vulnerabilidades o explicación de arquitectura, sin necesidad de trocear el código.
- **Asistente de terminal y operaciones**: el resultado de 46,2% en Terminal-Bench 4.0 lo hace adecuado para agentes que operan en entornos de shell, automatizando tareas de administración de sistemas y diagnóstico.
- **Despliegue en Bedrock con retención cero de datos**: para organizaciones que requieren que los prompts y salidas no se almacenen ni se usen para entrenamiento, con ejecución sobre AWS Nitro System sin acceso de operadores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | **65,4** | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | **20,5** | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rúbrica) | **32,1** | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | **74,2** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | **31,5** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | **46,2** | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados de benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint MXFP4 ocupa 626 GB, por lo que requiere al menos ~640 GB de VRAM agregada; MXFP8 requiere ~1,17 TB y BF16 ~2,22 TB.
- **GPU recomendadas**: para MXFP4 se necesitan múltiples aceleradores de 80 GB (por ejemplo, 8× H100 80 GB o 8× A100 80 GB); BF16 requiere un clúster mayor (aproximadamente 28× H100 80 GB).
- **Consumer GPU**: no cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU domésticas; es un modelo de centro de datos.
- **Opciones de despliegue**: SGLang y vLLM con soporte desde el primer día; Transformers para inferencia y fine-tuning con el checkpoint BF16. También disponible como servicio en Amazon Bedrock.
- **Latencia y throughput**: más de 400 tokens de salida por segundo en Bedrock; modo Turbo a 2.200 tokens/s en vista previa limitada. No se han publicado cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1B totales / 55B activos (MoE) | 1M | 65,4 | amazon-ergo-open-weight-license | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada; solo se dispone de sus resultados en los benchmarks del autor.

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- **Licencia**: la amazon-ergo-open-weight-license es una licencia "other" con términos específicos; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial.
- **Sesgos y alucinación**: no se han publicado en la información disponible análisis específicos de sesgos ni tasas de alucinación; como todo modelo generativo, existe riesgo de contenido incorrecto, especialmente en tareas de código donde los parches pueden compilar pero ser semánticamente erróneos.
- **Requisitos de hardware**: el tamaño del checkpoint (626 GB en MXFP4) excluye el despliegue en hardware de consumo y exige infraestructura de centro de datos.
- **Benchmarks del autor**: los resultados de FMR-Bench son internos y no verificables de forma independiente; los de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 provienen de la model card y no se han contrastado con evaluaciones de terceros.
- **Modo Turbo**: disponible solo en vista previa limitada, con precios pendientes de anuncio.
- **Informe de seguridad**: el Frontier Model Safety Report está pendiente de publicación, por lo que las evaluaciones de seguridad no son aún públicas.

## Enlaces

- Hugging Face (MXFP4): https://huggingface.co/Amazon-FMR/Ergo
- Hugging Face (MXFP8): https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Hugging Face (BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- X (Twitter): https://x.com/AmazonFMR
