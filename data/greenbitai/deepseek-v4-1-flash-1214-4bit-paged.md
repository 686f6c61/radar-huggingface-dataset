# GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged

## Resumen

DeepSeek-V4.1-Flash-1214-4bit-paged es una compilación cuantizada a 4 bits y con paginación de expertos del modelo DeepSeek-V4.1-Flash-1214, publicado por DeepSeek el 14 de diciembre de 2026. La ha preparado GreenBitAI, que mantiene una línea de builds ligeros para Apple Silicon bajo su formato propio `gbx-lm`. El modelo original es un transformer de tipo mixture-of-experts con torre de visión, y esta versión conserva los pesos enrutados de expertos en FP4 nativo de DeepSeek (MXFP4, valores E2M1 con una escala de potencia de dos por cada 32 parámetros) sin recuantizarlos.

El objetivo del build es hacer viable un modelo de escala muy grande en equipos de memoria limitada: los expertos viven en su propio contenedor (`experts.bin`, 268,95 GiB) y se paginan desde disco, de modo que la máquina carga lo que cabe y transmite el resto. La atención, los expertos compartidos, el embedding y la cabeza están en 8 bits, y las dos tablas engram en 4 bits. El repositorio ocupa 390,3 GiB en total.

Es relevante ahora porque demuestra un patrón de despliegue distinto al de los cuantizados clásicos: en lugar de comprimir hasta caber en una GPU, se combina una ventana de atención corta (128 tokens) con claves comprimidas de largo alcance en solo cuatro capas, lo que permite contextos de hasta 1M de tokens con unos pocos GB de caché. El modelo se ejecuta con `gbx_lm` v0.8.11 o superior, un binario firmado para Apple Silicon y para NVIDIA DGX Spark (GB10), sin instalación mediante pip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts con torre de visión; atención con ventana de 128 tokens y claves comprimidas de largo alcance en cuatro capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el recuento de parametros del Hub no esta verificado y el autor no lo publica) |
| Longitud de contexto | hasta 1M de tokens (la caché de sesión ocupa unos pocos GB) |
| Tipos de cuantizacion | Expertos enrutados: FP4 MXFP4 (E2M1 con escala de potencia de dos por bloque de 32), sin recuantizar; atención, expertos compartidos, embedding y cabeza en 8 bits; tablas engram en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT (el repositorio hereda la licencia de DeepSeek; la cabeza MTP conserva su propia licencia) |
| Formato de pesos | safetensors (`model.safetensors`, 10,48 GiB), más contenedores propios: `experts.bin` (268,95 GiB), `engram-layer-1/` y `engram-layer-14/` (51,50 GiB cada uno) y `mtp/` (7,85 GiB); total 390,3 GiB |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, lanzado el 14 de diciembre de 2026 como actualización de la versión anterior de V4.1-Flash (existen builds previos `-1017` y sin fecha). Es una arquitectura de mezcla de expertos con enrutamiento, en la que los expertos enrutados conservan el formato FP4 nativo de DeepSeek: valores E2M1 con una escala de potencia de dos cada 32 parámetros. La atención emplea una ventana local de 128 tokens y solo cuatro capas mantienen claves comprimidas de largo alcance, lo que reduce drásticamente la memoria de la caché KV incluso con contextos de un millón de tokens. El modelo incluye además dos tablas "engram" (capas 1 y 14) en 4 bits, cuya función concreta no se detalla en la documentación disponible.

La innovación de este build no está en el entrenamiento, que es el de DeepSeek y cuyos datos (tokens vistos, composición del corpus, uso de RLHF o DPO) no se publican en la información disponible, sino en el empaquetado: los pesos que se leen fraccionalmente a lo largo de la inferencia se aíslan en contenedores separados para que el sistema cargue solo lo necesario y pagine el resto desde disco. El directorio incluye también la cabeza especulativa (MTP, 7,85 GiB) de DeepSeek, desactivada por defecto y activable con `GBX_DEEPSEEK_MTP=on` para decodificación especulativa. El tokenizador, la plantilla de chat y la codificación de prompts son los de DeepSeek sin cambios.

## Capacidades

- Generación de texto conversacional multirrumpo con contexto de hasta 1M de tokens.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): admite imágenes como partes `image_url` con data URL base64 en la API compatible con OpenAI.
- Razonamiento y tareas de código y matemáticas: heredadas del modelo base, aunque sin benchmarks publicados en esta ficha.
- Decodificación especulativa opcional mediante la cabeza MTP propia de DeepSeek.
- Paginación automática de expertos: decide según la memoria de la máquina si los ligeros se mantienen residentes o se transmiten desde disco.
- Servidor compatible con OpenAI en el puerto 11688, con parámetros recomendados `temperature` 1.0 y `top_p` 1.0.
- Soporte de tool calling y agentes: no disponible de forma explícita en la documentación; la model card menciona resultados de herramientas en la codificación de prompts, lo que sugiere compatibilidad con plantillas que incluyen tool results.

## Casos de uso

- Asistente conversacional con memoria extensa en Mac Studio: el modelo mantiene hasta 1M de tokens de contexto con una caché de pocos GB, idóneo para sesiones largas de análisis documental sin reinicios.
- Análisis de documentos e imágenes en local: al aceptar `image_url` en base64, se pueden procesar capturas, diagramas o escaneos junto con texto en entornos sin salida a internet, porque el servidor no descarga imágenes de la web.
- Desarrollo sobre Apple Silicon en estudios pequeños: con 512 GB de RAM el modelo queda residente en unos 290 GB y corre a velocidad nativa; útil para prototipos de agentes o pipelines de texto que requieren privacidad total.
- Inferencia en NVIDIA DGX Spark (128 GB): el modelo no cabe entero, pero los expertos se paginan desde SSD y permite ejecutar un modelo de escala de cientos de GiB en un equipo de escritorio.
- Decodificación especulativa experimental: activando la cabeza MTP se puede evaluar el impacto de la especulación sobre latencia en un modelo MoE grande, un caso interesante para investigación aplicada.
- Servicio de API local en red de oficina: `gbx_lm` expone un endpoint compatible con OpenAI, por lo que herramientas existentes que usan `/v1/chat/completions` pueden apuntar a la máquina local sin cambios de cliente.
- Evaluación de paginación de expertos: útil para investigar el compromiso entre memoria residente y rendimiento (por ejemplo, 192 GB de presupuesto dan unos 12 tok/s en un Mac Studio de 512 GB).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM: no es una cifra fija; el build paginado llena lo que cabe y transmite el resto desde disco. En un Mac Studio de 512 GB queda residente en unos 290 GB. Abre en Mac de 64 GB, pero a unos 3 tokens por segundo. Limitado a 192 GB en el mismo Mac Studio decodifica a unos 12 tok/s.
- GPU recomendadas: Apple Silicon (arm64) con 192 GB o más de memoria unificada; NVIDIA DGX Spark (GB10, 128 GB) con paginación desde SSD. No hay build para Intel ni soporte de otras máquinas Linux.
- Cabe en GPU de consumo: no en el sentido habitual; no hay soporte para RTX 4090 ni similares, y el requisito en Apple Silicon es de 192 GB o más para un rendimiento razonable.
- Sistemas y drivers: macOS 15.0 o posterior en Mac; en DGX Spark, arm64, glibc 2.39 o posterior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13. No se necesita toolkit ni Python.
- Opciones de despliegue: únicamente `gbx_lm` v0.8.11 o superior (binario firmado y notarizado para macOS; tarball para Linux arm64). No lo lee `mlx-lm` ni, por los contenidos propios, llama.cpp, vLLM, Ollama o TGI.
- Latencia y throughput: 3 tok/s en Mac de 64 GB; 12 tok/s con presupuesto de 192 GB en Mac Studio de 512 GB; velocidad nativa cuando todos los expertos caben residentes (valor concreto no disponible).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad y despliegue |
|---|---|---|---|---|
| GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged (este) | no disponible (repo 390,3 GiB) | hasta 1M tokens | MIT | Solo binario `gbx_lm` en Apple Silicon y DGX Spark |
| GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged | no disponible | no disponible | MIT | Build previo con el mismo enfoque; disponible en Hugging Face |
| GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged | no disponible | no disponible | MIT | Primera build sin fecha; disponible en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | no disponible en la ficha | Pesos originales de DeepSeek; el build deriva de ellos |

## Limitaciones y advertencias

- Plataforma muy restringida: solo macOS 15+ en Apple Silicon y DGX Spark con CUDA 13; no hay build Intel ni soporte de otras máquinas Linux, y herramientas estándar como `mlx-lm` rechazan estos contenedores.
- Rendimiento dependiente de la memoria: con menos de 192 GB la decodificación cae a unos pocos tokens por segundo (3 tok/s en un Mac de 64 GB), lo que descarta usos interactivos intensivos.
- Descarga de 390,3 GiB en total, aunque se carga de forma perezosa; conviene planificar espacio en disco y ancho de banda.
- Riesgo de alucinación y sesgos: no hay datos publicados sobre evaluaciones de seguridad, sesgos ni alucinación; al ser un cuantizado a 4 bits de expertos y 8 bits en el resto, puede haber pérdida de precisión frente al modelo base, no medida en la documentación.
- Idiomas soportados no declarados; la ficha del Hub no lista idiomas.
- Licencia MIT heredada, pero la cabeza MTP conserva la licencia de DeepSeek; conviene revisar los términos del modelo base antes de uso comercial.
- El servidor escucha por defecto en todas las interfaces de red (puerto 11688); hay que usar `--host 127.0.0.1` para limitarlo a la máquina local.
- Las imágenes solo se aceptan inline en base64; el servidor no descarga URLs.
- Las versiones anteriores de `gbx_lm` rechazan el repositorio en lugar de leer mal los expertos FP4, y mezclar restos de versiones previas en el directorio de desempaquetado provoca fallos en macOS.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1214-4bit-paged
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Build previo 1017: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-1017-4bit-paged
- Primera build: https://huggingface.co/GreenBitAI/DeepSeek-V4.1-Flash-4bit-paged
- Binario `gbx_lm` para macOS: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Repositorio `gbx-lm`: https://github.com/GreenBitAI/gbx-lm
