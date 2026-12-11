# Mykel26/Ergo-bf16-respaldo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, se posiciona como un modelo de pesos abiertos de gama frontier orientado a tareas de codigo de larga duracion. Su ventana de contexto alcanza 1 millon de tokens, lo que permite manejar repositorios completos y sesiones agenticas extensas sin truncamiento.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La variante BF16 que nos ocupa ocupa 2,22 TB en disco, mientras que la MXFP4 se reduce a 626 GB, facilitando su adopcion en infraestructuras con recursos limitados.

Su relevancia actual radica en la combinacion de un contexto de 1M tokens con un rendimiento destacado en benchmarks de ingenieria de software agentica (74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0) y una velocidad de mas de 400 tokens de salida por segundo en Bedrock. La licencia es la Amazon Ergo Open Weight License, que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (via transformers); checkpoints MXFP4, MXFP8 y BF16 |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura de mezcla de expertos (MoE). De los 1,1 billones de parametros totales, solo 55 mil millones se activan por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso del mismo tamano. La ventana de contexto de 1 millon de tokens esta pensada para tareas de ingenieria de software que requieren manejar repositorios completos, historiales de terminal y trazas de agentes a lo largo de multiples pasos.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de atencion (como atencion lineal o decodificacion especulativa) mas alla de las menciones a SGLang y vLLM como motores de inferencia compatibles desde el primer dia. El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, cuyo informe de seguridad se anuncia como proximo.

## Capacidades

- Generacion de texto y codigo en ingles, con enfasis en tareas de ingenieria de software.
- Razonamiento agentico multi-paso para tareas de larga duracion (long-horizon).
- Ejecucion de tareas en terminal y entornos de linea de comandos (Terminal-Bench 4.0).
- Resolucion de problemas de software sobre repositorios reales (DeepSWE, FrontierSWE v2).
- Generacion de codigo de calidad evaluada mediante rubrica (Code Quality).
- Contexto de 1M tokens para sesiones agenticas y analisis de codebases extensos.
- Compatibilidad con tool calling y function calling segun los tags del modelo (conversational, coding).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion de bugs y refactorizacion sobre repositorios completos gracias a su contexto de 1M tokens, manteniendo el estado del repositorio y el historial de cambios en una sola ventana.
- Automatizacion de operaciones en terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell de forma iterativa.
- Revision de codigo en pipelines de CI/CD: puede integrarse como paso de revision automatica que analiza diffs, detecta regresiones y sugiere correcciones con contexto del repositorio completo.
- Migracion y modernizacion de codebases: su ventana de 1M tokens permite procesar modulos enteros y planificar refactorizaciones multi-archivo con coherencia entre ficheros.
- Asistente de desarrollo en IDE: con mas de 400 tokens por segundo en Bedrock, ofrece completado y generacion de codigo con latencia baja para interaccion en tiempo real.
- Tareas agenticas de larga duracion: el 20,5% en Ultra Long Horizon (FMR-Bench) lo hace apto para flujos que requieren decenas de pasos encadenados con planificacion y ejecucion sostenidas.
- Despliegue on-premise con SGLang o vLLM: la variante MXFP4 (626 GB) permite servir el modelo en infraestructura propia con GPUs de alta gama, manteniendo control sobre los datos.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo proporciona comparativas completas para los benchmarks internos FMR-Bench; para DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 unicamente se publican los resultados de Ergo.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante BF16 requiere aproximadamente 2,22 TB de almacenamiento y un volumen de VRAM del mismo orden para pesos en memoria; MXFP8 ronda 1,17 TB y MXFP4 unos 626 GB.
- GPU recomendadas: para MXFP4 se necesitan multiples aceleradores de alta gama (H100, H200, B200 o equivalentes) distribuidos en varios nodos; BF16 exige un cluster mayor.
- No cabe en GPUs de consumo (RTX 4090, 5090) ni en configuraciones de una sola GPU profesional.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; transformers para inferencia y fine-tuning con el checkpoint BF16; Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada, con precios pendientes de anuncio.
- Precio en Bedrock: 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 MM activos | 1M | 74,2 | Amazon Ergo Open Weight License | Bedrock, HF (MXFP4/MXFP8/BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card incluye a Kimi K3.1 Pro, GLM 5.3, Mistral Large 4, Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra como comparadores en benchmarks internos, pero no detalla sus especificaciones de parametros, contexto ni licencia. Para los benchmarks publicos (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0) no se ofrecen resultados de los competidores.

## Limitaciones y advertencias

- Idioma: la model card solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Licencia: la Amazon Ergo Open Weight License es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad factual en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo en la model card; el informe de seguridad (Ergo Frontier Model Safety Report) se anuncia como proximo.
- Requisitos de infraestructura: el despliegue on-premise exige clusters multi-GPU de gama alta; no es viable en hardware de consumo.
- Benchmarks internos: parte de las comparativas provienen de FMR-Bench, un benchmark interno de Amazon, lo que limita la verificacion independiente.
- Idiomas y contexto: aunque el contexto es de 1M tokens, el rendimiento efectivo en ventanas muy largas no esta cuantificado en la informacion disponible.
- Disponibilidad del checkpoint: el repositorio Mykel26/Ergo-bf16-respaldo es una copia de respaldo con 0 descargas; conviene usar los repositorios oficiales de Amazon-FMR.

## Enlaces

- Repositorio Hugging Face (respaldo): https://huggingface.co/Mykel26/Ergo-bf16-respaldo
- Checkpoint BF16 oficial: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
