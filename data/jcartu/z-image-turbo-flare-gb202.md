# jcartu/Z-Image-Turbo-FLARE-gb202

## Resumen

Z-Image-Turbo-FLARE-gb202 es un núcleo de difusión compilado para el runtime Flare (v0.7.4) que empaqueta el modelo text-to-image Tongyi-MAI/Z-Image-Turbo (Apache 2.0) en un formato listo para inferencia nativa en GPU Blackwell SM120 (`gb202`, single-GPU). Lo publica el usuario jcartu (LocalInferenceLab) y su propósito es servir generación de imágenes sin runtime de Python, con contratos de difusión nativos (`DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE`) y lectura de salida `IMAGE_RGB_U8`.

El paquete ocupa 18,98 GiB en disco y carga 30,92 GiB de VRAM en BF16, por lo que encaja en una RTX 5090 (32 GiB) o en una RTX PRO 6000 Blackwell (96 GiB). Genera imágenes de 1024x1024, 1280x768 y 768x1280 en 8 pasos con un scheduler FlowMatch Euler CFG-free, con latencias calientes de 2,46-2,67 s por imagen según resolución.

Su relevancia es de nicho: no es un modelo nuevo, sino un artefacto de despliegue optimizado para hardware Blackwell concreto (SM120) y para el stack HyperFlare, orientado a quien quiera servir Z-Image-Turbo en producción con baja latencia y sin dependencias de Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT `ZImageTransformer2DModel` (30 capas + 2 refinadores de ruido/contexto, dim=3840, RoPE 3D) con text encoder Qwen3-4B y VAE Flux `AutoencoderKL` de 16 canales |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es un modelo de difusion) |
| Tipos de cuantizacion | BF16 (pesos cargados en BF16; el repo esta etiquetado como "8-bit" pero la model card describe ejecucion en BF16) |
| Idiomas soportados | no disponible (prompts en texto; el text encoder es Qwen3-4B) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, empaquetado como nucleo Flare (18,98 GiB en disco) |

Otras especificaciones relevantes de la model card: arquitectura objetivo Blackwell SM120 (`sm_120`, `gb202-tp1`), runtime minimo `flare 0.7.4`, tamano de nucleo 18,98 GiB, VRAM cargada 30,92 GiB, scheduler `FlowMatchEulerDiscreteScheduler` (`shift=3.0`, CFG-free, `default_steps=8`, rango 1..16), ruido determinista Philox4x32-10 capturado en grafo CUDA y digest de entrada del nucleo `d5c6e26b46ff3b3ee2a17bf916350d38ae8169354c42264bf63bcfa413986060`.

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusion (DiT) de 30 capas con dos refinadores adicionales de ruido y contexto, dimension 3840 y RoPE 3D, empaquetado como `ZImageTransformer2DModel`. El pipeline completo consta de un text encoder Qwen3-4B de 35 capas que usa `hidden_states[-2]` en BF16 con plantilla `PROMPT_JINJA`, el backbone DiT y un decoder VAE Flux de 16 canales (`scaling=0.3611`, `shift=0.1159`) que decodifica en FP32 y devuelve `IMAGE_RGB_U8`. La generacion se hace con `FlowMatchEulerDiscreteScheduler` sin classifier-free guidance y 8 pasos por defecto.

No hay informacion sobre el entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, si hubo RLHF/DPO o tecnicas de destilacion). Lo que si documenta el paquete es la capa de despliegue: contratos nativos de Flare v0.7.4 (`DIFFUSION_ENCODE`, `DIFFUSION_DENOISE`, `DIFFUSION_DECODE`, `STATE_ROWS` sin KV), captura de grafo CUDA para el ruido Philox4x32-10, y una paridad dorada frente a `diffusers` de PSNR 26,35 dB y coseno 0,991608. El nucleo se exporta con `ignition export z-image-turbo` y no requiere runtime de Python para servir.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural.
- Resoluciones soportadas: 1024x1024 (por defecto), 1280x768 (apaisado) y 768x1280 (retrato), seleccionables mediante el campo `size`.
- Inferencia rapida: 8 pasos por defecto, con rango configurable de 1 a 16 pasos.
- Ruido determinista por semilla (`seed`) capturado en grafo CUDA, lo que permite reproducibilidad exacta.
- API HTTP compatible con `POST /v1/images/generations`, con respuesta en `b64_json` y eventos de progreso paso a paso mediante `stream: true`.
- Servicio sin runtime de Python (nucleo Flare nativo).
- No dispone de tool calling, agentes, vision de entrada, audio ni modo de razonamiento: es exclusivamente un modelo de generacion de imagenes.

## Casos de uso

- Generacion de imagenes en produccion con baja latencia: el nucleo sirve 1024x1024 en 2,67 s calientes con 8 pasos, adecuado para APIs de generacion de imagenes con requisitos de respuesta sub-3 segundos en una sola GPU.
- Prototipado de assets visuales para diseno y marketing: resoluciones 1280x768 y 768x1280 permiten generar banners, portadas y formatos verticales sin reescalado posterior.
- Pipelines de generacion reproducible: el ruido Philox4x32-10 con semilla por peticion y la paridad dorada frente a `diffusers` (PSNR 26,35 dB) permiten auditar y comparar resultados entre entornos.
- Despliegue en infraestructura Blackwell dedicada: al cargar 30,92 GiB en BF16, cabe en una RTX 5090 o RTX PRO 6000 Blackwell y evita la sobrecarga de un runtime Python en el servidor.
- Generacion de imagenes por lotes con streaming de progreso: el parametro `stream: true` expone eventos por paso, util para interfaces que muestran la progresion de la difusion.
- Evaluacion comparativa de recetas de inferencia: el par DUO del mismo autor permite comparaciones con la misma semilla para medir el efecto de ajustes de guiado o receta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible. Los unicos datos cuantitativos son de rendimiento y paridad:

| Metrica | Valor |
|---|---|
| Latencia fria (1024x1024, 8 pasos, SM120) | 2,73 s |
| Latencia caliente (1024x1024, 8 pasos, SM120) | 2,67 s |
| Latencia caliente (1280x768, 8 pasos, SM120) | 2,47 s |
| Latencia caliente (768x1280, 8 pasos, SM120) | 2,46 s |
| Paridad frente a `diffusers` (PSNR) | 26,35 dB |
| Paridad frente a `diffusers` (coseno) | 0,991608 |
| VRAM cargada | 30,92 GiB |
| Tamano en disco | 18,98 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 30,92 GiB cargados en BF16 (dato medido por el autor).
- GPU recomendadas: Blackwell SM120, es decir, RTX 5090 (32 GiB) o RTX PRO 6000 Blackwell (96 GiB). El nucleo esta compilado especificamente para `sm_120` / `gb202-tp1`; no se declara soporte para otras arquitecturas.
- Cabe en GPU consumer: si, en RTX 5090 (32 GiB), con un margen ajustado de aproximadamente 1 GiB sobre los 30,92 GiB cargados.
- Opciones de despliegue: runtime Flare >= v0.7.4 (`flare inspect`, `flare run --gpus 0 --host 127.0.0.1 --port 8000`), con API HTTP compatible con `/v1/images/generations`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: latencias calientes de 2,46-2,67 s por imagen a 8 pasos segun resolucion; el throughput no se documenta, aunque la receta de reproduccion usa `--max-concurrency 2`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Z-Image-Turbo-FLARE-gb202 | Nucleo de difusion Flare (Z-Image-Turbo) | no disponible | no aplica | 2,46-2,67 s/imagen en SM120 | Apache 2.0 | Hugging Face (jcartu) |
| Tongyi-MAI/Z-Image-Turbo | Modelo base text-to-image | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| WARMIND-Z-Image-Turbo-DUO-FLARE-gb202 | Variante DUO del mismo autor | no disponible | no aplica | no disponible | Apache 2.0 (segun linea base) | Hugging Face (jcartu) |

La comparativa se limita al modelo base y a la variante DUO del mismo autor, ya que no hay datos de benchmarks de calidad ni de otros modelos text-to-image en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el nucleo esta compilado exclusivamente para Blackwell SM120 (`gb202-tp1`); no funciona en GPUs Ampere, Ada u otras arquitecturas sin recompilar.
- Dependencia de runtime: requiere Flare >= v0.7.4; no es un checkpoint generico cargable en `diffusers` directamente.
- Ambiguedad en la cuantizacion: el repo esta etiquetado como "8-bit", pero la model card describe ejecucion en BF16 con 30,92 GiB de VRAM; conviene verificar el formato real antes de planificar despliegues.
- Sin datos de calidad de imagen: no hay FID, CLIP score ni evaluaciones humanas publicadas, por lo que el rendimiento visual no esta cuantificado.
- Riesgo de alucinacion visual y sesgos: al no haber informacion sobre el dataset de entrenamiento del modelo base, no se pueden caracterizar sesgos ni tasas de fallo en prompts concretos.
- Idiomas: no se declara soporte multilingue; el comportamiento con prompts en castellano no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- La verificacion de firma del publicador (LocalInferenceLab, huella SHA-256 `52bdd3a8dc62a31049a3bb038437e9857678e022f5d02ecc8795ee467cc3bdb8`) es un mecanismo del autor; no sustituye una auditoria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jcartu/Z-Image-Turbo-FLARE-gb202
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Variante DUO: https://huggingface.co/jcartu/WARMIND-Z-Image-Turbo-DUO-FLARE-gb202
- GitHub del autor: https://github.com/jcartu
- WARMIND Hub: https://github.com/jcartu/WARMIND
- Coleccion de nucleos SM120: https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3
- Coleccion Flare native diffusion: https://huggingface.co/collections/jcartu/flare-native-diffusion-stock-and-warmind-duo-6b1d2d458764a3cd46505b6d
- Runtime HyperFlare: https://github.com/NVIDIA/hyperflare-inference
- Discord de Local Inference Lab: https://discord.gg/localinferencelab
