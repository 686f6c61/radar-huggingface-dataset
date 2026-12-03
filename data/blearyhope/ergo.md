# blearyhope/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (bajo el sello Amazon-FMR) y orientado específicamente a ingeniería de software y flujos de trabajo agénticos. Cuenta con 1,1 billones de parámetros totales, de los cuales 55.000 millones están activos por token, y una ventana de contexto de 1 millón de tokens. Su propuesta de valor es resolver tareas de programación complejas y de larga duración manteniendo un coste y una latencia bajos gracias a la activación dispersa.

El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y está disponible tanto en Amazon Bedrock como para despliegue propio mediante SGLang y vLLM. La ficha que nos ocupa (blearyhope/Ergo) es una cuantización en 8 bits (mxfp4/8-bit) derivada del checkpoint BF16 oficial Amazon-FMR/Ergo-bf16.

Su relevancia actual radica en que combina un contexto extremadamente largo con un rendimiento puntero en benchmarks de ingeniería de software agéntica, un nicho donde hasta ahora los modelos abiertos quedaban por detrás de los propietarios. La licencia es la Amazon Ergo Open Weight License, que no es una licencia de código abierto estándar y debe revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones por token |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16; esta ficha concreta en 8-bit (mxfp4) |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (licencia de pesos abiertos de Amazon, no OSI) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parámetros totales y 55.000 millones activos por token, lo que implica una ratio de activación de aproximadamente el 5 %. Esta dispersión es la que permite que, pese al tamaño, el modelo sea desplegable en infraestructura razonable y alcance velocidades de generación altas. La ventana de contexto alcanza 1 millón de tokens, pensada para tareas de ingeniería que requieren manejar repositorios completos, trazas largas o sesiones agénticas prolongadas.

No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones de atención (lineal, decodificación especulativa u otras). Lo que sí se documenta es que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad específico anunciado pero no incluido en esta ficha. El checkpoint base es Amazon-FMR/Ergo-bf16 y esta variante es una cuantización del mismo.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1 millón de tokens.
- Ingeniería de software: escritura, revisión y depuración de código en tareas de largo horizonte.
- Razonamiento agéntico multi-paso, incluyendo planificación y ejecución de tareas encadenadas.
- Ejecución en terminal y entornos de línea de comandos (evaluado en Terminal-Bench 4.0).
- Flujos de trabajo de larga duración (evaluado en Ultra Long Horizon y FrontierSWE v2).
- Soporte de tool calling y function calling: la model card menciona endpoints compatibles y despliegue en SGLang y vLLM, si bien no detalla el esquema exacto de herramientas.
- Capacidades multilingües limitadas al inglés según el campo `language`.
- Modo de alta velocidad ("Turbo mode", hasta 2.200 tokens de salida por segundo) disponible en vista previa limitada en Bedrock.
- No se documentan capacidades de visión ni de audio.

## Casos de uso

- Agentes de ingeniería de software autónomos: el modelo puede abordar tareas de reparación de bugs y refactorización sobre repositorios completos gracias a su contexto de 1 millón de tokens y a su rendimiento en DeepSWE (74,2 %) y FrontierSWE v2 (31,5 %).
- Automatización de terminal y CI/CD: con 46,2 % en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en pipelines.
- Revisión de código a gran escala: puede cargar módulos enteros o varios ficheros en contexto y emitir revisiones con criterios de calidad medibles (32,1 en Code Quality).
- Asistentes de desarrollo en IDE: su velocidad (más de 400 tokens/s en Bedrock) lo hace viable para autocompletado y generación interactiva con baja latencia percibida.
- Migraciones y tareas de larga duración: el benchmark Ultra Long Horizon (20,5 %) apunta a escenarios donde el agente debe mantener coherencia durante muchas horas o pasos.
- Despliegue self-hosted en clústeres con SGLang o vLLM: equipos que no quieren depender de Bedrock pueden servirlo en su propia infraestructura con los pesos MXFP4 o MXFP8.
- Procesamiento de documentación técnica extensa: la ventana de 1M tokens permite resumir o consultar manuales y bases de código completas en una sola pasada.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se ofrecen para Ergo en la información disponible; el resto de columnas de la tabla original quedaron truncadas.

## Requisitos de hardware

- VRAM estimada: los pesos MXFP4 ocupan 626 GB, los MXFP8 1,17 TB y los BF16 2,22 TB. A ello hay que sumar la caché KV para contextos de hasta 1M tokens, que puede ser muy elevada.
- GPU recomendadas: no cabe en GPUs de consumo; requiere clústeres multi-GPU de clase数据中心 (H100, H200, B200 o A100 de 80 GB en número elevado). No se especifica el número mínimo de GPUs.
- GPU de consumo: no es viable en RTX 4090 ni similares por tamaño de pesos y contexto.
- Despliegue: SGLang y vLLM tienen soporte desde el primer día según la model card; también está disponible como servicio en Amazon Bedrock.
- Latencia y throughput: más de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada. No se publican cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | Amazon Ergo Open Weight License | Bedrock, HF (MXFP4/8, BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

No se dispone de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada; solo se conocen sus puntuaciones en los benchmarks de la model card.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: la Amazon Ergo Open Weight License no es una licencia de código abierto OSI; es imprescindible revisar sus términos antes de un uso comercial o de redistribución.
- Alucinación: no se documentan tasas de alucinación ni evaluaciones de veracidad; en tareas de código conviene validar las salidas con tests.
- Sesgos: no se publican análisis de sesgo en la información disponible.
- Contexto: aunque la ventana es de 1M tokens, el coste de caché KV en despliegue propio puede ser prohibitivo y no se documenta el rendimiento efectivo a esa longitud.
- Benchmarks internos: FMR-Bench es una evaluación interna de Amazon, por lo que sus resultados no son directamente comparables con benchmarks públicos independientes.
- Despliegue: el tamaño de los pesos (626 GB en MXFP4) excluye el uso en hardware de consumo y exige infraestructura de clúster.
- Seguridad: el informe de seguridad del modelo está anunciado pero no disponible en la información proporcionada.
- Esta ficha concreta (blearyhope/Ergo) es una cuantización de terceros con 141 descargas y 0 likes; conviene preferir los repositorios oficiales de Amazon-FMR para producción.

## Enlaces

- Ficha de Hugging Face: https://huggingface.co/blearyhope/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guía de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
