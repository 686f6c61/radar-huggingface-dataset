# GreenBitAI/Qwen3.8-Flash-Next-4bit-paged

## Resumen

GreenBitAI/Qwen3.8-Flash-Next-4bit-paged es una build cuantizada a 4 bits con paginacion de expertos del modelo Qwen/Qwen3.8-Flash-Next, una arquitectura MoE vision-language de Qwen. La publica GreenBitAI y deriva de la cuantizacion intermedia Vontra/Qwen3.8-Flash-Next-MLX-4bit. Su objetivo es permitir ejecutar un modelo de aproximadamente 105 GiB en equipos Apple Silicon con desde 24 GB de memoria unificada, y en NVIDIA DGX Spark (GB10, 128 GB), paginando los expertos enrutados desde disco en lugar de mantenerlos todos residentes.

La relevancia de esta build es que rompe la barrera de memoria: un modelo que no cabe entero en un Mac de 24-64 GB puede ejecutarse con velocidades de generacion de 21 a 92 tokens por segundo y lectura de prompts de hasta 1.010 tokens por segundo, segun el tamano de memoria. La paginacion introduce una deriva leve en tareas de calculo y de tool calling, cuantificada en la model card (105-106 de 106 calculos largos correctos y 88 de 200 tareas BFCL v2 frente a 90 con el modelo completo).

El modelo se distribuye en contenedores propietarios (safetensors para el tronco y la torre de vision, experts.bin, ple-q4.rows y mtp/) y se ejecuta con el binario gbx_lm, que expone una API compatible con OpenAI en el puerto 11688. No es un formato legible por mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) vision-language, transformer; derivada de Qwen/Qwen3.8-Flash-Next |
| Parametros totales | no disponible (el recuento de parametros no se ha verificado y no debe inferirse del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona prompts de hasta 30.000 tokens en las mediciones) |
| Tipos de cuantizacion | 4 bits (pesos MLX cuantizados); incluye tabla n-gram en 4 bits (`ple-q4.rows`) y cabeza draft MTP cuantizada |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (`model.safetensors`), `experts.bin`, `ple-q4.rows`, `mtp/`; no compatible con mlx-lm |
| Libreria | mlx / gbx_lm |
| Tamano del repo | 113,2 GB (105,46 GiB descomprimidos) |
| Tamano estimado de inferencia en memoria | 91 GB con el modelo completo en memoria; minimo recomendado 24 GB con paginacion |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Se trata de una arquitectura Mixture-of-Experts multimodal (vision-language) del linaje Qwen3.8, con tronco transformer y torre de vision propia. GreenBitAI no entrena el modelo: cuantiza y reparte la build de Vontra/Qwen3.8-Flash-Next-MLX-4bit en contenedores separados. El tronco y la torre de vision viven en `model.safetensors` (3,80 GiB), los expertos enrutados en `experts.bin` (70,31 GiB), la tabla n-gram en `ple-q4.rows` (29,80 GiB) y la cabeza draft del propio modelo en `mtp/` (1,52 GiB). De los 105,46 GiB totales, 103,94 GiB son los bytes originales del checkpoint fuente reubicados; la cabeza draft es de Qwen y ha sido cuantizada por GreenBitAI.

La innovacion tecnica clave es la paginacion de expertos: gbx_lm decide automaticamente cuanta memoria dedicar a residente segun la maquina y lee del disco los expertos no residentes. La cuantizacion, el tokenizer, la plantilla de chat y la licencia se mantienen identicas a la build de Vontra. En verificacion de build, los logits son bit-identicos en prompts de hasta 160 tokens y cada una de las 48 capas coincide exactamente con el modelo completo. El modelo soporta ademas decodificacion especulativa con su propia cabeza draft (`GBX_QWEN4_MTP=auto`), que eleva la generacion de 87 a 110 tokens por segundo cuando el modelo cabe entero. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en modo multi-turno.
- Comprension de imagenes: el modelo recibe imagenes conjuntamente con texto (pipeline image-text-to-text); las imagenes se envian como partes `image_url` con data URL base64, sin recuperacion remota.
- Razonamiento y calculo matematico: la model card reporta 105-106 de 106 calculos largos correctos con paginacion y 106 de 106 con el modelo completo.
- Tool calling / function calling: evaluado con BFCL v2 (88 de 200 tareas con paginacion, 90 con el modelo completo).
- Modo thinking: mencionado en las mediciones (las pruebas se hicieron con thinking desactivado), lo que implica que el modelo soporta activarlo o desactivarlo.
- Decodificacion especulativa con cabeza draft MTP propia.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente multimodal en local en un Mac de 32-64 GB: el modelo cabe paginado y permite conversaciones con imagenes (capturas, fotos, diagramas) mediante la API compatible con OpenAI, sin depender de servicios en la nube. Es adecuado porque la build esta disenada precisamente para eso y la torre de vision esta en el tronco residente.
- Analisis de documentos largos con prompts de hasta 30.000 tokens: la lectura de prompts alcanza entre 390 y 1.270 tokens por segundo segun la maquina, lo que hace viable procesar contratos, informes o codigo extenso en local.
- Automatizacion con tool calling en flujos multi-paso: soporta function calling y fue evaluado con BFCL v2; se puede integrar en agentes que llamen a APIs, ejecuten scripts o consulten bases de datos, con la salvedad de una tasa de acierto ligeramente inferior con paginacion (88/200 frente a 90/200).
- Inferencia en DGX Spark (128 GB) como servidor de red: en ese equipo el modelo se mantiene completo en memoria y expone la API OpenAI en el puerto 11688 a toda la red, util para un equipo de desarrollo compartido.
- Calculo simbolico y asistencia matematica en local: la alta tasa de acierto en calculos largos (105-106 de 106) lo hace apto para validacion de expresiones, resolucion de problemas paso a paso y comprobacion de derivaciones.
- Prototipado de agentes vision-language antes de pasar a produccion en GPU: permite evaluar un MoE multimodal grande en hardware de consumo Apple Silicon y decidir si merece la pena escalar a un despliegue con el checkpoint completo.
- Generacion de codigo asistida en entornos con privacidad estricta: al ejecutarse en local, el codigo no sale de la maquina; el rendimiento de generacion (21-92 tokens por segundo) es suficiente para autocompletado interactivo y refactorizaciones pequenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta dos evaluaciones internas y mediciones de velocidad:

| Prueba | Con paginacion | Modelo completo |
|---|---|---|
| Calculos largos correctos (sobre 106) | 105 o 106 | 106 |
| BFCL v2 multi-turn tool calling (sobre 200) | 88 | 90 |

Rendimiento medido en un Mac Studio con M3 Ultra (819 GB/s de ancho de banda), con thinking desactivado, mediana de nueve preguntas cortas:

| Memoria del Mac | Maximo en memoria | Escritura (tokens/s) | Lectura de prompt de 8.000 tokens (tokens/s) | Primer token tras prompt de 1.000 tokens |
|---|---|---|---|---|
| 24 GB | 13 GB | 21 | 390 | 10,4 s |
| 32 GB | 17 GB | 38 | 800 | 7,0 s |
| 36 GB | 21 GB | 48 | 840 | 6,5 s |
| 48 GB | 28 GB | 62 | 950 | 5,3 s |
| 64 GB | 38 GB | 92 | 1.010 | 4,3 s |
| 96 GB | 55 GB | 97 | 1.090 | 3,1 s |
| 128 GB o mas (todo en memoria) | 91 GB | 87 (110 con `GBX_QWEN4_MTP=auto`) | 1.270 | 1,0 s |

## Requisitos de hardware

- Memoria en Apple Silicon: minimo 24 GB de memoria unificada; con paginacion se mantienen residentes entre 13 GB (en Mac de 24 GB) y 91 GB (en Mac de 128 GB o superior). El modelo completo ocupa unos 105,46 GiB en disco.
- Chips recomendados: Apple M3 Ultra (mediciones de referencia); chips Max y Pro funcionan pero son proporcionalmente mas lentos por menor ancho de banda de memoria (el Max tiene entre la mitad y tres cuartas partes del ancho de banda del Ultra, el Pro entre un quinto y un tercio).
- Linux: exclusivamente NVIDIA DGX Spark (GB10) con 128 GB, arm64, glibc 2.39 o superior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13. Otras maquinas Linux no estan soportadas. En DGX Spark el modelo se mantiene completo en memoria.
- No cabe en GPUs de consumo tipo RTX 4090: el modelo completo requiere ~91 GB residentes y no hay build CUDA para esas tarjetas.
- Despliegue: unicamente mediante el binario firmado `gbx_lm` (macOS 15.0+ arm64 o Linux arm64 para DGX Spark). No requiere Python ni instalacion via pip. No es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Servidor: API compatible con OpenAI en el puerto 11688 (accesible por red por defecto; `--host 127.0.0.1` lo restringe a local).
- Variables utiles: `GBX_PAGING=off` (todo residente), `GBX_PAGING_SOFT=off` (mismo modelo exacto a un tercio de velocidad), `GBX_PAGING_SOFT=balanced` (escritura hasta un tercio mas rapida con algun error ocasional de digito), `GBX_QWEN4_MTP=auto` (decodificacion especulativa).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GreenBitAI/Qwen3.8-Flash-Next-4bit-paged | no disponible (MoE, 4 bits, 105,46 GiB en disco) | no disponible | 21-92 tokens/s segun memoria; 105-106/106 en calculos; 88/200 BFCL v2 | qwen-community-1.0 | Hugging Face; solo gbx_lm en Apple Silicon y DGX Spark |
| Vontra/Qwen3.8-Flash-Next-MLX-4bit | no disponible | no disponible | requiere cargar todo el modelo en memoria; cuantizacion, tokenizer y plantilla identicos a esta build | no disponible | Hugging Face; compatible con mlx-lm |
| Qwen/Qwen3.8-Flash-Next | no disponible | no disponible | modelo base completo, referencia de calidad | no disponible | Hugging Face |

No se dispone de datos de benchmarks publicos del modelo base ni de las builds cuantizadas, por lo que no es posible comparar calidad con alternativas de otros proveedores.

## Limitaciones y advertencias

- La paginacion degrada ligeramente las respuestas: en la model card se observa un fallo ocasional en calculos y dos aciertos menos en 200 tareas de tool calling BFCL v2 frente al modelo completo. La lectura de prompts es exacta en todos los casos.
- `GBX_PAGING_SOFT=balanced` puede introducir errores de digitos en calculos; para precision maxima usar `GBX_PAGING_SOFT=off`, a costa de un tercio de la velocidad.
- Dependencias de plataforma muy estrictas: macOS 15.0+ en Apple Silicon o DGX Spark con CUDA 13 y glibc 2.39+. No hay soporte para Intel, Windows ni otras GPU Blackwell, y no hay build para RTX, A100 ni H100.
- El formato de pesos es propietario y no es legible por mlx-lm; el modelo queda atado al binario `gbx_lm`, sin instalacion via pip y con el riesgo de mantener una dependencia binaria externa en produccion.
- El servidor expone la API a toda la red por defecto; restringir con `--host 127.0.0.1` en entornos sensibles.
- No se puede recuperar imagenes desde URL: solo data URL base64 inline, lo que obliga al cliente a descargar y codificar las imagenes.
- Sesgos conocidos: no disponible. Riesgo de alucinacion: no documentado en la informacion proporcionada, aunque es aplicable el comportamiento generico de modelos de lenguaje.
- Idiomas soportados: no disponible; no se puede confirmar calidad en castellano con datos publicados.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con terminos propios; conviene revisar el archivo LICENSE del repositorio antes de un uso comercial. El autor la hereda de la build de Vontra sin cambios.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.8-Flash-Next-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build de origen: https://huggingface.co/Vontra/Qwen3.8-Flash-Next-MLX-4bit
- Releases de gbx_lm (macOS arm64): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-darwin-arm64.tar.gz
- Releases de gbx_lm (Linux arm64 / DGX Spark): https://github.com/GreenBitAI/gbx-lm/releases/latest/download/gbx_lm-linux-arm64.tar.gz
