# FujitsuPolycom/Z-Image-Turbo-Jetson-Flare

## Resumen

Z-Image-Turbo-Jetson-Flare es una exportación cuantizada del modelo de difusión texto-a-imagen Tongyi-MAI/Z-Image-Turbo, preparada por FujitsuPolycom para el runtime nativo `flare` de NVIDIA en GPUs Jetson Orin (arquitectura `ga10b` / `sm_87`). El paquete convierte el modelo base en un núcleo de inferencia sin dependencias de Python ni de PyTorch, con pesos cuantizados en `Q4_G128` (W4A8 por grupos de 128 con recorte MSE) y kernels INT8 Tensor Core fusionados para la arquitectura SM87.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de difusión completo (DiT, encoder de texto Qwen3-4B y VAE `AutoencoderKL`) en una Jetson Orin Nano de 8 GB con un presupuesto fijo de 5,72 GiB de memoria GPU y 0 kB de swap. El modelo hereda la licencia Apache 2.0 del base y soporta 9 resoluciones predefinidas con generación en 8 pasos.

El repo ocupa 11,2 GB, de los cuales el núcleo en disco ocupa 5,1 GiB (4,97 GiB de pesos empaquetados más 61,6 MiB de artefactos de despliegue), y se distribuye bajo la librería `flare` con etiquetado `text-to-image`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión DiT (base: Tongyi-MAI/Z-Image-Turbo) con encoder de texto Qwen3-4B y VAE AutoencoderKL; cuantización W4A8 `Q4_G128` en DiT y encoder de texto, `Q4_0` en `embed_tokens` |
| Parametros totales | No disponible (dato no publicado en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens de texto máximo; secuencias de imagen con atencion para `S >= 4096` via SageAttention v1 |
| Tipos de cuantizacion | `Q4_G128` (group-128 MSE-clipped W4A8, GEMM INT8 `IMMA.16832.S8.S8` fusionado), `Q4_0` (`embed_tokens`), `bfloat16` (VAE decoder) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors empaquetados para el runtime `flare` (`kernels.safetensors` 1,32 MiB, `graphs.safetensors` 1,22 MiB) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada de Tongyi-MAI/Z-Image-Turbo: un modelo de difusión con backbone DiT (Diffusion Transformer) que incorpora un encoder de texto Qwen3-4B y un VAE `AutoencoderKL` en `bfloat16`. La exportación introduce dos optimizaciones específicas para SM87: por un lado, cuantización `Q4_G128` con cuantización de activaciones INT8 compartida por fila entre QKV y entre las puertas FFN (`gate`/`up`), lo que reduce el tráfico de memoria y permite usar kernels INT8 Tensor Core `IMMA.16832.S8.S8`; por otro, usa `SageAttention` v1 (`HEAD_DIM=128`, INT8 en QK y BF16 en V) para secuencias sin máscara de longitud `S >= 4096`, y SDPA en BF16 para secuencias más cortas.

El VAE decodifica con tiled decoding de formas estáticas de 32 latentes (`256px`) y solapamiento de `64px`, con 9 formas de salida predefinidas (cuadradas 512/768/1024, desktop 1280x720 y 1344x768, ultrawide 1344x576, teléfono 720x1280, 768x1344 y 640x1408). El modelo ejecuta generación en 8 pasos (rango 1..8) con 512 tokens de texto máximos. La exportación captura 20 grafos CUDA estáticos (7 de denoise, 9 de decode, 4 de encode) y 137 kernels distribuidos en 69 módulos. No se han publicado en la model card datos sobre tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO del modelo base.

## Capacidades

- Generación de imágenes texto-a-imagen en 8 pasos (rango configurable 1..8).
- Soporte de 9 resoluciones integradas: cuadradas (512x512, 768x768, 1024x1024), escritorio 16:9 (1280x720, 1344x768), ultrawide 21:9 (1344x576) y móvil 9:16 / 9:20 (720x1280, 768x1344, 640x1408).
- Decodificación VAE por mosaicos con solapamiento para reducir picos de memoria.
- Atención acelerada SageAttention v1 en SM87 para secuencias largas (`S >= 4096`) y SDPA BF16 para secuencias cortas.
- Ejecución sin dependencias de Python ni PyTorch en tiempo de inferencia (`flare` nativo).
- Servidor HTTP compatible con el endpoint `/v1/images/generations` y respuesta en `b64_json`.
- Gestión de memoria GPU fija (5,72 GiB) con `--memory-limit 1.0` y sin swap.
- No dispone de soporte documentado de tool calling, agentes, visión de entrada, audio ni razonamiento multi-paso.

## Casos de uso

- Generación de fondos de escritorio personalizados en 16:9 (1280x720, 1344x768): el modelo produce imágenes a 8 pasos en aproximadamente 56 s en Orin Nano Super y soporta prompts descriptivos de hasta 512 tokens.
- Creación de wallpapers ultrawide 21:9 (1344x576) para monitores panorámicos, aprovechando la resolución precalculada sin recompilación.
- Generación de fondos para móviles (720x1280, 768x1344, 640x1408) en el propio dispositivo Jetson, útil en aplicaciones de personalización con presupuesto de 5,72 GiB de VRAM.
- Prototipado offline de pipelines de texto-a-imagen en entornos sin conectividad, usando un Jetson Orin Nano Super como nodo de inferencia local.
- Aplicaciones de cartelería y activos gráficos rápidos: la generación en 8 pasos con 512 tokens permite iterar en menos de un minuto por imagen a 1024x1024.
- Servicio de API de generación de imágenes en red local: el endpoint `/v1/images/generations` permite integrar el modelo en un backend HTTP servido desde `flare --host 0.0.0.0 --port 8080`.
- Evaluación de cuantización W4A8 y kernels INT8 en GPUs SM87: útil como banco de pruebas para comparar calidad y tiempos frente a la versión `Q4_0`.
- Despliegue en entornos de borde con 32 GB o 64 GB AGX Orin para mayor margen de memoria usando el mismo artefacto.

## Benchmarks y rendimiento

| Resolucion | Categoria | Tiempo de pared (8 pasos) | Swap estable (`VmSwap`) |
|---|---|---:|---:|
| 512x512 | Cuadrada (rapida) | 16,30 s (1,39x frente a v1 `Q4_0`) | 0 kB |
| 1024x1024 | Cuadrada HD | 56,11 s (1,25x frente a v1 `Q4_0`) | 0 kB |
| 1344x768 | Escritorio 16:9 | 56,36 s (1,24x frente a v1: 69,67 s) | 0 kB |

Medido en Jetson Orin Nano Super 8 GB (`SM87`, 8 SMs, `MAXN_SUPER`, `flare run` 0ee77488b, `--memory-limit 1.0`, 8 pasos, `CmaTotal=16 MiB`). Arranque en frío hasta HTTP 200: 6,55 s. Memoria GPU fija: 5,72 GiB (553 MiB menos que v1 `Q4_0` con 6,26 GiB); 204 MiB de `MemAvailable` en estado estacionario tras generaciones; 0 llamadas JIT a `nvcc`.

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, FID, CLIP Score u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,72 GiB de memoria GPU fija en Jetson Orin Nano 8 GB con `--memory-limit 1.0`; 0 kB de swap en estado estacionario.
- GPU recomendadas: NVIDIA Jetson Orin Nano 8 GB (`SM87` / `ga10b`, 8 SMs), preferiblemente en modo Orin Nano Super 25W `MAXN_SUPER`; también funciona en AGX Orin de 32 GB o 64 GB con JetPack estándar.
- Almacenamiento: SSD NVMe local con 5,1 GiB de descarga (4,97 GiB de pesos empaquetados + 61,6 MiB de artefactos).
- Entorno de sistema: imagen `local-inference-lab/jetson-orin-slim` con `CmaTotal=16 MiB` para liberar RAM unificada; ejecutar `sudo sh -c 'sync && echo 3 > /proc/sys/vm/drop_caches'` antes de lanzar en Orin Nano de 8 GB.
- Opciones de despliegue: runtime nativo `flare` (commit 0ee77488b o posterior con soporte de difusión), pasando `@ga10b` explícitamente hasta que la autodetección NVML de GPU Tegra llegue a `flare` estándar.
- Latencia y throughput: 16,30 s a 512x512; 56,11 s a 1024x1024 y 56,36 s a 1344x768 (8 pasos, `TP=1`, `C=1`). Arranque en frío hasta HTTP 200: 6,55 s.
- No se documenta funcionamiento en GPUs de consumo tipo RTX 4090 ni en A100/H100; el artefacto está empaquetado específicamente para `sm_87`.

## Comparativa con modelos similares

No disponible. La model card no aporta datos de modelos comparables de difusión en Jetson Orin; la única referencia interna es la versión anterior v1 `Q4_0`, con 6,26 GiB de memoria GPU fija y tiempos de 512x512 y 1024x1024 de referencia (1,39x y 1,25x más lentos respectivamente) frente a este `Q4_G128`.

| Modelo | Memoria GPU fija | 1024x1024 (8 pasos) | Licencia |
|---|---:|---:|---|
| Z-Image-Turbo-Jetson-Flare `Q4_G128` | 5,72 GiB | 56,11 s | Apache-2.0 |
| Z-Image-Turbo v1 `Q4_0` | 6,26 GiB | referencia (x1,25) | Apache-2.0 |

## Limitaciones y advertencias

- Sin datos publicados de sesgos, idiomas soportados ni evaluación de calidad de imagen; el campo de idiomas figura como no disponible.
- Riesgo de alucinación de contenido visual y artefactos propios de la generación a 8 pasos: la calidad depende fuertemente del prompt y del seed.
- Contexto de texto limitado a 512 tokens: prompts largos o muy detallados se truncarán.
- La cuantización W4A8 `Q4_G128` y la atención SageAttention INT8 pueden introducir degradación de calidad frente al modelo base en BF16; no se aportan métricas de fidelidad (FID, CLIP Score) para cuantificar el impacto.
- Restricciones de hardware: empaquetado exclusivamente para `sm_87` / `ga10b`; no hay garantía de ejecución en otras GPUs o en CUDA de sobremesa sin reexportar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (Tongyi-MAI/Z-Image-Turbo) y el runtime deben cumplir sus respectivas condiciones; el artefacto está firmado por el publicador `FujitsuPolycom` (`publisher.json`).
- En Orin Nano de 8 GB es necesario vaciar la caché de páginas del kernel antes de arrancar y usar la imagen `jetson-orin-slim` con `CmaTotal=16 MiB`; sin estos ajustes el despliegue puede fallar por falta de memoria unificada.
- Dependencia de un commit concreto de `flare` (0ee77488b o posterior) y de pasar `@ga10b` manualmente en el lanzamiento.

## Enlaces

- Hugging Face: https://huggingface.co/FujitsuPolycom/Z-Image-Turbo-Jetson-Flare
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Perfil del autor Tongyi-MAI: https://huggingface.co/Tongyi-MAI
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson slim: https://github.com/local-inference-lab/jetson-orin-slim
