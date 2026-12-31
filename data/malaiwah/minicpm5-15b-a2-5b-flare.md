# malaiwah/MiniCPM5-15B-A2.5B-FLARE

## Resumen

MiniCPM5-15B-A2.5B-FLARE es un export de núcleos de ejecución (runtime cores) para el runtime Hyperflare (`flare`) del modelo MoE `openbmb/MiniCPM5-15B-A2.5B`, publicado por el usuario `malaiwah`. No es un modelo entrenado desde cero: es una cuantización y empaquetado del checkpoint BF16 oficial (`MiniCPM5MoEForCausalLM`, 15 000 millones de parámetros totales y unos 2 500 millones activos por token) en dos variantes listas para servir con el binario oficial `flare`.

El problema que resuelve es el despliegue de un MoE de 15 B con capas de atención completa sobre GPUs de consumo SM120 (Blackwell). La rama `gb202-compact` aplica MXFP8 en proyecciones y NVFP4 W4A16 en expertos, reduciendo el almacenamiento a 8,10 GiB y el consumo en VRAM a 9,47 GiB fijos (10,20 GiB con caché KV limitada a 16 384 tokens), lo que permite ejecutar el modelo en una RTX 5070 de 12 GB. La rama `gb202` mantiene BF16 completo para RTX 5090 o RTX PRO 6000.

Es relevante ahora porque el runtime incorpora soporte nativo de tool calling en streaming (`XML_FUNCTION_ELEMENTS`, gramáticas JSON Schema con `strict: true`) y modo de razonamiento con etiquetas think, además de 26 CUDA graphs estáticas que cubren un contexto lógico de 524 288 tokens con páginas KV en FP8 de 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso en capa 0 + 27 capas MoE con atención completa (28 capas Gated Full-Attention, GQA 16:1, RoPE NeoX 128-dim) |
| Parametros totales | 15 B (clase `MiniCPM5MoEForCausalLM`) |
| Parametros activos | ~2,5 B por token |
| Longitud de contexto | 524 288 tokens lógicos (26 CUDA graphs); límite práctico de KV configurable (`--kv-cache-limit 16384` o `65536` recomendados) |
| Tipos de cuantizacion | `gb202-compact`: MXFP8 en proyecciones + NVFP4 W4A16 en expertos, router FP32; `gb202`: BF16 completo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (core de runtime `flare`, `model.safetensors`, `deployments/gb202-tp1/rank-0/*`, `weights/*.safetensors`, `publisher.json`) |

## Arquitectura y entrenamiento

La arquitectura capturada por el core consta de 28 capas de atención completa con 32 cabezas de consulta y 2 de clave/valor (`head_dim = 128`, GQA 16:1), RoPE NeoX completo de 128 dimensiones con `rope_theta = 5 000 000,0` y gating sigmoideo por cabeza (`attn_output * sigmoid(gate)`). La capa 0 es un MLP SwiGLU denso con `intermediate_size = 8 192`. Las capas 1 a 27 son MoE de 160 expertos con selección top-16 mediante `sigmoid(logits) + e_score_correction_bias`, renormalización de puntuaciones sin sesgo con `routed_scaling_factor = 3,66`, expertos enrutados con `moe_intermediate_size = 512` y un experto compartido SwiGLU sin gating sumado al resultado. El router se mantiene en FP32 persistente (`gate.weight` de 160 x 2 048).

Sobre el entrenamiento del modelo base no hay información en el material proporcionado: número de tokens, composición del dataset y si hubo RLHF o DPO figuran como no disponibles. Lo que sí documenta la ficha del export es la ruta de optimización del runtime: Ignition exportó los núcleos desde el checkpoint BF16 fijado (`060a32668a2363f99451509bac436c103e7c5268`); en `gb202-compact`, las proyecciones `(query, gate, k_proj, v_proj)` se desempaquetan y fusionan en un único GEMM MXFP8 blockscaled `qgkv_proj` mediante `b12x`, y los expertos se ejecutan en BF16 no potencia de dos o en NVFP4 W4A16 en línea. Ambas ramas compilan 26 grafos CUDA estáticos con chunks de prefill de 4 096 tokens, páginas KV FP8 de 128 tokens y concurrencia por defecto de 4.

## Capacidades

- Generación de texto en pipeline `text-generation` con el runtime `flare`.
- Razonamiento en modo think activado por defecto, desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Tool calling nativo en streaming mediante `XML_FUNCTION_ELEMENTS` (`<function name="..."><param name="...">...</param></function>` con soporte de `<![CDATA[...]]>` para parámetros de código o marcado).
- Gramáticas estrictas de esquema JSON con `strict: true` y `tool_choice` forzado.
- Soporte de la CDN `input_audio` como expansión de marcadores soft-token en el chat (requiere la fusión `NVIDIA/hyperflare-inference#1652`).
- Concurrencia de 4 peticiones por defecto con 26 grafos CUDA precapturados.
- Capacidades multilingües: no disponible (los idiomas del modelo base no se declaran en la información proporcionada).

## Casos de uso

- Agentes de herramientas en local sobre GPU de consumo: en la rama `gb202-compact` (10,20 GiB de VRAM) el modelo cabe en una RTX 5070 de 12 GB, y el parser nativo de llamadas a función con `strict: true` permite encadenar llamadas a APIs con validación de esquema por paso.
- Automatización de atención al cliente multi-turno: la ventana lógica de 524 288 tokens y las páginas KV en FP8 de 128 tokens permiten mantener historiales largos, siempre ajustando `--kv-cache-limit` al presupuesto real de VRAM.
- Generación y refactorización de código con salida estructurada: el soporte de `<![CDATA[...]]>` en parámetros de herramientas facilita devolver bloques de código y marcado sin escape manual, integrable en pipelines de revisión.
- Orquestación de workflows con selección dinámica de herramientas: el modo think más `tool_choice` forzado permite forzar una herramienta concreta cuando el enrutamiento lo determina el sistema.
- Servicio de inferencia con endpoint compatible OpenAI: el binario expone `/v1/chat/completions` en el puerto 8020, lo que permite sustituir un proveedor externo por despliegue propio con licencia Apache 2.0.
- Evaluación y benchmarking de eficiencia MoE: los dos niveles de cuantización (MXFP8+NVFP4 frente a BF16 completo) permiten medir la degradación de calidad respecto al checkpoint BF16 sobre la misma ventana de contexto.
- Prototipado de asistentes de voz sobre una base multimodal, combinando este núcleo con los cores de audio y omni del mismo autor (MiniCPM-o 5.5, Qwen3-ASR, Qwen3-TTS) en una misma máquina SM120.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Rama `gb202-compact` (MXFP8 + NVFP4): 8,10 GiB de pesos almacenados (8,99 GiB sin comprimir), 9,47 GiB fijos en dispositivo y 10,20 GiB (`10 446 MiB`) en vivo con `--kv-cache-limit 16384`.
- Rama `gb202` (BF16 completo): 27,94 GiB de pesos almacenados, 28,37 GiB fijos y 31,4 GiB en vivo con `--kv-cache-limit 16384`.
- GPU objetivo declaradas: RTX 5070 12 GB, RTX 5070 Ti 16 GB, RTX 5080 16 GB, RTX 5090 32 GB y RTX PRO 6000 Blackwell 96 GB, todas SM120 (`gb202`/`gb202-tp1`).
- Cabe en GPU de consumo: sí, la rama compacta en RTX 5070 de 12 GB; la rama BF16 exige como mínimo RTX 5090 de 32 GB.
- Opciones de despliegue: binario oficial `flare` de `NVIDIA/hyperflare-inference@main` (>= `457614a1`), con `flare download` y `flare run`; no se documentan exportaciones a GGUF ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no se publican cifras en la información proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-FLARE `gb202-compact` | 15 B totales / ~2,5 B activos | 524 288 tokens lógicos, KV práctico configurable | No disponible | Apache 2.0 | Hugging Face, runtime `flare` (CUDA, SM120) |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15 B totales / ~2,5 B activos | No disponible | No disponible | Apache 2.0 | Hugging Face, pesos BF16 upstream |
| MiniCPM-o 5.5 (export FLARE del mismo autor) | No disponible | No disponible | No disponible | No disponible | Hugging Face, runtime `flare` |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; el export no aporta evaluación de sesgos ni de seguridad.
- Riesgo de alucinación: sin datos de evaluación; al ser una cuantización de un modelo base, hereda íntegro el riesgo del checkpoint original.
- Restricción de idioma: no se declaran idiomas soportados, por lo que la cobertura multilingüe debe verificarse empíricamente antes de producción.
- Restricción de hardware: los cores están etiquetados para SM120; no se documenta funcionamiento en Ampere, Hopper ni en GPUs anteriores.
- Dependencia de versión del runtime: el parser nativo de herramientas y las gramáticas estrictas exigen `NVIDIA/hyperflare-inference` posterior a `457614a1` (fusión de la PR #1648 en `3640c2af`); versiones anteriores pierden تلك capacidades.
- La rama `gb202-compact` degrada los expertos a NVFP4 W4A16 y las proyecciones a MXFP8; el router se preserva en FP32, pero no se publica la pérdida de calidad frente al BF16.
- El repositorio pesa 38,6 GB y contiene dos ramas completas, por lo que la descarga debe hacerse con `--revision` para limitarse a la rama deseada.
- Las recetas de despliegue `minicpm5_moe` y `minicpmo` en `local-inference-lab/hyperflare-blackwell-recipes#922` están abiertas y no fusionadas, de modo que no hay procedimiento oficial estable de extremo a extremo más allá de los comandos de la ficha.
- El modelo tiene 0 descargas y 0 likes y fue creado el 2026-12-31: es un export reciente sin validación comunitaria.

## Enlaces

- [Hugging Face: malaiwah/MiniCPM5-15B-A2.5B-FLARE](https://huggingface.co/malaiwah/MiniCPM5-15B-A2.5B-FLARE)
- [Modelo base: openbmb/MiniCPM5-15B-A2.5B](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B)
- [Runtime: NVIDIA/hyperflare-inference](https://github.com/NVIDIA/hyperflare-inference)
- [PR NVIDIA/hyperflare-inference#1648 (parser XML_FUNCTION_ELEMENTS y gramáticas estrictas)](https://github.com/NVIDIA/hyperflare-inference/pull/1648)
- [PR NVIDIA/hyperflare-inference#1652 (expansión de input_audio)](https://github.com/NVIDIA/hyperflare-inference/pull/1652)
- [PR local-inference-lab/hyperflare-blackwell-recipes#922 (recetas minicpm5_moe y minicpmo)](https://github.com/local-inference-lab/hyperflare-blackwell-recipes/pull/922)
- [PR local-inference-lab/hyperflare-audio-recipes#2](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/2)
- [PR local-inference-lab/hyperflare-audio-recipes#3](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/3)
- [PR local-inference-lab/hyperflare-audio-recipes#4](https://github.com/local-inference-lab/hyperflare-audio-recipes/pull/4)
- [Núcleo compañero: malaiwah/MiniCPM-o-5_5-FLARE](https://huggingface.co/malaiwah/MiniCPM-o-5_5-FLARE)
- [Núcleo compañero: malaiwah/moshiko-pytorch-bf16-FLARE](https://huggingface.co/malaiwah/moshiko-pytorch-bf16-FLARE)
- [Núcleo compañero: malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE](https://huggingface.co/malaiwah/Qwen3-TTS-12Hz-1.7B-Base-FLARE)
- [Núcleo compañero: malaiwah/Qwen3-ASR-1.7B-FLARE](https://huggingface.co/malaiwah/Qwen3-ASR-1.7B-FLARE)
