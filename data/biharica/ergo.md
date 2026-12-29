# biharica/Ergo

## Resumen

Amazon Ergo es un modelo de pesos abiertos de tipo mixture-of-experts (MoE) desarrollado por Amazon (Amazon FMR), orientado a ingenieria de software y flujos de trabajo agenticos. Cuenta con 1,1 billones de parametros totales, 55.000 millones de parametros activos por token y una ventana de contexto de 1.048.576 tokens (1M), lo que lo situa en la gama alta de los modelos abiertos para tareas largas y complejas.

El modelo esta disenado para tareas de larga duracion manteniendo velocidad y eficiencia de coste: la model card reporta mas de 400 tokens de salida por segundo en Amazon Bedrock, con un modo Turbo que alcanza 2.200 tokens por segundo en vista previa limitada. Se distribuye en tres precisiones (MXFP4, MXFP8 y BF16) y soporta SGLang y vLLM desde el primer dia.

La ficha corresponde a la variante cuantizada en MXFP4 publicada por el usuario biharica (biharica/Ergo), derivada de Amazon-FMR/Ergo-bf16. Es relevante ahora porque combina un contexto de 1M tokens con resultados lideres en benchmarks de ingenieria de software frente a otros modelos abiertos de su categoria, y porque su licencia especifica (amazon-ergo-open-weight-license) condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55.000 millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit, mxfp4), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer de tipo mixture-of-experts con 1,1 billones de parametros totales y 55.000 millones activos por token. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron etapas de RLHF o DPO; tampoco describe innovaciones tecnicas concretas mas alla de la propia arquitectura MoE y la ventana de 1M tokens. Tampoco se especifica el numero de expertos ni la estrategia de enrutamiento.

La model card menciona que el modelo fue evaluado para su lanzamiento bajo el Amazon Frontier Model Safety Framework, con un informe de seguridad (Ergo Frontier Model Safety Report) anunciado como proximo. La informacion disponible no permite confirmar detalles adicionales sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto conversacional en ingles (pipeline text-generation, tag conversational).
- Ingenieria de software: resolucion de tareas de codigo complejas, con resultados destacados en DeepSWE (74,2%), FrontierSWE v2 (31,5%), Terminal-Bench 4.0 (46,2%) y FMR-Bench AI SWE (65,4%).
- Flujos agenticos y tareas de larga duracion: la model card lo describe como orientado a "agentic workflows" y "long-running tasks", con evaluacion especifica en Ultra Long Horizon (20,5% pass@1).
- Contexto extendido de 1M tokens, adecuado para repositorios grandes, sesiones largas y razonamiento multi-paso.
- Calidad de codigo evaluada con rubrica (32,1 puntos en FMR-Bench Code Quality).
- Capacidades multilingues: no disponible (el modelo declara solo ingles).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Revision y refactorizacion de repositorios grandes: con 1M tokens de contexto, el modelo puede cargar varios ficheros o un monorepo amplio y proponer cambios coherentes entre modulos, algo inviable con ventanas de 32K-128K.
- Agentes de ingenieria autonoma: su evaluacion en Ultra Long Horizon y Terminal-Bench 4.0 lo hace adecuado para agentes que ejecutan tareas largas en terminal, iteran sobre fallos de tests y mantienen estado durante muchas interacciones.
- Generacion de codigo en pipelines de CI/CD: puede integrarse via SGLang o vLLM para revisar pull requests, generar parches o ejecutar tareas de correccion automatizada con latencias de mas de 400 tokens/s en Bedrock.
- Asistentes de programacion en IDE: con 55B parametros activos, el coste por token es menor que el de un modelo denso de 1T, lo que permite ofrecer autocompletado y explicacion de codigo con buena relacion coste/calidad.
- Migracion de codigo entre lenguajes o frameworks: la combinacion de calidad de codigo y contexto largo permite analizar APIs completas y generar equivalentes consistentes.
- Analisis de trazas y logs extensos: la ventana de 1M tokens permite volcar logs de produccion o trazas de ejecucion completas y pedir diagnosticos de causa raiz.
- Evaluacion de tareas de ingenieria internas: el propio FMR-Bench AI SWE sugiere uso en entornos corporativos con tareas reales de ingenieria, no solo benchmarks academicos.

## Benchmarks y rendimiento

Datos publicados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |

Resultados adicionales citados en la model card: DeepSWE 74,2%, FrontierSWE v2 31,5%, Terminal-Bench 4.0 46,2%. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia de tamano de descarga, el checkpoint MXFP4 ocupa 626 GB, el MXFP8 1,17 TB y el BF16 2,22 TB; la VRAM necesaria sera al menos del orden del tamano del checkpoint mas overhead de KV cache para el contexto de 1M tokens.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del checkpoint, no cabe en GPUs consumer (RTX 4090, 24 GB) en ninguna de las precisiones publicadas.
- Despliegue: SGLang y vLLM con soporte desde el primer dia; Transformers para inferencia o fine-tuning usando el checkpoint BF16 (Amazon-FMR/Ergo-bf16). Tambien disponible como servicio en Amazon Bedrock.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Amazon Bedrock; modo Turbo hasta 2.200 tokens/s en vista previa limitada. No se publican cifras de latencia para despliegue propio.
- Parametros de muestreo recomendados: temperature 1.0, top_p 0.99, max_tokens hasta 131.072 (128K), contexto 1.048.576 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia |
|---|---|---|---|---|---|
| Amazon Ergo | 1,1T totales / 55B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible |

La comparativa se limita a los benchmarks publicados por Amazon en la model card; no se dispone de parametros, contexto ni licencia del resto de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible; la evaluacion de seguridad se remite a un informe de seguridad aun no publicado.
- Alucinacion: no hay datos especificos sobre tasas de alucinacion; como modelo de codigo y agentes, conviene validar sus salidas en tareas de produccion.
- Licencia: la amazon-ergo-open-weight-license es una licencia "other" con terminos propios; es imprescindible revisar sus restricciones antes de cualquier uso comercial.
- Contexto: aunque soporta 1M tokens, los max_tokens recomendados son 128K; el rendimiento efectivo en contextos muy largos no esta desglosado por longitud.
- Requisitos de hardware muy elevados: incluso en MXFP4 el checkpoint ocupa 626 GB, lo que descarta despliegue en hardware de consumo.
- El repositorio biharica/Ergo es una copia cuantizada de terceros; la version de referencia y mantenida es la de Amazon-FMR.
- Benchmarks en su mayoria internos (FMR-Bench), lo que limita la comparabilidad independiente.

## Enlaces

- Repositorio Hugging Face (variante MXFP4, objeto de esta ficha): https://huggingface.co/biharica/Ergo
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Variante MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Variante MXFP4 original: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Documentacion en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cuenta de Amazon FMR en X: https://x.com/AmazonFMR
