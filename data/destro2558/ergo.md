# Destro2558/Ergo

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos orientado a tareas complejas y de larga duracion, con una ventana de contexto de 1.048.576 tokens (1M).

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Su enfoque principal es la resolucion de tareas de ingenieria de software de horizonte largo, con resultados destacados en benchmarks como DeepSWE (74,2%), FrontierSWE v2 (31,5%) y Terminal-Bench 4.0 (46,2%).

La relevancia de Ergo radica en su combinacion de contexto extremadamente largo, velocidad de inferencia elevada (mas de 400 tokens de salida por segundo en Bedrock) y un rendimiento en tareas de codigo que supera a modelos comparables de pesos abiertos. La ficha que sigue se basa en la informacion disponible en la model card del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un modelo de arquitectura mixture-of-experts con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token. La model card no detalla la composicion exacta de los expertos, el numero de capas ni los mecanismos de atencion empleados. El modelo esta disenado para tareas de horizonte largo, lo que se refleja en su ventana de contexto de 1M tokens y en su rendimiento en benchmarks como Ultra Long Horizon (20,5% pass@1).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Los checkpoints disponibles incluyen versiones en MXFP4, MXFP8 y BF16, lo que facilita el despliegue en distintos entornos de hardware.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Razonamiento y resolucion de tareas de ingenieria de software de horizonte largo.
- Generacion y edicion de codigo, con resultados destacados en benchmarks de SWE.
- Capacidades agenticas y de razonamiento multi-paso para tareas complejas.
- Soporte de tool calling y function calling (implicito en el tag `endpoints_compatible` y en el enfoque agentico del modelo).
- Capacidad de operar en entornos de terminal y ejecucion de comandos (Terminal-Bench 4.0).
- Modo de alta velocidad (Turbo mode) con hasta 2.200 tokens de salida por segundo en Bedrock, en preview limitada.
- Idioma: ingles unicamente.

## Casos de uso

- **Ingenieria de software automatizada**: el modelo puede abordar tareas de reparacion y generacion de codigo en repositorios reales, con un 74,2% en DeepSWE y un 65,4% en FMR-Bench AI SWE, lo que lo hace adecuado para pipelines de CI/CD que requieran resolucion autonoma de issues.
- **Agentes de terminal**: con un 46,2% en Terminal-Bench 4.0, Ergo puede operar en entornos de linea de comandos para tareas de administracion, depuracion y automatizacion de flujos de trabajo tecnicos.
- **Tareas de horizonte largo**: su contexto de 1M tokens y su 20,5% en Ultra Long Horizon lo hacen adecuado para proyectos que requieran mantener estado y coherencia durante miles de pasos de razonamiento.
- **Atencion al cliente tecnica**: la ventana de contexto de 1M tokens permite gestionar conversaciones multi-turno con historiales extensos y documentacion de referencia adjunta.
- **Generacion de codigo en produccion**: la integracion con SGLang y vLLM, junto con el soporte de tool calling, permite desplegarlo en pipelines de generacion y revision de codigo a escala.
- **Analisis de repositorios completos**: la capacidad de procesar hasta 1M tokens permite cargar bases de codigo extensas para tareas de refactorizacion, auditoria o documentacion automatica.
- **Despliegue en Bedrock con retencion cero**: para organizaciones que requieran que los prompts y salidas no se almacenen ni se usen para entrenamiento, con acceso via AWS Nitro System.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de benchmarks comparativos provienen de la model card. Las celdas marcadas como "no disponible" no aparecen en la informacion proporcionada. Los benchmarks FMR-Bench son internos de Amazon. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el checkpoint MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB. La inferencia requiere memoria suficiente para alojar el checkpoint completo o el subconjunto de expertos activos, segun la estrategia de offloading.
- **GPU recomendadas**: para el checkpoint MXFP4 se requiere un nodo multi-GPU de alta gama (varias A100 80GB o H100 80GB). El BF16 requiere aproximadamente 2,22 TB de memoria agregada, lo que implica multiples nodos o GPUs de gran capacidad.
- **Consumer GPU**: el modelo no cabe en GPUs de consumo (RTX 4090, 24 GB) en ninguna de sus cuantizaciones publicadas.
- **Opciones de despliegue**: SGLang y vLLM soportan Ergo desde el primer dia. Para inferencia o fine-tuning con Hugging Face Transformers se debe usar el checkpoint BF16. Tambien esta disponible en Amazon Bedrock.
- **Latencia y throughput**: mas de 400 tokens de salida por segundo en Amazon Bedrock; el Turbo mode alcanza 2.200 tokens por segundo en preview limitada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo | 1,1 billones | 55 mil millones | 1M | amazon-ergo-open-weight-license | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye comparaciones de rendimiento con Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra, pero no proporciona sus especificaciones tecnicas (parametros, contexto, licencia). No se dispone de informacion suficiente para una comparativa tecnica completa.

## Limitaciones y advertencias

- **Idioma**: el modelo solo soporta ingles, lo que limita su uso en entornos multilingues o en castellano.
- **Licencia**: la amazon-ergo-open-weight-license es una licencia "other" que debe revisarse antes de cualquier uso comercial; no es una licencia open source estandar.
- **Sesgos**: no se ha publicado informacion sobre sesgos conocidos en la model card.
- **Alucinacion**: no se han publicado tasas de alucinacion ni evaluaciones especificas de fidelidad factual.
- **Contexto**: aunque la ventana es de 1M tokens, no se especifica el rendimiento real en tareas de recuperacion en contextos extremadamente largos.
- **Hardware**: el modelo requiere infraestructura de alta gama (multi-GPU) para despliegue propio, lo que excluye su uso en hardware de consumo.
- **Seguridad**: el informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion, por lo que las evaluaciones de seguridad no estan disponibles publicamente.
- **Datos de entrenamiento**: no se detalla la composicion del dataset ni el numero de tokens, lo que dificulta evaluar posibles sesgos o limitaciones de dominio.

## Enlaces

- [Modelo en Hugging Face (MXFP4)](https://huggingface.co/Destro2558/Ergo)
- [Modelo base en Hugging Face (BF16)](https://huggingface.co/Amazon-FMR/Ergo-bf16)
- [Version MXFP8](https://huggingface.co/Amazon-FMR/Ergo-mxfp8)
- [Blog de lanzamiento](https://www.aboutamazon.com/amazon-ergo)
- [Model card en Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [Licencia](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md)
- [Receta de vLLM](https://recipes.vllm.ai/Amazon-FMR/Ergo)
- [Cookbook de SGLang](https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo)
- [Cuenta de X de Amazon FMR](https://x.com/AmazonFMR)
