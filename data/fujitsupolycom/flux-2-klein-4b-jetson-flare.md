# FujitsuPolycom/FLUX.2-klein-4B-Jetson-Flare

## Resumen

FLUX.2-klein-4B-Jetson-Flare es un núcleo de difusión cuantizado y empaquetado específicamente para ejecutarse de forma nativa en NVIDIA Jetson Orin (arquitectura `ga10b`, `sm_87`) mediante el runtime `flare` de Hyperflare. Parte del modelo base `black-forest-labs/FLUX.2-klein-4B` de Black Forest Labs y lo adapta para inferencia local en dispositivos de borde con memoria unificada limitada, ofreciendo generación de texto a imagen y edición de imagen multiturno a través de una API compatible con los endpoints `/v1/images/generations` y `/v1/images/edits`.

La contribución técnica principal es la cuantización W4A8 con grupos de 128 elementos (MSE-clipped) aplicada a los bloques DiT y a las capas del encoder de contexto Qwen3-4B, combinada con un kernel GEMM fusionado para Tensor Cores INT8 de SM87 (`IMMA.16832.S8.S8`) que elimina el espacio de trabajo de de-cuantización. Todo el pipeline corre sin dependencias de Python ni PyTorch, con el VAE `AutoencoderKLFlux2` en `bfloat16` completo.

Es relevante porque demuestra que un modelo de difusión de 4B parámetros puede ejecutarse en una Jetson Orin Nano de 8 GB con 4,97 GiB de memoria GPU fija, hasta 1536x864 con 4 pasos de muestreo y latencias de 12 a 39 segundos, algo que abre la puerta a edición de imagen generativa offline en dispositivos de borde sin intercambio a disco.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión DiT (FLUX.2-klein) con encoder de contexto Qwen3-4B y VAE `AutoencoderKLFlux2` |
| Parámetros totales | 4B (modelo base FLUX.2-klein-4B; distribución exacta no disponible) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión; ventana de contexto textual no especificada) |
| Tipos de cuantización | `Q4_G128` (W4A8 con grupos de 128, MSE-clipped) en 5 bloques DiT dobles, 20 bloques DiT simples, `context_embedder` y capas 0..26 de Qwen3-4B; `Q4_0` en `embed_tokens`; VAE en `bfloat16` |
| Idiomas soportados | No disponibles (prompts de texto; idiomas no declarados) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato nativo `flare` (Hyperflare); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización del FLUX.2-klein-4B de Black Forest Labs (revisión `e7b7dc27f91deacad38e78976d1f2b499d76a294`), un transformer de difusión compuesto por bloques DiT dobles y simples que condicionan la generación con un encoder de texto basado en Qwen3-4B. Sobre esa base, FujitsuPolycom aplica cuantización W4A8 con grupos de 128 elementos y recorte MSE en los bloques DiT, el `context_embedder` y las 27 primeras capas del encoder de contexto, manteniendo el VAE completo en `bfloat16`. Los embeddings de tokens pasan a `Q4_0`.

La innovación clave es el kernel `q4_g128_w4a8_gemm_bf16`, un GEMM fusionado que usa las instrucciones `IMMA.16832.S8.S8` de los Tensor Cores INT8 de SM87 con salida en `bfloat16` y sin espacio de trabajo de de-cuantización. Según la model card, rinde entre 10,94 y 14,87 TOPS en `ga10b`. El decoder VAE emplea tileado con solapamiento de 128 píxeles y feathered blending para resoluciones mayores de 512, y el encoder de visión de referencia usa lienzos emparejados por aspecto (768x768, 1024x576, 576x1024). No se publica información sobre el dataset de entrenamiento ni sobre procesos de RLHF o DPO; siendo una cuantización, hereda las características del modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) mediante `/v1/images/generations`.
- Edición de imágenes mediante `/v1/images/edits`, incluyendo edición multiturno encadenando generaciones previas.
- Entrada de imagen codificada en base64 (PNG y JPEG).
- Once resoluciones integradas: cuadradas (512x512, 768x768, 1024x1024), escritorio 16:9 (1280x720, 1344x768, 1536x864), ultrapanorámica 21:9 (1344x576) y móvil 9:16/9:20 (720x1280, 768x1344, 640x1408, 864x1536).
- Control de semilla (`seed`) y número de pasos (`steps`), con flujo típico de 4 pasos.
- Salida en `b64_json`.
- Capacidad de visión declarada (`supports_vision: true`) en el endpoint de edición.
- Ejecución nativa sin Python ni PyTorch, mediante la CLI `flare` y el runtime Hyperflare.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no de lenguaje).

## Casos de uso

- Edición de imagen en campo sin conectividad: el modelo corre en Jetson Orin Nano y permite retocar fotografías localmente a través de `/v1/images/edits` sin enviar datos a la nube, útil en inspección de campo o dispositivos aislados.
- Generación de activos gráficos para interfaces móviles: con 11 resoluciones integradas, resulta adecuado para producir fondos y banners en formatos 9:16 y 21:9 directamente en el dispositivo, evitando previsualizaciones con recortes.
- Iteración de diseño asistida en dispositivo: la edición multiturno permite encadenar prompts sobre una imagen generada previamente (por ejemplo, añadir objetos a una escena) con latencias de 38,5 s a 1024x1024.
- Prototipado de flujos de difusión en borde: investigadores pueden evaluar un pipeline FLUX.2 de 4B en hardware Tegra con 4,97 GiB fijos, usando los datos de latencia y memoria de la model card como referencia reproducible.
- Automatización de catálogos en dispositivos de almacén o tienda: generar variantes de producto a partir de una imagen base mediante el endpoint de edición, sin depender de infraestructura servidor.
- Integración en aplicaciones con API OpenAI-compatible: los endpoints `/v1/images/generations` y `/v1/images/edits` siguen el esquema de OpenAI, lo que simplifica migrar clientes existentes hacia inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP, etc.) en la información disponible. La model card sí aporta medidas de latencia y memoria en Jetson Orin Nano Super 8 GB (`SM87`, 8 SMs, `MAXN_SUPER`, 4 pasos):

| Flujo | Resolución | Tiempo de pared (4 pasos) | `VmSwap` estable |
|---|---|---:|---:|
| `/v1/images/generations` (T2I) | 512x512 | 12,75 s (12,77 s en frío) | 0 kB |
| `/v1/images/edits` (edición) | 512x512 | 14,4 s | 0 kB |
| `/v1/images/generations` (T2I) | 1024x1024 | 31,1 s (31,12–31,19 s) | 0 kB |
| `/v1/images/edits` (multiturno) | 1024x1024 | 38,5 s (38,42–38,56 s) | 0 kB |
| `/v1/images/generations` (16:9 HD+) | 1536x864 | 34,98 s | 0 kB |
| `/v1/images/generations` (9:16 HD+) | 864x1536 | 34,80 s | 0 kB |

Datos adicionales: arranque en frío hasta HTTP 200 en 4,75–5,00 s, 4,97 GiB de memoria GPU fijos (580 MiB menos que el núcleo `Q4_0` v1 anterior), `MemAvailable` entre 1.253 y 1.401 MiB, `VmRSS` de 6.513 MiB y ninguna llamada JIT a `nvcc`.

## Requisitos de hardware

- GPU objetivo: NVIDIA Jetson Orin Nano 8 GB (`SM87` / `ga10b`); funciona también en AGX Orin de 32 GB y 64 GB con JetPack estándar.
- Memoria GPU: 4,97 GiB fijos con el límite `--memory-limit 1.0`; se recomienda `CmaTotal=16 MiB` (imagen `jetson-orin-slim`) para máxima RAM unificada.
- Almacenamiento: SSD NVMe local con 3,9 GiB de descarga.
- Entorno: CLI `flare` nativa (`0ee77488b` o posterior con soporte de difusión y edición), sin Python ni PyTorch; hay que pasar `@ga10b` explícitamente hasta que llegue la autodetección NVML de GPU Tegra.
- Ajustes previos: vaciar cachés de página de Linux con `sync && echo 3 > /proc/sys/vm/drop_caches` antes del arranque.
- Latencia y rendimiento: ver tabla de benchmarks (12,75 s a 512x512 y hasta 38,5 s en edición 1024x1024); 10,94–14,87 TOPS en el GEMM fusionado.
- No se documentan opciones de despliegue en vLLM, llama.cpp, Ollama o TGI; el único runtime soportado es `flare`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resoluciones | Rendimiento en borde | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Jetson-Flare | 4B (cuantizado W4A8) | Hasta 1536x864 / 864x1536 | 4,97 GiB GPU, 12,75–38,5 s en Jetson Orin Nano | Apache-2.0 | Hugging Face (`FujitsuPolycom`) |
| black-forest-labs/FLUX.2-klein-4B | 4B | No disponible | No disponible; sin cuantización específica para Jetson | Apache-2.0 | Hugging Face (modelo base) |
| Otras cuantizaciones de FLUX.2-klein-4B (GGUF, etc.) | 4B | No disponible | No disponible en la información proporcionada | Heredada | No disponibles |

No se dispone de datos de benchmarks comparativos con otros modelos de difusión de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- La calidad de imagen no se ha documentado con métricas objetivas (FID, CLIP, etc.); solo se publican latencias y consumo de memoria.
- No se declaran idiomas soportados para los prompts de texto.
- La cuantización W4A8 introduce pérdida de precisión frente al modelo base en `bfloat16`; no se cuantifica el impacto en la calidad final.
- El modelo está optimizado y validado únicamente para `ga10b` / `sm_87`; no hay garantía de funcionamiento en otras GPU sin adaptar el kernel GEMM.
- No hay soporte de tool calling, razonamiento multi-paso ni agentes; es un modelo de generación y edición de imagen.
- Licencia Apache-2.0: uso comercial permitido, pero se heredan las condiciones del modelo base de Black Forest Labs.
- Requiere pasar `@ga10b` explícitamente y vaciar cachés de página antes del arranque; autodetección NVML de GPU Tegra no disponible en `flare` estándar.
- Los tiempos de latencia se midieron en Jetson Orin Nano Super 8 GB en modo `MAXN_SUPER` con 4 pasos; otros modos de potencia y número de pasos alterarán estos valores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujitsuPolycom/FLUX.2-klein-4B-Jetson-Flare
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson Orin slim: https://github.com/local-inference-lab/jetson-orin-slim
