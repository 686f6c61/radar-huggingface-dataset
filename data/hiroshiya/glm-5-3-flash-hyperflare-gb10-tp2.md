# hiroshiya/GLM-5.3-Flash-HYPERFLARE-GB10-TP2

## Resumen

GLM-5.3-Flash-HYPERFLARE-GB10-TP2 es un paquete de inferencia preparado y firmado para servir el modelo GLM-5.3-Flash en configuracion tensor-parallel de dos nodos, publicado por el usuario hiroshiya sobre el checkpoint base `nvidia/GLM-5.3-Flash-FP4-Local`. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue que empaqueta pesos en FP4 (NVFP4) junto con kernels precompilados para la arquitectura SM121 de los sistemas GB10 (DGX Spark), de modo que el runtime Hyperflare de NVIDIA pueda cargarlo directamente en GPU sin compilacion en tiempo de ejecucion ni dependencias de Python.

El modelo subyacente es GLM-5.3-Flash, un modelo multimodal image-text-to-text de la familia GLM distribuido por NVIDIA en formato FP4 para despliegue local. El paquete anade soporte de vision y una ventana de contexto de 1.048.576 tokens, con una cache KV de aproximadamente 4,5 millones de tokens, lo que lo situa en la categoria de modelos de contexto largo orientados a cargas de trabajo agénticas y de documento extenso.

Su relevancia es fundamentalmente practica: demuestra un flujo de despliegue reproducible sobre hardware de sobremesa de NVIDIA (dos DGX Spark conectados por ConnectX-7) evitando las fricciones habituales de vLLM en estos entornos, como arranques en frio lentos o problemas de compatibilidad. La licencia es el NVIDIA Open Model Agreement, no una licencia de codigo abierto permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); paquete compilado para SM121 (GB10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | FP4 / NVFP4 (formato del checkpoint base) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement |
| Formato de pesos | Paquete de runtime Hyperflare (pesos FP4 + kernels precompilados y grafos capturados) |
| Vocabulario | 154.880 tokens |
| Chunk de prefill | 4.096 tokens |
| Concurrencia | 4 peticiones, 2 ranks |
| Cache KV | ~4,5 millones de tokens (estado de continuacion, latente paginado) |
| Decodificacion especulativa | MTP, anchuras 1, 2, 4 y 6 (fijada a 5 tokens de borrador en el export) |
| Tamano del repositorio | 359,7 GB |
| Hardware objetivo | 2x DGX Spark (GB10 / SM121) con ConnectX-7 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base GLM-5.3-Flash (numero de capas, dimension oculta, si emplea mezcla de expertos o atencion lineal). Lo que si se documenta es la capa de despliegue: Hyperflare (anteriormente Flare) es un runtime de inferencia de NVIDIA escrito en Rust que sirve paquetes firmados directamente en GPU mediante kernels precompilados y grafos de ejecucion capturados, sin Python ni compilacion en runtime. El paralelismo entre nodos se realiza a traves de Orbit sobre RoCE, sin necesidad de CUDA runtime ni NCCL.

El paquete incorpora decodificacion especulativa basada en MTP (multi-token prediction) con anchuras de 1, 2, 4 y 6, aunque el export fija el limite en 5 tokens de borrador, valor no modificable sin reexportar. Tambien fija la concurrencia (4 peticiones sobre 2 ranks) y el tamano de chunk de prefill (4.096 tokens). No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Generacion de texto y razonamiento sobre contextos de hasta 1.048.576 tokens.
- Procesamiento multimodal image-text-to-text: el paquete se sirve con soporte de vision activado.
- Cache KV de aproximadamente 4,5 millones de tokens, adecuada para sesiones largas y multiples historiales concurrentes.
- Decodificacion especulativa MTP para acelerar la generacion.
- API compatible con OpenAI expuesta por el runtime Hyperflare.
- Verificacion de firma del publicador antes de cargar el paquete.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades agenticas y de razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentacion extensa: con una ventana de 1.048.576 tokens, el modelo puede ingerir contratos completos, expedientes o bases de codigo de gran tamano en una sola pasada sin fragmentacion ni recuperacion externa.
- Procesamiento de imagenes y texto combinados: al servirse con vision activada, resulta adecuado para extraer informacion de capturas, diagramas o documentos escaneados junto a instrucciones textuales.
- Asistentes de larga duracion: la cache de estado de continuacion y el almacenamiento latente paginado permiten mantener conversaciones multi-turno prolongadas sin reconstruir el contexto en cada peticion.
- Despliegue en entornos de laboratorio o edge con hardware NVIDIA de sobremesa: dos DGX Spark conectados por ConnectX-7 ofrecen una alternativa sin Docker ni variables de entorno complejas frente a vLLM.
- Evaluacion y prototipado de modelos FP4: el paquete permite medir el comportamiento real de GLM-5.3-Flash en cuantizacion NVFP4 sobre SM121 antes de comprometerse con infraestructura mayor.
- Reproduccion de resultados de inferencia: al estar el runtime fijado a un commit concreto (`0f1a46ab`) y el checkpoint base a otro (`76348ddb`), el paquete sirve para replicar experimentos de forma determinista.
- Servicio interno con API compatible con OpenAI: integrable en herramientas que ya consumen la interfaz de OpenAI sin adaptadores adicionales.

## Benchmarks y rendimiento

La model card remite a un fichero BENCH.md con resultados generados con `llama-benchy` sobre una configuracion de doble Asus GX10, pero los valores numericos no se incluyen en la informacion proporcionada.

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Dos DGX Spark (FE o variantes) conectados mediante cable QSFP-56 sobre ConnectX-7 a 200 GbE, con RoCE configurado.
- Almacenamiento: al menos ~185 GiB libres (unos 10 GiB para compilar `flare` y ~181 GiB para el paquete).
- Driver NVIDIA R580 o superior en ambos nodos.
- Tensor parallel fijado a 2; no es posible TP=4 con este paquete sin reexportarlo.
- CUDA runtime y NCCL no son necesarios para servir: el paralelismo entre nodos corre directamente sobre RoCE.
- Compilacion de `flare` desde fuente requiere `rustc` y `cargo` recientes, ademas de build-essential, cmake, ninja-build, pkg-config, protobuf-compiler, libssl-dev, python3-dev, liburing-dev y libibverbs-dev (o sus equivalentes en Fedora).
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el paquete esta disenado para GB10 y un total de ~181 GiB de pesos distribuidos en dos nodos.
- Opciones de despliegue: ejecutable `flare` instalado via repositorio APT firmado, o imagen de contenedor. vLLM, llama.cpp, Ollama y TGI no son compatibles con este paquete.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| GLM-5.3-Flash-HYPERFLARE-GB10-TP2 (este) | no disponible | 1.048.576 | FP4/NVFP4 | NVIDIA Open Model Agreement | 2x DGX Spark (GB10) |
| nvidia/GLM-5.3-Flash-FP4-Local | no disponible | no disponible | FP4 | NVIDIA Open Model Agreement | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion suficiente para establecer una comparativa con modelos alternativos de la misma categoria, tamano o tarea.

## Limitaciones y advertencias

- Las propiedades del paquete estan fijadas en el export: concurrencia de 4 peticiones, chunk de prefill de 4.096 tokens y un maximo de 5 tokens especulativos. Modificarlas exige reexportar el paquete.
- Tensor parallel limitado a 2; no admite TP=4 sin reexportacion.
- Dependencia estricta de hardware GB10/SM121 y de dos nodos DGX Spark con ConnectX-7; no es portable a otras GPU.
- El runtime Hyperflare evoluciona rapidamente y puede introducir cambios incompatibles entre releases; se recomienda fijar el commit `0f1a46ab`.
- La licencia NVIDIA Open Model Agreement no es de codigo abierto permisiva: conviene revisar sus terminos antes de cualquier uso comercial.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni limitaciones idiomaticas del modelo base.
- El paquete tiene 0 descargas y solo 2 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria amplia.
- La documentacion de Hyperflare es, segun el propio autor, confusa y extensa, lo que eleva la curva de aprendizaje.
- Al ser un artefacto de despliegue sobre un checkpoint de terceros, la responsabilidad sobre el comportamiento del modelo recae en el modelo base, no en el empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hiroshiya/GLM-5.3-Flash-HYPERFLARE-GB10-TP2
- Checkpoint base: https://huggingface.co/nvidia/GLM-5.3-Flash-FP4-Local
- Repositorio del autor: https://github.com/hiroshi-ya/GLM-5.3-Flash-HYPERFLARE-TP2
- Runtime Hyperflare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Hyperflare (antes Flare) local inference: https://github.com/NVIDIA/flare-local-inference
- Releases de Hyperflare: https://github.com/NVIDIA/hyperflare-inference/releases
- Guia de conexion de multiples DGX Spark: https://build.nvidia.com/spark/connect-multiple-sparks/overview
- Herramienta de benchmarks llama-benchy: https://github.com/eugr/llama-benchy
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
