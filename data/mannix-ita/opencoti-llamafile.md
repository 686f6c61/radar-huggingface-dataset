# ManniX-ITA/opencoti-llamafile

## Resumen

opencoti-llamafile es un binario autoejecutable (formato APE, *Actually Portable Executable*) derivado de Mozilla-Ocho llamafile y mantenido por ManniX-ITA, que empaqueta en un solo archivo un motor de inferencia basado en llama.cpp con una serie de parches propios denominada opencoti. No es un modelo de pesos, sino infraestructura de despliegue: cualquier GGUF que cargue en llama.cpp upstream carga aqui, aunque las optimizaciones de opencoti estan construidas y validadas especificamente para las familias Gemma-4 (objetivo principal) y Qwen (secundario / verificacion).

El proyecto anade gestion avanzada de la cache KV (residencia y cuantizacion PolyKV y KVarN, ventana deslizante de KV que permite una cache mayor que la VRAM), servicio multipesion elastico con slots elasticos y puerta de admision KV que devuelve 429 con `Retry-After`, pools de prefijos compartidos PolyKV con plano de control REST, extension de contexto largo DCA, decodificacion especulativa MTP, atencion dispersa, duplicacion de capas RYS, backends GPU CUDA y Vulkan, y una API de introspeccion y control en tiempo de ejecucion.

Su relevancia practica radica en el formato de distribucion: un unico ejecutable de ~1,7 GB para Windows y Linux x86_64 que incluye todas las bibliotecas CUDA 13 (sm_75/80/86/89/90/120) y Vulkan, de modo que el usuario solo necesita el driver de la GPU, sin CUDA Toolkit ni MSVC. El repositorio, de 398,8 GB, agrupa tambien los artefactos antiguos archivados, la serie completa de parches en `patches/` y la documentacion en `docs/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Motor de inferencia (fork parcheado de Mozilla-Ocho llamafile sobre llama.cpp); no es un modelo de pesos |
| Parametros totales | No aplica (segun el GGUF cargado) |
| Parametros activos | No aplica (segun el GGUF cargado) |
| Longitud de contexto | Depende del GGUF; extension de contexto largo DCA disponible para modelos de clase 1M (validado en Qwen2.5-14B-1M) |
| Tipos de cuantizacion | GGUF (cuantizaciones estandar de llama.cpp) mas cuantizacion avanzada de cache KV: PolyKV y KVarN |
| Idiomas soportados | No disponible (depende del modelo GGUF cargado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; el propio motor se distribuye como ejecutable unico `.llamafile` / `.llamafile.exe`, con variante dividida en `components/` (engine, cuda, cuda12, sbsa, vulkan, macos, media) |

## Arquitectura y entrenamiento

El motor hereda la arquitectura de llamafile: un binario poliglota APE que ejecuta llamafile/llama.cpp de forma nativa en x86_64 y aarch64 sobre Linux, Windows, macOS y BSD, con bibliotecas GPU embebidas que se extraen en tiempo de ejecucion junto al ejecutable (en `<exe folder>/.llamafile/v/opencoti-<ver>-<tag>/p/...`) porque una biblioteca GPU no puede cargarse desde el interior del archivo. Las variantes difieren solo en las bibliotecas GPU incluidas: universal (~1,7 GB, Windows + Linux x86_64), win-x86_64-gpu (~0,9 GB), win-x86_64-gpu-cuda12 (~0,45 GB para tarjetas anteriores a sm_75), x86_64 (~1,2 GB) y aarch64 (~0,47 GB, con CUDA 13 sbsa para sm_110 DGX Spark GB10 / Jetson Thor y sm_121). En Windows las bibliotecas se compilan en modo compresion de tamano para no superar el limite de 4 GiB por ejecutable.

La serie de parches opencoti anade: kernels especificos para `head_dim` 256/512 (Gemma-4) y 128 (Qwen), doble cache iSWA con rolling-KV, SharedKVPool y cableado de DCA, MTP especulativo con drafters gemma4-assistant y NextN self-spec en Qwen, MoE fusionado, atencion dispersa, duplicacion de capas RYS, backend Vulkan junto a CUDA, y un plano de control REST con puerta de admision KV. No hay informacion sobre datos de entrenamiento: el artefacto no incluye pesos de modelo, solo el motor. Las variantes de bibliotecas embebidas son verificadas por el publicador (se rechaza cualquier release cuyo ejecutable unico embeba algo distinto al archivo suelto equivalente) y existe un formato de fijacion por sha256 en `pin/` descrito en `PIN_FORMAT.md`.

## Capacidades

- Ejecucion de inferencia de texto sobre cualquier GGUF soportado por llama.cpp upstream, en modo CLI interactivo o en modo servidor (`--server --port 8080`).
- Gestión avanzada de cache KV: PolyKV, KVarN, ventana deslizante de KV para caches mayores que la VRAM y pools de prefijos compartidos.
- Servicio multipesion elastico con slots elasticos y puerta de admision KV que aplica backpressure devolviendo HTTP 429 con `Retry-After`.
- Extension de contexto largo mediante DCA, validada en modelos de clase 1M.
- Decodificacion especulativa MTP: drafters gemma4-assistant para Gemma-4 y NextN self-spec con borrador multi-paso fusionado para Qwen.
- Atencion dispersa y duplicacion de capas RYS.
- Aceleracion GPU en CUDA 13 (sm_75/80/86/89/90/120), CUDA 12 legacy (sm_52/61/70) y Vulkan (AMD, Intel y NVIDIA), con caida a CPU si no hay biblioteca GPU utilizable.
- API de introspeccion y control en tiempo de ejecucion, mas plano de control REST para los pools de prefijos compartidos.
- Sidecars de codec y voz en el componente `media` de la distribucion dividida.
- Soporte multilingue: no disponible como dato propio; depende del GGUF cargado.
- Tool calling / function calling: no disponible como dato especifico del motor.

## Casos de uso

- Despliegue en estaciones Windows sin CUDA Toolkit: el `.exe` universal (~1,7 GB) incluye CUDA 13 y Vulkan; basta con el driver NVIDIA, AMD o Intel para servir un GGUF en modo `--server` con `-ngl 99 --flash-attn on`.
- Servicio multipesion con backpressure controlado: la puerta de admision KV rechaza peticiones cuando la cache no puede atenderlas, devolviendo 429 y `Retry-After`, lo que permite a un balanceador o cliente reintentar sin saturar la GPU.
- Contexto largo sobre GPU limitada de VRAM: la ventana deslizante de KV mantiene una cache mayor que la VRAM disponible, util para sesiones de analisis de documentos largos con modelos de clase 1M y DCA activado.
- Servidores de desarrollo compartido con prefijos comunes: los pools de prefijos compartidos PolyKV evitan recomputar prefijos identicos (system prompts largos, plantillas de agente) entre sesiones concurrentes y se gestionan desde el plano de control REST.
- Servicio en ARM Linux con GPU: el binario aarch64 (~0,47 GB) con CUDA 13 sbsa cubre plataformas sm_110 (DGX Spark GB10 / Jetson Thor) y sm_121, para inferencia en borde o en nodos ARM de datacenter.
- Aprovechamiento de hardware grafico no NVIDIA: la ruta Vulkan permite ejecutar los modelos objetivo en GPU AMD o Intel sin salir del mismo binario.
- Integracion reproducible en pipelines: la distribucion dividida (`components/engine/<build>/...-bare.llamafile`, ~135 MB, solo CPU por si mismo, mas un directorio por biblioteca) con ficheros de pin sha256 en `pin/` permite fijar cada componente en un empaquetado o imagen de contenedor.
- Despliegue en tarjetas Maxwell, Pascal o Volta: la variante con CUDA 12 legacy (sm_52/61/70) mantiene soporte para GPUs antiguas que quedan fuera de sm_75.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe las optimizaciones y las familias de modelos sobre las que se han validado (Gemma-4 y Qwen), pero no incluye cifras de throughput, latencia ni evaluaciones de calidad.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra propia; depende del GGUF cargado y de la cuantizacion elegida.
- GPUs objetivo por biblioteca embebida: CUDA 13 para sm_75, sm_80, sm_86, sm_89, sm_90 y sm_120; CUDA 12 legacy para sm_52, sm_61 y sm_70 (Maxwell, Pascal, Volta); CUDA 13 sbsa para sm_110 y sm_121 en aarch64; Vulkan para AMD, Intel y NVIDIA.
- Tarjetas consumer: si, mediante Vulkan en cualquier GPU AMD/Intel/NVIDIA con driver Vulkan, o mediante CUDA en tarjetas de sm_75 en adelante; por debajo de sm_75 hay que usar la variante con CUDA 12 legacy.
- Caida a CPU: el motor funciona en CPU si no hay biblioteca GPU utilizable; el ejecutable `-bare` (~135 MB) es solo CPU por si mismo.
- Opciones de despliegue: ejecutable unico autoejecutable en Linux x86_64, Linux aarch64, Windows x86_64, macOS y BSD; modo servidor HTTP con `--server --port 8080`; distribucion dividida por componentes con fijado sha256; modo CLI interactivo sin `--server`. No se documentan integraciones con vLLM, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Extraccion de bibliotecas: en la primera ejecucion con GPU la biblioteca se extrae junto al ejecutable, por lo que el directorio del binario debe ser escribible.

## Comparativa con modelos similares

| Proyecto | Tipo | Licencia | Formato de distribucion | Aceleracion GPU | Notas |
|---|---|---|---|---|---|
| opencoti-llamafile | Motor de inferencia (fork de llamafile) | Apache-2.0 | Ejecutable unico por plataforma (~0,45-1,7 GB) o componentes | CUDA 13, CUDA 12 legacy, Vulkan, sbsa | Gestion KV avanzada, slots elasticos, contexto largo DCA, MTP |
| Mozilla-Ocho llamafile | Motor de inferencia upstream | No disponible en la informacion | Ejecutable unico APE | CUDA y Metal | Base sobre la que se aplican los parches opencoti; sin las funciones opencoti |
| llama.cpp | Motor de inferencia | No disponible en la informacion | Codigo fuente y binarios | CUDA, Vulkan, Metal y otros | Mismo soporte GGUF; sin la capa de gestion KV y servicio elastico de opencoti |
| vLLM | Servidor de inferencia | No disponible en la informacion | Paquete Python | CUDA | No dispone de binario unico portable; no comparado en rendimiento por ausencia de datos |

Datos de rendimiento comparativo: no disponible.

## Limitaciones y advertencias

- El conjunto de funciones opencoti no es agnostico al modelo: solo esta construido, ajustado y validado en Gemma-4 (principal) y Qwen (secundario). En otras arquitecturas las funciones opencoti caen de forma segura o no estan validadas; hay que consultar la seccion de familias de modelos de `USAGE.md` antes de confiar en ellas.
- No es un modelo: no aporta pesos ni capacidades de razonamiento propias. Cualquier evaluacion de calidad, sesgos o alucinacion depende exclusivamente del GGUF cargado.
- La licencia Apache-2.0 cubre el artefacto del motor; los modelos GGUF que se carguen tienen su propia licencia, que puede restringir el uso comercial.
- La compatibilidad con CUDA requiere conocer la arquitectura de la GPU: una tarjeta anterior a sm_75 no arrancara con la biblioteca CUDA 13 y debe usar la variante CUDA 12 legacy o Vulkan.
- En la primera ejecucion con GPU las bibliotecas se extraen junto al ejecutable: sin permisos de escritura en ese directorio la aceleracion GPU no estara disponible.
- El repositorio pesa 398,8 GB por el archivo de releases historicos; conviene descargar solo el artefacto necesario y verificar contra los `SHA256SUMS` de `releases/`.
- Los ejecutables de Windows estan limitados a 4 GiB por el sistema; las bibliotecas van comprimidas, lo que anade tiempo de extraccion en el primer arranque.
- No hay informacion publicada sobre sesgos, tasas de alucinacion, idiomas soportados ni rendimiento medido del motor.
- El proyecto se apoya en una serie de parches propia sobre un fork; la divergencia respecto a upstream llamafile debe revisarse en `USAGE.md` antes de actualizar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ManniX-ITA/opencoti-llamafile
- Proyecto opencoti en GitHub: https://github.com/mann1x/opencoti
- Releases de opencoti en GitHub: https://github.com/mann1x/opencoti/releases
- Drafters gemma4-assistant (ManniX-ITA en Hugging Face): https://huggingface.co/ManniX-ITA
- llamafile upstream (Mozilla-Ocho): https://github.com/Mozilla-Ocho/llamafile
- Documentacion de KVarN en el repositorio: `docs/features/kvarn.md`
- Guia de uso y divergencias con llamafile: `USAGE.md`
- Serie de parches: `patches/`
- Notas de version y sumas de verificacion: `releases/` y `releases/archived/`
- Formato de ficheros de pin: `PIN_FORMAT.md` y `pin/index.txt`
