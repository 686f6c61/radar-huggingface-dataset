# jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202

## Resumen

Qwen-Image-2.1-Turbo-FLARE-gb202 es un artefacto de inferencia, no un modelo entrenado desde cero: se trata del core de difusion nativo para Flare v0.7.4 compilado por el usuario jcartu (namespace LocalInferenceLab) a partir del checkpoint `Qwen/Qwen-Image-2.1-Turbo` de Alibaba Qwen. Su proposito es servir generacion de imagenes texto-a-imagen sobre GPUs Blackwell con compute capability SM120 (familia `gb202`, es decir, RTX 50xx y profesionales GB202) sin dependencia de Python en tiempo de servicio, lo que reduce el overhead de arranque y el consumo de memoria frente a un stack `diffusers` convencional.

El paquete integra tres componentes en un unico core: un text encoder basado en el backbone Qwen3-VL (36 capas, BF16, con descarte de 14 tokens de sistema), un DiT `QwenImage21Transformer2DModel` de aproximadamente 7B parametros (32 capas, atencion 32x128, RoPE de 3 ejes) y un VAE `AutoencoderKLQwenImage21` con `z_dim=64` que decodifica en 2D de fotograma unico y devuelve directamente `IMAGE_RGBA_U8`. El scheduler es FlowMatch Euler destilado sin CFG en 8 pasos, lo que explica las latencias medidas de 2,77 s para 1024x1024 en caliente.

La relevancia de esta ficha es acotada y conviene ser explicito: el repo tiene 0 descargas y 0 likes en el momento de la consulta, el autor no es el desarrollador original del modelo y la licencia heredada es `qwen-research`, no permisiva para uso comercial general. El interes tecnico esta en el contrato de inferencia (encode/denoise/decode, K/V de prefijo cacheado en `t=0`, captura de grafos CUDA, ruido Philox4x32-10 determinista por semilla) y en las cifras de rendimiento declaradas sobre SM120, no en una mejora de calidad del modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion texto-a-imagen: text encoder Qwen3-VL + DiT `QwenImage21Transformer2DModel` + VAE `AutoencoderKLQwenImage21`; runtime Flare v0.7.4 |
| Parametros totales | 11.999.584 en el fichero safetensors del repo; el DiT se declara como 7B y el text encoder como backbone Qwen3-VL de 36 capas (el recuento del safetensors no cubre el conjunto completo del pipeline) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el text encoder trunca a 36 capas pre-final-norm y descarta 14 tokens de sistema; no se publica limite de tokens de prompt) |
| Tipos de cuantizacion | BF16 en text encoder y DiT; el tag del repo indica `8-bit` sin detallar el esquema; no se documentan GGUF ni FP8 |
| Idiomas soportados | no disponible en la model card; el ejemplo de prompt incluye texto en ingles y japones en la imagen generada |
| Licencia | `qwen-research` (etiquetada como `other`), heredada de Qwen/Qwen-Image-2.1-Turbo |
| Formato de pesos | safetensors (core Flare); tamano del repo 29,9 GB, core en disco 27,85 GiB |
| Hardware objetivo | Blackwell SM120 (`sm_120`, `gb202-tp1`), un solo GPU |
| VRAM cargada | 40,36 GiB |
| Resoluciones | 1024x1024 (por defecto), 1536x1024, 1024x1536 |
| Pasos de muestreo | 8 (FlowMatch Euler destilado, sin CFG) |

## Arquitectura y entrenamiento

No hay entrenamiento propio en este artefacto: es una recompilacion del checkpoint `Qwen/Qwen-Image-2.1-Turbo`, por lo que los datos de preentrenamiento, el volumen de tokens, la composicion del dataset y las etapas de RLHF o DPO no se documentan en la informacion disponible. Lo que si se especifica es la topologia de inferencia: un text encoder Qwen3-VL de 36 capas en BF16 que opera antes de la normalizacion final y descarta 14 tokens de sistema; un DiT de 32 capas con atencion de dimension 32x128 y RoPE de 3 ejes; y un VAE con `z_dim=64` que realiza decodificacion 2D pura de fotograma unico, sin procesamiento temporal.

La innovacion tecnica del paquete es el contrato Flare v0.7.4 (`DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE`, filas de estado con KV cero y lectura nativa `IMAGE_RGBA_U8`). Aprovecha la arquitectura con `causal_condition=True` para precalcular las K/V del prefijo una sola vez en `t=0` dentro de la fase de encode y ejecutar los 8 pasos de denoising solo sobre el objetivo, evitando recalcular la condicion en cada paso. El ruido se genera con Philox4x32-10 capturado en grafo CUDA y ligado a la semilla de la peticion, lo que da reproducibilidad bit a bit por semilla. La paridad con `diffusers` se declara en PSNR 33,70 dB y coseno 0,999220, y el core lleva un digest de entrada (`19c14917...b5469c`) y una firma de publicador (huella SHA-256 `52bdd3a8...c3bdb8`) de LocalInferenceLab.

## Capacidades

- Generacion de imagenes texto-a-imagen en tres relaciones de aspecto fijas: 1024x1024, 1536x1024 y 1024x1536.
- Salida con canal alfa: PNG y WebP conservan RGBA completo; JPEG se codifica automaticamente en RGB mediante `RGBX`.
- Generacion determinista por semilla gracias al ruido Philox4x32-10 capturado en grafo CUDA.
- Renderizado de texto dentro de la imagen, incluyendo mezcla de alfabetos (el ejemplo oficial combina rotulacion en ingles y japones).
- Muestreo rapido en 8 pasos sin classifier-free guidance, apto para latencia interactiva.
- Servicio HTTP compatible con el endpoint `POST /v1/images/generations` y respuesta en `b64_json` o formato de fichero.
- Sin soporte declarado de tool calling, function calling, agentes, vision de entrada, audio ni modo de razonamiento: es exclusivamente un modelo de generacion de imagen.
- Capacidades multilingues: no documentadas; la unica evidencia es el ejemplo de prompt bilingue.

## Casos de uso

- Prototipado de pipelines de imagen generativa en estaciones con GPU Blackwell: al no requerir runtime Python en servicio, el core se puede levantar con `flare run` y exponer un endpoint compatible con el esquema de OpenAI, lo que simplifica la integracion en herramientas internas que ya hablan ese contrato.
- Generacion de assets con transparencia para interfaces y marketing: la lectura nativa `IMAGE_RGBA_U8` y la preservacion de alfa en PNG y WebP permiten producir recortes listos para composicion sin postproceso de matting.
- Iteracion creativa de baja latencia: con 2,77 s en caliente para 1024x1024 y 8 pasos, encaja en herramientas de exploracion de prompts donde el usuario prueba variaciones en rafaga y necesita respuesta sub-5 s.
- Produccion de material grafico con texto integrado: el encoder Qwen3-VL y el ejemplo de rotulacion multialfabeto lo hacen util para mockups de carteleria, packaging o escaparates donde la legibilidad del texto generado es un requisito.
- Formato editorial multi-relacion: las tres resoluciones soportadas cubren cuadrado para redes, apaisado para cabeceras y retrato para stories o portadas, sin reescalado posterior.
- Reproducibilidad en evaluacion y auditoria: la semilla determina el ruido y el core esta firmado con digest y huella de publicador, lo que permite regenerar exactamente la misma imagen en un entorno controlado para comparar versiones del runtime.
- Referencia para portar difusion a Flare: sirve como ejemplo de contrato encode/denoise/decode con cacheo de K/V de prefijo en `t=0`, util para equipos que quieran compilar otros checkpoints con la misma herramienta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, GenEval, etc.) en la informacion disponible. Los unicos datos medidos son de latencia y paridad numerica frente a `diffusers`, sobre SM120:

| Metrica | Valor |
|---|---|
| Latencia en frio, 1024x1024, 8 pasos | 2,83 s |
| Latencia en caliente, 1024x1024, 8 pasos | 2,77 s |
| Latencia en caliente, 1536x1024, 8 pasos | 4,76 s |
| Latencia en caliente, 1024x1536, 8 pasos | 4,67 s |
| Paridad PSNR frente a `diffusers` | 33,70 dB |
| Paridad coseno frente a `diffusers` | 0,999220 |
| VRAM cargada | 40,36 GiB |
| Tamano del core en disco | 27,85 GiB |

No se proporcionan cifras de throughput en imagenes por segundo con concurrencia ni de latencia bajo batching.

## Requisitos de hardware

- VRAM: 40,36 GiB cargados segun la model card, lo que descarta cualquier GPU de consumo con menos de 48 GB. No se documenta una variante cuantizada que reduzca ese consumo de forma verificada.
- GPU objetivo: Blackwell SM120, familia `gb202-tp1`. En la practica implica RTX 5090 (32 GB, insuficiente segun la cifra declarada), RTX PRO 6000 Blackwell (96 GB) o aceleradores GB202 profesionales con al menos 48 GB.
- No cabe en GPU de consumo de gama media ni en RTX 4090 (24 GB) ni en A100 de 40 GB, segun la VRAM declarada.
- Despliegue: exclusivamente mediante el runtime Flare (`flare inspect`, `flare run`), version minima 0.7.4. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que ademas no cubren pipelines de difusion de este tipo.
- Reproduccion del core: `ignition export qwen-image-2.1-turbo --repo-id ... --gpus 0 --no-compile --autotune-effort off`.
- Latencia y throughput: 2,77 s por imagen 1024x1024 en caliente con 8 pasos; no se publican datos de concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Notas |
|---|---|---|---|---|
| Qwen-Image-2.1-Turbo-FLARE-gb202 (este) | DiT ~7B + text encoder Qwen3-VL | 1024x1024, 1536x1024, 1024x1536; 8 pasos | `qwen-research` | Solo SM120, runtime Flare, 40,36 GiB de VRAM |
| Qwen/Qwen-Image-2.1-Turbo (upstream) | mismo backbone | no disponible en la informacion | `qwen-research` | Checkpoint original; corre en stack Python (`diffusers`) y no esta atado a SM120 |
| Alternativas de difusion abiertas (FLUX.1, SD3.5, etc.) | no disponible | no disponible | varian (Apache 2.0, comunidad, etc.) | No se dispone de datos verificados en la informacion proporcionada para comparar calidad, latencia ni VRAM |

La comparacion relevante es contra el propio upstream: este repo no mejora el modelo, cambia el runtime. Frente a `diffusers`, la model card reporta paridad numerica alta (PSNR 33,70 dB) con un servicio sin Python y latencias de un digito de segundos, a cambio de perder portabilidad de hardware y de quedar ligado a una version concreta de Flare.

## Limitaciones y advertencias

- Licencia `qwen-research`: no es una licencia permisiva. Restringe el uso comercial y exige revisar el fichero `LICENSE` antes de cualquier despliegue en producto. El tag `license:other` del repo refleja esa herencia.
- Dependencia dura de hardware: solo funciona en Blackwell SM120 (`gb202`). No hay camino de ejecucion en Ampere, Hopper, Ada ni en GPUs de consumo con menos de 48 GB.
- Dependencia de runtime: requiere Flare >= 0.7.4. Una actualizacion incompatible del runtime puede invalidar el core, y no existen alternativas de servido declaradas.
- Cobertura de resoluciones cerrada: solo tres tamanos exactos. No se documenta soporte de otras relaciones de aspecto ni de escalado arbitrario.
- Sin datos de calidad: no hay benchmarks de fidelidad al prompt, FID ni evaluaciones humanas. La paridad con `diffusers` mide equivalencia numerica, no calidad.
- Riesgo de alucinacion visual y de texto: como todo modelo de difusion, puede generar rotulacion ilegible o incoherente, especialmente en alfabetos no latinos, pese al ejemplo bilingue de la model card.
- Sesgos: no se documenta ninguna evaluacion de sesgos demograficos, estilisticos o culturales del checkpoint base.
- Idiomas: no se declara cobertura linguistica del text encoder para prompts; el truncado a 36 capas y el descarte de 14 tokens de sistema pueden afectar a prompts largos o muy estructurados.
- Madurez y trazabilidad: 0 descargas y 0 likes, publicador individual (LocalInferenceLab) y no el equipo Qwen. El artefacto esta firmado con digest y huella SHA-256, lo que permite verificar integridad, pero no sustituye una auditoria del contenido.
- Recuento de parametros confuso: el safetensors declara 11.999.584 parametros mientras la model card habla de un DiT de 7B y un text encoder de 36 capas. Conviene no tomar ninguna de las dos cifras como tamano total del pipeline sin verificacion.
- Sin datos de concurrencia ni de memoria bajo batching: las latencias publicadas son de peticion unica, por lo que el dimensionado para produccion con carga real queda sin guia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1-Turbo
- Runtime Flare: https://github.com/NVIDIA/hyperflare-inference
- Licencia del modelo base: https://huggingface.co/jcartu/Qwen-Image-2.1-Turbo-FLARE-gb202/blob/main/LICENSE
- Muestras generadas: `./assets/sample_1024x1024.png`, `./assets/sample_1536x1024.png`, `./assets/sample_1024x1536.png` dentro del repositorio
