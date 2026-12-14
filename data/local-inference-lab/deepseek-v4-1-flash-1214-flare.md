# local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE

## Resumen

DeepSeek-V4.1-Flash-1214-FLARE es un paquete de pesos preparado y firmado para el runtime de inferencia Flare, desarrollado por NVIDIA, a partir del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`. No es un modelo nuevo, sino una distribucion optimizada del checkpoint original de DeepSeek para servir en local sobre GPUs Blackwell (SM120) mediante tensor-parallel en configuraciones de 3 o 4 GPUs.

El modelo base es un transformer de mezcla de expertos (MoE) multimodal texto-imagen con 40 capas, anchura oculta de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas un experto compartido y enrutamiento top-6. Su ventana de contexto alcanza 1.048.576 tokens y los pesos de los expertos se almacenan en formato MXFP4 con bloques de 32x32 y escalas E8M0. El paquete FLARE anade kernels precompilados, grafos de ejecucion capturados y verificacion de firma del publicador, eliminando Python y la compilacion en tiempo de ejecucion.

La relevancia de esta publicacion radica en que permite desplegar un modelo MoE de gran tamano en hardware de estacion de trabajo (hasta 4x RTX PRO 6000 Blackwell de 96 GB) con una API compatible con OpenAI, sin depender de vLLM, SGLang, llama.cpp ni Transformers, que no pueden cargar este formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto e imagen) con 40 capas y 3 capas MTP de borrador |
| Parametros totales | no disponible (peso del paquete ~481 GiB en MXFP4) |
| Parametros activos | no disponible (384 expertos enrutados + 1 compartido, top-6) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4 (bloques 32x32, escalas E8M0); escalas CSF comprimidas sin perdida |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Flare firmado (`model.safetensors` como primario + ficheros companion direccionados por contenido + `publisher.json`) |
| Anchura oculta | 5.120 |
| Cabezas de atencion | 64 |
| Vocabulario | 129.280 entradas |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, anchura oculta de 5.120, 64 cabezas de atencion, 384 expertos enrutados mas un experto compartido y enrutamiento top-6. Incluye tres capas MTP (multi-token prediction) de borrador, que Flare aprovecha para verificacion especulativa adaptativa (MTP-7 con presupuesto 256 en TP=4 y MTP-5 con presupuesto 64 en TP=3). Los pesos de los expertos se almacenan en MXFP4 con bloques de 32x32 y escalas E8M0, y el paquete conserva las escalas CSF inline comprimidas sin perdida.

El paquete FLARE no reentrena el modelo: prepara el checkpoint para cada plataforma compilando kernels y capturando grafos de ejecucion. En la revision `gb202` se comparten shards canonicos con `LCM=12` entre los despliegues `gb202-tp4` (4 GPUs, `C=64`, ~21,96M tokens de KV) y `gb202-tp3` (3 GPUs, `C=16`, ~2,31M tokens de KV, ajuste nativo de `128K x C=16`) dentro de un unico paquete firmado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multimodal (texto e imagen) con entradas `image_url` en formato PNG, JPEG o WebP estatico.
- Presupuesto de 4.096 tokens visuales por peticion y `image_concurrency=4`.
- Contexto de hasta 1.048.576 tokens por peticion.
- Soporte de llamada a herramientas en paralelo (parallel tool calling), segun la model card del modelo base.
- Mejoras declaradas en benchmarks de agentes de codigo, ciencia, GUI y matematicas de investigacion.
- API compatible con OpenAI bajo el nombre de modelo `DeepSeek-V4.1-Flash`, con endpoint `/v1` y health en `/health`.
- Verificacion de firma del publicador antes de cargar el paquete.
- Soporte de tensor-parallel en multiples GPUs o hosts mediante Orbit.
- Tablas de embeddings Engram en RAM del sistema o en NVMe local.

## Casos de uso

- Agentes de codigo en local: el modelo soporta llamadas a herramientas en paralelo y un contexto de 1M tokens, lo que permite mantener repositorios completos en la ventana y encadenar pasos de edicion y ejecucion de tests sin salir del entorno local.
- Analisis de documentos largos con imagenes: informes, planos o capturas de GUI se pueden enviar como `image_url` junto a texto extenso, aprovechando el presupuesto de 4.096 tokens visuales y el contexto de 1M tokens para resumir o extraer datos.
- Asistentes de investigacion matematica: las mejoras declaradas en benchmarks de matematicas de investigacion y ciencia lo hacen adecuado para razonamiento multi-paso con verificacion especulativa MTP, reduciendo latencia en cadenas largas.
- Automatizacion de interfaces graficas (GUI): el modelo procesa capturas de pantalla y puede integrarse en agentes que interpretan el estado de una aplicacion y proponen acciones, con hasta 64 peticiones concurrentes en TP=4.
- Servicio interno con API OpenAI-compatible: al exponer `/v1` con el nombre `DeepSeek-V4.1-Flash`, se puede conectar a clientes existentes (SDKs de OpenAI, frameworks de agentes) sin adaptar el codigo de integracion.
- Procesamiento por lotes de imagenes y texto en una estacion de trabajo: con 3 o 4 RTX PRO 6000 Blackwell de 96 GB se puede servir el modelo en local para tareas de extraccion y clasificacion multimodal sin depender de la nube.
- Evaluacion de modelos en entorno aislado: la firma del paquete y la ausencia de Python en el runtime facilitan despliegues reproducibles en entornos con requisitos de integridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mejoras en benchmarks de agentes de codigo, ciencia, GUI y matematicas de investigacion, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM: el paquete `gb202` ocupa ~481 GiB y requiere 3 o 4 GPUs de 96 GB (RTX PRO 6000 Blackwell, SM120) en un mismo host Linux x86-64.
- Configuracion `gb202-tp4`: 4x 96 GB, `C=64`, hasta 64 peticiones concurrentes, chunks de prefill de 16.384 tokens, MTP-7 con presupuesto 256 y ~21,96M tokens de KV (73,6 GiB).
- Configuracion `gb202-tp3`: 3x 96 GB, `C=16`, hasta 16 peticiones concurrentes, chunks de prefill de 16.896 tokens, MTP-5 con presupuesto 64 y ~2,31M tokens de KV (5,9 GiB), con ajuste nativo de `128K x C=16`.
- RAM del sistema: >= 320 GiB si las tablas de embeddings Engram se mantienen en RAM (`--embedding-table-storage ram`); ~70-150 GiB si se leen desde NVMe local (`--embedding-table-storage disk`).
- No cabe en GPUs de consumo (RTX 4090, etc.) ni en A100/H100 de 80 GB por el tamano del paquete y el requisito de SM120.
- Despliegue: runtime Flare (contenedor `ghcr.io/local-inference-lab/flare:release` v0.7.4 o paquete APT `flare-inference` en Ubuntu/DGX OS). No es compatible con Transformers, vLLM, SGLang ni llama.cpp.
- Nota de despliegue: en `flare <= v0.7.4` con `gb202` es necesario pasar `CUDA_DEVICE_MAX_CONNECTIONS=32` para evitar aliasing en SM120; se corrige automaticamente en v0.7.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-FLARE | no disponible (paquete ~481 GiB MXFP4) | 1.048.576 | Paquete Flare firmado, solo runtime Flare | MIT | Hugging Face, revision `gb202` |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | 1.048.576 | Checkpoint original, cargable en runtimes estandar | MIT | Hugging Face |
| Otros MoE multimodales de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. La diferencia principal frente al checkpoint base es el formato: FLARE solo se carga con el runtime Flare, mientras que el checkpoint original es el que usan Transformers, vLLM, SGLang o llama.cpp.

## Limitaciones y advertencias

- El formato FLARE no es portable: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.
- Requiere hardware muy especifico: 3 o 4 RTX PRO 6000 Blackwell de 96 GB (SM120) en Linux x86-64; no hay soporte para otras GPUs en la informacion disponible.
- El paquete ocupa ~481 GiB, por lo que el almacenamiento y la descarga son considerables.
- Los ficheros primarios, companion y `publisher.json` deben mantenerse juntos con sus nombres originales; no se deben mezclar ficheros entre revisiones.
- En `flare <= v0.7.4` con `gb202` hay que fijar `CUDA_DEVICE_MAX_CONNECTIONS=32` para evitar problemas de aliasing en SM120.
- La configuracion TP=3 limita la concurrencia a 16 peticiones y el KV a ~2,31M tokens, frente a 64 peticiones y ~21,96M en TP=4.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni idiomas soportados.
- La licencia MIT del modelo base permite uso comercial, pero el runtime Flare y sus paquetes pueden tener condiciones propias que no se detallan en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Setup `gb202`: https://huggingface.co/local-inference-lab/DeepSeek-V4.1-Flash-1214-FLARE/blob/gb202/README.md
- Runtime Flare (NVIDIA): https://github.com/NVIDIA/flare-local-inference
- Pull request de correccion SM120: https://github.com/NVIDIA/hyperflare-inference/pull/961
