# mando2222/moss-image

## Resumen

MOSS-Image es un modelo de difusion text-to-image basado en flow matching, portado para ejecutarse en una unica tarjeta Tenstorrent Blackhole p150 mediante `ttnn` puro (sin el arbol de fuentes de tt-metal ni vLLM). El port lo mantiene el usuario comunitario mando2222 y se distribuye como un bundle "thin" v6 de `tt-dit-server`: `tt-model pull` construye un entorno virtual aislado por modelo y `tt-model serve` levanta una API HTTP de imagenes con endpoints asincronos y compatibles con OpenAI. El modelo base es `OpenMOSS-Team/MOSS-Image-Base`.

La arquitectura combina un DiT de flow matching de aproximadamente 5.000 millones de parametros (single-stream in-context, 42 capas), un codificador de texto hibrido Qwen3.5-9B Gated-DeltaNet y el decodificador VAE de FLUX.2 small. El bundle pesa unos 26 GB en bf16 y no incluye version cuantizada. El estado del proyecto es experimental y no verificado por Tenstorrent, orientado a investigacion y evaluacion sobre hardware Blackhole.

Es relevante ahora porque demuestra la viabilidad de ejecutar un modelo de difusion de gran tamano en aceleradores Tenstorrent con un stack puro de `ttnn`, incluyendo decodificacion VAE en dispositivo con precision numerica cercana al decodificador fp32 de referencia, y soporte opcional de tensor parallelism en mallas de 1, 2 o 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching DiT single-stream in-context (42 capas, ~5B) + codificador de texto Qwen3.5-9B Gated-DeltaNet hibrido + VAE decoder FLUX.2 small |
| Parametros totales | ~5.000 millones en el DiT (el codificador de texto Qwen3.5-9B y el VAE se suman aparte; total exacto no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, sin ventana de tokens) |
| Tipos de cuantizacion | solo bf16 (no hay build cuantizado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors bf16 (~26 GB), bundle `tt-model` thin v6 |

## Arquitectura y entrenamiento

El componente generativo es un Diffusion Transformer (DiT) de flow matching con atencion single-stream in-context de 42 capas y aproximadamente 5.000 millones de parametros. La condicion de texto se inyecta mediante un codificador Qwen3.5-9B con arquitectura hibrida Gated-DeltaNet, y la imagen latente se decodifica con el VAE de FLUX.2 small. El paquete `mando2222/moss-image` es un port de inferencia, no un reentrenamiento: los pesos provienen de `OpenMOSS-Team/MOSS-Image-Base` y se descargan a una cache HF hermeticamente aislada en el primer arranque del servidor.

El port se ejecuta con `ttnn==0.80.0` (el runtime TT-Metalium va dentro del wheel de ttnn) sobre una Blackhole p150, sin instalacion de tt-metal en el host. El VAE se decodifica por defecto en dispositivo en `ttnn` puro, con PCC frente al decodificador fp32 de diffusers de 0,99994 en 256² y 512² y 1,0000 en 1024² y 1344×768 no cuadrado (MAD ~1,3e-3), y con latencia de ~1,4 s frente a ~6,6 s en host a 1024². El DiT admite tensor parallelism opcional en mallas `1×N` mediante la variable `MOSS_MESH`. No se dispone de datos sobre el dataset de entrenamiento, el numero de tokens vistos ni sobre si hubo RLHF, DPO u otras etapas de ajuste.

## Capacidades

- Generacion de imagenes text-to-image a partir de prompts en lenguaje natural.
- Generacion con control de layout mediante prompts en JSON estructurado (capacidad nativa de MOSS-Image).
- Resoluciones configurables, incluyendo 256², 512², 1024² y 1344×768 no cuadrada.
- Control de pasos de inferencia (`num_inference_steps`) y semilla (`seed`) para reproducibilidad.
- API HTTP asincrona con jobs (`/generate`, `/jobs/{id}`, `/images/{id}.png`) y endpoint compatible con OpenAI (`/v1/images/generations`).
- Ejecucion en una o varias tarjetas Blackhole p150 mediante tensor parallelism del DiT (`MOSS_MESH=1x1`, `1x2`, `1x4`).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Investigacion en accelerators Tenstorrent: validar el rendimiento de un DiT de ~5B en Blackhole p150 y comparar la precision numerica del port frente a la referencia en CPU o GPU, gracias a las metricas de PCC publicadas (0,99735 end-to-end a 256² y 4 pasos).
- Generacion de imagenes en entornos air-gapped: el bundle se puede pre-cargar con `tt-model pull --with-weights` y pre-staging de SFPI para servir un endpoint de imagenes sin acceso a red.
- Prototipado de pipelines de diseno con control de layout: usar los prompts JSON estructurados de MOSS-Image para fijar la composicion de la escena en flujos de generacion de mockups o material grafico.
- Evaluacion de despliegue con API compatible con OpenAI: integrar el endpoint `/v1/images/generations` en herramientas cliente existentes sin cambiar el codigo de integracion.
- Escalado horizontal en mallas multi-chip: desplegar en 1×2 o 1×4 Blackhole p150 para reducir la latencia de generacion a 1024² y 50 pasos (referencia de ~235 s en un solo chip).
- Benchmarking de decodificacion VAE en dispositivo: comparar la ruta `ttnn` (por defecto) frente a la ruta host fp32 (`MOSS_VAE_DEVICE=0`) para medir precision y throughput en distintas resoluciones.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| PCC end-to-end de imagen frente a referencia CPU (256², 4 pasos) | 0,99735 |
| PCC de `last_hidden_state` del codificador de texto frente a referencia HF | 0,9997 |
| PCC del forward completo del DiT (42 capas) frente a referencia | 0,99986 |
| Latencia, 256² / 4 pasos | ~25 s |
| Latencia, 1024² / 50 pasos | ~235 s |
| Arranque en caliente del bundle, 256² / 4 pasos | ~12,5 s |
| PCC VAE en dispositivo frente a host fp32 (256² y 512²) | 0,99994 |
| PCC VAE en dispositivo frente a host fp32 (1024² y 1344×768) | 1,0000 |
| Latencia de decodificacion VAE en dispositivo a 1024² | ~1,4 s (frente a ~6,6 s en host) |

Medido en una unica Blackhole p150 (node4), `ttnn==0.80.0`, pesos bf16. No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible en el sentido de VRAM de GPU; el modelo se ejecuta sobre memoria de dispositivo de Tenstorrent. Los pesos bf16 ocupan ~26 GB.
- GPU recomendadas: no aplica; requiere una tarjeta Tenstorrent Blackhole p150 con firmware y driver, o una malla de 2 o 4 chips para tensor parallelism.
- No cabe en GPU consumer (no es compatible con CUDA en este formato de bundle).
- Opciones de despliegue: `tt-model pull mando2222/moss-image` y `tt-model serve mando2222/moss-image` (servidor ASGI con uvicorn en el puerto 8000 por defecto). No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~25 s por imagen a 256² y 4 pasos; ~235 s por imagen a 1024² y 50 pasos; ~12,5 s en arranque en caliente del bundle a 256² y 4 pasos.
- El primer arranque aprovisiona SFPI por red y hace JIT-warming de kernels; en hosts air-gapped hay que pre-staging `<ttnn>/runtime/sfpi`.
- Para mallas multi-chip es necesario resetear los dies antes de servir (`tt-smi -r <dies>`) y fijar `TT_METAL_VISIBLE_DEVICES` al conjunto correcto de chips enlazados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| mando2222/moss-image | ~5B (DiT) + Qwen3.5-9B + VAE | no aplica | Apache 2.0 | Hugging Face, bundle tt-model | Port a Tenstorrent Blackhole p150, experimental |
| OpenMOSS-Team/MOSS-Image-Base | ~5B (DiT) + Qwen3.5-9B + VAE | no aplica | no disponible en la informacion | Hugging Face | Modelo base original; requisitos de hardware no disponibles |
| FLUX.2 small | no disponible | no aplica | no disponible | no disponible | Solo se referencia su VAE decoder dentro de este port |

No se dispone de datos suficientes para comparar rendimiento de calidad de imagen con alternativas como FLUX.1, SDXL o SD3.

## Limitaciones y advertencias

- Estado experimental: no es un modelo verificado por Tenstorrent y el empaquetado `tt-model package-thin` (v6 thin) esta en fase BETA.
- Solo bf16: no existe build cuantizado, lo que limita el despliegue en hardware con menos memoria.
- Requiere hardware especifico Tenstorrent Blackhole p150; no es portable a GPU CUDA en este formato.
- El primer arranque necesita acceso a red para descargar SFPI; en entornos aislados hay que pre-staging manualmente.
- En mallas multi-chip es obligatorio resetear los dies (`tt-smi -r`) antes de servir y tras reinicios; un emparejamiento incorrecto de dies provoca fallos de handshake de fabric.
- El paquete no incluye datos sobre sesgos del modelo base ni sobre idiomas soportados en los prompts.
- Riesgo de alucinacion visual y de fidelidad al prompt inherente a los modelos de difusion; no se han publicado evaluaciones de calidad en la informacion disponible.
- La licencia Apache 2.0 del port permite uso comercial, pero conviene verificar la licencia del modelo base `OpenMOSS-Team/MOSS-Image-Base` antes de produccion (no disponible en la informacion).
- El bundle es un puntero a los pesos: sin `--with-weights` la primera ejecucion descarga ~26 GB.

## Enlaces

- Hugging Face del port: https://huggingface.co/mando2222/moss-image
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Repositorio de tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Documentacion de la API: `API_SPEC.md` en el repositorio companion y pestana Discussions del modelo
