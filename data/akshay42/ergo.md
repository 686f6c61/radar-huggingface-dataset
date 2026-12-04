# akshay42/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon (FMR) y orientado a ingeniería de software y flujos de trabajo agénticos. Cuenta con 1,1 billones de parámetros totales y 55 mil millones de parámetros activos por token, junto con una ventana de contexto de 1.048.576 tokens (1M). Se distribuye bajo pesos abiertos y está pensado para tareas complejas y de larga duración que requieren razonamiento multi-paso sobre repositorios y terminales.

El modelo se publica en tres precisiones (MXFP4, MXFP8 y BF16) y está disponible tanto en Amazon Bedrock como en despliegue propio mediante SGLang y vLLM. Su relevancia actual radica en que combina un contexto extremadamente largo con un rendimiento destacado en benchmarks de ingeniería de software agéntica, un nicho donde hasta ahora dominaban modelos propietarios.

La ficha que sigue se basa en la model card del checkpoint cuantizado `akshay42/Ergo` (derivado de `Amazon-FMR/Ergo-bf16`) y en los datos publicados por el autor. Algunos datos técnicos, como la composición exacta del dataset de entrenamiento o los detalles de alineación, no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atención no disponibles |
| Parámetros totales | 1.105.550.933.760 (≈1,1 billones) |
| Parámetros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | MXFP4 (8-bit, formato mxfp4), MXFP8 y BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (transformers); repositorios MXFP4, MXFP8 y BF16 |

## Arquitectura y entrenamiento

Ergo es un modelo de lenguaje autorregresivo con arquitectura mixture-of-experts: 1,1 billones de parámetros totales de los que se activan 55 mil millones por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La model card no detalla el número de capas, la configuración de atención ni el mecanismo de enrutamiento de expertos. El contexto máximo es de 1.048.576 tokens y la generación recomendada se limita a 131.072 tokens por respuesta.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación. La model card menciona que el modelo fue evaluado para su publicación bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicación. Tampoco se documentan innovaciones específicas de decodificación (como decodificación especulativa) más allá del llamado "Turbo mode" disponible en Bedrock en vista previa limitada.

## Capacidades

- Generación de texto conversacional en inglés.
- Ingeniería de software: resolución de tareas de código, parches y trabajo sobre repositorios reales (destaca en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0).
- Flujos de trabajo agénticos de larga duración: la ventana de 1M tokens permite mantener estado de tareas extensas y multi-paso.
- Razonamiento multi-paso y planificación sobre herramientas y terminal.
- Uso en entornos de terminal y ejecución de comandos (Terminal-Bench).
- Capacidad de ejecución en Amazon Bedrock con retención cero de datos.
- No se documentan capacidades de visión, audio ni tool calling explícito en la información disponible; el soporte de function calling no está confirmado en la model card.
- Idiomas: únicamente inglés según la etiqueta de idioma del repositorio.

## Casos de uso

- Agentes de ingeniería de software autónomos: el modelo puede recibir un repositorio completo y una tarea de larga duración (corregir un bug, implementar una feature) y operar sobre múltiples archivos gracias a su contexto de 1M tokens, manteniendo el estado del trabajo entre pasos.
- Automatización de tareas en terminal: con su rendimiento en Terminal-Bench 4.0 (46,2%), es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores de forma iterativa en entornos tipo shell.
- Revisión de código a gran escala: puede analizar diffs y repositorios extensos en una sola pasada de contexto, detectando problemas de calidad y coherencia entre módulos.
- Migraciones y refactorizaciones de proyectos grandes: el contexto de 1M tokens permite cargar varios ficheros y guías de estilo simultáneamente, reduciendo la pérdida de coherencia en cambios que abarcan muchos archivos.
- Asistentes de desarrollo integrados en IDE o CI/CD: mediante SGLang o vLLM en infraestructura propia, o a través de Amazon Bedrock con precios de 1 USD por millón de tokens de entrada y 3 USD por millón de salida, se puede integrar en pipelines de revisión automática.
- Investigación en agentes de largo horizonte: su resultado en Ultra Long Horizon (20,5% pass@1) lo hace útil como banco de pruebas para estudiar planificación y consistencia en tareas prolongadas.
- Evaluación comparativa de modelos de código: sirve como referencia open-weights para medir el estado del arte en benchmarks internos y públicos de SWE.

## Benchmarks y rendimiento

Datos publicados en la model card (pass@1 salvo indicación):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rúbrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB de descarga, por lo que la inferencia requiere al menos ese tamaño en memoria agregada; el MXFP8 ocupa 1,17 TB y el BF16 2,22 TB.
- No cabe en ninguna GPU de consumo individual; se necesita un clúster multi-GPU (por ejemplo, varias H100 o A100 de 80 GB) o instancias con memoria agregada suficiente.
- GPU recomendadas: H100, H200, A100 80 GB en configuraciones multi-nodo; el modelo está soportado de serie por SGLang y vLLM.
- Opciones de despliegue: SGLang, vLLM y Amazon Bedrock; para inferencia o fine-tuning con Transformers se recomienda el checkpoint BF16 (`Amazon-FMR/Ergo-bf16`).
- Latencia y throughput: más de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.
- Parámetros de muestreo recomendados: temperature 1,0, top_p 0,99, max_tokens hasta 131.072.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada; solo se dispone de sus resultados en los benchmarks de la model card.

## Limitaciones y advertencias

- Idiomas: solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: no se documentan evaluaciones específicas de veracidad fuera de los benchmarks de código.
- Sesgos: no se publica información sobre sesgos conocidos ni sobre la composición del dataset de entrenamiento.
- Licencia: la amazon-ergo-open-weight-license es una licencia propia ("other"); es imprescindible revisar sus términos antes de cualquier uso comercial, ya que puede imponer restricciones adicionales.
- Contexto: aunque la ventana es de 1M tokens, la generación recomendada se limita a 131.072 tokens; el rendimiento en contextos extremos no está cuantificado.
- Despliegue: el tamaño del checkpoint (626 GB en MXFP4) hace inviable la inferencia en hardware de consumo.
- Seguridad: la evaluación de seguridad se realizó bajo el Frontier Model Safety Framework de Amazon, pero el informe correspondiente aún no se ha publicado.
- Este repositorio concreto (`akshay42/Ergo`) es una copia cuantizada de terceros (0 descargas, 0 likes); para producción conviene usar los repositorios oficiales de `Amazon-FMR`.

## Enlaces

- Repositorio Hugging Face del checkpoint: https://huggingface.co/akshay42/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
