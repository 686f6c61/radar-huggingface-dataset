# gartha-otto1/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon y orientado a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo un coste de inferencia contenido gracias a su arquitectura dispersa. Su ventana de contexto alcanza el millon de tokens.

El modelo se distribuye bajo la licencia Amazon Ergo Open Weight License y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. Se publica en tres precisiones (MXFP4, MXFP8 y BF16), lo que permite ajustar el equilibrio entre calidad y requisitos de memoria.

La relevancia de Ergo radica en su enfoque especifico hacia tareas de ingenieria de software de horizonte largo, con resultados destacados en benchmarks como DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0, ademas de un rendimiento de mas de 400 tokens de salida por segundo en Bedrock. Esta ficha cubre el checkpoint BF16 alojado en el repositorio `gartha-otto1/Ergo-bf16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalles internos no disponibles) |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (checkpoint BF16); repositorios MXFP4 y MXFP8 separados |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales de los cuales se activan 55.000 millones por token. La model card no detalla el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica el volumen de tokens de preentrenamiento ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica mas destacable documentada es la ventana de contexto de un millon de tokens, orientada a tareas de ingenieria de software de horizonte largo (modificacion de repositorios extensos, ejecucion de terminal, razonamiento multi-paso sostenido). El modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, cuyo informe de seguridad se anuncia como proximo. No se dispone de informacion sobre tecnicas de atencion lineal, decodificacion especulativa u otras optimizaciones internas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de codigo de horizonte largo y multi-paso.
- Codificacion agentica: interaccion con terminal, ejecucion de comandos y flujos de trabajo autonomos (Terminal-Bench 4.0, DeepSWE).
- Razonamiento de horizonte ultra largo (benchmark Ultra Long Horizon).
- Calidad de codigo evaluada mediante rubrica (Code Quality).
- Soporte de contexto de hasta 1.000.000 tokens para repositorios y conversaciones extensas.
- Capacidades multilingues limitadas al ingles segun los metadatos del modelo.
- No se documenta en la informacion disponible soporte explicito de tool calling, vision, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Refactorizacion de repositorios extensos: gracias a su contexto de 1M tokens, el modelo puede cargar grandes porciones de una base de codigo y aplicar cambios coherentes entre multiples ficheros en una sola sesion.
- Agentes de ingenieria autonomos: integrado en pipelines que ejecutan comandos de terminal, interpretan la salida y corrigen errores de forma iterativa, adecuado por sus resultados en Terminal-Bench 4.0.
- Revision de codigo automatizada en CI/CD: el modelo puede analizar diffs y proponer correcciones con criterios de calidad medidos en FMR-Bench Code Quality.
- Migraciones tecnicas de larga duracion: tareas que requieren mantener estado a lo largo de muchas interacciones se benefician del horizonte largo evaluado en Ultra Long Horizon.
- Asistencia a desarrolladores en IDE: generacion y explicacion de codigo en ingles con baja latencia gracias a los 55.000 millones de parametros activos y al throughput de Bedrock.
- Automatizacion de tareas de mantenimiento: actualizacion de dependencias, correccion de tests fallidos y generacion de parches en flujos desatendidos.
- Despliegue self-hosted para equipos con requisitos de privacidad: mediante SGLang o vLLM con los checkpoints MXFP4/MXFP8 para reducir huella de memoria.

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

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se ofrecen para Ergo en la informacion disponible; el resto de comparativas publicas no incluye cifras para esos benchmarks.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 2,22 TB de pesos, por lo que la inferencia requiere multiples GPU de alta capacidad (por ejemplo, 8x H100 80 GB o superior) o particionado en varios nodos.
- Version MXFP8: descarga de 1,17 TB, adecuada para nodos con agregados de memoria en torno a 1,5 TB.
- Version MXFP4: descarga de 626 GB, la opcion mas accesible para despliegues multi-GPU con menor presupuesto de memoria.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU profesional.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Transformers para inferencia y fine-tuning usando el checkpoint BF16.
- Throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada.
- Latencia y throughput en hardware propio: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 mM activos | 1M | 65,4 | Amazon Ergo Open Weight License | Bedrock, HF (MXFP4/MXFP8/BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparables no aparecen en la informacion proporcionada; solo se dispone de sus puntuaciones en los benchmarks publicados por Amazon.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado principalmente en ingles puede presentar sesgos culturales y linguisticos propios de esa distribucion.
- Riesgo de alucinacion: no cuantificado; en tareas de codigo puede generar APIs o funciones inexistentes, por lo que se recomienda validacion automatica en produccion.
- Limitacion idiomatica: los metadatos solo declaran soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la Amazon Ergo Open Weight License es una licencia "other" con terminos propios; es imprescindible revisar el fichero LICENSE.md antes de cualquier uso comercial.
- Requisitos de infraestructura muy elevados: incluso la version MXFP4 (626 GB) exige despliegues multi-GPU, lo que limita su adopcion a organizaciones con recursos considerables.
- Los benchmarks FMR-Bench son internos de Amazon y no verificables de forma independiente; las comparativas con modelos de terceros solo cubren esos benchmarks propietarios.
- El informe de seguridad del Frontier Model Safety Framework se anuncia como pendiente de publicacion en el momento de la model card.
- Los datos de fecha del repositorio (creacion en diciembre de 2026) deben tratarse con cautela segun la fuente.

## Enlaces

- Repositorio BF16 en Hugging Face: https://huggingface.co/gartha-otto1/Ergo-bf16
- Repositorio BF16 original de Amazon: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
