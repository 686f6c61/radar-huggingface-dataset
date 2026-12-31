# Gizmoduck777/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixtura de expertos (MoE) desarrollado por Amazon, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales, 55.000 millones de parametros activos por token y una ventana de contexto de 1 millon de tokens, lo que le permite abordar tareas complejas y de larga duracion manteniendo un coste de inferencia relativamente bajo gracias a su naturaleza dispersa.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue propio mediante SGLang y vLLM. Su foco en tareas de ingenieria —con resultados declarados de 74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0 y 65,4% en su benchmark interno FMR-Bench AI SWE— lo posiciona como una alternativa de pesos abiertos a modelos frontera de codigo.

La relevancia actual radica en la combinacion de contexto extremadamente largo (1M tokens), velocidad de generacion declarada superior a 400 tokens por segundo en Bedrock y una licencia propia de pesos abiertos de Amazon, lo que lo hace candidato para automatizacion de tareas de desarrollo de software a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (repo de 2.215,8 GB en BF16) |

## Arquitectura y entrenamiento

Ergo es un modelo de lenguaje autorregresivo basado en una arquitectura de mixtura de expertos con 1,1 billones de parametros totales de los que 55.000 millones se activan por token, lo que reduce el coste computacional de inferencia en comparacion con un modelo denso del mismo tamano. La etiqueta del repositorio confirma soporte para generacion de texto, conversacion y codificacion, y la model card indica que esta orientado a tareas agenticas de larga duracion con ventana de 1M tokens.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se detallan innovaciones tecnicas concretas como decodificacion especulativa, atencion lineal o diseno hibrido; la model card menciona un modo "Turbo" con hasta 2.200 tokens por segundo disponible en vista previa limitada en Bedrock, sin especificar el mecanismo subyacente. El modelo fue evaluado para su publicacion bajo el marco de seguridad de modelos frontera de Amazon.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo, parches y trabajo sobre repositorios, con resultados declarados en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Flujos de trabajo agenticos de varios pasos y horizontes largos (benchmark interno Ultra Long Horizon).
- Manejo de contexto de 1M tokens, adecuado para repositorios y sesiones extensas.
- Formato de generacion conversacional (pipeline text-generation).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento con etiquetas think.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede encadenar acciones sobre repositorios y terminales en tareas de varios pasos, respaldado por los resultados declarados en Terminal-Bench 4.0 (46,2%) y Ultra Long Horizon (20,5%).
- Revision y generacion de codigo a escala de repositorio: la ventana de 1M tokens permite cargar ficheros, historial y contexto de un proyecto completo sin troceado agresivo, util para refactorizaciones y auditorias.
- Integracion en pipelines de CI/CD: mediante SGLang o vLLM, se puede desplegar como servicio de generacion de parches y revisiones automaticas en infraestructura propia.
- Asistente conversacional tecnico en ingles: el pipeline conversational y la licencia abierta permiten construir asistentes de soporte para desarrolladores con contexto largo de documentacion.
- Automatizacion de tareas de mantenimiento de codigo: generacion de tests, migraciones y documentacion tecnica mediante llamadas por lotes al modelo en Bedrock (1 USD por millon de tokens de entrada, 3 USD por millon de salida).
- Despliegue soberano o en nube privada: los pesos abiertos en MXFP4 (626 GB) y el soporte de SGLang/vLLM permiten ejecutar el modelo fuera de Bedrock para cargas con requisitos de residencia de datos.
- Evaluacion e investigacion en agentes de programacion: uso como linea base open-weights frente a modelos propietarios en benchmarks de SWE.

## Benchmarks y rendimiento

Resultados declarados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (interno) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |

Resultados adicionales citados en la seccion de highlights de la model card: 74,2% en DeepSWE, 31,5% en FrontierSWE v2 y 46,2% en Terminal-Bench 4.0. La tabla comparativa publica de la model card esta truncada en la informacion disponible, por lo que no se dispone de los valores de los modelos de referencia en esos tres benchmarks. No se han publicado en la informacion disponible resultados de MMLU, HumanEval o GSM8K.

Rendimiento declarado en Bedrock: mas de 400 tokens de salida por segundo; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada, con precios por anunciar.

## Requisitos de hardware

- VRAM estimada: con MXFP4, los pesos ocupan aproximadamente 626 GB, por lo que se requiere al menos ~650 GB de memoria agregada; con MXFP8, ~1,17 TB; con BF16, ~2,22 TB (tamano del repo: 2.215,8 GB).
- GPU recomendadas: no se especifican en la informacion disponible; por volumen de pesos, el despliegue requiere nodos multi-GPU de clase datacenter (A100/H100 o superiores en configuracion agregada) o instancias equivalentes en la nube.
- GPU de consumo: no cabe en GPU consumer individual; el checkpoint MXFP4 de 626 GB excede la VRAM de cualquier GPU individual actual.
- Opciones de despliegue: SGLang y vLLM son compatibles desde el primer dia segun la model card; Hugging Face Transformers con el checkpoint BF16 para inferencia o ajuste fino; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens por segundo en Bedrock; 2.200 tokens por segundo en modo Turbo (vista previa limitada). No hay datos de latencia ni throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (FMR-Bench AI SWE) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1B totales / 55B activos (MoE) | 1M tokens | 65,4 | amazon-ergo-open-weight-license | Pesos en HF (MXFP4/MXFP8/BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |
| Nemotron 3 Ultra | no disponible | no disponible | 4,1 | no disponible | no disponible |

La informacion proporcionada solo incluye parametros, contexto y licencia de Ergo; el resto de modelos de la tabla son los referenciados en los benchmarks de la model card y no se dispone de sus especificaciones completas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo cuenta con evaluacion de seguridad bajo el marco de modelos frontera de Amazon, cuyo informe esta por publicar.
- Riesgo de alucinacion: como modelo generativo de codigo y texto, es aplicable el riesgo general de generacion incorrecta; no se publican tasas especificas de alucinacion.
- Idioma: la model card solo declara soporte de ingles (en); el rendimiento en castellano u otros idiomas no esta garantizado.
- Licencia: amazon-ergo-open-weight-license (licencia propia de pesos abiertos de Amazon); deben revisarse los terminos del fichero LICENSE.md antes de uso comercial o redistribucion.
- Contexto: la ventana es de 1M tokens, pero no hay datos publicados sobre degradacion de calidad con longitudes cercanas al maximo.
- Produccion: el modo Turbo esta en vista previa limitada y el precio no esta anunciado; los benchmarks internos (FMR-Bench) no son reproducibles externamente y los valores de modelos competidores en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 no estan disponibles en la informacion proporcionada.
- Hardware: el despliegue propio exige infraestructura multi-GPU de gran escala (>600 GB en MXFP4), no apta para entornos de consumo.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Gizmoduck777/Ergo-bf16
- Repo BF16 oficial: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repo MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Repo MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Paper: no disponible
- Demo: no disponible
