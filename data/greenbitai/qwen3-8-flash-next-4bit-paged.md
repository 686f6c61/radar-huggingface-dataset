# GreenBitAI/Qwen3.8-Flash-Next-4bit-paged

## Resumen

Qwen3.8-Flash-Next-4bit-paged es una build cuantizada a 4 bits del modelo Qwen3.8-Flash-Next de Qwen, publicada por GreenBitAI. Se trata de un modelo de lenguaje y vision (image-text-to-text) con arquitectura Mixture-of-Experts, cuantizado en formato MLX para Apple Silicon y para la NVIDIA DGX Spark (GB10). Su rasgo distintivo es el paginado de expertos: los expertos enrutados se almacenan en contenedores externos (`experts.bin`) y un runtime propio, `gbx_lm`, los carga y descarga de forma dinamica, de modo que un modelo de unos 105 GiB puede ejecutarse en maquinas de 24 GB de memoria unificada.

La relevancia practica reside en democratizar la inferencia de un MoE de gran tamano en hardware de consumo: con 32 GB de memoria en un Mac, la build reporta unos 47 tokens/s en generacion y 790 tokens/s en lectura de prompt, con un primer token en 7,0 s tras un prompt de 1.000 tokens. El paginado introduce, no obstante, ligeras diferencias numericas respecto al modelo completo (104-106 de 106 calculos largos correctos, 88 de 200 tareas BFCL v2 frente a 90 con el modelo entero).

El repositorio ocupa 113,2 GB, se distribuye bajo licencia `qwen-community-1.0` y no emplea los formatos estandar de `mlx-lm`: requiere el binario firmado `gbx_lm`, que expone una API compatible con OpenAI en el puerto 11688.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts con torre de vision (transformer multimodal) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el autor menciona prompts de hasta 30.000 tokens en sus pruebas) |
| Tipos de cuantizacion | 4 bits (formato MLX con expertos paginados) |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-1.0 (license: other) |
| Formato de pesos | safetensors (tronco y torre de vision), `experts.bin`, `ple-q4.rows` y `mtp/` |

Desglose de ficheros del repositorio (113,2 GB):

| Fichero | Tamano | Contenido |
|---|---|---|
| `model.safetensors` | 3,80 GiB | tronco y torre de vision |
| `experts.bin` | 70,31 GiB | expertos enrutados |
| `ple-q4.rows` | 29,80 GiB | tabla de n-gramas (PLE) |
| `mtp/` | 1,52 GiB | cabeza borrador propia del modelo (multi-token prediction) |

Total declarado por el autor: 105,46 GiB, de los cuales 103,94 GiB son bytes de la build original movidos a estos contenedores; la cabeza borrador es de Qwen y fue cuantizada por GreenBitAI.

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base es Qwen/Qwen3.8-Flash-Next, con arquitectura Mixture-of-Experts y capacidad vision-language. La build cuantizada conserva cuantizacion, tokenizador y plantilla de chat de `Vontra/Qwen3.8-Flash-Next-MLX-4bit`. El repositorio incluye una tabla de n-gramas (`ple-q4.rows`, 29,80 GiB) y una cabeza de prediccion multi-token (`mtp/`, 1,52 GiB), elementos asociados a la decodificacion especulativa del modelo original.

La innovacion tecnica de esta build es el paginado de expertos implementado en `gbx_lm`: los expertos residen en contenedores independientes y el programa planifica dinamicamente cuanto mantiene en memoria segun la RAM disponible, sin flags de configuracion. En modo `GBX_PAGING_SOFT=off` se obtiene el mismo modelo exacto a aproximadamente un tercio de la velocidad; en modo `balanced` se escribe hasta un tercio mas rapido a costa de errores ocasionales en digitos de calculos. La lectura de prompt es exacta en todos los casos. En la verificacion de la build, con el checkpoint original disponible para comparar, los logits fueron identicos bit a bit en prompts de hasta 160 tokens y cada una de las 48 capas coincidio con el modelo completo.

No se dispone de datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y multimodal: acepta imagenes como partes `image_url` de la API de OpenAI (base64 `data:` inline; el servidor no descarga imagenes de la web).
- Razonamiento y calculo: el autor reporta 104-106 aciertos de 106 calculos largos en build paginada y 106/106 con el modelo completo; existe un modo "thinking" desactivable (las pruebas se midieron con thinking off).
- Tool calling: evaluado con BFCL v2, con 88/200 tareas multi-turno resueltas en build paginada y 90/200 con el modelo completo.
- Razonamiento multi-paso y agentes: soportado por el entrenamiento del modelo base, segun los resultados de BFCL v2.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades multilingues: no disponible (idiomas no declarados en la informacion).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con historial largo (el autor leyo prompts de hasta 30.000 tokens sin problemas) y puede servir varias conversaciones desde un Mac de 24-64 GB gracias al paginado de expertos.
- Asistentes de codigo en local: uso como asistente de programacion en Apple Silicon sin GPU dedicada, sirviendo una API compatible con OpenAI en el puerto 11688 a la que apuntar editores y extensiones.
- Analisis de imagenes en escritorio: procesamiento de capturas, documentos escaneados o diagramas enviados como `image_url` en base64, sin depender de la nube, gracias a la torre de vision del modelo.
- Agentes con function calling: pipelines de agentes multi-paso que invocan herramientas, con BFCL v2 como referencia de fiabilidad (88/200 tareas aciertas en paginado).
- Procesamiento documental con lotes largos: lectura de prompts extensos (hasta 30.000 tokens) a 720-1.230 tokens/s segun memoria disponible, adecuado para resumen y extraccion sobre documentos largos.
- Despliegue en DGX Spark para experimentacion con MoE: en el DGX Spark de 128 GB el modelo se mantiene entero en memoria, sirviendo como banco de pruebas de un MoE de gran tamano en un dispositivo de escritorio.
- Servidor de inferencia en red local: `gbx_lm` expone la API a todas las maquinas de la red por defecto; con `--host 127.0.0.1` se restringe a local. Util para compartir un unico Mac Studio entre un equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica mediciones propias de rendimiento y de dos pruebas de calidad, realizadas en un Mac Studio con M3 Ultra (819 GB/s de ancho de banda) y mediana de nueve preguntas cortas con thinking off:

| Memoria del Mac | Maximo en memoria | Escritura (tokens/s) | Lectura de prompt de 8.000 tokens (tokens/s) | Primer token tras prompt de 1.000 tokens |
|---|---|---|---|---|
| 24 GB | 15 GB | 32 | 720 | 7,6 s |
| 32 GB | 19 GB | 47 | 790 | 7,0 s |
| 36 GB | 25 GB | 57 | 870 | 5,8 s |
| 48 GB | 33 GB | 69 | 990 | 4,8 s |
| 64 GB | 44 GB | 97 | 1.080 | 3,6 s |
| 96 GB | 68 GB | 105 | 1.120 | 2,1 s |
| 128 GB o mas | 93 GB (todo) | 113 | 1.230 | 1,0 s |

Calidad frente al modelo completo, segun el autor:

| Prueba | Paginado (24-64 GB) | Modelo entero |
|---|---|---|
| Calculos largos | 104-106 de 106 | 106 de 106 |
| BFCL v2 (200 tareas de tool calling multi-turno) | 88 de 200 | 90 de 200 |

## Requisitos de hardware

- VRAM/memoria unificada: minimo 24 GB en Mac (15 GB maximo retenidos en memoria); 32-48 GB recomendables; 64 GB o mas para generacion cercana a 100 tokens/s; 128 GB o DGX Spark (128 GB) para cargar el modelo completo.
- Apple Silicon obligatorio en macOS 15.0 o posterior, solo arm64 (sin build para Intel). Las velocidades dependen del chip: se midio con M3 Ultra; el autor indica que un Max rinde entre la mitad y tres cuartas partes del ancho de banda y un Pro entre un quinto y un tercio.
- Linux: unicamente NVIDIA DGX Spark (GB10), arm64 con glibc 2.39 o posterior (DGX OS / Ubuntu 24.04) y driver NVIDIA con soporte CUDA 13; el binario incluye las librerias CUDA, sin toolkit ni Python.
- Otras GPU consumer (RTX 4090, etc.) y plataformas como A100/H100 no estan soportadas segun la informacion disponible.
- Despliegue: exclusivamente mediante el binario firmado `gbx_lm` (descargado de GitHub Releases, sin `pip install`); sirve una API compatible con OpenAI en el puerto 11688. No es compatible con `mlx-lm`, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (32-113 tokens/s de generacion; 720-1.230 tokens/s de lectura de prompt; primer token entre 1,0 y 7,6 s).
- Descarga: los pesos se descargan en el primer uso a `~/.libra/cache/models`; `HF_HOME` cambia la ubicacion y `HF_TOKEN` evita limites de descarga anonima.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-4bit-paged (esta build) | no disponible (105,46 GiB en 4 bits) | no disponible | 47-113 tokens/s en Mac de 32-128 GB | qwen-community-1.0 | HF + binario `gbx_lm` |
| `Vontra/Qwen3.8-Flash-Next-MLX-4bit` | mismos pesos sin paginar | no disponible | requiere memoria para el modelo completo | sin cambios respecto al base | MLX, formato distinto |
| `Qwen/Qwen3.8-Flash-Next` (base) | no disponible | no disponible | requiere el hardware original | qwen-community-1.0 | HF |

La unica diferencia entre las tres versiones es el formato y el mecanismo de carga; cuantizacion, tokenizador, plantilla de chat y licencia son identicas en la build de GreenBitAI respecto a la de Vontra. No hay datos de rendimiento de las versiones sin paginar en la informacion disponible.

## Limitaciones y advertencias

- El paginado de expertos introduce diferencias numericas: ligeras en calidad de respuesta (2 puntos menos en BFCL v2, hasta 2 calculos largos fallidos de 106) y posibles errores en digitos con `GBX_PAGING_SOFT=balanced`.
- Riesgo de alucinacion: no disponible en la informacion proporcionada; el modelo es un LLM y no incluye mecanismos de verificacion.
- Idiomas soportados no declarados: no se puede garantizar el rendimiento en castellano u otros idiomas distintos de los principales del modelo base.
- Licencia `qwen-community-1.0`: es una licencia comunitaria con condiciones especificas; conviene revisar `LICENSE` antes de uso comercial. No es una licencia OSI abierta estandar.
- Restriccion de plataforma severa: solo Apple Silicon (macOS 15+) y NVIDIA DGX Spark; no hay build para Linux x86, GPUs NVIDIA consumer ni despliegues cloud tipicos.
- No es compatible con herramientas estandar del ecosistema MLX ni con servidores de inferencia convencionales; el runtime es un binario cerrado firmado, sin codigo Python instalable.
- El servidor escucha por defecto en todas las interfaces de red; hay que usar `--host 127.0.0.1` para restringirlo.
- El servidor no descarga imagenes desde URLs: solo acepta imagenes inline en base64.
- Tamano de descarga de 113,2 GB y requisito de almacenamiento local en `~/.libra/cache/models`.
- El recuento de parametros del Hub no esta verificado; no infieras tamano ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/GreenBitAI/Qwen3.8-Flash-Next-4bit-paged
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Build MLX de referencia: https://huggingface.co/Vontra/Qwen3.8-Flash-Next-MLX-4bit
- Runtime `gbx_lm`: https://github.com/GreenBitAI/gbx-lm/releases/latest
- Licencia: fichero `LICENSE` del repositorio
