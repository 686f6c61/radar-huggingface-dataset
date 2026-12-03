# Amaro-peter/Ergo

## Resumen

Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el sello Amazon-FMR) y orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, se posiciona como un modelo de pesos abiertos de gama alta pensado para tareas complejas y de larga duracion, con una ventana de contexto de 1 millon de tokens.

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y esta integrado desde su lanzamiento en SGLang y vLLM, ademas de estar disponible como servicio gestionado en Amazon Bedrock. Su propuesta de valor combina rendimiento en benchmarks de codigo agentico con velocidad de inferencia (mas de 400 tokens de salida por segundo en Bedrock) y un esquema de precios por token.

La relevancia actual de Ergo radica en su enfoque explicito hacia tareas de ingenieria de software de horizonte largo, un terreno donde los modelos abiertos han ido ganando terreno frente a las APIs propietarias. La ficha que sigue se basa en la informacion publicada en Hugging Face y en la model card del autor; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (8-bit, mxfp4), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (repositorios MXFP4, MXFP8 y BF16) |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura mixture-of-experts: de los 1,1 billones de parametros totales, solo 55 mil millones se activan por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La ventana de contexto alcanza 1 millon de tokens, una cifra orientada a tareas agenticas que requieren mantener en memoria grandes bases de codigo, historiales de terminal o trazas de ejecucion prolongadas.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones de decodificacion (por ejemplo, decodificacion especulativa) mas alla de la mencion a un "modo Turbo" en Bedrock que alcanza 2.200 tokens de salida por segundo en previsualizacion limitada. El modelo ha sido evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, cuyo informe de seguridad se anuncia como proximo. Toda esta informacion de entrenamiento debe considerarse no disponible a partir de las fuentes consultadas.

## Capacidades

- Generacion de texto y codigo orientada a ingenieria de software: resolucion de tareas de programacion reales, con resultados destacados en benchmarks como DeepSWE y FMR-Bench AI SWE.
- Razonamiento agentico multi-paso: disenado para tareas largas y de multiples interacciones (horizonte largo), incluyendo el benchmark Ultra Long Horizon.
- Uso en entornos de terminal y herramientas de linea de comandos (Terminal-Bench 4.0).
- Calidad de codigo evaluada mediante rubricas (Code Quality, puntuacion de rubrica).
- Soporte de contexto largo: hasta 1 millon de tokens para mantener estado en flujos agenticos prolongados.
- Capacidades conversacionales (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (`endpoints_compatible`) y con los motores SGLang y vLLM.
- Idioma: exclusivamente ingles segun los metadatos; no se documentan capacidades multilingues adicionales.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede mantener el estado de una tarea de refactorizacion o correccion de bugs a lo largo de muchas iteraciones gracias a su contexto de 1 millon de tokens y a su rendimiento en benchmarks de horizonte largo (Ultra Long Horizon, 20,5 pass@1).
- Automatizacion de tareas en terminal: integrado en pipelines que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa, aprovechando su puntuacion en Terminal-Bench 4.0 (46,2).
- Revision y mejora de calidad de codigo: uso en herramientas de analisis estatico asistido que evaluan estilo, mantenibilidad y correccion, respaldado por su puntuacion en Code Quality (32,1 en rubrica).
- Migraciones de bases de codigo grandes: la ventana de 1M tokens permite cargar modulos completos o repositorios extensos en una sola pasada para tareas de traduccion entre lenguajes o actualizacion de dependencias.
- Asistencia en CI/CD: el modelo puede integrarse via vLLM o SGLang en pipelines internos para generar parches, tests o documentacion a partir de errores de build, con coste controlado por su naturaleza MoE (55B activos).
- Despliegue gestionado en produccion: a traves de Amazon Bedrock a 1 USD por millon de tokens de entrada y 3 USD por millon de salida, con retencion cero de datos, adecuado para equipos que no quieren operar infraestructura propia.
- Investigacion en agentes de codigo: su condicion de pesos abiertos permite experimentar con tecnicas de prompting, herramientas y evaluacion en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los resultados de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 se citan en la seccion de highlights de la model card sin comparativa completa en la informacion disponible. No se han publicado resultados de MMLU, HumanEval o GSM8K en las fuentes consultadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio MXFP4 ocupa 626 GB, por lo que se necesita al menos ese volumen de memoria agregada; MXFP8 requiere 1,17 TB y BF16 2,22 TB.
- No cabe en ninguna GPU de consumo (RTX 4090, 24 GB) ni en configuraciones multi-GPU de gama consumer realistas; requiere nodos de clase servidor.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible, pero el orden de magnitud (cientos de GB a mas de 2 TB) implica multiples aceleradores de datacenter (A100, H100 o equivalentes) con agregacion de memoria.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; tambien disponible como servicio en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en previsualizacion limitada, con precios por anunciar. No se publican cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ergo | 1,1 B totales / 55 B activos (MoE) | 1M tokens | amazon-ergo-open-weight-license | Pesos abiertos (MXFP4, MXFP8, BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible |

Los modelos comparados aparecen unicamente como referencias en la tabla de benchmarks de la model card; la informacion disponible no incluye sus especificaciones tecnicas, licencias ni canales de distribucion. En los tres benchmarks internos de FMR-Bench, Ergo supera a todos los comparadores listados.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; su uso en castellano u otros idiomas no esta garantizado ni documentado.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni evaluaciones especificas de factualidad; en tareas de codigo, la generacion de APIs o funciones inexistentes sigue siendo un riesgo a validar con tests.
- Sesgos: no se publica informacion sobre sesgos conocidos en la model card consultada.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; es imprescindible revisar el texto completo antes de cualquier uso comercial o redistribucion.
- Requisitos de infraestructura: el despliegue propio exige cientos de GB de memoria (626 GB en MXFP4), lo que limita su uso a organizaciones con infraestructura de datacenter.
- Benchmarks internos: FMR-Bench es un benchmark propio de Amazon, por lo que sus resultados deben interpretarse con cautela y complementarse con evaluaciones independientes.
- Seguridad: el informe de seguridad (Ergo Frontier Model Safety Report) se anuncia como proximo y no estaba disponible en el momento de redactar esta ficha.
- Datos de entrenamiento no disponibles: sin informacion sobre composicion del dataset, numero de tokens o tecnicas de alineacion, no es posible evaluar riesgos de contaminacion de benchmarks.

## Enlaces

- Repositorio Hugging Face (MXFP4): https://huggingface.co/Amaro-peter/Ergo
- Repositorio oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Repositorio BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
