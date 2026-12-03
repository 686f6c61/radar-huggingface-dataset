# ml-resources/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR (Frontier Model Research), orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, esta disenado para abordar tareas complejas y de larga duracion manteniendo una latencia y un coste de inferencia contenidos gracias a su arquitectura dispersa.

El modelo destaca por su ventana de contexto de 1 millon de tokens, lo que lo situa en la categoria de modelos de contexto extendido para repositorios completos y sesiones agenticas prolongadas. Se distribuye como pesos abiertos bajo la licencia propietaria Amazon Ergo Open Weight License, con variantes en MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB).

La relevancia actual de Ergo radica en su posicionamiento como modelo frontier de codigo y agentes, con resultados que superan a alternativas como Kimi K3.1 Pro, GLM 5.3 o Mistral Large 4 en benchmarks internos de ingenieria de software, y con soporte de dia uno en SGLang y vLLM, ademas de disponibilidad gestionada en Amazon Bedrock.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 598.207.921.920 (aprox. 1,1 billones segun model card) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (propietaria, "other") |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones activos por token, lo que permite un equilibrio entre capacidad y coste computacional en inferencia. La model card no detalla el numero de expertos, la estrategia de enrutamiento, el numero de capas ni el mecanismo de atencion empleado; esta informacion figura como no disponible en la documentacion publica consultada. El modelo se distribuye en tres precisiones (MXFP4, MXFP8 y BF16), lo que sugiere un pipeline de cuantizacion post-entrenamiento orientado a despliegue en hardware con soporte de formatos de coma flotante de precision reducida (MXFP).

En cuanto al entrenamiento, la model card no especifica el volumen de tokens, la composicion del dataset, ni si se aplicaron fases de RLHF, DPO o aprendizaje por refuerzo orientado a agentes. Si se menciona que el modelo ha sido evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad en preparacion. Las innovaciones tecnicas destacadas por el autor se centran en el rendimiento en tareas agenticas de largo horizonte y en la velocidad de inferencia (mas de 400 tokens de salida por segundo en Bedrock), mas que en detalles arquitectonicos internos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento orientado a ingenieria de software: resolucion de tareas de codigo, refactorizacion y calidad de codigo evaluada con rubricas.
- Capacidades agenticas de largo horizonte: ejecucion de tareas prolongadas con multiples pasos (Terminal-Bench 4.0, FrontierSWE v2, Ultra Long Horizon).
- Soporte de contexto extremadamente largo (1M tokens), adecuado para repositorios completos y sesiones agenticas extensas.
- Orientacion a flujos de trabajo de tipo terminal y automatizacion de ingenieria (Terminal-Bench).
- Compatibilidad con endpoints y despliegue en SGLang y vLLM desde el primer dia.
- Modo turbo en Bedrock (hasta 2.200 tokens de salida por segundo) en vista previa limitada.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte explicito de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede ejecutar tareas de varios pasos sobre repositorios reales (FrontierSWE v2, DeepSWE) gracias a su contexto de 1M tokens y a su entrenamiento orientado a horizonte largo, lo que permite mantener el estado de un proyecto completo durante una sesion agentica.
- Automatizacion de terminal y operaciones: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que interpretan salidas de shell, ejecutan comandos y corrigen errores de forma iterativa en pipelines de CI/CD.
- Revision y mejora de calidad de codigo: su puntuacion de 32,1 en Code Quality (rubrica interna) lo hace util para tareas de revision automatizada, refactorizacion y aplicacion de estandares de estilo en bases de codigo grandes.
- Asistente de desarrollo en IDE o plataforma interna: con un contexto de 1M tokens puede cargar modulos enteros y documentacion asociada para responder consultas tecnicas con trazabilidad al codigo fuente.
- Migracion y modernizacion de codigo legacy: la ventana de contexto permite analizar repositorios completos y proponer cambios coherentes entre multiples ficheros, reduciendo el riesgo de roturas por cambios aislados.
- Despliegue gestionado en produccion: a traves de Amazon Bedrock con precio de 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens cacheados y 3 USD por millon de salida, con retencion cero de datos, lo que facilita su uso en entornos con requisitos de privacidad.
- Automatizacion de tareas de mantenimiento en monorepos: el contexto de 1M tokens y la velocidad de salida (mas de 400 tokens/s en Bedrock) permiten procesar grandes volumenes de codigo en ventanas de tiempo razonables.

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

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo se publican para Ergo en la informacion disponible; no se han facilitado resultados de los modelos comparados en esos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante MXFP4 ocupa 626 GB en disco, por lo que requiere al menos ese volumen de memoria agregada; MXFP8 requiere 1,17 TB y BF16 2,22 TB. No se dispone de estimaciones oficiales de VRAM por GPU individual.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del modelo, el despliegue requiere multiples aceleradores de alta gama (clase H100/A100 o superior) con agregacion de memoria; no cabe en GPUs de consumo.
- GPU de consumo: no es viable en tarjetas consumer (RTX 4090, etc.) dado el volumen de pesos incluso en MXFP4.
- Opciones de despliegue: SGLang y vLLM con soporte oficial desde el lanzamiento; Amazon Bedrock como opcion gestionada. Soporte de llama.cpp u Ollama: no disponible.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo turbo con hasta 2.200 tokens/s en vista previa limitada, con precio pendiente de anuncio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento destacado |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 T totales / 55 B activos (MoE) | 1M tokens | Amazon Ergo Open Weight License | Pesos abiertos (MXFP4/MXFP8/BF16) y Bedrock | 74,2 DeepSWE; 65,4 FMR-Bench AI SWE |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | no disponible | 58,6 FMR-Bench AI SWE; 13,1 Ultra Long Horizon |
| GLM 5.3 | no disponible | no disponible | no disponible | no disponible | 44,3 FMR-Bench AI SWE; 9,7 Ultra Long Horizon |
| Mistral Large 4 | no disponible | no disponible | no disponible | no disponible | 39,4 FMR-Bench AI SWE; 7,5 Ultra Long Horizon |

Los datos de parametros, contexto y licencia de los modelos comparados no se detallan en la informacion proporcionada; solo se dispone de sus resultados en los benchmarks FMR-Bench publicados por Amazon.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el modelo solo declara soporte de ingles, lo que limita su uso en otros idiomas.
- Riesgo de alucinacion: no se cuantifica en la model card; como modelo generativo de gran escala, es esperable en tareas fuera de su dominio de entrenamiento, aunque no se aportan tasas concretas.
- Limitaciones de contexto e idioma: la ventana de 1M tokens es amplia, pero el soporte linguistico se restringe al ingles; el rendimiento en otros idiomas no esta evaluado.
- Restricciones de licencia: la Amazon Ergo Open Weight License es propietaria y distinta de licencias permisivas como Apache 2.0 o MIT; es imprescindible revisar sus terminos antes de uso comercial. El enlace a la licencia figura en la model card.
- Requisitos de hardware muy elevados: incluso en MXFP4 el modelo ocupa 626 GB, lo que excluye el despliegue en hardware de consumo y exige infraestructura multi-GPU.
- Seguridad: el modelo ha sido evaluado bajo el Frontier Model Safety Framework de Amazon, pero el informe de seguridad esta pendiente de publicacion, por lo que no hay datos publicos sobre evaluaciones de riesgo.
- Benchmarks internos: parte de los resultados (FMR-Bench) provienen de evaluaciones internas del propio desarrollador, lo que limita la comparabilidad independiente.
- Fecha de publicacion: la model card y el repositorio estan fechados en diciembre de 2026; verificar la vigencia de los datos antes de tomar decisiones de adopcion.

## Enlaces

- Modelo en Hugging Face (MXFP4): https://huggingface.co/ml-resources/Ergo
- Modelo base en Hugging Face: https://huggingface.co/Amazon-FMR/Ergo
- Variante MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Variante BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de despliegue en SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de despliegue en vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
