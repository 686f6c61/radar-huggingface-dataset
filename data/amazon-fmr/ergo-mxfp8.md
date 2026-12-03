# Amazon-FMR/Ergo-mxfp8

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon-FMR, orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, se posiciona como un modelo de pesos abiertos de primera linea para tareas de codigo de larga duracion, con una ventana de contexto de 1 millon de tokens. La version aqui descrita, `Ergo-mxfp8`, es la cuantizacion en MXFP8 del checkpoint base en BF16, lo que reduce el tamano de descarga de 2,22 TB a 1,17 TB manteniendo el formato de pesos safetensors y compatibilidad con `transformers`.

El modelo resuelve el problema de automatizar tareas de ingenieria de software complejas y de horizonte largo, donde los agentes deben mantener coherencia durante muchas iteraciones y sobre repositorios extensos. Su contexto de 1M tokens y su entrenamiento especifico en tareas SWE y de terminal lo diferencian de modelos generalistas del mismo orden de magnitud. Es relevante ahora porque Amazon lo distribuye tanto en pesos abiertos (via Hugging Face, en tres precisiones: MXFP4, MXFP8 y BF16) como en Amazon Bedrock como servicio gestionado, con precios publicados y soporte nativo en SGLang y vLLM desde el primer dia.

La licencia es propietaria (`amazon-ergo-open-weight-license`), no OSI, y el modelo solo declara soporte para ingles. La ficha se centra en la variante MXFP8, aunque se referencian las otras dos precisiones cuando aporta contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) sobre transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.139.373.801.216 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP8 (esta variante); el autor publica tambien MXFP4 y BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `amazon-ergo-open-weight-license` (licencia propia, no OSI) |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repo | 1167,3 GB (descarga MXFP8); MXFP4 626 GB; BF16 2,22 TB |
| Modelo base | `Amazon-FMR/Ergo-bf16` (relacion: quantized) |
| Pipeline | text-generation |
| Descargas / likes | 1088 / 35 |
| Fecha de creacion / actualizacion | 2026-11-27 / 2026-12-02 |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parametros totales y 55 mil millones activos por token, lo que implica un ratio de activacion de aproximadamente el 4,8 %. La model card no detalla el numero de expertos, la estrategia de enrutamiento (top-k), el tipo de atencion (full, sliding window, linear) ni la composicion exacta del dataset de entrenamiento. Tampoco se especifica el numero de tokens de preentrenamiento ni si se aplicaron fases de RLHF, DPO o RL con verificadores, aunque la orientacion a tareas agenticas y de codigo sugiere un post-entrenamiento especifico para SWE y uso de herramientas. La ventana de 1M tokens es la innovacion mas destacable a nivel de arquitectura junto con el diseno MoE de gran escala.

La variante MXFP8 es una cuantizacion del checkpoint BF16 (`Amazon-FMR/Ergo-bf16`) en formato microscaling FP8, que reduce a la mitad el peso en disco y memoria frente a BF16. El autor indica que para inferencia o fine-tuning con Hugging Face Transformers debe usarse el checkpoint BF16, lo que sugiere que la ruta recomendada para MXFP8 es SGLang o vLLM, ambos con soporte declarado desde el lanzamiento. No se han publicado detalles sobre decodificacion especulativa, atencion lineal ni otras optimizaciones internas.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento y resolucion de tareas de ingenieria de software de horizonte largo (agentes que operan durante muchas iteraciones).
- Generacion y edicion de codigo, incluyendo tareas de terminal y linea de comandos (Terminal-Bench 4.0).
- Flujos agenticos multi-paso con contexto de hasta 1M tokens, adecuado para repositorios completos y sesiones prolongadas.
- Capacidad declarada de "agentic workflows" y "long-running tasks" segun la model card.
- No se declara soporte de vision, audio ni tool calling/function calling explicito en la informacion disponible; la model card menciona agentes y uso de terminal, pero no detalla el protocolo de herramientas.
- Multilingue: solo ingles declarado.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede abordar tareas de reparacion y desarrollo sobre repositorios extensos gracias a su contexto de 1M tokens, manteniendo el estado del proyecto durante sesiones largas.
- Automatizacion de tareas de terminal y CI/CD: con resultados de 46,2 % en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines.
- Revision y mejora de calidad de codigo: la puntuacion de 32,1 en Code Quality (rubrica) lo hace util para revisiones automatizadas y refactorizaciones con criterios de estilo.
- Asistentes de desarrollo en IDE: integrable via SGLang o vLLM para autocompletado y generacion de parches en entornos de desarrollo, con latencia alta pero throughput elevado en Bedrock (mas de 400 tokens/s de salida).
- Migraciones y tareas de larga duracion: su rendimiento en Ultra Long Horizon (20,5) lo orienta a trabajos que requieren decenas de pasos sin perder el hilo.
- Evaluacion interna de codigo (FMR-Bench AI SWE): util como referencia para equipos que quieran comparar sus propios agentes contra un modelo de primera linea en tareas SWE reales.
- Procesamiento de bases de codigo completas: el contexto de 1M tokens permite analisis de repositorios enteros sin trocear, util para auditorias de seguridad o documentacion automatica.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (pass@1 salvo indicacion). La tabla original incluye mas benchmarks publicos de codigo agentico que no se han podido recuperar completos en la informacion disponible; se reproducen los datos disponibles.

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Ademas, el autor declara mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2200 tokens/s en vista previa limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP8 ocupa 1,17 TB en disco; en memoria requiere del orden de 1,2 TB o mas para pesos, mas overhead de KV cache. El contexto de 1M tokens implica una KV cache muy grande, por lo que el despliegue realista requiere multiples GPUs.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el volumen de pesos, se necesitan nodos multi-GPU de clase H100/H200/B200 o equivalente. No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional.
- Opciones de despliegue: SGLang y vLLM con soporte declarado desde el primer dia. Para Transformers se recomienda el checkpoint BF16. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: mas de 400 tokens/s de salida en Bedrock; modo Turbo hasta 2200 tokens/s (vista previa limitada). No se publican cifras de latencia ni throughput para despliegue propio.

## Comparativa con modelos similares

Comparativa con alternativas de la misma categoria (modelos de pesos abiertos de gran escala orientados a codigo y agentes), segun los datos de la model card. Los parametros de los competidores no estan disponibles en la informacion proporcionada.

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo (MXFP8) | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Hugging Face + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia propietaria `amazon-ergo-open-weight-license`: no es OSI; es imprescindible revisar los terminos antes de uso comercial, redistribucion o fine-tuning.
- Riesgo de alucinacion inherente a modelos generativos de gran escala; no se publican tasas de alucinacion ni evaluaciones de veracidad.
- No se detallan sesgos conocidos ni evaluaciones de sesgo en la informacion disponible.
- El contexto de 1M tokens implica costes de memoria y latencia elevados; el despliegue en hardware propio exige infraestructura multi-GPU de gama alta.
- La model card no especifica el protocolo de tool calling ni detalles de entrenamiento (tokens, composicion del dataset, RLHF/DPO), lo que limita la reproducibilidad.
- La variante MXFP8 no es la recomendada por el autor para Transformers; para esa ruta debe usarse BF16.
- La evaluacion de seguridad se remite a un informe aun no publicado ("forthcoming Ergo Frontier Model Safety Report").
- El modo Turbo (2200 tokens/s) esta en vista previa limitada y sin precios anunciados.

## Enlaces

- Modelo en Hugging Face (MXFP8): https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-mxfp8/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
