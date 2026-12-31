# locraftapp/joi-c1-avatar-turbo

## Resumen

LocAvatar · Joi C1-Avatar Turbo es un paquete de pesos pre-cuantizados y reels de demostracion para ejecutar el modelo de generacion de video de human digitales Joi C1-Avatar Turbo de Tencent dentro del motor nativo LocAvatar, escrito en C++20/CUDA (`joi_native` y `recavsr720_native`). Lo publica el usuario locraftapp en Hugging Face y su proposito es ofrecer un despliegue de inferencia en tiempo real sobre una unica GPU consumer, sin dependencias de Python.

El paquete combina el backbone de avatar de Joi C1-Avatar (derivado de MiniMax-H3) con un modulo de superresolucion de video ReCaVSR-5B y un decodificador de video en streaming TAEH3 ajustado sobre H3. La cuantizacion W4A8 ConvRot-256 y FP8 E4M3 reduce el peso total del repositorio a 5,4 GB, permitiendo alcanzar entre 26 y 43,8 fps a 540p en una RTX 4090 y entre 8,7 y 17 fps efectivos a 720p segun la relacion de aspecto.

Su relevancia actual radica en que demuestra una via practica de avatares conversacionales en tiempo real en hardware de gama alta de consumo (RTX 4090 de 24 GB), un escenario historicamente reservado a GPUs de datacenter como A100 o H100. El repositorio fue creado y actualizado el 31 de diciembre de 2026 y no tiene descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de avatar (derivado de MiniMax-H3) + superresolucion ReCaVSR-5B + decodificador TAEH3 en streaming |
| Parametros totales | No disponible (los pesos suman 5,4 GB en el repositorio; ReCaVSR denominado "5B" en la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 ConvRot-256, FP8 E4M3 (SM89 / SM120), BF16, FP16 |
| Idiomas soportados | No disponibles (demos disponibles en ingles y chino) |
| Licencia | `minimax-h3-community-and-apache-2.0` (etiqueta `other`): Apache-2.0 para codigo y pesos ReCaVSR-5B, MiniMax-H3 Community License para el backbone |
| Formato de pesos | safetensors (sin empaquetar), mas configuraciones JSON y embeddings de prompt en safetensors |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: redistribuye los pesos de Joi C1-Avatar Turbo de Tencent reempaquetados para su uso en el motor nativo C++20/CUDA. El componente principal es `joi_44l_w4a8.safetensors` (9,8 GiB), una conversion sin perdida a W4A8 ConvRot-256 del fichero original `tencent/Joi-C1-Avatar/weights/turbo/avatar.pt`, con una similitud coseno superior a 0,9999 frente a la version PyTorch. El pipeline de calidad incluye `recavsr720_fp8.safetensors` (4,8 GiB, FP8 E4M3 para SM89/SM120), requantizado desde los 9,9 GiB en BF16 del `transformer.safetensors` original, lo que reduce el tamano un 51 % y fija el consumo de la etapa 2 en 7,8-9,2 GiB de VRAM.

Se anaden el decodificador FlashDecoder-S en BF16 (219 MiB) y un decodificador de video en streaming TAEH3 en FP16 (22 MiB) ajustado sobre H3, que habilita la generacion incremental de fotogramas con la latencia propia de un flujo de video en directo. Para el modo 540p en tiempo real se emplea QuickSRNet 1,5×. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO.

## Capacidades

- Generacion de video de human digitales y avatares parlantes (talking-head) a relacion 1:1, 16:9 y 9:16.
- Generacion en tiempo real con 26 a 43,8 fps estables segun salida y resolucion.
- Decodificacion en streaming de video (TAEH3) con tiempo hasta el primer fotograma de aproximadamente 0,71-0,91 s.
- Superresolucion de video con ReCaVSR-5B hasta 720p y 1280×720 / 720×1280.
- Ejecucion en motor nativo C++20/CUDA (`joi_native` y `recavsr720_native`), sin runtime Python.
- Prompts guiados mediante embeddings precalculados (`prompt.safetensors`).
- Demos incluidas en ingles y chino (H.264 + AAC 32 kHz).
- Soporte de cuantizacion W4A8 y FP8 E4M3 para optimizar huella de VRAM.
- No se documentan capacidades de tool calling, agentes, razonamiento multipaso ni vision.

## Casos de uso

- Avatar conversacional en tiempo real para atencion al cliente: el pipeline a 540p sostiene entre 26 y 43,8 fps con 0,7-0,9 s de latencia hasta el primer fotograma, lo que permite responder por voz y mostrar una cara animada en una unica RTX 4090.
- Presentadores virtuales para streaming y demos de producto: con salida 16:9 a 960×528 y unas 27 fps, el modelo puede alimentar emisiones en directo con avatares expresivos (casos `G_singing_06` y `G_emotion_01`).
- Doctores o tutores virtuales en formato vertical: la salida 9:16 a 528×960 alcanza 26,97 fps con 13,58 GiB de VRAM, adecuada para aplicaciones moviles de salud o formacion.
- Produccion de video pregrabado en 720p: el modo de calidad con ReCaVSR-5B genera 720×720 y 1280×720 con 8,7-17 fps efectivos, viable para renderizado por lotes de piezas publicitarias.
- Prototipado rapido de human digitales con TAEH3 y QuickSRNet: sirve para iterar sobre estilos y casos (estilizado, realista y retrato) antes de decidir la configuracion final de produccion.
- Despliegue en entornos embebidos o sin Python: el motor nativo en C++20/CUDA facilita la integracion en aplicaciones de escritorio o servidores ligeros, evitando el coste de un entorno Python completo.
- Demostraciones academicas y de investigacion en generacion de avatar: los pesos requantizados (W4A8 y FP8) permiten repetir experimentos sobre una GPU de 24 GB en lugar de requerir tarjetas de gama profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card si aporta mediciones de rendimiento verificadas sobre una RTX 4090 (sm_89, 24 GB):

| Modo | Caso | Resolucion | FPS estables | TTFF | VRAM pico |
|---|---|---:|---:|---:|---:|
| 540p tiempo real (44L W4A8 + TAEH3 + QuickSRNet 1,5×) | `hanfu_02_star_eyes` | 528×528 | 43,48 fps | 0,71 s | 11,63 GiB |
| 540p tiempo real | `catgirl_01_devil` | 528×528 | 43,80 fps | 0,71 s | 11,64 GiB |
| 540p tiempo real | `puppy_05_hearts_wink` | 528×528 | 43,40 fps | 0,71 s | 11,64 GiB |
| 540p tiempo real | `G_singing_06` | 960×528 | 26,97 fps | 0,91 s | 13,62 GiB |
| 540p tiempo real | `G_emotion_01` | 960×528 | 26,91 fps | 0,87 s | 13,62 GiB |
| 540p tiempo real | `G_open_film_06` | 960×528 | 26,88 fps | 0,88 s | 13,62 GiB |
| 540p tiempo real | `joi_shenlubai_room0` | 528×960 | 26,97 fps | 0,90 s | 13,58 GiB |

| Modo 720p (Full-44L + VAE tiled + ReCaVSR-5B FP8) | Resolucion | FPS etapa 1 | FPS SR etapa 2 | FPS extremo a extremo | VRAM pico (S1 / SR) |
|---|---:|---:|---:|---:|---:|
| 1:1 estilizado | 720×720 | 18,5 fps | 42,0-53,4 fps | 12,9-13,7 fps | 15,09 / 7,83 GiB |
| 16:9 realista | 1280×720 | 11,6-11,8 fps | 34,1-34,3 fps | 8,7-8,8 fps | 18,31 / 9,18 GiB |
| 9:16 retrato | 720×1280 | 27,0 fps | 45,1 fps | 17,0 fps | 13,6 / 8,56 GiB |

## Requisitos de hardware

- Inferencia en tiempo real 540p: entre 11,63 y 13,62 GiB de VRAM pico segun relacion de aspecto.
- Inferencia 720p: hasta 18,31 GiB en la etapa 1 y 9,18 GiB en superresolucion; en RTX 4090 (24 GB) las etapas no caben co-residentes.
- GPU verificada: NVIDIA RTX 4090 (sm_89, 24 GB), unica GPU.
- RTX 5090 (32 GB, SM120) permite co-residencia de etapa 1 y ReCaVSR-5B para streaming 720p en tiempo real, segun la model card.
- Compatibilidad FP8 E4M3 orientada a SM89 y SM120; el resto de arquitecturas no se documenta.
- No cabe en GPUs consumer con menos de 24 GB si se busca el modo 540p en tiempo real completo.
- Opciones de despliegue: motor nativo C++20/CUDA de LocAvatar (`joi_native`, `recavsr720_native`); descarga con `hf download locraftapp/joi-c1-avatar-turbo --local-dir models/joi-c1-avatar-turbo --exclude "demos/*"`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: TTFF de 0,71 s en 1:1 y 0,87-0,91 s en 16:9 y 9:16.
- Throughput: 43,4-43,8 fps a 528×528, 26,88-26,97 fps a 960×528 y 528×960, y 8,7-17 fps efectivos en 720p.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LocAvatar Joi C1-Avatar Turbo (este paquete) | No disponible (repositorio de 5,4 GB) | No disponible | 43,8 fps a 528×528; 8,7-17 fps a 720p en RTX 4090 | MiniMax-H3 Community + Apache-2.0 | Hugging Face (0 descargas) y GitHub LocAvatar |
| Tencent Joi-C1-Avatar (upstream) | No disponible | No disponible | Base del paquete; sin mediciones detalladas en la informacion disponible | Apache-2.0 (codigo y ReCaVSR-5B) + MiniMax-H3 Community | Hugging Face y GitHub |
| MiniMax-H3 (backbone del avatar) | No disponible | No disponible | No disponible | MiniMax-H3 Community License | Hugging Face |

No se dispone de modelos comparables adicionales con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia compuesta: el backbone H3 Avatar esta sujeto a la MiniMax-H3 Community License, con terminos especificos que deben revisarse antes de un uso comercial; el codigo y los pesos ReCaVSR-5B son Apache-2.0.
- El motor nativo de LocAvatar se distribuye bajo BUSL-1.1, una licencia que puede restringir el uso comercial segun la version y el contexto del repositorio.
- El paquete no incluye el codigo de inferencia ni la guia completa; es necesario clonar la rama `Joi` de locraftapp/locavatar y seguir `docs/JOI_AVATAR.md`.
- La model card no documenta sesgos, riesgo de alucinacion ni idiomas soportados de forma explicita; las demos cubren solo ingles y chino.
- Las mediciones estan verificadas unicamente en RTX 4090 (24 GB); el rendimiento en otras GPUs esta sin confirmar.
- En 720p sobre 24 GB, las dos etapas no caben simultaneamente, lo que obliga a escalonar y reduce el rendimiento extremo a extremo a 8,7-17 fps.
- El repositorio no registra descargas ni likes, por lo que no existe validacion de la comunidad sobre la fidelidad de los pesos reempaquetados.
- La cuantizacion W4A8 y FP8 puede introducir degradaciones en escenarios concretos; la model card solo afirma una similitud coseno superior a 0,9999 en el reempaquetado W4A8 frente a PyTorch, no en el resto de conversiones.

## Enlaces

- [Hugging Face: locraftapp/joi-c1-avatar-turbo](https://huggingface.co/locraftapp/joi-c1-avatar-turbo)
- [Repositorio LocAvatar](https://github.com/locraftapp/locavatar)
- [Guia de despliegue LocAvatar (docs/JOI_AVATAR.md)](https://github.com/locraftapp/locavatar/blob/Joi/docs/JOI_AVATAR.md)
- [Tencent Joi-C1-Avatar en Hugging Face](https://huggingface.co/tencent/Joi-C1-Avatar)
- [Tencent Joi-C1-Avatar en GitHub](https://github.com/Tencent/Joi-C1-Avatar)
- [MiniMax-H3 en Hugging Face](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- [Referencia de tiers y casos oficiales de Joi](https://joi.qq.com/#tiers)
