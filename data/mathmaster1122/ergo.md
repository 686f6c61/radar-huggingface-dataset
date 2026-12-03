# mathmaster1122/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon Frontier Model Research (FMR), disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, Ergo se posiciona como un modelo de pesos abiertos de frontera orientado a tareas complejas y de larga duracion, priorizando velocidad y eficiencia de coste. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo habilita para razonamiento multi-paso sobre bases de codigo extensas.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y esta disponible tanto en Amazon Bedrock como para despliegue propio mediante SGLang y vLLM. La version aqui catalogada (mathmaster1122/Ergo) es una cuantizacion de 8 bits en formato MXFP4 del checkpoint base Amazon-FMR/Ergo-bf16.

Su relevancia actual radica en que combina un contexto de 1M tokens con un rendimiento destacado en benchmarks de ingenieria de software agentica (74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0) y velocidades de mas de 400 tokens de salida por segundo en Bedrock, lo que lo convierte en una opcion competitiva frente a otros modelos abiertos de gran escala para automatizacion de tareas de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16; esta ficha: 8-bit MXFP4 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura mixture-of-experts de 1,1 billones de parametros totales, de los cuales 55.000 millones se activan por token. Esta relacion de activacion (aproximadamente el 5% del total) es la que permite combinar capacidad de parametros masiva con un coste de inferencia contenido. El modelo esta optimizado para tareas de ingenieria de software y flujos agenticos de larga duracion, con una ventana de contexto de 1M tokens que soporta razonamiento sobre repositorios completos y sesiones multi-paso extendidas.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, segun indica la model card. Se recomienda el checkpoint BF16 (Amazon-FMR/Ergo-bf16) para inferencia o ajuste fino con Hugging Face Transformers, y SGLang y vLLM ofrecen soporte desde el primer dia.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, parcheo y trabajo sobre bases de codigo extensas (74,2% en DeepSWE, 31,5% en FrontierSWE v2).
- Razonamiento agentico de largo horizonte: 20,5% en Ultra Long Horizon y 46,2% en Terminal-Bench 4.0.
- Calidad de codigo evaluada con rubrica (32,1 en Code Quality).
- Flujos de trabajo agenticos multi-paso disenados para tareas complejas y de larga duracion.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Automatizacion de ingenieria de software: el modelo puede recibir un repositorio completo dentro de su ventana de 1M tokens y generar parches o refactorizaciones coherentes con el contexto global del proyecto, gracias a su alto rendimiento en DeepSWE y FMR-Bench AI SWE.
- Agentes de terminal y operaciones: con un 46,2% en Terminal-Bench 4.0, Ergo es adecuado para agentes que ejecutan comandos, diagnostican fallos y resuelven tareas de sistema en entornos controlados.
- Revision de codigo a gran escala: su contexto de 1M tokens permite analizar diffs extensos y multiples ficheros simultaneamente, detectando inconsistencias que modelos con ventanas menores no pueden correlacionar.
- Tareas de larga duracion (long-horizon): el 20,5% en Ultra Long Horizon lo hace apropiado para pipelines agenticos que requieren decenas de pasos de razonamiento sin perder el hilo, como migraciones de codigo o auditorias de seguridad.
- Generacion de codigo en produccion: su velocidad de mas de 400 tokens por segundo en Bedrock y el soporte en vLLM y SGLang permiten integrarlo en pipelines de CI/CD para generacion y validacion automatizada de codigo.
- Asistentes de desarrollo integrados en IDE: la combinacion de contexto largo y baja latencia permite sugerencias contextualizadas sobre proyectos grandes sin truncar informacion relevante.
- Despliegue en infraestructura propia con SGLang o vLLM para equipos que requieren retencion cero de datos y control total sobre el entorno de inferencia.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 provienen de los highlights de la model card; la tabla comparativa completa solo incluye FMR-Bench, Ultra Long Horizon y Code Quality. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB, por lo que la inferencia requiere al menos esa cantidad de memoria agregada; el MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- GPU recomendadas: se requiere un despliegue multi-GPU de clase datacenter (H100, H200, B200 o A100 de 80 GB en configuracion multiple). No cabe en GPUs de consumo.
- Cabe en consumer GPU: no. El modelo de 1,1 billones de parametros, incluso en MXFP4, excede con mucho la VRAM de cualquier GPU de consumo (RTX 4090, 5090, etc.).
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y ajuste fino usando el checkpoint BF16. Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.
- Parametros de muestreo recomendados: temperature 1,0, top_p 0,99, max_tokens hasta 131.072.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |

Ergo lidera la comparativa en los tres benchmarks reportados frente a Kimi K3.1 Pro, GLM 5.3 y Mistral Large 4. No se dispone de datos de parametros, contexto ni licencia de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion en la informacion disponible.
- Sesgos: no se documentan sesgos conocidos en la model card; la evaluacion de seguridad se remite al futuro Ergo Frontier Model Safety Report, aun no publicado.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Requisitos de hardware: el despliegue propio exige infraestructura multi-GPU de clase datacenter (626 GB minimo en MXFP4), lo que limita su uso a organizaciones con capacidad de computo significativa.
- Contexto efectivo: aunque la ventana es de 1M tokens, no se documenta el rendimiento degradado a longitudes cercanas al maximo.
- Tool calling: no se confirma explicitamente el soporte de function calling en la informacion disponible, pese a la orientacion agentica del modelo.
- Esta ficha corresponde a una cuantizacion de terceros (mathmaster1122/Ergo, 8-bit MXFP4) del checkpoint oficial; para produccion se recomienda usar los repositorios oficiales de Amazon-FMR.

## Enlaces

- Modelo en Hugging Face (esta ficha): https://huggingface.co/mathmaster1122/Ergo
- Checkpoint base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
