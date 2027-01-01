# GreenBitAI/Qwen4-35B-A3B-8bit-paged

## Resumen
Qwen4-35B-A3B-8bit-paged es una compilación cuantizada a 8 bits del modelo mixto Qwen4-35B-A3B de Qwen (MoE de 35.000 millones de parámetros totales y 3.000 millones activos, con 1M de tokens de contexto), empaquetada por GreenBitAI para ejecutarse con `gbx_lm` en Mac con Apple Silicon y en NVIDIA DGX Spark (GB10). El modelo base es multimodal (imagen-texto y vídeo), e incorpora cabezas de borrador propias de Qwen para decodificación especulativa.

La aportación de esta versión es doble: por un lado, la cuantización homogénea a 8 bits (grupo 64) de todo el modelo, incluidos los expertos enrutados, el tronco, la torre de visión, la tabla n-gram y las cabezas de borrador, con un total de 57,0 GiB; por otro, el "expert paging", que permite cargar los expertos desde disco de forma dinámica para ejecutar el modelo en Mac desde 16 GB de memoria. La librería `gbx_lm` no requiere Python ni `pip install`: es un binario firmado y notarizado.

Es relevante porque demuestra que un MoE multimodal de contexto 1M puede desplegarse con calidad cercana a BF16 en hardware de consumo (Apple Silicon) y en dispositivos compactos con 128 GB (DGX Spark), con servidor API compatible con OpenAI y soporte de caché de prompt cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer con atención lineal, shared experts, hyper-connections, torre de visión y cabezas de borrador MTP/DFlash 2 |
| Parametros totales | 35.000 millones (según nombre y model card del modelo base) |
| Parametros activos | 3.000 millones (según nombre y model card del modelo base) |
| Longitud de contexto | 1M de tokens |
| Tipos de cuantizacion | 8 bits grupo 64 (expertos, tronco, tabla n-gram, cabezas de borrador); torre de visión en BF16 sin cuantizar; borrador DFlash 2 en 4 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors + contenedores propios (`experts.bin`, `ple-q4.rows`, `mtp/`, `dflash/`), no legibles por `mlx-lm` |
| Tamano del repositorio | 61,2 GB |
| Tarea (pipeline) | image-text-to-text |
| Libreria | gbx-lm (binario `gbx_lm`, sin dependencia de Python) |
| Plataformas soportadas | macOS 15+ en Apple Silicon (arm64); Linux arm64 en NVIDIA DGX Spark (GB10), glibc 2.39+ |
| Hardware minimo | Mac con 16 GB de memoria (gbx-lm v0.8.14+); DGX Spark con 128 GB |

Desglose de componentes del repo, según la model card:

| Componente | Bits | Tamano |
|---|---|---|
| Expertos enrutados (`experts.bin`) | 8, grupo 64 | 31,88 GiB |
| Tronco y torre de visión (`model.safetensors`) | 8, grupo 64 (visión BF16) | 3,65 GiB |
| Tabla n-gram (`ple-q4.rows`) | 8, grupo 64 | 20,27 GiB |
| Cabeza de borrador (`mtp/`) | 8 | 0,85 GiB |
| Borrador DFlash 2 (`dflash/`) | 4 | 0,38 GiB |
| Total | | 57,0 GiB |

## Arquitectura y entrenamiento
El modelo base es un MoE de Qwen con 35.000 millones de parámetros totales y 3.000 millones activos por token, ventana de contexto de 1M de tokens y capacidades multimodales de imagen y vídeo. Incluye atención lineal, shared experts, hyper-connections y una torre de visión, además de una cabeza de predicción multi-token (MTP) y un borrador adicional DFlash 2 para decodificación especulativa. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF, DPO u otro método de alineación.

La cuantización aplicada es de 8 bits con tamaño de grupo 64 en todas las partes cuantizables, dejando la torre de visión en BF16 tal como se publicó. Se incluye una tabla n-gram de 20,27 GiB (el nombre de fichero `ple-q4.rows` es histórico; las filas son de 8 bits). Esta compilación de 8 bits es la referencia frente a la que se midió la variante de 4 bits (31,9 GiB): alimentando 128 tokens tras 4.000 y 32.000 tokens de código fuente, las predicciones del siguiente token de la variante de 4 bits se sitúan a 0,03 y 0,08 de divergencia KL respecto a esta. La carga de expertos ("expert paging") se decide al cargar el modelo según la memoria disponible: con memoria suficiente, se retiene todo en RAM; en Mac más pequeños, se pagina y se reduce la velocidad sin cambiar la calidad de las respuestas. Para conversaciones con `prompt_cache_key` y mensaje de sistema (como en Codex y Claude Code), la caché se guarda a 4 bits (1M de tokens ocupan unos 8 GiB más unos 1,5 GiB de la caché del borrador); el resto se guarda a 16 bits, tres veces más.

## Capacidades
- Generación de texto y razonamiento en conversaciones multi-turno con hasta 1M de tokens de contexto.
- Comprensión de imágenes (pipeline image-text-to-text), enviadas como `image_url` con `data:` URL en base64; el servidor no descarga imágenes de la web.
- Comprensión de vídeo mediante `video_url` (formato vLLM) o la parte `video` de Qwen (URL o lista de fotogramas con `fps`). Muestreo de 2 fotogramas por segundo, máximo 32 fotogramas; GIF, WebP y APNG se leen directamente; mp4/mov requieren `ffmpeg` en algunos casos.
- Modo de razonamiento (thinking), cuya descripción queda truncada en la model card disponible; no se especifican más detalles.
- Decodificación especulativa con cabeza de borrador MTP propia y borrador DFlash 2 opcional (4 bits).
- API compatible con OpenAI en el puerto 11688 (`/v1/chat/completions`), con caché de prompt cuantizada a 4 bits cuando se usa `prompt_cache_key` y mensaje de sistema.
- Ejecución vía binario `gbx_lm` sin Python ni `pip`; descarga de pesos desde el Hub en el primer uso (`HF_HOME`, `HF_TOKEN`).
- Control de paginación de expertos mediante la variable `GBX_PAGING=off` para forzar carga completa en memoria.
- Idiomas soportados no disponibles en la información consultada.
- Soporte de tool calling y function calling: no disponible en la información consultada (la API OpenAI-compatible lo permitiría, pero la model card no lo documenta explícitamente).

## Casos de uso
- **Asistente de código local en Mac**: con 1M de tokens de contexto y una caché de prompt a 4 bits (unos 8 GiB para 1M de tokens), el modelo puede mantener conversaciones largas con bases de código completas en un Mac de 32 GB o más, con la ventaja de no enviar código a la nube.
- **Agentes tipo Codex o Claude Code**: la model card menciona explícitamente conversaciones con `prompt_cache_key` y mensaje de sistema como las de Codex y Claude Code, por lo que el modelo está pensado para integrarse como backend local de agentes de programación con sesiones persistentes.
- **Análisis de documentos e imágenes en movilidad**: en un Mac portátil, el modelo puede responder preguntas sobre capturas, diagramas o fotos enviadas por API local, útil para herramientas internas que no pueden depender de servicios externos.
- **Procesado de vídeo corto**: con muestreo de 2 fps y hasta 32 fotogramas por clip, sirve para resumir o etiquetar clips breves (hasta unos 16 segundos a 2 fps) en flujos de archivado o control de calidad de contenido.
- **Servidor privado en red local**: `gbx_lm` sirve la API OpenAI-compatible en el puerto 11688 a todas las máquinas de la red (o solo a localhost con `--host 127.0.0.1`), válido para equipos que quieren un endpoint compartido sin infraestructura cloud.
- **Despliegue en DGX Spark**: con 128 GB de memoria, el modelo se mantiene entero en memoria en un dispositivo compacto, lo que permite uso como estación de trabajo de IA para inferencia multimodal sin GPU de datacenter.
- **Comparación de cuantizaciones en investigación**: la ficha y la model card documentan la divergencia KL (0,03 y 0,08) frente a la variante de 4 bits, útil para estudios de cuantización y calidad en MoE de contexto largo.
- **Evaluación con contexto muy largo en código**: los experimentos con 4.000 y 32.000 tokens de código fuente indican que el modelo se ha probado con prompts largos de programación, un caso de uso realista para revisión de código completo.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos cuantitativos de calidad son las medidas de divergencia KL entre esta versión de 8 bits y la de 4 bits: 0,03 y 0,08 con 128 tokens de continuación tras 4.000 y 32.000 tokens de código fuente, respectivamente.

## Requisitos de hardware
- **VRAM/RAM**: el modelo completo ocupa 57,0 GiB en disco; en DGX Spark (128 GB) se mantiene entero en memoria. En Mac se carga según la memoria disponible: desde 16 GB funciona con paginación de expertos (más lento, misma calidad); con memoria suficiente, todo en RAM a velocidad completa.
- **GPU y plataformas soportadas**: Apple Silicon (arm64) con macOS 15.0 o posterior; NVIDIA DGX Spark (GB10) con driver CUDA 13 y glibc 2.39+ (DGX OS / Ubuntu 24.04). Otras máquinas Linux y Mac Intel no están soportadas.
- **¿Cabe en GPU de consumo?**: no en RTX 4090 (24 GB) ni en GPUs de consumo NVIDIA, porque `gbx_lm` solo soporta DGX Spark en Linux. En Apple Silicon de consumo (16 GB o más) funciona mediante paginación.
- **Opciones de despliegue**: únicamente `gbx_lm` (binario autónomo de GitHub, sin Python); los contenedores no eligen formato legible por `mlx-lm`, vLLM, TGI, llama.cpp u Ollama. API OpenAI-compatible en el puerto 11688.
- **Caché de prompt**: 1M de tokens a 4 bits ocupan unos 8 GiB, más 1,5 GiB de caché del borrador; sin `prompt_cache_key`, la caché se guarda a 16 bits (tres veces más).
- **Latencia y throughput**: no disponibles.
- **Dependencias adicionales**: `ffmpeg` para ciertos formatos de vídeo (mp4/mov en Mac; mp4 en DGX Spark), que gbx-lm llama pero no incluye.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-8bit-paged | 35B totales / 3B activos | 1M tokens | Texto, imagen, vídeo | Apache 2.0 | Hugging Face, `gbx_lm` binario |
| Qwen4-35B-A3B-4bit-paged (GreenBitAI) | 35B totales / 3B activos | 1M tokens | Texto, imagen, vídeo | Apache 2.0 | Hugging Face, 31,9 GiB, misma librería |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M tokens | Texto, imagen, vídeo | Apache 2.0 (según la ficha) | Hugging Face |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia clave frente a la variante de 4 bits es el tamaño (57,0 GiB frente a 31,9 GiB) y la distancia de calidad medida: divergencia KL de 0,03 y 0,08 a favor de la versión de 8 bits. No se dispone de comparativas con modelos de terceros en la información consultada.

## Limitaciones y advertencias
- **Hardware restringido**: solo funciona con `gbx_lm` en Apple Silicon (macOS 15+) y en NVIDIA DGX Spark; no hay soporte para GPUs NVIDIA de consumo, Mac Intel ni otras máquinas Linux.
- **Librería no estándar**: los pesos no se pueden cargar con `mlx-lm`, vLLM, TGI, llama.cpp u Ollama; el formato es propietario (`experts.bin`, `ple-q4.rows`, `mtp/`, `dflash/`).
- **Tamaño del repo**: 61,2 GB en disco, lo que exige espacio de almacenamiento considerable.
- **Memoria insuficiente**: en Mac de 16 GB o poco más la paginación de expertos implica latencia mayor; la model card no cuantifica la degradación.
- **Dependencia de `ffmpeg`**: ciertos formatos de vídeo (mp4/mov en Mac, mp4 en DGX Spark) requieren `ffmpeg` instalado aparte.
- **Seguridad de media**: las URL locales y remotas están desactivadas por defecto; deben habilitarse con `GBX_ALLOWED_LOCAL_MEDIA_PATH` y `GBX_ALLOWED_MEDIA_DOMAINS`, y el servidor no descarga imágenes de la web (solo `data:` URL).
- **Idiomas**: no consta la lista de idiomas soportados; no se puede asegurar el rendimiento en castellano u otros idiomas sin probarlo.
- **Sesgos y alucinaciones**: la información consultada no documenta sesgos conocidos ni tasas de alucinación.
- **Licencia**: Apache 2.0, sin restricciones específicas documentadas en la model card; el modelo base Qwen4-35B-A3B tiene la misma licencia según la ficha.
- **Modelo base referenciado**: `Qwen/Qwen4-35B-A3B`; conviene verificar sus propios avisos y condiciones de uso antes de desplegar en producción.
- **Versión mínima**: requiere `gbx-lm` v0.8.9 o posterior, y v0.8.14 o posterior para el requisito de 16 GB en Mac.
- **Cifras sin verificar**: el recuento de parámetros del repositorio no está verificado; las cifras de 35B totales y 3B activos proceden del nombre y la model card.

## Enlaces
- Hugging Face: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-8bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 4 bits: https://huggingface.co/GreenBitAI/Qwen4-35B-A3B-4bit-paged
- Binario gbx_lm (releases): https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
