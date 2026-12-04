# cdogtrash/Amazon-Ergo12-3-26

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mezcla de expertos (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, Ergo apunta a tareas complejas y de larga duracion manteniendo un coste de inferencia contenido gracias a su arquitectura dispersa. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo posiciona para gestionar repositorios completos o sesiones agenticas prolongadas.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM. La version aqui referenciada (`cdogtrash/Amazon-Ergo12-3-26`) es una cuantizacion de 8 bits en formato MXFP4 derivada del checkpoint BF16 oficial `Amazon-FMR/Ergo-bf16`.

La relevancia actual de Ergo radica en su enfoque declarado hacia el software engineering agentico de horizonte largo, con resultados destacados en benchmarks propios como FMR-Bench AI SWE (65,4% pass@1) y Ultra Long Horizon (20,5% pass@1), donde supera a alternativas como Kimi K3.1 Pro, GLM 5.3 o Mistral Large 4 segun los datos publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo transformer con arquitectura de mezcla de expertos (MoE) de 1,1 billones de parametros totales y 55 mil millones activos por token, lo que permite un coste computacional por token muy inferior al de un modelo denso del mismo tamano. La ventana de contexto de 1M tokens esta orientada a tareas de ingenieria de software que requieren manejar repositorios extensos, trazas de ejecucion largas o sesiones agenticas multi-paso.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. No se especifican innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de codigo, depuracion y refactorizacion.
- Flujos de trabajo agenticos de horizonte largo (multi-step reasoning), con soporte declarado para tareas prolongadas.
- Capacidad de codificacion evaluada en benchmarks especificos de SWE (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, FMR-Bench AI SWE).
- Ventana de contexto de 1M tokens para manejar grandes volumenes de codigo o documentacion.
- Generacion de hasta 131.072 tokens de salida (128K) por peticion.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y despliegue en SGLang y vLLM.
- No se documentan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Resolucion automatica de issues en repositorios: el modelo puede recibir un repositorio completo (hasta 1M tokens de contexto), localizar el fallo y proponer un parche, adecuado por su entrenamiento orientado a SWE y sus resultados en DeepSWE (74,2%).
- Agentes de ingenieria de larga duracion: sesiones agenticas que ejecutan tareas de multiples pasos durante horas, apoyadas en el benchmark Ultra Long Horizon (20,5% pass@1) y la ventana de 1M tokens para mantener el estado.
- Automatizacion de terminal y operaciones: uso en entornos de linea de comandos y tareas de sistema, respaldado por su resultado en Terminal-Bench 4.0 (46,2%).
- Generacion de codigo en produccion: integracion en pipelines de CI/CD para revision de codigo, generacion de tests o correccion automatica, con despliegue en vLLM o SGLang.
- Asistente de desarrollo en IDE: autocompletado y explicacion de codigo con contexto de proyecto completo, gracias a la ventana de 1M tokens.
- Despliegue en Amazon Bedrock: atencion a cargas de trabajo empresariales con retencion cero de datos y precio de 1 USD por millon de tokens de entrada y 3 USD por millon de salida.
- Evaluacion y fine-tuning: uso del checkpoint BF16 con Transformers para ajuste fino en dominios especificos de ingenieria.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: FMR-Bench es un benchmark interno del autor; los resultados de modelos competidores en DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 no se incluyen en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint MXFP4 ocupa 626 GB en disco, por lo que la inferencia requiere del orden de 626 GB de memoria agregada (multi-GPU). El checkpoint MXFP8 requiere 1,17 TB y el BF16 2,22 TB.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU convencional; requiere nodos multi-GPU de clase servidor.
- GPU recomendadas: no especificadas en la informacion disponible; por volumen de memoria se necesitan configuraciones de varias A100/H100 o equivalentes.
- Opciones de despliegue: SGLang, vLLM (soporte desde el primer dia) y Transformers (con el checkpoint BF16 para inferencia o fine-tuning).
- Rendimiento declarado: mas de 400 tokens de salida por segundo en Amazon Bedrock; el modo Turbo alcanza 2.200 tokens por segundo en vista previa limitada.
- Latencia y throughput en hardware propio: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos + Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos competidores no se detallan en la informacion proporcionada; solo se dispone de sus resultados en FMR-Bench AI SWE. La comparativa completa queda por tanto limitada a ese benchmark.

## Limitaciones y advertencias

- Solo soporta ingles; no se declara soporte multilingue.
- Los benchmarks FMR-Bench son internos del autor, lo que limita la comparabilidad independiente.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo generativo, puede producir codigo incorrecto o referencias inexistentes.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia `amazon-ergo-open-weight-license`: es necesario revisar los terminos del archivo LICENSE.md para uso comercial, ya que no es una licencia OSI estandar.
- El modelo es una cuantizacion de 8 bits (MXFP4) derivada del BF16; puede presentar degradacion respecto al checkpoint original en tareas sensibles a la precision.
- El repositorio referenciado tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-03); no hay validacion comunitaria independiente.
- Requiere hardware de clase servidor multi-GPU; no es desplegable en equipos de consumo.
- El informe de seguridad del Frontier Model Safety Framework esta pendiente de publicacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cdogtrash/Amazon-Ergo12-3-26
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8 oficial: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X del autor: https://x.com/AmazonFMR
