# mando2222/moss-image-omni

## Resumen

MOSS-Image Omni es un bundle delgado (thin bundle) de tipo `vllm-omni` publicado por el usuario `mando2222` que empaqueta el port a TTNN de MOSS-Image (`ttnn_moss`) junto con su clase de pipeline de vLLM-Omni, y apunta a los pesos originales del modelo base `OpenMOSS-Team/MOSS-Image-Base`. El objetivo no es entrenar un modelo nuevo, sino hacer que un modelo de generación de texto a imagen (text-to-image) basado en DiT (Diffusion Transformer) se ejecute sobre dos tarjetas Tenstorrent Blackhole p150a mediante el plugin TT de vLLM y `vllm serve --omni`.

Tecnicamente es relevante porque demuestra una puesta en produccion de un modelo difusor sobre aceleradores no-GPU, con optimizaciones especificas de la arquitectura: paralelismo tensorial en malla 1x2, fusion de operaciones (qkv-head attention, RoPE en una sola llamada, activaciones SiTU y residuales con gating), loop residente en dispositivo sin intervencion del host entre pasos de denoising, decodificador VAE partido por filas y cache de pasos tipo TaylorSeer. El repositorio no tiene descargas ni likes en la informacion disponible, y no declara licencia ni idiomas.

El modelo hereda las caracteristicas del base MOSS-Image-Base (no especificadas en la informacion disponible en cuanto a parametros o contexto), y este bundle aporta los scripts y configuracion de despliegue en Tenstorrent con la API OpenAI Images en el puerto 20000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con text encoder causal (GDN token scan) y VAE; port TTNN (`ttnn_moss`) sobre vLLM-Omni |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (text encoder procesa prompts con buckets de 32 tokens) |
| Tipos de cuantizacion | no disponible (matmuls en HiFi2 con pesos bf16; latentes en fp32 en dispositivo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | bundle v6 thin (`vllm-omni`); apunta a pesos upstream de `OpenMOSS-Team/MOSS-Image-Base` (formato de pesos del base no disponible) |

Otros datos del bundle: tags `1x2`, `blackhole`, `tenstorrent`, `thin`, `tt-model`, `tt-model-cache`, `vllm-omni`; pipeline `text-to-image`; tamano de repo 0.0 GB; creado el 2026-12-17 y actualizado el 2026-12-18.

## Arquitectura y entrenamiento

La arquitectura subyacente es un DiT con atencion qkv-head fusionada y RoPE en una sola llamada `ttnn.experimental.rotary_embedding` con acumulacion fp32. El text encoder es causal y emplea un GDN token scan que se detiene en la longitud real del prompt. El modelo corre en paralelismo tensorial sobre las dos Blackhole p150a en una malla 1x2 (`MOSS_MESH=1x2`), con un chunk de flash-SDPA de 256 y matmuls en HiFi2 con pesos bf16 mediante `ttnn.experimental.minimal_matmul`. Las activaciones SiTU, la modulacion y los residuales con gating se ejecutan como operaciones fusionadas.

Entre pasos de denoising no se ejecuta nada en el host: el latente permanece en fp32 en las tarjetas, la combinacion de guidance y el paso de Euler se resuelven con operaciones TTNN, la modulacion temporal se precalcula para toda la agenda y las tablas RoPE se cachean por resolucion y longitud de prompt. La predecodificacion del VAE (denormalizacion batch-norm y 2x2 pixel unshuffle) tambien corre en dispositivo. Todo ello produce, segun la model card, los mismos latentes e imagenes bit a bit que el bucle host equivalente. El modelo base no declara en esta ficha datos de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones de entrenamiento; la informacion disponible se centra en la ruta de inferencia optimizada, no en cambios de pesos.

## Capacidades

- Generacion de imagenes a partir de prompts de texto (pipeline `text-to-image`), con resoluciones como 1024x1024.
- Reproducibilidad por semilla (`seed`), con ruido inicial sembrado subido una vez al dispositivo.
- API compatible con OpenAI Images (`/v1/images/generations`, respuesta `b64_json` o similar), con `model` fijado a `OpenMOSS-Team/MOSS-Image-Base`.
- Cache de pasos (TaylorSeer de primer orden, amortiguado en tiempo de agenda) para acelerar el muestreo; el sampler exacto sigue disponible con `MOSS_CACHE=off`.
- Decodificador VAE partido por filas entre tarjetas con intercambio de filas halo y estadisticas GroupNorm combinadas.
- Buckets de texto de 32 tokens (`MOSS_TEXT_BUCKET=32`, `MOSS_TE_BUCKET=32`) que reducen recompilaciones de kernels al variar la longitud del prompt.
- Text encoder residente entre peticiones (`MOSS_TE_RESIDENT=1`) y cache de tablas RoPE por resolucion.
- No se documentan en la informacion disponible capacidades de vision de entrada, audio, tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Generacion de imagenes por lotes en infraestructura Tenstorrent: servicio `tt-model serve` expuesto en el puerto 20000 que responde peticiones OpenAI Images; adecuado porque evita dependencias de GPU CUDA y reutiliza kernels compilados en disco entre reinicios.
- Prototipado de interfaces de generacion de imagenes: llamadas `curl` o clientes compatibles con OpenAI Images que piden imagenes 1024x1024 con `seed` fija para resultados repetibles, util en pruebas de regresion visual.
- Servicio interno de generacion de imagenes con prompts repetidos o de longitudes recurrentes: los buckets de 32 tokens y el text encoder residente reducen el coste entre 17,4-19,0 s frente a 22,6-34,9 s sin buckets en prompts nuevos.
- Evaluacion de rendimiento en aceleradores alternativos a GPU: el bundle permite medir latencias (15,1-15,4 s por imagen 1024x1024 a 50 pasos con split VAE y cache de pasos) y comparar contra las 35,3-35,9 s de la revision anterior.
- Investigacion sobre difusion sobre hardware especializado: permite ejecutar un DiT con paralelismo tensorial 1x2, fusion de operaciones y loop residente, y verificar la equivalencia bit a bit con el bucle host.
- Generacion de imagenes en entornos aislados sin GPUs NVIDIA: al ser un bundle `vllm-omni` sobre tt-metal 0.80.0, se puede desplegar en dos Blackhole p150a con `tt-model serve`.
- Produccion de imagenes para pruebas A/B de prompts: el sampler exacto (`MOSS_CACHE=off`) y la cache de pasos (con PSNR 22-27 dB respecto al exacto en el bench de 4 prompts) permiten elegir entre fidelidad y latencia.

## Benchmarks y rendimiento

La model card aporta datos de latencia en hardware Tenstorrent Blackhole (1x2, dos p150a), no resultados de calidad de benchmarks como MMLU, HumanEval o GSM8K.

| Escenario (1024x1024, 50 pasos, caliente) | Tiempo |
|---|---|
| Revision anterior (VAE replicado, sampler exacto) | 35,3-35,9 s |
| Split VAE, sampler exacto (`MOSS_CACHE=off`) | 34,0-34,4 s |
| Esta revision (split VAE + cache de pasos) | 15,1-15,4 s |

| Escenario (1024x1024, 50 pasos, caliente, en proceso) | Prompt repetido | Longitud de prompt nueva |
|---|---|---|
| Sin buckets | 14,8 s | 22,6-34,9 s |
| Con buckets | 14,8 s | 17,4-19,0 s (aproximadamente 22 s para el primer prompt de un bucket de 32 tokens nuevo) |

- A traves de la API en el puerto 20000: 14,7 s con prompt repetido; 17,5-17,6 s con prompts nuevos de 106 y 120 tokens (frente a 22,6-23,6 s de la revision anterior en prompts de unos 25 tokens).
- El primer prompt de cada bucket de 32 tokens tras una instalacion tarda 32-37 s por compilacion de kernels.
- Quality de las optimizaciones: split VAE con 44-46 dB PSNR frente a las imagenes del decodificador anterior; cache de pasos con 22-27 dB PSNR frente al sampler exacto en el bench de 4 prompts (configuracion `F1B1:every=4/3:tay=1:td=0.5`); `F1B1:every=4/2:tay=1:td=0.5` ejecuta 28 pasos completos en 20,4 s y se aproxima mejor al exacto.
- La configuracion de buckets produce imagenes bit identicas.

## Requisitos de hardware

- Dos tarjetas Tenstorrent Blackhole p150a: el DiT corre en paralelismo tensorial sobre una malla 1x2.
- Firmware tt-metal 0.80.0 y la version de SFPI que declara ttnn 0.80.0.
- VRAM/media estimada: no aplica en el sentido de VRAM de GPU; no se especifica el consumo de memoria de las tarjetas en la informacion disponible.
- No cabe en GPUs de consumo (RTX 4090, etc.): el bundle esta orientado a Tenstorrent Blackhole; no se documenta ruta para CUDA.
- Despliegue: `tt-model serve <repo>`, que instala el bundle en un venv propio en el primer uso y sirve en el puerto 20000 (o el siguiente libre); `tt-model pull` para revisiones (empieza con cache de kernels vacia).
- Primer arranque: la primera peticion compila kernels para el tamano de imagen y tarda varios minutos; las siguientes del mismo tamano los reutilizan.
- Latencia y throughput medidos en la propia model card: 15,1-15,4 s por imagen 1024x1024 a 50 pasos en caliente; 14,7 s por peticion via API con prompt repetido; 17,5-17,6 s por prompt nuevo de 106-120 tokens. El primer prompt de cada bucket tarda 32-37 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MOSS-Image Omni (este bundle, sobre MOSS-Image-Base) | Text-to-image, DiT en Tenstorrent | no disponible | no disponible | 15,1-15,4 s por imagen 1024x1024 (50 pasos, 2x Blackhole) | no disponible | Hugging Face `mando2222/moss-image-omni` |
| OpenMOSS-Team/MOSS-Image-Base | Text-to-image, DiT (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face `OpenMOSS-Team/MOSS-Image-Base` |
| tenstorrent/tt-flux-klein | Repositorio de optimizaciones para flux-klein en TTNN | no disponible | no disponible | Fuente de row-split VAE y step caching; no da cifras propias en la informacion disponible | no disponible | GitHub `tenstorrent/tt-flux-klein` |

No hay en la informacion disponible comparativas cuantitativas frente a otros modelos de texto a imagen (por ejemplo, familias Flux o SD) en el mismo hardware; las comparativas se limitan a las revisiones internas del bundle descritas en los benchmarks.

## Limitaciones y advertencias

- Repo con 0 descargas y 0 likes y creado unos dias antes de la ultima actualizacion: se trata de un bundle de reciente publicacion y con validacion externa no documentada.
- Licencia no disponible en la ficha de Hugging Face del bundle: no se puede asumir uso comercial hasta verificar la licencia del modelo base `OpenMOSS-Team/MOSS-Image-Base` (tambien no disponible en la informacion proporcionada).
- No hay datos de idiomas: no se puede garantizar el comportamiento de los prompts en castellano ni multilingue.
- La primera peticion de cada bucket de 32 tokens tras una instalacion tarda 32-37 s por compilacion de kernels; el primer arranque del servicio puede tardar varios minutos.
- La cache de pasos (`MOSS_CACHE`, activada por defecto) no reproduce el sampler exacto: 22-27 dB PSNR frente a el en el bench de 4 prompts, aunque conserva composicion y detalle. Para fidelidad maxima hay que usar `MOSS_CACHE=off` (34,0-34,4 s).
- Limitacion de hardware estricta: requiere exactamente dos Blackhole p150a y tt-metal 0.80.0 con la SFPI correspondiente; no hay ruta CUDA documentada.
- La recompilacion de atencion sigue ocurriendo una vez por cada longitud nueva (aproximadamente 2 s) incluso con buckets.
- No se documentan sesgos, tasas de alucinacion ni limites de resolucion; no hay evaluaciones de calidad en benchmarks estandar.
- El bundle no incluye los pesos (repo de 0.0 GB): la descarga real depende de `OpenMOSS-Team/MOSS-Image-Base` y del acceso a sus pesos.

## Enlaces

- https://huggingface.co/mando2222/moss-image-omni
- https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- https://github.com/tenstorrent/tt-flux-klein
