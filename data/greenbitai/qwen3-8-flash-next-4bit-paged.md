# GreenBitAI/Qwen3.8-Flash-Next-4bit-paged

## Resumen

Qwen3.8-Flash-Next-4bit-paged es una build cuantizada a 4 bits y con paginación de expertos del modelo Qwen3.8-Flash-Next, publicada por GreenBitAI sobre el checkpoint intermedio `Vontra/Qwen3.8-Flash-Next-MLX-4bit`. Es un modelo de mezcla de expertos (MoE) multimodal de tipo vision-language, con arquitectura `qwen4_exp`, distribuido en formato MLX/safetensors y ejecutable mediante el binario firmado `gbx_lm`. Su propósito es permitir la inferencia de un modelo de gran tamaño en máquinas con memoria limitada: los pesos que se leen fracción a fracción (expertos enrutados y tabla de n-gramas) se almacenan en contenedores independientes y se cargan o transmiten desde disco según la memoria disponible.

El repositorio ocupa 113,2 GB e incluye cuatro artefactos: `model.safetensors` (3,80 GiB de pesos residentes), `experts.bin` (70,31 GiB de expertos enrutados), `ple-q4.rows` (29,80 GiB de tabla de n-gramas) y `mtp/` (1,52 GiB de cabeza draft, desactivada por defecto). El total declarado es de 105,46 GiB. La cuantización, el tokenizador, la plantilla de chat y la licencia son idénticos a los del checkpoint fuente cuantizado.

Es relevante ahora porque demuestra una vía práctica para ejecutar modelos MoE de gran tamaño en hardware de consumo y en Apple Silicon: el modelo se adapta dinámicamente a la memoria del equipo, permanece residente lo que cabe y transmite el resto desde SSD, en lugar de exigir que todos los pesos quepan en RAM o VRAM. La licencia es `qwen-community-1.0` y la fecha de actualización del repositorio es el 25 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal vision-language, tipo `qwen4_exp`; 48 capas segun la verificacion por capas del autor |
| Parametros totales | No disponible (el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; el autor muestra pruebas con prompts de 4k, 16k y 54k tokens y conversaciones de 54k tokens |
| Tipos de cuantizacion | 4 bits (MLX 4-bit); tabla de n-gramas almacenada como `ple-q4.rows` |
| Idiomas soportados | No disponible |
| Licencia | qwen-community-1.0 (campo `license: other` en la model card) |
| Formato de pesos | safetensors (residentes) mas contenedores propietarios `experts.bin` y `ple-q4.rows`; lectura mediante `gbx_lm`, no mediante `mlx-lm` |

Artefactos del repositorio:

| Archivo | Tamano | Contenido |
|---|---|---|
| `model.safetensors` | 3,80 GiB | Pesos residentes |
| `experts.bin` | 70,31 GiB | Expertos enrutados |
| `ple-q4.rows` | 29,80 GiB | Tabla de n-gramas |
| `mtp/` | 1,52 GiB | Cabeza draft, desactivada por defecto |
| Total | 105,46 GiB | 103,94 GiB del checkpoint fuente mas 1,52 GiB de la cabeza draft |

## Arquitectura y entrenamiento

La model card identifica el modelo como una mezcla de expertos de tipo vision-language, con 48 capas según la verificación por capas realizada en la build. La peculiaridad técnica de esta entrega no está en la arquitectura del checkpoint base, sino en el empaquetado: los pesos que se leen de forma fraccionada se trasladan a contenedores propios (`experts.bin` para los expertos enrutados y `ple-q4.rows` para la tabla de n-gramas) sin copiar bytes, de modo que una máquina carga solo lo que necesita en cada momento. Cada token se enruta a unos pocos expertos; los que están en memoria no tienen coste de acceso y los que no lo están deben leerse de disco antes de completar el token.

La lectura del modelo cuenta con decodificación especulativa opcional mediante la cabeza draft `mtp/` (1,52 GiB), desactivada por defecto. El autor declara verificaciones de build contra el checkpoint fuente: logits bit-idénticos en 5 prompts hasta 160 tokens (un prompt más largo difiere como máximo en 6,8, con el mismo token greedy en toda la secuencia) y coincidencia exacta capa por capa en 48 capas con 2 muestreos, con un pico de 88,89 GiB en esa prueba. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno mediante una API compatible con OpenAI.
- Entrada multimodal de imagen y texto: las imágenes se envían como partes `image_url` con la imagen en línea codificada en base64 (`data:` URL); el servidor no descarga imágenes de la web.
- Razonamiento sobre prompts largos, con pruebas documentadas con prompts de 4k, 16k y 54k tokens y conversaciones de 54k tokens.
- Generación de código y prosa: la medición de decodificación del autor promedia sobre código, prosa y chat.
- Decodificación especulativa opcional mediante la cabeza draft (`mtp/`), que eleva la decodificación de 24 a 41 tok/s en prompts cortos.
- Modo de paginación automático: el modelo ocupa la memoria disponible y transmite el resto desde disco; puede forzarse el comportamiento residente con `GBX_PAGING=off` y `GBX_PLE=off`.
- No se documenta en la información disponible el soporte de tool calling, function calling, uso de agentes ni capacidades de audio.

## Casos de uso

- Asistente conversacional multimodal en local: el modelo atiende conversaciones de hasta 54k tokens con respuestas en 54 s para la primera y 2,2 s por cada mensaje posterior de 1,3k tokens en un DGX Spark, lo que lo hace adecuado para chat con imágenes y contexto largo sin salir del equipo.
- Análisis de documentos e imágenes en Apple Silicon: al aceptar `image_url` en base64 junto a texto, permite describir capturas, diagramas o fotografías dentro de una conversación gestionada por un servidor compatible con OpenAI en el puerto 11688.
- Generación y revisión de código en estación de trabajo: la decodificación de 41 tok/s con la cabeza draft y el promedio declarado sobre código, prosa y chat permiten usar el modelo como asistente de programación local en un Mac Studio o DGX Spark.
- Prototipado de aplicaciones con API OpenAI-compatible: el binario `gbx_lm` expone `/v1/chat/completions`, por lo que se puede sustituir la URL de un cliente existente sin reescribir la integración y con control de red mediante `--host 127.0.0.1`.
- Procesamiento de prompts largos en un único nodo: la mejora de v0.8.2 a v0.8.3 en el DGX Spark (de 480 a 1065 tok/s en prompts de 54k tokens) lo hace viable para resúmenes y análisis de documentos de decenas de miles de tokens en hardware no de centro de datos.
- Ejecución en equipos con memoria limitada: en máquinas desde 24 GB el modelo transmite los expertos que no caben desde SSD; aunque es más lento cuanto menor es la memoria, permite ejecutar un modelo de más de 100 GiB sin requisitos de VRAM de centro de datos.
- Investigación sobre paginación de expertos MoE: el diseño de contenedores separados y las verificaciones de equivalencia numérica con el checkpoint fuente lo convierten en una referencia para estudiar el intercambio entre memoria residente, ancho de banda de SSD y latencia por token.

## Benchmarks y rendimiento

El autor publica mediciones de rendimiento del runtime `gbx_lm` sobre NVIDIA DGX Spark (128 GB), mediana de tres ejecuciones con la misma máquina y los mismos prompts:

| Prueba | gbx-lm v0.8.2 | gbx-lm v0.8.3 |
|---|---|---|
| Prompt de 4k tokens | 1028 tok/s | 1274 tok/s |
| Prompt de 16k tokens | 911 tok/s | 1243 tok/s |
| Prompt de 54k tokens | 480 tok/s | 1065 tok/s |
| Conversación de 54k tokens, primera respuesta | 117 s | 54 s |
| Conversación de 54k tokens, siguiente mensaje de 1,3k tokens | 4,9 s | 2,2 s |

Decodificación: 24 tok/s en prompts cortos y 41 tok/s con la cabeza draft activada (promedio sobre código, prosa y chat).

Memoria: en un Mac Studio de 512 GB el modelo se estabiliza en torno a 76 GB residentes. En un DGX Spark de 128 GB cabe entero y nada se pagina.

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las verificaciones de build contra el checkpoint fuente indican logits bit-idénticos en 5 prompts hasta 160 tokens, una diferencia máxima de 6,8 en un prompt más largo con el mismo token greedy, y coincidencia exacta capa por capa en 48 capas con 2 muestreos y un pico de 88,89 GiB en esa prueba.

## Requisitos de hardware

- Memoria: la build paginada no tiene una cifra fija; llena la memoria disponible y transmite el resto desde disco. Requisito mínimo declarado de 24 GB en Mac.
- Mac: macOS 15.0 o posterior, Apple Silicon (arm64) sin build para Intel, 24 GB de memoria o más, sin Python (el binario `gbx_lm` incluye lo necesario). El build de Mac está firmado con Developer ID y notarizado.
- Linux: gbx-lm v0.8.1 o posterior, exclusivamente NVIDIA DGX Spark (GB10) con arm64 y glibc 2.39 o posterior (DGX OS / Ubuntu 24.04), driver NVIDIA con soporte CUDA 13; no requiere toolkit CUDA ni Python. Otras máquinas Linux no están soportadas todavía.
- VRAM: no se aplica en el sentido habitual; en Apple Silicon el modelo usa memoria unificada y en DGX Spark usa los 128 GB de memoria del sistema. No se proporcionan cifras de VRAM por GPU.
- Despliegue: exclusivamente mediante `gbx_lm` (binario único firmado, descargado desde los releases de GitHub), que sirve una API compatible con OpenAI en el puerto 11688 por defecto. No es un formato que lea `mlx-lm` y no hay nada que instalar con `pip`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 24 tok/s de decodificación en prompts cortos y 41 tok/s con la cabeza draft; 1274 tok/s de procesamiento de prompt de 4k tokens y 1065 tok/s en 54k tokens con v0.8.3 en DGX Spark.
- Rendimiento en máquinas pequeñas: el autor no ha medido la degradación entre tamaños de máquina y declara explícitamente que no dará una cifra; la espera depende de la distancia a la que la máquina esté de poder retener los expertos y de la velocidad del SSD.
- Caché: los pesos se descargan en el primer uso a `~/.libra/cache/models`; se puede redirigir con `HF_HOME` y usar `HF_TOKEN` si se alcanzan los límites de descarga anónima del Hub.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.8-Flash-Next-4bit-paged | MoE vision-language, 4 bits, paginado | No disponible (probado hasta 54k tokens) | 24 tok/s decodificación, 41 con draft; 1274 tok/s de prompt en DGX Spark | qwen-community-1.0 | Hugging Face, runtime `gbx_lm` |
| Vontra/Qwen3.8-Flash-Next-MLX-4bit | MoE vision-language, 4 bits, residente | No disponible | No disponible | qwen-community-1.0 | Hugging Face, formato MLX |
| Qwen/Qwen3.8-Flash-Next | MoE vision-language base | No disponible | No disponible | No disponible | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de calidad ni de especificaciones completas de los modelos comparables, por lo que la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- La paginación introduce latencia dependiente del almacenamiento: cada token que enruta a expertos no residentes debe esperar a que se lean del SSD. El autor no cuantifica esta degradación entre tamaños de máquina.
- Compatibilidad de plataforma muy restringida: macOS 15 o posterior en Apple Silicon, o Linux exclusivamente en NVIDIA DGX Spark (GB10) con gbx-lm v0.8.1 o posterior. No hay build para Intel, ni soporte para otras máquinas Linux, ni para GPUs de consumo de NVIDIA.
- El formato de pesos no es estándar: `experts.bin` y `ple-q4.rows` no los lee `mlx-lm`; el modelo solo funciona con el binario `gbx_lm`, que se descarga desde GitHub y se ejecuta como binario firmado. No hay paquete de Python.
- El servidor escucha por defecto en todas las interfaces de red (puerto 11688); para limitarlo a la máquina local hay que usar `--host 127.0.0.1`.
- Las imágenes deben enviarse en línea como `data:` URL en base64; el servidor no descarga imágenes desde la web.
- En Mac, restos de una versión anterior en el directorio de desempaquetado provocan `Killed: 9`; hay que ejecutar el `rm -rf` indicado antes de reintentar.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir el tamaño de pesos ni la VRAM; el tamaño del repo es de 113,2 GB.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones propias y no una licencia permisiva estándar; hay que revisar el archivo `LICENSE` antes de un uso comercial. La model card no detalla restricciones.
- No se documenta la lista de idiomas soportados ni el rendimiento multilingüe.
- No se documenta el soporte de tool calling, function calling ni uso de agentes, lo que limita su uso en pipelines que dependan de esas capacidades.
- No hay benchmarks de calidad publicados en la información disponible; las cifras de rendimiento son del runtime y de la máquina de pruebas del autor, no de calidad del modelo.
- Riesgo de alucinación y sesgos: no se informa de evaluaciones de sesgo o de tasas de alucinación en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.8-Flash-Next-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Checkpoint fuente cuantizado: https://huggingface.co/Vontra/Qwen3.8-Flash-Next-MLX-4bit
- Repositorio del runtime gbx-lm: https://github.com/GreenBitAI/gbx-lm
- Releases de gbx_lm: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Build Linux arm64: https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
