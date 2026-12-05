# bidi-archive/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de pesos abiertos desarrollado por Amazon (bajo la organizacion Amazon-FMR) orientado especificamente a ingenieria de software y flujos de trabajo agenticos. Se trata de un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos, disenado para abordar tareas complejas y de larga duracion manteniendo velocidad y eficiencia de coste. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la categoria de modelos de contexto ultralargo.

El modelo se distribuye en tres formatos de precision: MXFP4 (626 GB), MXFP8 (1,17 TB) y BF16 (2,22 TB). La ficha que nos ocupa corresponde al checkpoint MXFP4 alojado en el repositorio bidi-archive/Ergo, derivado del modelo base Amazon-FMR/Ergo-bf16 mediante cuantizacion. Esta disponible tanto en Amazon Bedrock como para despliegue en hardware propio mediante SGLang y vLLM.

Su relevancia actual radica en que combina un contexto de 1M tokens con un rendimiento destacado en benchmarks de ingenieria de software (74,2% en DeepSWE, 46,2% en Terminal-Bench 4.0) y velocidades de mas de 400 tokens de salida por segundo en Bedrock, lo que lo posiciona como una alternativa de pesos abiertos para tareas de codigo y agentes de larga duracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (transformers); MXFP4, MXFP8 y BF16 |

## Arquitectura y entrenamiento

Ergo es un modelo de mezcla de expertos (MoE) con 1,1 billones de parametros totales de los que 55.000 millones estan activos por token, lo que permite un equilibrio entre capacidad y coste de inferencia. La arquitectura sigue el paradigma transformer con enrutamiento a expertos, disenada para soportar tareas de larga duracion y contexto ultralargo de hasta 1M tokens. El modelo esta optimizado para ingenieria de software y flujos agenticos, segun indica el autor en la model card.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplicaron tecnicas de RLHF o DPO. La model card menciona que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, depuracion y desarrollo de proyectos segun los benchmarks reportados (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0, FMR-Bench AI SWE).
- Flujos de trabajo agenticos: disenado explicitamente para tareas complejas y de larga duracion (Ultra Long Horizon).
- Razonamiento multi-paso orientado a agentes.
- Capacidades de codificacion etiquetadas explicitamente en el repositorio (tag "coding").
- Modo de alta velocidad: mas de 400 tokens de salida por segundo en Bedrock, con un "Turbo mode" que alcanza 2.200 tokens por segundo en vista previa limitada.
- Soporte multilingue limitado al ingles.
- No se especifica en la informacion disponible soporte explicito de tool calling, vision, audio ni etiquetas think.

## Casos de uso

- Desarrollo de software asistido: el modelo puede resolver tareas de ingenieria reales (65,4% en FMR-Bench AI SWE) y generar codigo de calidad en pipelines de desarrollo, integrándose mediante SGLang o vLLM en entornos de CI/CD.
- Agentes autonomos de larga duracion: gracias a su contexto de 1M tokens y su rendimiento en Ultra Long Horizon (20,5%), puede mantener el estado de tareas complejas que se extienden durante muchas iteraciones sin perder contexto.
- Refactorizacion de bases de codigo extensas: la ventana de 1M tokens permite cargar modulos o repositorios completos y razonar sobre ellos de forma global.
- Automatizacion de operaciones en terminal: con un 46,2% en Terminal-Bench 4.0, es adecuado para agentes que ejecutan comandos y gestionan entornos de sistema.
- Atencion al cliente tecnica: puede gestionar conversaciones multi-turno con historial largo y contexto de documentacion extensa, aunque limitado al ingles.
- Generacion de codigo en produccion a gran escala: el precio de Bedrock (1 $ por millon de tokens de entrada, 3 $ por millon de salida) y su velocidad superior a 400 tokens/s lo hacen viable para cargas de trabajo de alto volumen.
- Evaluacion y revision de codigo automatizada: puede analizar cambios y aplicar criterios de calidad (32,1 en Code Quality de FMR-Bench).

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de la tabla de FMR-Bench provienen de la model card del autor. Los valores de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 se citan en la seccion de highlights sin comparativa detallada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint MXFP4 ocupa 626 GB, por lo que requiere agregados de GPU con al menos esa capacidad mas margen para KV cache. El checkpoint BF16 (2,22 TB) exige hardware considerablemente mayor.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por el tamano del modelo se requieren despliegues multi-GPU de clase datacenter (A100, H100 o superiores).
- No cabe en GPU de consumo: con 1,1 billones de parametros totales, no es viable en tarjetas consumer como RTX 4090.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y fine-tuning usando el checkpoint BF16. Amazon Bedrock como opcion gestionada.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo Turbo con 2.200 tokens por segundo en vista previa limitada. No se dispone de cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Pesos abiertos (MXFP4/MXFP8/BF16) y Bedrock |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

La informacion proporcionada solo incluye datos comparativos de FMR-Bench; no se dispone de parametros, contexto ni licencias de los modelos alternativos.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta ingles oficialmente, lo que limita su uso en entornos en castellano sin fine-tuning adicional.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos especificos; es imprescindible revisar el archivo LICENSE.md antes de cualquier uso comercial.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como todo modelo generativo, es susceptible a errores factuales, especialmente en tareas de codigo donde puede producir APIs o sintaxis inexistentes.
- Sesgos: no se detallan sesgos conocidos en la informacion proporcionada.
- Requisitos de hardware: el tamano del modelo (626 GB en MXFP4) hace inviable su despliegue en infraestructura convencional, limitando su uso a organizaciones con clusters de GPU de gran escala o al servicio gestionado en Bedrock.
- Benchmarks internos: varios resultados (FMR-Bench) provienen de una evaluacion interna del propio autor, lo que puede introducir sesgo de seleccion.
- Informe de seguridad pendiente: la evaluacion de seguridad bajo el Frontier Model Safety Framework se publicara en un informe aun no disponible.
- Repositorio de terceros: esta ficha corresponde a bidi-archive/Ergo, una copia cuantizada del modelo original; conviene verificar la integridad y procedencia frente al repositorio oficial Amazon-FMR/Ergo.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/bidi-archive/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Checkpoint MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Checkpoint MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Guia de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X del autor: https://x.com/AmazonFMR
