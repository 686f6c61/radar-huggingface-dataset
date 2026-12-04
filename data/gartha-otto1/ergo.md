# gartha-otto1/Ergo

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Amazon FMR, disenado especificamente para ingenieria de software y flujos de trabajo agenticos. Con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, el modelo apunta a tareas complejas y de larga duracion manteniendo un coste de inferencia contenido gracias a su arquitectura dispersa. Su ventana de contexto alcanza 1.048.576 tokens (1M), lo que lo situa en la gama alta de modelos open-weights para contextos extensos.

El modelo se distribuye en tres formatos de precision (MXFP4, MXFP8 y BF16) y esta pensado para ejecutarse tanto en Amazon Bedrock como en hardware propio mediante SGLang y vLLM. La version aqui descrita (gartha-otto1/Ergo) es una cuantizacion en 8 bits en formato MXFP4 del checkpoint base Amazon-FMR/Ergo-bf16, publicada por un tercero. La relevancia actual del modelo radica en su enfoque en tareas de ingenieria de software de horizonte largo, un nicho donde pocos modelos open-weights ofrecen contexto de 1M tokens combinado con un rendimiento destacado en benchmarks de codigo agentico.

La licencia es la amazon-ergo-open-weight-license, que no es una licencia open source estandar y debe revisarse con atencion antes de cualquier uso comercial. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; detalles de capas y atencion no disponibles |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4 (8-bit), MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (no es open source estandar) |
| Formato de pesos | safetensors (transformers); disponible tambien en MXFP4, MXFP8 y BF16 |
| Tamano del repo | 626,1 GB (version MXFP4) |
| Parametros de muestreo recomendados | temperature 1.0, top_p 0.99, max_tokens hasta 131.072 |
| Modelo base | Amazon-FMR/Ergo-bf16 |

## Arquitectura y entrenamiento

Amazon Ergo es un modelo de lenguaje basado en una arquitectura transformer con mezcla de expertos (MoE). Cuenta con 1,1 billones de parametros totales de los cuales solo 55 mil millones se activan por token, lo que reduce el coste computacional de la inferencia en comparacion con un modelo denso del mismo tamano. La model card no detalla el numero de capas, la configuracion de atencion ni el numero de expertos por capa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineacion. La model card menciona que el modelo fue evaluado bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Tampoco se detallan innovaciones tecnicas especificas como decodificacion especulativa o mecanismos de atencion lineal; solo se confirma la ventana de contexto de 1M tokens y el modo Turbo disponible en Bedrock con hasta 2.200 tokens de salida por segundo en vista previa limitada.

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 1M tokens.
- Ingenieria de software: resolucion de tareas de codigo, depuracion y generacion en entornos de desarrollo reales, segun los benchmarks reportados.
- Razonamiento agentico de horizonte largo: tareas de multiples pasos y ejecucion prolongada, con resultados destacados en Ultra Long Horizon.
- Capacidades de codificacion evaluadas en DeepSWE, FrontierSWE v2, Terminal-Bench 4.0 y FMR-Bench AI SWE.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el enfasis en flujos agenticos lo sugiere.
- Multilingue: solo ingles declarado.
- Modo Turbo en Amazon Bedrock (vista previa limitada) con hasta 2.200 tokens de salida por segundo.
- Sin capacidades de vision ni audio declaradas.

## Casos de uso

- Automatizacion de ingenieria de software: el modelo puede abordar tareas de modificacion de codigo en repositorios reales, con resultados de 65,4% en FMR-Bench AI SWE, lo que lo hace adecuado para pipelines de revision y refactorizacion automatizada.
- Agentes de codigo de larga duracion: con 1M tokens de contexto y un 20,5% en Ultra Long Horizon, puede mantener el estado de tareas que requieren muchas iteraciones sin perder el hilo del repositorio o de la conversacion.
- Asistencia en terminal y entornos de linea de comandos: su 46,2% en Terminal-Bench 4.0 lo orienta a tareas de shell, scripts y automatizacion de sistemas.
- Generacion de codigo en produccion: integrable via vLLM o SGLang en pipelines de CI/CD para generar parches, tests o documentacion tecnica con throughput alto (mas de 400 tokens/s en Bedrock).
- Analisis de bases de codigo extensas: la ventana de 1M tokens permite cargar fragmentos grandes de un repositorio para tareas de auditoria, busqueda semantica o explicacion de arquitectura.
- Despliegue en Bedrock con retencion cero de datos: para organizaciones que necesitan que Amazon no almacene prompts ni salidas, con precio de 1 USD por millon de tokens de entrada y 3 USD por millon de salida.
- Fine-tuning sobre el checkpoint BF16: para adaptar el modelo a dominios especificos de ingenieria mediante Hugging Face Transformers.

## Benchmarks y rendimiento

Resultados reportados en la model card (pass@1 salvo indicacion):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| Code Quality (rubrica) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | no disponible | no disponible | no disponible |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: los datos de la tabla de la model card estan truncados en la informacion proporcionada; las filas DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 solo incluyen el valor de Ergo. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la version MXFP4 ocupa 626 GB en disco; la inferencia requiere un nodo multi-GPU con al menos esa capacidad agregada de memoria. La version MXFP8 ocupa 1,17 TB y la BF16 2,22 TB.
- GPU recomendadas: nodos con multiples GPU de datacenter (A100 80 GB, H100 80 GB, H200) para servir el modelo completo; no cabe en una GPU de consumo.
- GPU de consumo: no es viable en RTX 4090 ni similares, dado el tamano del checkpoint y los 1,1 billones de parametros totales.
- Opciones de despliegue: SGLang y vLLM con soporte desde el primer dia; Hugging Face Transformers para inferencia y fine-tuning usando el checkpoint BF16; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo Turbo alcanza 2.200 tokens/s en vista previa limitada. No se dispone de cifras de throughput para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Ultra Long Horizon | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos | 1M | 65,4 | 20,5 | amazon-ergo-open-weight-license | Bedrock, HF (MXFP4/MXFP8/BF16) |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | 13,1 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | 9,7 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | 7,5 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | 6,0 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no estan disponibles en la informacion proporcionada; solo se dispone de sus puntuaciones en los benchmarks de la model card.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- La licencia amazon-ergo-open-weight-license no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- La version descrita es una cuantizacion de terceros (gartha-otto1) del checkpoint base de Amazon; no es una publicacion oficial y puede introducir degradacion respecto al BF16.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- El checkpoint MXFP4 requiere infraestructura multi-GPU de datacenter; no es desplegable en hardware de consumo.
- El modo Turbo esta en vista previa limitada y su precio no se ha anunciado.
- El informe de seguridad (Ergo Frontier Model Safety Report) esta pendiente de publicacion, por lo que las evaluaciones de seguridad no son verificables de forma independiente.
- Los benchmarks propios (FMR-Bench) son internos de Amazon y no auditables externamente.

## Enlaces

- Modelo en Hugging Face (cuantizacion MXFP4): https://huggingface.co/gartha-otto1/Ergo
- Checkpoint base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Version MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Cuenta de X de Amazon FMR: https://x.com/AmazonFMR
