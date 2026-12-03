# Lmoore78/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (Amazon-FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos de frontera orientado a tareas complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M).

El modelo se distribuye en tres formatos de precision: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Su enfoque principal es la resolucion de tareas de ingenieria de software de horizonte largo, con resultados destacados en benchmarks como DeepSWE (74,2%), Terminal-Bench 4.0 (46,2%) y FMR-Bench AI SWE (65,4%).

La relevancia de Ergo radica en su combinacion de contexto extremadamente largo, velocidad de inferencia (mas de 400 tokens de salida por segundo en Bedrock) y especializacion en tareas agenticas de codigo, lo que lo convierte en una alternativa significativa frente a otros modelos de pesos abiertos de gran escala orientados a SWE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un modelo de arquitectura mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, lo que permite un equilibrio entre capacidad y eficiencia computacional. El modelo esta optimizado para tareas de ingenieria de software y flujos agenticos de larga duracion, con una ventana de contexto de 1M tokens que habilita el procesamiento de repositorios completos y conversaciones multi-turno extensas. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16), lo que facilita su despliegue en distintos entornos de hardware. Segun la informacion disponible, Ergo ha sido evaluado bajo el Frontier Model Safety Framework de Amazon, aunque el informe de seguridad aun no se ha publicado. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o mecanismos de atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento agentico y resolucion de tareas de multiples pasos de larga duracion (Ultra Long Horizon).
- Ingenieria de software: generacion, revision y depuracion de codigo en tareas complejas (DeepSWE, Terminal-Bench).
- Capacidades de coding evaluadas en benchmarks especificos de SWE y calidad de codigo.
- Soporte de tool calling y function calling (segun tags del modelo: conversational, coding).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Modo de razonamiento extendido implicito en tareas de horizonte largo (Ultra Long Horizon).
- No se mencionan capacidades de vision, audio ni otros modos en la informacion disponible.

## Casos de uso

- **Ingenieria de software automatizada en produccion**: Ergo puede resolver tareas de SWE de horizonte largo (74,2% en DeepSWE) y ejecutar comandos en terminal (46,2% en Terminal-Bench 4.0), lo que lo hace adecuado para pipelines de CI/CD donde se requiere generar, revisar y corregir codigo de forma autonoma en repositorios extensos.
- **Agentes autonomos de larga duracion**: Con 1M tokens de contexto y un rendimiento del 20,5% en Ultra Long Horizon, Ergo puede mantener el estado de tareas agenticas complejas durante horas, gestionando multiples pasos de razonamiento y llamadas a herramientas sin perder el hilo de la conversacion.
- **Asistencia a desarrolladores en IDE**: Integrado mediante tool calling, Ergo puede analizar repositorios completos (hasta 1M tokens) y ofrecer sugerencias contextualizadas, refactorizaciones y explicaciones de codigo en entornos de desarrollo.
- **Generacion de codigo en pipelines de CI/CD**: El modelo puede integrarse en flujos automatizados de integracion continua para generar tests, corregir errores detectados por linters o proponer parches, aprovechando su velocidad de inferencia (mas de 400 tokens/s en Bedrock) para reducir la latencia en pipelines.
- **Depuracion y analisis de calidad de codigo**: Con una puntuacion de 32,1 en Code Quality (rubric score), Ergo es adecuado para tareas de revision de codigo automatizada, identificacion de malas practicas y sugerencia de mejoras en bases de codigo grandes.
- **Atencion al cliente tecnica especializada**: Aunque el modelo esta orientado a SWE, su capacidad conversacional y su contexto de 1M tokens permiten gestionar conversaciones multi-turno con historiales extensos en soporte tecnico de software, manteniendo coherencia durante sesiones prolongadas.
- **Investigacion y prototipado en agentes de codigo**: Investigadores pueden desplegar Ergo en hardware propio mediante SGLang o vLLM para experimentar con agentes de codigo de gran escala, aprovechando los checkpoints MXFP4 (626 GB) para reducir requisitos de almacenamiento.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | **65,4** | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | **20,5** | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | **32,1** | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se reportan para Ergo en la informacion disponible; no se proporcionan resultados de los modelos comparativos en esos benchmarks. La tabla de benchmarks de la model card incluye ademas resultados parciales para Code Quality de algunos modelos, pero la informacion proporcionada se interrumpe.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere al menos esa cantidad de memoria distribuida. El checkpoint MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- **GPU recomendadas**: no se especifican modelos concretos en la informacion disponible, pero por el tamano del modelo se requiere un cluster multi-GPU de alta gama (A100, H100 o superior) con memoria agregada suficiente para el checkpoint seleccionado.
- **Consumer GPU**: el modelo no cabe en GPUs de consumo (RTX 4090, etc.) debido a sus 1,1 billones de parametros totales y al tamano minimo del checkpoint MXFP4 (626 GB).
- **Opciones de despliegue**: SGLang y vLLM soportan Ergo desde el primer dia. Para inferencia o fine-tuning con Hugging Face Transformers se debe usar el checkpoint BF16 (Amazon-FMR/Ergo-bf16).
- **Latencia y throughput**: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada (precios por anunciar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Ergo** | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Hugging Face, Amazon Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | 0,0 | no disponible | no disponible |

La informacion disponible no detalla parametros, contexto ni licencia de los modelos comparativos; solo se reportan sus resultados en los benchmarks FMR-Bench. Ergo lidera en las tres metricas de FMR-Bench reportadas.

## Limitaciones y advertencias

- **Idioma**: el modelo solo declara soporte para ingles, lo que limita su uso en entornos multilingues o en castellano.
- **Sesgos**: no se proporciona informacion sobre sesgos conocidos en la model card; se recomienda evaluar en el caso de uso concreto.
- **Riesgo de alucinacion**: no se documenta en la informacion disponible; como modelo generativo de gran escala, es susceptible de alucinacion en tareas de codigo y texto.
- **Licencia**: la amazon-ergo-open-weight-license es una licencia "other" que puede imponer restricciones al uso comercial; es necesario revisar los terminos completos en el enlace de licencia antes de usarlo en produccion.
- **Requisitos de hardware**: el modelo no es desplegable en GPUs de consumo; requiere infraestructura multi-GPU de alta gama, lo que limita su adopcion en entornos con recursos reducidos.
- **Informe de seguridad pendiente**: el Ergo Frontier Model Safety Report aun no se ha publicado, por lo que las evaluaciones de seguridad no estan disponibles publicamente.
- **Contexto maximo de generacion**: aunque la ventana de contexto es de 1M tokens, la generacion maxima recomendada es de hasta 131.072 tokens (128K).
- **Datos de benchmarks incompletos**: los resultados comparativos con otros modelos solo cubren FMR-Bench; no hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Enlaces

- [Modelo en Hugging Face (MXFP4)](https://huggingface.co/Lmoore78/Ergo)
- [Modelo base BF16](https://huggingface.co/Amazon-FMR/Ergo-bf16)
- [Checkpoint MXFP4 (Amazon-FMR)](https://huggingface.co/Amazon-FMR/Ergo)
- [Checkpoint MXFP8](https://huggingface.co/Amazon-FMR/Ergo-mxfp8)
- [Licencia](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
- [Blog de lanzamiento](https://www.aboutamazon.com/amazon-ergo)
- [Model card en Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [Receta de vLLM](https://recipes.vllm.ai/Amazon-FMR/Ergo)
- [Cookbook de SGLang](https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo)
- [Amazon FMR en X](https://x.com/AmazonFMR)
