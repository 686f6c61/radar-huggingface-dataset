# AMAImedia/Amazon-Ergo-1.1T-DSpark-BF16

## Resumen

Amazon Ergo 1.1T DSpark BF16 es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 1,1 billones de parametros totales y 55.000 millones de parametros activos por token, desarrollado por Amazon (repositorio original Amazon-FMR/Ergo-bf16) y redistribuido en Hugging Face por AMAImedia bajo el marco NOESIS. Esta disenado especificamente para ingenieria de software y flujos de trabajo agenticos de larga duracion, con una ventana de contexto de 1 millon de tokens. Su relevancia radica en combinar escala frontera con eficiencia de inferencia (solo 55B activos) y velocidades superiores a 400 tokens de salida por segundo en Amazon Bedrock.

El modelo se publica bajo la licencia open-weight de Amazon Ergo y esta disponible tanto en Amazon Bedrock (a 1 USD por millon de tokens de entrada y 3 USD por millon de salida) como para despliegue propio mediante SGLang y vLLM. La version alojada en este repositorio es la BF16 completa, con un tamano de repositorio de 2222,3 GB, lo que la hace apta para infraestructura de centro de datos pero no para hardware de consumo.

La model card reporta resultados destacados en benchmarks de ingenieria de software (74,2% en DeepSWE, 31,5% en FrontierSWE v2, 46,2% en Terminal-Bench 4.0) y una evaluacion de seguridad bajo el marco Frontier Model Safety de Amazon. El modelo solo declara soporte para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer |
| Parametros totales | 1.105.550.933.760 (1,1 billones) |
| Parametros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | BF16 (version publicada); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de mezcla de expertos con 1,1 billones de parametros totales de los que se activan 55.000 millones por token, lo que permite un coste de inferencia muy inferior al de un modelo denso del mismo tamano. La ventana de contexto alcanza 1 millon de tokens, orientada a tareas de ingenieria de software de horizonte largo y flujos agenticos multi-paso. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Entre las innovaciones destacadas figura un modo turbo que alcanza 2200 tokens de salida por segundo (en vista previa limitada) frente a los mas de 400 tokens por segundo del modo estandar en Amazon Bedrock. El modelo se distribuye con soporte nativo en SGLang y vLLM desde el primer dia. No se dispone de informacion publica sobre detalles de atencion, decodificacion especulativa u otras optimizaciones internas.

## Capacidades

- Generacion de texto conversacional en ingles.
- Ingenieria de software: resolucion de tareas de codigo complejas y de larga duracion (DeepSWE, FrontierSWE v2, Terminal-Bench 4.0).
- Flujos de trabajo agenticos multi-paso con razonamiento de horizonte largo (benchmark Ultra Long Horizon).
- Procesamiento de contextos de hasta 1 millon de tokens, adecuado para repositorios completos o sesiones prolongadas.
- Integracion con herramientas y function calling: la model card menciona compatibilidad con endpoints y despliegue en SGLang/vLLM, aunque no detalla el esquema de tool calling.
- Modo turbo de alta velocidad (2200 tokens/s) en vista previa limitada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Ingenieria de software asistida: el modelo puede abordar tareas de reparacion y desarrollo sobre repositorios completos gracias a su contexto de 1M tokens, con resultados reportados del 74,2% en DeepSWE.
- Agentes autonomos de larga duracion: su rendimiento en Ultra Long Horizon (20,5% pass@1) lo hace adecuado para pipelines agenticos que encadenan decenas de pasos con estado persistente.
- Automatizacion de terminal y operaciones: con un 46,2% en Terminal-Bench 4.0, puede emplearse en agentes que ejecutan comandos y resuelven incidencias en entornos de shell.
- Revision de codigo a gran escala: la ventana de 1M tokens permite analizar diferencias y ficheros completos en una sola pasada sin troceado.
- Despliegue en produccion en la nube: disponible en Amazon Bedrock con retencion cero de datos y precios de 1/3 USD por millon de tokens de entrada/salida, apto para cargas empresariales.
- Servicio de inferencia propio de alta velocidad: mediante SGLang o vLLM en infraestructura con GPUs de centro de datos, con throughput superior a 400 tokens/s.
- Plataformas de doblaje y automatizacion multilingue: el marco NOESIS/AMAImedia lo integra en su plataforma de doblaje automatizado, aunque el modelo solo declara ingles.

## Benchmarks y rendimiento

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (pass@1) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon (pass@1) | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 provienen de los highlights de la model card; la tabla comparativa solo incluye FMR-Bench AI SWE y Ultra Long Horizon. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2210 GB solo para pesos (1,1 billones de parametros a 2 bytes), lo que exige multiples GPUs de centro de datos.
- GPUs recomendadas: nodos multi-GPU con H100, H200 o Blackwell; no es viable en una sola GPU.
- GPU de consumo: no cabe en ninguna GPU consumer, ni siquiera con cuantizacion agresiva, dado el tamano total del modelo.
- Opciones de despliegue: SGLang y vLLM con soporte nativo; Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; modo turbo de 2200 tokens/s en vista previa limitada. No se dispone de cifras de latencia para despliegue propio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amazon Ergo 1.1T | 1,1T totales / 55B activos | 1M | 65,4 | amazon-ergo-open-weight-license | Bedrock, SGLang, vLLM, HF |
| Kimi K3.1 Pro | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | 39,4 | no disponible | no disponible |
| Inkling 2 Small | no disponible | no disponible | 51,3 | no disponible | no disponible |

Los datos de parametros, contexto y licencia de los modelos comparados no figuran en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles segun los metadatos; no se declaran capacidades multilingues.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en tareas de codigo y agenticas de horizonte largo.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es imprescindible revisar sus terminos antes de un uso comercial.
- El repositorio es una redistribucion de AMAImedia (NOESIS) del modelo original de Amazon-FMR; conviene verificar la integridad y procedencia de los pesos.
- El tamano de 2222,3 GB y la necesidad de multiples GPUs de centro de datos limitan su uso a organizaciones con infraestructura dedicada.
- No se detallan sesgos conocidos, composicion del dataset de entrenamiento ni procesos de alineacion, lo que dificulta evaluar riesgos especificos.
- El modo turbo (2200 tokens/s) esta en vista previa limitada y su precio aun no se ha anunciado.
- La model card incluye llamadas a donaciones y enlaces externos ajenos al modelo; no deben interpretarse como parte de la documentacion tecnica.

## Enlaces

- Hugging Face: https://huggingface.co/AMAImedia/Amazon-Ergo-1.1T-DSpark-BF16
- Repositorio original: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Amazon Bedrock (model card): https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Receta vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
- Web AMAImedia: https://www.amaimedia.com
- X (Twitter): https://x.com/AMAImediacom
- LinkedIn: https://www.linkedin.com/in/ilia-bolotnikov
- Telegram: https://t.me/djbionicl
