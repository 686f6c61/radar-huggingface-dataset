# Amazon-FMR/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (bajo la organización Amazon-FMR en Hugging Face) y orientado específicamente a ingeniería de software y flujos de trabajo agénticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55 mil millones de parámetros activos por token, lo que le permite combinar una gran capacidad con un coste de inferencia contenido. Su ventana de contexto alcanza 1.048.576 tokens (1M), pensada para tareas de larga duración sobre repositorios y terminales.

El modelo se distribuye en tres precisiones: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB), y está disponible tanto en Amazon Bedrock como para despliegue propio mediante SGLang y vLLM. Su propuesta de valor se centra en el rendimiento en tareas de software reales, con resultados destacados en benchmarks como DeepSWE (74,2%), Terminal-Bench 4.0 (46,2%) y FMR-Bench AI SWE (65,4%), además de una velocidad declarada de más de 400 tokens de salida por segundo en Bedrock.

La relevancia actual del modelo radica en su combinación de escala MoE, contexto de 1M tokens y enfoque agéntico, con una licencia propia de pesos abiertos (amazon-ergo-open-weight-license) que conviene revisar antes de un uso comercial. Está disponible únicamente en inglés según los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; detalles de capas y attention no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (626 GB), MXFP8 (1,17 TB), BF16 (2,22 TB) |
| Idiomas soportados | Inglés (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (repositorios en MXFP4, MXFP8 y BF16) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos con 1,1 billones de parámetros totales y 55 mil millones activos por token, lo que sitúa su coste computacional por paso en el orden de un modelo denso de ~55B. La model card no detalla el número de capas, el número de expertos, la estrategia de enrutamiento ni innovaciones concretas de atención; únicamente se confirma la arquitectura MoE y la ventana de contexto de 1M tokens. Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La información disponible indica que el modelo fue evaluado para su publicación bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad (Ergo Frontier Model Safety Report) anunciado como próximo. Los parámetros de muestreo recomendados son temperature 1.0, top_p 0.99 y un máximo de 131.072 tokens de salida (128K), sobre una ventana de contexto de 1M. No se han publicado detalles sobre decodificación especulativa ni otras optimizaciones internas más allá de la mención a un "Turbo mode" en Bedrock que alcanza 2.200 tokens de salida por segundo en vista previa limitada.

## Capacidades

- Generación de texto conversacional en inglés, con soporte de conversaciones multi-turno.
- Ingeniería de software: resolución de tareas de código, parcheo de repositorios y trabajo sobre terminal (Terminal-Bench, DeepSWE, FrontierSWE v2).
- Flujos agénticos de larga duración: el benchmark interno Ultra Long Horizon evalúa tareas de horizonte extendido (20,5% pass@1).
- Razonamiento multi-paso sobre contextos muy largos gracias a la ventana de 1M tokens.
- Calidad de código evaluada mediante rúbrica (Code Quality, 32,1 en escala de rúbrica).
- Compatibilidad con endpoints (tag endpoints_compatible) para integración en servicios de inferencia.
- No se documenta soporte explícito de tool calling, visión, audio ni modo de razonamiento extendido en la información disponible; el tag "coding" y el enfoque agéntico sugieren uso con herramientas, pero sin confirmación en la model card.

## Casos de uso

- Mantenimiento de repositorios a gran escala: el modelo puede recibir un repositorio completo o una parte sustancial dentro de su ventana de 1M tokens y proponer parches coherentes con el contexto del proyecto, lo que encaja con sus resultados en DeepSWE (74,2%).
- Automatización de tareas de terminal: con 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos, interpretan salidas y corrigen errores en entornos de shell.
- Agentes de larga duración: el benchmark Ultra Long Horizon mide tareas que requieren muchos pasos; el modelo puede sostener cadenas de acciones extensas sin perder el hilo gracias al contexto de 1M tokens.
- Revisión de código y control de calidad: la métrica Code Quality (32,1) sugiere uso en pipelines de revisión automatizada, generación de tests y detección de defectos antes de fusionar cambios.
- Asistencia en migraciones y refactorizaciones: la combinación de contexto largo y capacidad de código permite abordar cambios que afectan a múltiples ficheros de forma coordinada.
- Despliegue en producción sobre Bedrock: con precio de 1 USD por millón de tokens de entrada, 0,03 USD por millón de tokens de entrada en caché y 3 USD por millón de salida, y más de 400 tokens/s, es viable para asistentes de desarrollo integrados en IDE o CI/CD con requisitos de latencia estrictos.
- Inferencia autoalojada en clústeres: mediante SGLang o vLLM con los checkpoints MXFP4/MXFP8, para organizaciones que necesitan mantener los datos en su propia infraestructura.

## Benchmarks y rendimiento

Resultados publicados en la model card (pass@1 salvo indicación):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rúbrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Además, la model card cita 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0. No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, por lo que requiere al menos ~640 GB de memoria agregada; MXFP8 necesita ~1,17 TB y BF16 ~2,22 TB.
- GPU recomendadas: no cabe en GPU de consumo. Se requieren nodos multi-GPU de centro de datos (A100 80 GB, H100 80 GB, H200 o equivalentes); para MXFP4 harían falta del orden de 8-10 GPU de 80 GB como mínimo, y para BF16 alrededor de 28-30 GPU de 80 GB.
- GPU de consumo: no viable en RTX 4090 ni similares por tamaño del checkpoint y por los 55B de parámetros activos.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer día; Transformers para inferencia y fine-tuning usando el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: más de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada. No se publican cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1B totales / 55B activos (MoE) | 1M | 65,4 | amazon-ergo-open-weight-license | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

La model card incluye además comparaciones con Muse Spark Open, Beam, Inkling 2 Small y Nemotron 3 Ultra, pero sin detallar sus parámetros, contexto ni licencia. No se dispone de información suficiente para comparar estos aspectos con rigor.

## Limitaciones y advertencias

- Idiomas: solo se declara inglés; no hay soporte multilingüe documentado, lo que limita su uso en castellano u otros idiomas.
- Alucinación: no se han publicado tasas de alucinación ni evaluaciones de veracidad; en tareas de código el riesgo se traslada a parches plausibles pero incorrectos.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.
- Licencia: la amazon-ergo-open-weight-license es una licencia propia; es imprescindible revisar sus términos antes de cualquier uso comercial, redistribución o fine-tuning.
- Contexto: aunque la ventana es de 1M tokens, el máximo de salida recomendado es de 128K tokens, lo que puede limitar tareas que requieran respuestas muy extensas.
- Despliegue: el tamaño del checkpoint (626 GB en la variante más pequeña) excluye el uso en hardware de consumo y exige infraestructura de centro de datos.
- Seguridad: el informe de seguridad (Ergo Frontier Model Safety Report) está anunciado pero no disponible en la información proporcionada.
- Datos de entrenamiento y arquitectura fina no publicados, lo que dificulta la reproducibilidad y el análisis técnico detallado.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Checkpoint BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cuenta de X: https://x.com/AmazonFMR
