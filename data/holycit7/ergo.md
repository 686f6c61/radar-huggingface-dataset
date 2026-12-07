# Holycit7/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, el modelo apunta a tareas complejas y de larga duracion manteniendo un coste computacional por token relativamente bajo gracias a su arquitectura dispersa. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la categoria de modelos de contexto extendido.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La version aqui referenciada (Holycit7/Ergo) es una cuantizacion MXFP4 de 8 bits derivada del checkpoint BF16 oficial (Amazon-FMR/Ergo-bf16), con un tamano de repositorio de 626,1 GB.

Su relevancia radica en la combinacion de un contexto de 1M tokens con un rendimiento declarado superior a 400 tokens de salida por segundo en Bedrock, lo que lo posiciona para tareas de agente autonomo prolongado, refactorizacion de bases de codigo extensas y automatizacion de ingenieria de software a gran escala. La licencia es la Amazon Ergo Open Weight License, de tipo "other", lo que exige revisar sus terminos antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que implica un ratio de activacion de aproximadamente el 5 % del total. La model card no detalla el numero de capas, el numero de expertos por capa ni el mecanismo de enrutamiento. Tampoco se especifica la composicion del dataset de entrenamiento, el numero de tokens procesados, ni si se emplearon tecnicas de RLHF, DPO u otras etapas de alineacion posteriores al preentrenamiento.

La innovacion tecnica mas destacable documentada es la ventana de contexto de 1M tokens combinada con un regimen de decodificacion de alto throughput (mas de 400 tokens por segundo en Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en preview limitada). El modelo se ofrece en tres precisiones (MXFP4, MXFP8 y BF16) y cuenta con soporte nativo en SGLang y vLLM desde el lanzamiento. Los parametros de muestreo recomendados son temperature 1.0, top_p 0.99 y max_tokens de hasta 131.072 (128K).

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parcheo de repositorios y trabajo sobre bases de codigo extensas.
- Flujos agenticos de larga duracion: la ventana de 1M tokens permite mantener estado de tareas prolongadas sin truncamiento.
- Ejecucion de tareas en terminal y entornos de linea de comandos (evaluado en Terminal-Bench 4.0).
- Razonamiento multi-paso orientado a agentes autonomos.
- Capacidades de coding evaluadas en benchmarks especificos de SWE (DeepSWE, FrontierSWE v2, FMR-Bench AI SWE).
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.
- No se documenta soporte de vision, audio ni otras modalidades.
- No se documenta un modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Agente autonomo de ingenieria de software: el modelo puede abordar tareas de reparacion y desarrollo sobre repositorios completos gracias a su contexto de 1M tokens, manteniendo el estado de la tarea a lo largo de ejecuciones prolongadas y obteniendo 74,2 % en DeepSWE y 31,5 % en FrontierSWE v2.
- Refactorizacion de bases de codigo grandes: con 1M tokens de contexto puede cargar modulos completos o multiples ficheros relacionados y aplicar cambios coherentes sin perder referencias cruzadas.
- Automatizacion de tareas en terminal: su rendimiento de 46,2 % en Terminal-Bench 4.0 lo hace adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa.
- Generacion de codigo en pipelines de CI/CD: integrable mediante SGLang o vLLM para tareas de generacion y revision de parches, con throughput superior a 400 tokens por segundo en Bedrock.
- Asistente de desarrollo en IDE o plataforma interna: la combinacion de contexto largo y velocidad permite sugerencias sobre ficheros extensos y conversaciones de depuracion multi-turno.
- Evaluacion y auditoria de codigo a gran escala: puede procesar repositorios enteros en una sola pasada para detectar patrones, inconsistencias o riesgos, aprovechando la ventana de 1M tokens.
- Despliegue en Bedrock con retencion cero de datos: para organizaciones que requieren que los prompts y salidas no se almacenen ni se usen para entrenamiento, con precio de 1 USD por millon de tokens de entrada y 3 USD por millon de salida.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubric score) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco; la inferencia requiere al menos esa cantidad de memoria agregada, distribuida entre varias GPU. El checkpoint MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Por el volumen de pesos, el despliegue requiere nodos multi-GPU de clase数据中心 (A100, H100 o superiores) o instancias en la nube; no cabe en GPU de consumo.
- GPU de consumo: no es viable en tarjetas consumer (RTX 4090, etc.) por el tamano del modelo.
- Opciones de despliegue: SGLang y vLLM con soporte nativo; Hugging Face Transformers para inferencia y fine-tuning usando el checkpoint BF16 (Amazon-FMR/Ergo-bf16); Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo con 2.200 tokens por segundo en preview limitada. No se documentan cifras de latencia para despliegue en hardware propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | Amazon Ergo Open Weight License | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada; la comparativa se limita a los resultados de benchmark publicados en la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- No se detallan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan tasas especificas.
- La licencia Amazon Ergo Open Weight License es de tipo "other"; es imprescindible revisar sus terminos antes de cualquier uso comercial.
- El modelo no cabe en hardware de consumo; el despliegue propio exige infraestructura multi-GPU significativa (626 GB en MXFP4).
- No se documenta soporte explicito de tool calling, vision ni audio.
- Los benchmarks FMR-Bench son internos de Amazon, lo que limita la comparabilidad externa.
- El repositorio Holycit7/Ergo es una cuantizacion de terceros (0 descargas, 0 likes en el momento de la consulta); para produccion conviene partir de los checkpoints oficiales de Amazon-FMR.
- No se especifican datos de entrenamiento, alineacion ni evaluaciones de seguridad mas alla de la referencia al marco de seguridad de Amazon.

## Enlaces

- Modelo en Hugging Face (cuantizacion MXFP4 de terceros): https://huggingface.co/Holycit7/Ergo
- Checkpoint oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint oficial MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint oficial BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
