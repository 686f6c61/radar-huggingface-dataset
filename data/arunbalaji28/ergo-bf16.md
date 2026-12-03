# arunbalaji28/Ergo-bf16

## Resumen

Amazon Ergo es un modelo de lenguaje de tipo mixture-of-experts (MoE) con 1,1 billones de parametros totales y 55 mil millones de parametros activos por token, desarrollado por Amazon (repositorio oficial bajo la organizacion Amazon-FMR). Esta disenado especificamente para ingenieria de software y flujos de trabajo agenticos, es decir, tareas de codigo de larga duracion que requieren planificacion multi-paso, uso de herramientas y edicion sostenida sobre repositorios reales. Su ventana de contexto alcanza 1 millon de tokens, lo que permite procesar bases de codigo completas o historiales de conversacion muy extensos sin truncamiento.

El modelo se distribuye en tres precisiones (MXFP4 de 626 GB, MXFP8 de 1,17 TB y BF16 de 2,22 TB) y esta disponible tanto en Amazon Bedrock como para despliegue propio mediante SGLang y vLLM. La relevancia actual radica en su posicionamiento como modelo abierto de referencia para tareas SWE (software engineering), con resultados declarados de 74,2% en DeepSWE y 65,4% en el benchmark interno FMR-Bench AI SWE, superando en la model card a alternativas como Kimi K3.1 Pro, GLM 5.3 o Mistral Large 4.

La ficha que sigue se basa exclusivamente en la informacion disponible en Hugging Face y en la model card publicada; los datos no confirmados se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer (detalles de capas no disponibles) |
| Parametros totales | 1.105.550.933.760 (~1,1 billones) |
| Parametros activos | 55 mil millones |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4, MXFP8, BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Ergo es un transformer con arquitectura de mezcla de expertos (MoE) en el que solo se activan 55 mil millones de parametros de los 1,1 billones totales en cada paso de inferencia. Esta relacion de activacion (aproximadamente un 5% del total) es la que permite combinar una capacidad de representacion propia de un modelo de escala frontera con un coste computacional y una latencia propios de un modelo mucho menor. La model card no detalla el numero de capas, el numero de expertos por capa ni la estrategia de enrutamiento.

No se dispone de informacion publica sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento. La model card menciona que el modelo fue evaluado para su publicacion bajo el Frontier Model Safety Framework de Amazon, con un informe de seguridad pendiente de publicacion. Tampoco se documentan innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal; lo unico reseñable en el plano de rendimiento es la velocidad declarada de mas de 400 tokens de salida por segundo en Bedrock, con un "modo turbo" que alcanza 2.200 tokens por segundo en preview limitada.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de dialogos multi-turno.
- Ingenieria de software: generacion, edicion y refactorizacion de codigo, con resultados destacados en benchmarks SWE.
- Razonamiento agentico multi-paso orientado a tareas de larga duracion (long-horizon), segun los benchmarks Ultra Long Horizon y Terminal-Bench 4.0.
- Procesamiento de contexto muy largo (1M tokens), adecuado para repositorios completos o sesiones de agente prolongadas.
- Uso en entornos de terminal y ejecucion de comandos (Terminal-Bench 4.0).
- Integracion con infraestructura de despliegue estandar (transformers, SGLang, vLLM) y con Amazon Bedrock.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Capacidades de vision o audio: no disponibles.
- Multilingue: limitado a ingles segun el campo `language` de la model card.

## Casos de uso

- Agentes de ingenieria de software autonomos: el modelo puede recibir un repositorio completo (hasta 1M tokens de contexto), planificar una modificacion multi-archivo y ejecutar los cambios de forma iterativa, apoyandose en sus resultados en DeepSWE y FMR-Bench AI SWE.
- Asistencia en terminal y automatizacion de operaciones: con 46,2% en Terminal-Bench 4.0, es adecuado para agentes que interpretan salidas de shell, depuran errores y ejecutan comandos en pipelines de CI/CD.
- Refactorizacion de bases de codigo legacy: la ventana de 1M tokens permite cargar modulos extensos y mantener coherencia entre ficheros sin trocear el contexto.
- Revision de codigo y control de calidad: su puntuacion de 32,1 en Code Quality (rubric score) lo hace util para revisiones automatizadas en pull requests dentro de flujos de integracion continua.
- Tareas de larga duracion con multiples pasos: su rendimiento de 20,5 en Ultra Long Horizon lo posiciona para agentes que mantienen estado durante horas o dias de trabajo.
- Despliegue en produccion a bajo coste por token: en Bedrock cuesta 1 USD por millon de tokens de entrada, 0,03 USD por millon de tokens de entrada en cache y 3 USD por millon de salida, con retencion cero de datos, lo que facilita su uso en entornos con requisitos de privacidad.
- Inferencia self-hosted en clusteres propios: con pesos MXFP4 (626 GB) y soporte de SGLang y vLLM desde el primer dia, encaja en infraestructuras con GPUs de gran memoria.

## Benchmarks y rendimiento

Resultados declarados en la model card (pass@1 salvo donde se indica):

| Benchmark | Ergo | Kimi K3.1 Pro | GLM 5.3 | Mistral Large 4 | Muse Spark Open | Beam | Inkling 2 Small | Nemotron 3 Ultra |
|---|---|---|---|---|---|---|---|---|
| FMR-Bench AI SWE (interno) | 65,4 | 58,6 | 44,3 | 39,4 | 28,1 | 26,4 | 51,3 | 4,1 |
| FMR-Bench Ultra Long Horizon | 20,5 | 13,1 | 9,7 | 7,5 | 1,2 | 0,8 | 6,0 | 0,0 |
| FMR-Bench Code Quality (rubric) | 32,1 | 28,1 | 19,7 | 20,4 | 8,3 | 5,4 | 26,6 | 1,4 |
| DeepSWE | 74,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| FrontierSWE v2 | 31,5 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Terminal-Bench 4.0 | 46,2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card solo incluye la tabla comparativa completa para los tres benchmarks internos de FMR-Bench; para DeepSWE, FrontierSWE v2 y Terminal-Bench 4.0 unicamente se publica el resultado de Ergo, sin cifras de los modelos comparados. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 2,22 TB, por lo que requieren multiples GPUs de 80 GB (del orden de 28 unidades) o equivalentes. En MXFP8 el peso baja a unos 1,17 TB y en MXFP4 a unos 626 GB, lo que reduce el numero de GPUs necesario pero sigue exigiendo un cluster multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB y H200 para despliegues en BF16 o MXFP8; el formato MXFP4 esta pensado para maximizar la eficiencia en hardware con soporte de tipos de baja precision.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090, 24 GB) ni en configuraciones multi-GPU de consumo razonables; el modelo es exclusivamente de clase servidor.
- Opciones de despliegue: vLLM (recipes.vllm.ai/Amazon-FMR/Ergo), SGLang (docs.sglang.io/cookbook/autoregressive/Amazon/Ergo), transformers, y Amazon Bedrock como servicio gestionado.
- Latencia y throughput: mas de 400 tokens de salida por segundo en Bedrock; el modo turbo alcanza 2.200 tokens por segundo en preview limitada, con precios pendientes de anuncio. No se han publicado cifras de latencia o throughput para despliegue self-hosted.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DeepSWE | FMR-Bench AI SWE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Amazon Ergo | 1,1 B totales / 55 B activos (MoE) | 1M | 74,2 | 65,4 | Amazon Ergo Open Weight License | Hugging Face, Bedrock, SGLang, vLLM |
| Kimi K3.1 Pro | no disponible | no disponible | no disponible | 58,6 | no disponible | no disponible |
| GLM 5.3 | no disponible | no disponible | no disponible | 44,3 | no disponible | no disponible |
| Mistral Large 4 | no disponible | no disponible | no disponible | 39,4 | no disponible | no disponible |

La comparativa se limita a los datos publicados en la model card de Ergo; para el resto de modelos no se dispone de especificaciones de parametros, contexto ni licencia en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles, por lo que su uso en castellano u otros idiomas no esta garantizado ni evaluado.
- Alucinacion: no se han publicado evaluaciones de factualidad ni tasas de alucinacion; en tareas de codigo el riesgo se traslada a APIs inventadas o cambios incorrectos que compilan pero no cumplen la especificacion.
- Sesgos: no se documentan analisis de sesgos en la model card; el informe de seguridad de Ergo esta pendiente de publicacion.
- Licencia: la Amazon Ergo Open Weight License es una licencia propia ("other"), no una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial, redistribucion o despliegue en produccion.
- Coste de infraestructura: incluso en MXFP4, el modelo requiere cientos de GB de VRAM, lo que excluye el despliegue en hardware de consumo y limita el self-hosting a organizaciones con clusters de GPUs de clase servidor.
- Repositorio espejo: el ID consultado (arunbalaji28/Ergo-bf16) es una copia no oficial; el repositorio de referencia es Amazon-FMR/Ergo-bf16, y conviene verificar la integridad de los pesos antes de usarlos.
- Benchmarks internos: parte de los resultados destacados (FMR-Bench) provienen de un benchmark interno de Amazon, no reproducible de forma independiente, y la tabla comparativa no incluye cifras de los competidores en DeepSWE, FrontierSWE v2 ni Terminal-Bench 4.0.
- Sin datos de entrenamiento: la ausencia de informacion sobre el corpus de entrenamiento y el proceso de alineamiento dificulta evaluar riesgos de contaminacion de benchmarks.

## Enlaces

- Hugging Face (espejo consultado): https://huggingface.co/arunbalaji28/Ergo-bf16
- Repositorio oficial BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Repositorio MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio MXFP8: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Blog de lanzamiento: https://www.aboutamazon.com/amazon-ergo
- Model card en Amazon Bedrock: https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html
- Licencia: https://huggingface.co/Amazon-FMR/Ergo-bf16/blob/main/LICENSE.md
- Receta de vLLM: https://recipes.vllm.ai/Amazon-FMR/Ergo
- Cookbook de SGLang: https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo
