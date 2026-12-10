# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen

Qwen4-35B-A3B-8bit-paged es una cuantizacion a 8 bits del modelo mixto de expertos Qwen4-35B-A3B de Alibaba Qwen, empaquetada por GreenBitAI para ejecutarse con su runtime propietario `gbx_lm`. El modelo base combina 35.000 millones de parametros totales con 3.000 millones activos por token (arquitectura MoE con atencion lineal hibrida, hiper-conexiones y una cabeza de borrador MTP para decodificacion especulativa), y admite un contexto de hasta 1 millon de tokens. Esta version empaqueta los expertos enrutados, el tronco, la torre de vision y una tabla n-gram en 8 bits con grupo 64, sumando 56,7 GiB en disco.

La particularidad del build es el paginado de expertos: el runtime carga en memoria lo que cabe y lee del disco el resto (expertos y filas n-gram) a medida que los tokens los necesitan. Esto permite ejecutar un modelo de 35B en Macs con Apple Silicon desde 16 GB de memoria unificada, o mantenerlo entero en un NVIDIA DGX Spark de 128 GB. El modelo procesa texto, imagen y video (pipeline image-text-to-text) y expone una API compatible con OpenAI en el puerto 11688.

Es relevante porque demuestra una via practica para servir modelos MoE grandes en hardware de consumo mediante paginado selectivo de expertos, con una perdida de calidad medida frente al build de 4 bits (divergencia KL de 0,03 y 0,08 tras 4.000 y 32.000 tokens de contexto). La licencia Apache 2.0 facilita su uso comercial, aunque el runtime no es estandar y no se instala via pip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, hiper-conexiones, torre de vision y cabeza de borrador MTP |
| Parametros totales | 35B (3.271.923.603 parametros reportados en safetensors del tronco) |
| Parametros activos | 3B (aproximado, segun nombre A3B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8 bits, grupo 64 (expertos, tronco, tabla n-gram y cabeza de borrador); torre de vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tronco y vision), experts.bin, ple-q4.rows (filas 8 bits), mtp/; contenedor propio de `gbx_lm`, no compatible con mlx-lm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parametros totales y unos 3B activos por token. Incorpora atencion lineal hibrida junto a atencion estandar, hiper-conexiones entre capas, expertos compartidos y una cabeza de borrador MTP (multi-token prediction) que habilita decodificacion especulativa. Incluye una torre de vision para entradas de imagen y video. El contexto maximo es de 1 millon de tokens.

Esta version de GreenBitAI no reentrena el modelo: cuantiza a 8 bits con grupo 64 los expertos enrutados (31,88 GiB), el tronco y la tabla n-gram (20,27 GiB, nombre historico `ple-q4.rows` pese a ser 8 bits), y la cabeza de borrador (0,85 GiB), manteniendo la torre de vision en BF16 (3,65 GiB). El total en disco es de 56,7 GiB. La innovacion principal es el paginado: el runtime decide al cargar cuanta memoria asignar y pagina expertos y filas n-gram desde disco. La cache de sesion se mantiene a 4 bits y, desde gbx-lm v0.8.10, su indexador a 8 bits por encima de 128k tokens, de modo que una conversacion de 1M tokens ocupa unos 8 GiB mas 1,5 GiB de cache de la cabeza de borrador. No se detallan en la informacion disponible los datos de entrenamiento (tokens, composicion, RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable mediante `reasoning_effort` (low, high, xhigh); la respuesta razonada se devuelve en `reasoning_content`.
- Comprension de imagenes via partes `image_url` de OpenAI (URL http(s) o data URL base64) y flag `--images` en CLI.
- Comprension de video mediante partes `video_url` o el formato propio de Qwen; muestreo a 2 fps con maximo 32 fotogramas; soporte de GIF, WebP y APNG directo, y mp4 u otros mediante ffmpeg.
- Decodificacion especulativa con cabeza de borrador MTP integrada.
- Contexto largo de hasta 1M tokens con cache de sesion comprimida a 4 bits.
- Servidor con API compatible con OpenAI (`/v1/chat/completions`) en el puerto 11688.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Mac: con 16 GB o mas de memoria unificada, el modelo pagina expertos desde disco y permite autocompletado y explicacion de codigo sin enviar datos a la nube, aprovechando el contexto largo para repos completos.
- Analisis de documentos extensos: la ventana de 1M tokens y la cache de sesion a 4 bits (unos 8 GiB para 1M tokens) permiten resumir o consultar contratos, informes o libros enteros en una sola conversacion.
- Descripcion y analisis de imagenes: la torre de vision en BF16 procesa fotos enviadas como data URL o URL http, util para catalogacion de inventario, accesibilidad o moderacion de contenido visual.
- Analisis de video de vigilancia o deportivo: el muestreo a 2 fps con hasta 32 fotogramas permite resumir clips cortos o extraer eventos concretos sin infraestructura GPU dedicada.
- Prototipado de agentes con razonamiento: el modo thinking con `reasoning_effort` alto o xhigh y la cabeza MTP aceleran tareas de razonamiento multi-paso en un DGX Spark que mantiene el modelo entero en 128 GB.
- Despliegue en DGX Spark para equipos de investigacion: el modelo completo cabe en memoria y se sirve via API OpenAI-compatible, lo que permite integrarlo en pipelines existentes sin reescribir clientes.
- Evaluacion de cuantizaciones: al ser la referencia contra la que se mide el build de 4 bits, sirve para comparar perdida de calidad (KL de 0,03 y 0,08) en tareas de prediccion de siguiente token sobre codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la divergencia KL del build de 4 bits frente a este build de 8 bits: 0,03 tras 4.000 tokens y 0,08 tras 32.000 tokens de codigo fuente, alimentando 128 tokens en cada caso.

## Requisitos de hardware

- VRAM/memoria: 16 GB o mas en Mac (memoria unificada); 128 GB en DGX Spark, donde el modelo se mantiene entero.
- Mac: macOS 15.0 o superior, chip Apple Silicon arm64; no hay build para Intel.
- Linux: exclusivamente NVIDIA DGX Spark (GB10), arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04), driver con soporte CUDA 13; el binario incluye las librerias CUDA necesarias.
- GPU de consumo: no se documenta soporte para RTX 4090 u otras GPU consumer; el runtime solo soporta Apple Silicon y DGX Spark.
- Despliegue: exclusivamente mediante el binario `gbx_lm` (v0.8.9 o superior); no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Paginado: activo por defecto cuando la memoria es insuficiente; `GBX_PAGING=off` fuerza mantener expertos en memoria.
- Cache: 4 bits para la sesion; unos 8 GiB para 1M tokens mas 1,5 GiB de la cabeza de borrador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|---|
| GreenBitAI/Qwen4-35B-A3B-8bit-paged | 35B | 3B | 1M | 8 bits grupo 64 | Apache 2.0 | gbx_lm (Mac, DGX Spark) |
| GreenBitAI/Qwen4-35B-A3B-4bit-paged | 35B | 3B | 1M | 4 bits | Apache 2.0 | gbx_lm (Mac, DGX Spark) |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | 1M | BF16 | Apache 2.0 | ecosistema estandar (no confirmado) |

El build de 4 bits ocupa 31,5 GiB frente a los 56,7 GiB de este, con divergencia KL de 0,03 y 0,08 frente al 8 bits. El modelo base en BF16 requiere bastante mas memoria y no se beneficia del paginado de expertos de gbx_lm. No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El runtime `gbx_lm` es un binario firmado que no se instala via pip y no es compatible con mlx-lm ni con el ecosistema estandar de inferencia; ata el despliegue a Mac Apple Silicon o DGX Spark.
- No hay soporte para GPU NVIDIA de consumo (RTX 4090, etc.) ni para otros servidores Linux distintos del DGX Spark.
- El paginado desde disco degrada la latencia cuando la memoria es insuficiente; el rendimiento a plena velocidad exige que modelo y tabla n-gram quepan en memoria.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- El acceso a video local y dominios web esta deshabilitado por defecto y requiere variables de entorno (`GBX_ALLOWED_LOCAL_MEDIA_PATH`, `GBX_ALLOWED_MEDIA_DOMAINS`); mp4 requiere ffmpeg instalado aparte.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- Actualizar el runtime exige borrar el directorio de descompresion previo (`~/.libra/cache/onefile/gbx_lm`) para evitar el error `Killed: 9` en macOS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Repositorio del runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Descarga del binario (macOS arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Descarga del binario (Linux arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
