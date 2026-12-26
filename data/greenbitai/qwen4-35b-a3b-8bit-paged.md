# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen
Qwen4-35B-A3B-8bit-paged es una distribucion cuantizada a 8 bits del modelo mixto de expertos Qwen4-35B-A3B de Qwen, publicada por GreenBitAI. Mantiene los 35.000 millones de parametros del modelo base con 3.000 millones activos por token y una ventana de contexto de 1 millon de tokens, e incorpora en el mismo paquete la torre de vision, una cabeza de borrador (draft head) de prediccion especulativa y una tabla n-gram usada por el mecanismo de paging de expertos.

El paquete esta disenado para ejecutarse con `gbx_lm`, un binario firmado que expone una API compatible con OpenAI en el puerto 11688 y que no requiere Python. El mecanismo de paging permite cargar en memoria solo una parte de los expertos enrutados y de la tabla n-gram, leyendo el resto desde disco a medida que los tokens los necesitan, lo que hace viable el modelo en Mac con Apple Silicon de 24 GB o mas y en NVIDIA DGX Spark (GB10, 128 GB).

Su relevancia actual es practica: ocupa 56,7 GiB en disco, soporta entrada de imagen y video, y sirve como referencia de calidad frente a la build de 4 bits del mismo modelo (31,5 GiB), cuya divergencia KL respecto a esta version se situa en 0,03 y 0,08 tras 4.000 y 32.000 tokens de codigo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (qwen4_moe) con atencion, atencion lineal, expertos compartidos y hyper-connections; incluye torre de vision |
| Parametros totales | 35B (segun el modelo base) |
| Parametros activos | 3B (segun el modelo base) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | 8 bits, grupo 64 (expertos enrutados, tronco, tabla n-gram y draft head); torre de vision en BF16; cache de sesion a 4 bits e indexador a 8 bits mas alla de 128k tokens (gbx-lm v0.8.10) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tronco y torre de vision) y contenedores propios: `experts.bin`, `ple-q4.rows`, `mtp/`; no es un formato legible por `mlx-lm` |

Desglose del tamano en disco:

| Componente | Bits | Tamano |
|---|---|---|
| Expertos enrutados (`experts.bin`) | 8, grupo 64 | 31,88 GiB |
| Tronco y torre de vision (`model.safetensors`) | 8, grupo 64; vision en BF16 | 3,65 GiB |
| Tabla n-gram (`ple-q4.rows`) | 8, grupo 64 | 20,27 GiB |
| Draft head (`mtp/`) | 8 | 0,85 GiB |
| Total | | 56,7 GiB |

## Arquitectura y entrenamiento
El modelo base es un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, combinando bloques de atencion clasica con bloques de atencion lineal, expertos compartidos y hyper-connections. La distribucion de GreenBitAI anade una torre de vision que se conserva en BF16 tal como la publico el autor original, y una cabeza de borrador (`mtp/`) que habilita decodificacion especulativa para acelerar la generacion.

La cuantizacion se aplica a 8 bits con grupos de 64 elementos en todos los componentes salvo la torre de vision. Los expertos enrutados y la tabla n-gram se almacenan en archivos separados que `gbx_lm` pagina desde disco segun la memoria disponible, de modo que en equipos con menos RAM que el modelo solo una parte reside en memoria. La cache de sesion trabaja a 4 bits, con un indexador a 8 bits a partir de 128k tokens; segun la model card, una conversacion de 1M tokens consume unos 8 GiB, mas unos 1,5 GiB para la cache del draft head.

No se proporcionan en la informacion disponible datos sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre etapas de RLHF o DPO del modelo base. Tampoco se detalla el metodo exacto de cuantizacion (algoritmo, calibracion o histogramas).

## Capacidades
- Generacion de texto en modo conversacional con ventana de 1M tokens.
- Razonamiento multimodal de imagen: entrada image-text-to-text, con imagenes enviadas como `image_url` en base64 o mediante `--images` en linea de comandos.
- Entrada de video: soporta partes `video_url` al estilo de vLLM o el formato `video` de Qwen (URL o lista de frames con `fps`); muestreo a 2 fps con un maximo de 32 frames. GIF, WebP y APNG se leen directamente; mp4 y otros formatos requieren `ffmpeg`.
- Modo thinking mediante etiquetas think, controlable en el cliente (la model card describe el modo como opcional/activable).
- Decodificacion especulativa con la cabeza de borrador incluida (`mtp/`) para reducir la latencia por token.
- Servidor compatible con OpenAI: endpoint `/v1/chat/completions` en el puerto 11688, accesible en red o restringido a localhost.
- Ejecucion con paging de expertos y de la tabla n-gram, controlable mediante `GBX_PAGING=off`.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.

## Casos de uso
- Asistente multimodal local en Mac: despliegue de un modelo de 35B con vision en un portatil Apple Silicon de 24 GB o mas, aprovechando el paging de expertos para no requerir un servidor dedicado. Es adecuado porque el binario no necesita Python ni entorno CUDA y expone una API estandar.
- Analisis de documentos escaneados o capturas: la combinacion de torre de vision con 1M tokens de contexto permite introducir varias imagenes y texto largo en la misma peticion sin truncar el historial.
- Revision de video corto: extraccion de descripciones o resumenes a partir de clips muestreados a 2 fps (hasta 32 frames), util para catalogacion de material audiovisual.
- Servidor de inferencia en red local para un equipo pequeno: `gbx_lm` sirve la API a todas las maquinas de la red en el puerto 11688, con la opcion de limitar a `127.0.0.1`; el modelo se descarga una sola vez en `~/.libra/cache/models`.
- Evaluacion de calidad de cuantizaciones: esta build es la referencia de 8 bits contra la que se mide la build de 4 bits (divergencia KL de 0,03 y 0,08 tras 4.000 y 32.000 tokens de codigo), por lo que sirve para comparar degradacion antes de adoptar versiones mas pequenas.
- Ejecucion en DGX Spark: en un equipo con 128 GB el modelo completo reside en memoria sin paging, lo que permite sesiones largas sin penalizacion de lectura de disco.
- Prototipado de conversaciones de muy largo alcance: con cache a 4 bits e indexador a 8 bits mas alla de 128k tokens, una conversacion de 1M tokens ocupa unos 8 GiB, viable para analisis de corpus extensos en una sola sesion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica medica de rendimiento proporcionada es la divergencia KL entre esta build de 8 bits y la de 4 bits: 0,03 tras 4.000 tokens de codigo fuente y 0,08 tras 32.000 tokens, con 128 tokens de prediccion.

## Requisitos de hardware
- VRAM/RAM: el paquete completo ocupa 56,7 GiB en disco. En Mac se requiere Apple Silicon (arm64) con macOS 15.0 o posterior y 24 GB de memoria o mas; los expertos y la tabla n-gram se paginan desde disco cuando no caben.
- En Mac con memoria suficiente para mantener el modelo y la tabla n-gram, ambos residen en memoria y la ejecucion es a plena velocidad; con menos memoria que el modelo, solo se paginan los expertos.
- En Linux solo se soporta NVIDIA DGX Spark (GB10), arm64 con glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte de CUDA 13. No se necesita toolkit CUDA: el binario incluye las librerias que usa.
- En DGX Spark (128 GB) el modelo se mantiene completo en memoria.
- Cache adicional: unos 8 GiB para una conversacion de 1M tokens y unos 1,5 GiB para la cache del draft head.
- No hay soporte para GPUs de consumo tipo RTX 4090 ni para Intel en Mac: no disponible.
- Despliegue: exclusivamente mediante `gbx_lm` (v0.8.9 o posterior), binario firmado y notarizado para macOS y tarball para Linux arm64. No es compatible con vLLM, llama.cpp, Ollama, TGI ni `mlx-lm`; tampoco existe paquete pip.
- Latencia y throughput: no disponibles. El texto muestra que el paging reduce el rendimiento frente a la ejecucion residente, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-8bit-paged | 35B totales, 3B activos | 1M | 8 bits, grupo 64 | apache-2.0 | safetensors + contenedores propios; `gbx_lm` | Referencia de calidad; 56,7 GiB |
| Qwen4-35B-A3B-4bit-paged | 35B totales, 3B activos | 1M | 4 bits + cabecera 8 bits | apache-2.0 | Igual que la 8-bit; `gbx_lm` | 31,5 GiB; KL de 0,03 y 0,08 frente a la 8-bit |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | BF16 | apache-2.0 | safetensors; frameworks habituales | Sin paging de expertos; requiere mucha mas memoria |

## Limitaciones y advertencias
- Restriccion de runtime: no funciona con `mlx-lm`, vLLM, llama.cpp ni Ollama; solo con `gbx_lm`, lo que limita la portabilidad respecto a formatos como GGUF.
- Plataformas soportadas muy acotadas: Apple Silicon y NVIDIA DGX Spark (GB10). No hay build para Intel ni para otras maquinas Linux.
- El paging desde disco introduce latencia adicional; el rendimiento en equipos con memoria insuficiente depende del almacenamiento local.
- Requiere macOS 15.0 o posterior y, en el caso del video, `ffmpeg` instalado aparte.
- La torre de vision no esta cuantizada (BF16), por lo que su huella y precision no coinciden con el resto del paquete.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al tratarse de un modelo cuantizado, la degradacion frente al base en BF16 es posible, medida parcialmente por las cifras de KL indicadas.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin clausulas de uso restringido conocidas.
- Seguridad del servidor: por defecto `gbx_lm` expone la API a todas las maquinas de la red; se recomienda `--host 127.0.0.1` si no se desea exposicion.
- Medios externos: el servidor no descarga imagenes de la web; para video, las rutas locales y dominios externos estan desactivados salvo habilitar `GBX_ALLOWED_LOCAL_MEDIA_PATH` y `GBX_ALLOWED_MEDIA_DOMAINS`.
- El nombre del archivo de tabla n-gram (`ple-q4.rows`) es historico: las filas almacenadas son de 8 bits, no de 4.

## Enlaces
- Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 4 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Licencia: https://www.apache.org/licenses/LICENSE-2.0
- Repositorio y releases de gbx-lm: https://github.com/GreenBitAI/gbx-lm/releases/latest
