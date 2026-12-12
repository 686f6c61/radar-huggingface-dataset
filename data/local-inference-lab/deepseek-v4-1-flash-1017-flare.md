# local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE

## Resumen

DeepSeek-V4.1-Flash-1017-FLARE es un paquete de pesos preparados y firmados para el runtime de inferencia Flare, desarrollado por NVIDIA, que empaqueta el modelo DeepSeek V4.1 Flash 1017 de DeepSeek para servir en configuraciones tensor-parallel de 3 y 4 GPUs. No se trata de un modelo nuevo, sino de una distribucion optimizada del checkpoint original: pesos precompilados, kernels compilados, grafos de ejecucion capturados y metadatos firmados que permiten arrancar el modelo sin Python ni compilacion en tiempo de ejecucion.

El modelo base es un transformer de tipo mixture-of-experts multimodal (texto e imagen) con 40 capas, anchura oculta de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas un experto compartido, enrutamiento top-6 y un vocabulario de 129.280 entradas. Su ventana de contexto alcanza 1.048.576 tokens por peticion, e incorpora tres capas MTP (multi-token prediction) para decodificacion especulativa. Los pesos de los expertos se almacenan en MXFP4 con bloques 32x32 y escalas E8M0.

La relevancia de este repositorio es practica: permite desplegar un modelo de contexto de un millon de tokens en hardware local de gama alta (RTX PRO 6000 Blackwell de 96 GB o DGX Spark GB10) con una API compatible con OpenAI, verificacion de firma del publicador y soporte multi-host mediante Orbit. El paquete completo ocupa aproximadamente 481 GiB en la variante gb202 y unos 490 GB en la variante gb10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 3 capas MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (384 expertos enrutados + 1 compartido, top-6) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (expertos, bloques 32x32, escalas E8M0); CSF inline para escalas de expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare propietario (model.safetensors de metadatos, ficheros companion content-addressed, publisher.json); no compatible con Transformers, vLLM, SGLang ni llama.cpp |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer con mezcla de expertos: 40 capas, hidden width de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas uno compartido con enrutamiento top-6, y un vocabulario de 129.280 tokens. Incorpora tres capas MTP (multi-token prediction) que habilitan decodificacion especulativa adaptativa (MTP-7 en la configuracion gb202-tp4). El checkpoint almacena los pesos de los expertos en MXFP4 con bloques de 32x32 y escalas E8M0, lo que reduce el espacio ocupado por los expertos manteniendo precision razonable.

El repositorio no documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esa informacion corresponde a la model card del modelo base y no se incluye aqui. La innovacion tecnica destacable de este paquete es el formato Flare: pesos preparados y firmados con kernels precompilados y grafos de ejecucion capturados, sin Python ni compilacion en runtime. La variante gb202 comparte 443,4 GiB de shards canonicos LCM=12 entre los despliegues TP=4 y TP=3 en un unico paquete firmado, conservando las escalas CSF inline comprimidas sin perdida. La variante gb10 anade cabezas con weight-streaming SM121 .cs y colectivos RoCEv2 solapados por row-shard para servir a traves de cuatro hosts DGX Spark.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text).
- Contexto ultralargo: hasta 1.048.576 tokens por peticion, adecuado para documentos extensos, bases de codigo completas o conversaciones de muchas vueltas.
- Decodificacion especulativa mediante capas MTP: MTP-7 adaptativo en gb202-tp4, con prefill en fragmentos de 16.384 tokens y hasta 64 peticiones concurrentes.
- Servicio de API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`, con endpoint `/v1` y health check en `/health`.
- Despliegue tensor-parallel: TP=3 y TP=4 en gb202 (3 o 4 RTX PRO 6000 Blackwell de 96 GB en un solo host), TP=4 multi-host en gb10 (4 DGX Spark).
- Verificacion de firma del publicador antes de cargar el paquete, con trust store persistente para la aceptacion de licencia.
- Soporte multi-host mediante Orbit para colectivos entre GPUs y hosts.
- Capacidades de tool calling, agentes o thinking mode: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto, el modelo puede ingerir una base de codigo entera o un monorepo de gran tamano en una sola peticion y responder preguntas sobre arquitectura, dependencias o cambios, sin necesidad de trocear el codigo.
- Procesamiento de documentacion legal o cientifica extensa: contratos, expedientes o articulos de cientos de paginas caben en una unica ventana, lo que permite resumir, comparar clausulas o extraer entidades manteniendo la coherencia global del documento.
- Asistentes multimodales sobre capturas y diagramas: al aceptar imagen y texto, sirve para interpretar diagramas de arquitectura, capturas de pantalla de errores o tablas escaneadas junto con instrucciones textuales en la misma peticion.
- Inferencia local en infraestructura propia: el paquete Flare esta pensado para servirse en 3 o 4 GPUs de 96 GB en un solo host (gb202) o en cuatro DGX Spark (gb10), lo que permite mantener datos sensibles dentro del perimetro sin depender de APIs externas.
- Servicio interno compatible con OpenAI: al exponer `/v1` con el nombre `DeepSeek-V4.1-Flash`, se puede conectar a clientes y frameworks que ya hablan el protocolo de OpenAI sin adaptadores adicionales.
- Atencion al cliente con contexto largo: conversaciones multi-turno con historial extenso e imagenes adjuntas (por ejemplo, capturas de producto o facturas) caben en la ventana de un millon de tokens, con hasta 64 peticiones concurrentes en gb202-tp4.
- Despliegue por lotes de evaluaciones: el prefill en fragmentos de 16.384 tokens y el soporte de 21,98M tokens KV en gb202-tp4 permiten procesar grandes volumenes de documentos en paralelo en un solo nodo.

## Benchmarks y rendimiento

La informacion disponible incluye datos de rendimiento del runtime Flare, no del modelo frente a otros modelos:

| Metrica | gb202-tp4 | gb202-tp3 | gb10-tp4 |
|---|---|---|---|
| GPUs | 4x RTX PRO 6000 Blackwell 96 GB | 3x RTX PRO 6000 Blackwell 96 GB | 4x DGX Spark GB10 (multi-host) |
| Peticiones concurrentes | 64 | 16 | no disponible |
| Prefill (fragmento) | 16.384 tokens | no disponible | no disponible |
| Presupuesto KV | 21,98M tokens | 2,21M tokens | no disponible |
| Tamano del paquete | ~481 GiB (compartido con tp3) | ~481 GiB (compartido con tp4) | ~490 GB |
| Decodificacion especulativa | MTP-7 adaptativo | no disponible | no disponible |

No se han publicado resultados de benchmarks del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: el paquete gb202 ocupa ~481 GiB y requiere 3 o 4 GPUs de 96 GB; el paquete gb10 ocupa ~490 GB repartidos en 4 DGX Spark.
- GPUs recomendadas: RTX PRO 6000 Blackwell de 96 GB (SM120) en un solo host para gb202; DGX Spark GB10 (SM121) en cuatro hosts para gb10.
- Cabe en GPU de consumo: no; se necesitan GPUs profesionales o de centro de datos con 96 GB por unidad y un minimo de 3.
- Opciones de despliegue: exclusivamente el runtime Flare (binario `flare` via APT firmado o imagen de contenedor `ghcr.io/local-inference-lab/flare:release`). No es compatible con vLLM, SGLang, llama.cpp, Ollama ni Transformers.
- Alternativas para menos GPUs: los paquetes companion TrellisMX de 3,00 bpw (TP=1/2/3 con offload, 20,46M KV en 3 GPUs, 2.029 tok/s con C=32) y 2,35 bpw (TP=1/2 con offload, 7,03M KV en 2 GPUs, 1.105 tok/s con C=16) permiten servir en 1 o 2 GPUs de 96 GB con offload de expertos a CPU-RAM.
- Latencia y throughput: solo se documenta throughput para los paquetes TrellisMX companion (2.029 tok/s y 1.105 tok/s en los escenarios indicados); para los paquetes gb202 y gb10 no se proporcionan cifras de latencia o throughput en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Hardware |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-FLARE (este) | MoE 384+1 expertos, top-6 | 1.048.576 | MIT | Paquete Flare firmado | 3-4x 96 GB (gb202) o 4x DGX Spark (gb10) |
| DeepSeek-V4.1-Flash-1017 (base) | MoE 384+1 expertos, top-6 | 1.048.576 | MIT | safetensors (checkpoint original) | segun runtime (vLLM, SGLang, etc.) |
| DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE | MoE, cuantizacion 3,00 bpw | 1.048.576 | MIT | Paquete Flare | 3x 96 GB o TP=3/2/1 con offload |
| DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE | MoE, cuantizacion 2,35 bpw | 1.048.576 | MIT | Paquete Flare | 2x 96 GB o TP=2/1 con offload |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye modelos de otros desarrolladores con los que contrastar. Las diferencias entre variantes estan en el nivel de cuantizacion, el numero de GPUs necesarias y el presupuesto KV resultante.

## Limitaciones y advertencias

- Formato cerrado: el paquete Flare no se puede cargar con Transformers, vLLM, SGLang ni llama.cpp; obliga a usar el runtime Flare de NVIDIA y su flujo de descarga y verificacion.
- Requisito de hardware estricto: minimo 3 GPUs de 96 GB (gb202) o 4 DGX Spark (gb10); no hay soporte para GPUs de consumo.
- Integridad del paquete: el README advierte de mantener el fichero primario, todos los companion y `publisher.json` juntos con sus nombres originales, y de no mezclar ficheros entre revisiones.
- Idiomas soportados: no disponibles en la informacion proporcionada; no se puede confirmar cobertura multilingue.
- Sesgos y alucinacion: no hay informacion sobre sesgos conocidos ni tasas de alucinacion en la documentacion disponible; como modelo generativo, mantiene el riesgo habitual y requiere validacion en produccion.
- Licencia MIT: permite uso comercial, pero la aceptacion de la licencia y del publicador se gestiona a traves del trust store de Flare, lo que anade un paso operativo en cada despliegue nuevo.
- Presupuesto KV asimetrico entre despliegues: gb202-tp3 solo soporta 2,21M tokens KV frente a 21,98M en gb202-tp4; planificar la concurrencia en funcion del despliegue elegido.
- Datos de entrenamiento y benchmarks del modelo no documentados en esta fuente; no se pueden verificar capacidades especificas (tool calling, agentes, thinking mode) a partir de la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Runtime Flare (GitHub): https://github.com/NVIDIA/flare-local-inference
- Guia de instalacion gb202: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb202/README.md
- Guia de instalacion gb10: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-FLARE/blob/gb10/README.md
- Variante TrellisMX 3,00 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-3.00bpw-FLARE
- Variante TrellisMX 2,35 bpw: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1017-TrellisMX-2.35bpw-FLARE
- Imagen de contenedor: ghcr.io/local-inference-lab/flare:release
