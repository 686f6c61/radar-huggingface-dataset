# GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged

## Resumen

DeepSeek-V4.1-Flash-1214-4bit-paged es una cuantización de 4 bits con paginación de expertos del modelo DeepSeek-V4.1-Flash-1214 (actualización del 14 de diciembre de 2026), publicada por GreenBitAI. El modelo base es un Mixture-of-Experts multimodal (image-text-to-text) de DeepSeek, y esta build preserva los pesos FP4 originales de los expertos enrutados (MXFP4: valores E2M1 con una escala de potencia de dos cada 32 elementos) sin recuantizarlos, mientras que atención, expertos compartidos, embeddings y cabeza se almacenan en 8 bits y las dos tablas engram en 4 bits.

La particularidad de esta publicación es su diseño paginado: los pesos que se leen de forma fraccionaria residen en contenedores separados (`experts.bin`, `engram-layer-1/`, `engram-layer-14/`, `mtp/`), de modo que la máquina carga solo lo que cabe en memoria y transmite el resto desde disco. Esto permite ejecutar un modelo cuyo repositorio ocupa 419,1 GB (390,3 GiB de pesos) en equipos con mucha menos RAM, a costa de velocidad de decodificación.

Es relevante porque demuestra una vía práctica para servir modelos MoE de escala muy grande en hardware de consumo y estaciones de trabajo (Apple Silicon de 192-512 GB, NVIDIA DGX Spark de 128 GB) mediante `gbx_lm`, un binario firmado específico, en lugar de los formatos habituales de `llama.cpp` o vLLM. La licencia es MIT, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (deepseek_v41) multimodal image-text-to-text, con atención de ventana local de 128 tokens y 4 capas con claves comprimidas de largo alcance; incluye torre de visión y cabeza draft MTP |
| Parámetros totales | no disponible (el recuento del Hub no está verificado y no se debe inferir del tamaño de pesos) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (según la model card; el coste de caché es de unos pocos GB gracias a la ventana de 128 tokens y las 4 capas de claves comprimidas) |
| Tipos de cuantización | Expertos enrutados en MXFP4 nativo de DeepSeek (E2M1, escala de potencia de dos cada 32); atención, expertos compartidos, embedding y cabeza en 8 bits; tablas engram en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, 10,48 GiB) más contenedores propios: `experts.bin` (268,95 GiB), `engram-layer-1/` (51,50 GiB), `engram-layer-14/` (51,50 GiB), `mtp/` (7,85 GiB); total 390,3 GiB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts multimodal de DeepSeek con torre de visión, capaz de procesar entradas de texto e imagen. La build de GreenBitAI no modifica la arquitectura: conserva los expertos enrutados en FP4 tal como los publica DeepSeek, cuantiza a 8 bits las partes densas (atención, expertos compartidos, embeddings y cabeza) y a 4 bits las dos tablas engram (capas 1 y 14). Incluye además la cabeza draft MTP de DeepSeek, convertida desde el repositorio original y desactivada por defecto, que permite decodificación especulativa.

La innovación técnica principal es la paginación de expertos: `experts.bin` y las tablas engram viven en contenedores independientes que `gbx_lm` carga parcialmente según la RAM disponible, transmitiendo el resto desde SSD. En un Mac Studio de 512 GB el modelo se estabiliza en unos 290 GB residentes; limitado a 192 GB en la misma máquina decodifica a unos 12 tok/s. La caché de sesión es pequeña por diseño: la atención mantiene una ventana de 128 tokens y solo cuatro capas almacenan claves comprimidas de largo alcance, de modo que incluso un contexto de 1M tokens cuesta unos pocos GB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 1M tokens.
- Comprensión de imágenes: el modelo lee imágenes además de texto, enviadas como partes `image_url` de la API OpenAI (URL http(s) o `data:` en base64).
- Razonamiento y código: capacidades propias del modelo base DeepSeek-V4.1-Flash (no detalladas en la información disponible).
- Decodificación especulativa opcional mediante la cabeza draft MTP incluida (`GBX_DEEPSEEK_MTP=on`).
- API compatible con OpenAI servida en el puerto 11688 por defecto.
- Codificación de prompts y plantilla de chat de DeepSeek sin cambios, con marcado de tokens de control para que texto que se parezca a un token de control se lea como texto.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en estación de trabajo Apple Silicon: servir el modelo con `gbx_lm` en un Mac Studio de 512 GB para conversaciones con imágenes y texto, aprovechando que los pesos residentes (~290 GB) cubren la mayor parte de los expertos y la latencia es la de un modelo no paginado.
- Procesamiento de documentos largos con imágenes: análisis de informes, capturas o diagramas junto a contextos de hasta 1M tokens, viable porque la caché de atención comprimida mantiene el consumo en unos pocos GB.
- Prototipado de agentes multimodales en local: exponer la API OpenAI-compatible en `127.0.0.1:11688` y conectar frameworks que hablan ese protocolo, sin depender de servicios en la nube.
- Evaluación de modelos MoE de gran escala en hardware limitado: usar la paginación para probar el modelo en un DGX Spark de 128 GB (donde no cabe entero y los expertos se transmiten desde SSD) antes de decidir un despliegue mayor.
- Generación asistida con decodificación especulativa: activar `GBX_DEEPSEEK_MTP=on` para acelerar la decodificación en máquinas donde los pesos caben, comparando throughput con y sin la cabeza draft.
- Investigación sobre cuantización FP4 y paginación: estudiar el comportamiento de expertos MXFP4 nativos sin recuantizar y medir el impacto de la paginación desde disco en latencia y calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento presentes son de la model card: en un Mac Studio de 512 GB con margen suficiente el modelo se estabiliza en unos 290 GB residentes; limitado a un presupuesto de 192 GB en la misma máquina decodifica a aproximadamente 12 tok/s. No se indica throughput para el caso sin paginación.

## Requisitos de hardware

- VRAM/RAM estimada: no es una cifra fija en una build paginada; el repositorio ocupa 419,1 GB (390,3 GiB de pesos). En un Mac Studio de 512 GB se estabiliza en unos 290 GB residentes; con un presupuesto de 192 GB funciona transmitiendo expertos desde disco a ~12 tok/s.
- GPU recomendadas: Apple Silicon (arm64) con macOS 15.0 o posterior; en Linux, exclusivamente NVIDIA DGX Spark (GB10) con arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04) y driver con soporte CUDA 13.
- Cabe en consumer GPU: no en GPUs consumer convencionales; el soporte se limita a Apple Silicon y DGX Spark.
- Opciones de despliegue: exclusivamente `gbx_lm` v0.8.11 o posterior (binario firmado y notarizado para macOS; tarball `gbx_lm-linux-arm64.tar.gz` para DGX Spark). No usa `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI; los contenedores no son un formato que `mlx-lm` lea.
- Latencia y throughput: ~12 tok/s con presupuesto de 192 GB en Mac Studio de 512 GB (paginado); sin dato para el caso residente.
- Variables de control: `GBX_PAGING=off` mantiene los expertos residentes; `GBX_ENGRAM=off` mantiene las tablas engram residentes; `GBX_DEEPSEEK_MTP=on` activa la decodificación especulativa.
- Almacenamiento: se necesita espacio para ~419 GB de pesos en `~/.libra/cache/models` (configurable con `HF_HOME`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-4bit-paged (este) | no disponible | hasta 1M tokens | safetensors + contenedores propios; `gbx_lm` en Apple Silicon y DGX Spark | MIT | Hugging Face, 11 descargas |
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | pesos originales de DeepSeek | MIT (heredada) | Hugging Face (deepseek-ai) |
| GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged | no disponible | no disponible | build 4-bit paginada de la versión anterior (2026-10-17) | MIT | Hugging Face |
| GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged | no disponible | no disponible | build 4-bit paginada de la versión inicial | MIT | Hugging Face |

No se dispone de datos de parámetros, benchmarks ni contexto de los modelos comparables más allá de lo indicado; no se han identificado alternativas de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Dependencia fuerte de un runtime propietario: solo funciona con `gbx_lm` v0.8.11 o posterior; versiones anteriores rechazan el repositorio. No hay soporte para `mlx-lm`, vLLM, llama.cpp ni Ollama.
- Plataformas muy restringidas: Apple Silicon con macOS 15.0+ o, en Linux, únicamente NVIDIA DGX Spark (GB10). No hay build para Intel ni para otras máquinas Linux.
- El rendimiento depende de la RAM disponible: con paginación desde disco la decodificación cae a ~12 tok/s en el caso medido; el modelo no cabe en un DGX Spark de 128 GB.
- Requiere ~419 GB de almacenamiento para los pesos y descarga en el primer uso.
- La cuantización a 8 bits de atención, expertos compartidos, embeddings y cabeza, y a 4 bits de las tablas engram, puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; son los propios del modelo base DeepSeek-V4.1-Flash.
- Idiomas soportados: no disponible; la model card no detalla cobertura lingüística.
- La cabeza draft MTP se distribuye con la licencia de DeepSeek y está desactivada por defecto; activarla cambia el comportamiento de decodificación.
- La licencia MIT permite uso comercial, pero el modelo base y la cabeza draft conservan las condiciones de DeepSeek; conviene verificar el repositorio base antes de un despliegue comercial.
- El recuento de parámetros del Hub no está verificado y no debe usarse para inferir tamaño o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build anterior (2026-10-17): https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged
- Build inicial: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged
- Repositorio y releases de `gbx_lm`: https://github.com/GreenBitAI/gbx-lm/releases/latest
