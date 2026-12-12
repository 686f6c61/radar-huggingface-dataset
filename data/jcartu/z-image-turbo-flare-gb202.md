# jcartu/Z-Image-Turbo-FLARE-gb202

## Resumen

Z-Image-Turbo-FLARE-gb202 es un núcleo de inferencia de difusión empaquetado y compilado por el autor jcartu (namespace LocalInferenceLab) a partir del modelo de generación de imágenes Tongyi-MAI/Z-Image-Turbo, publicado bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una conversión del checkpoint original al formato nativo de Flare v0.7.4, el runtime de inferencia de difusión de NVIDIA, con el objetivo de servir el modelo sin dependencias de Python en tiempo de ejecución y con el máximo aprovechamiento del hardware Blackwell.

El paquete está específicamente optimizado para GPUs Blackwell SM120 (arquitectura gb202, es decir, RTX 5090 y RTX PRO 6000 Blackwell), e incluye captura de grafos CUDA para el ruido determinista Philox4x32-10 y contratos nativos de difusión (DIFFUSION_ENCODE, DIFFUSION_DENOISE, DIFFUSION_DECODE). El resultado es un text-to-image con latencias de calentamiento en torno a 2,5 segundos por imagen a 8 pasos, lo que lo sitúa como una opción de despliegue de muy baja latencia para generación de imágenes en producción sobre hardware consumer de gama alta.

La relevancia actual del paquete radica en que demuestra un flujo de empaquetado reproducible (mediante la herramienta ignition export) que convierte checkpoints de difusión de Hugging Face en núcleos nativos ejecutables con API compatible con OpenAI (POST /v1/images/generations), eliminando la sobrecarga de frameworks Python como diffusers en el camino crítico de inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) ZImageTransformer2DModel + text encoder Qwen3-4B + VAE Flux AutoencoderKL |
| Parámetros totales | 11.967.900 (según safetensors del repo; el backbone DiT completo tiene 30 capas, dim=3840) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text encoder Qwen3-4B de 35 capas; sin dato de ventana publicada) |
| Tipos de cuantización | BF16 para el núcleo y text encoder; FP32 para el decoder VAE; tag "8-bit" en el repo (sin detalle de esquema) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (núcleo Flare compilado, 18,98 GiB en disco) |

## Arquitectura y entrenamiento

El paquete envuelve el checkpoint Tongyi-MAI/Z-Image-Turbo, un modelo de difusión de tipo DiT con backbone ZImageTransformer2DModel de 30 capas más 2 refinadores (de ruido y de contexto), dimensión 3840 y RoPE 3D. El pipeline completo consta de un text encoder Qwen3-4B (35 capas, se usa hidden_states[-2], BF16, con plantilla PROMPT_JINJA nativa), el backbone DiT en BF16 y un decoder VAE Flux AutoencoderKL de 16 canales con scaling 0.3611 y shift 0.1159, que decodifica en FP32 a IMAGE_RGB_U8. El scheduler es FlowMatchEulerDiscreteScheduler con shift=3.0, sin CFG (CFG-free) y 8 pasos por defecto (rango 1..16).

La innovación técnica del paquete no está en el entrenamiento (no se documenta en la información disponible; se hereda del modelo base de Tongyi-MAI) sino en el runtime: contratos nativos de difusión de Flare v0.7.4, cero dependencias de Python en serving, captura de grafos CUDA para el ruido determinista Philox4x32-10 indexado por seed de la petición, y verificación de paridad frente a diffusers con PSNR de 26,35 dB y similitud coseno de 0,991608. El núcleo ocupa 18,98 GiB en disco y 30,92 GiB de VRAM cargado en BF16.

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) a partir de prompts en lenguaje natural.
- Resoluciones soportadas: 1024x1024 (por defecto), 1280x768 (apaisado) y 768x1280 (retrato).
- Generación en 8 pasos de inferencia por defecto (rango configurable de 1 a 16), sin classifier-free guidance.
- Ruido determinista reproducible mediante seed de la petición (Philox4x32-10 capturado en grafo CUDA).
- Servicio HTTP con API compatible con OpenAI: POST /v1/images/generations, respuesta en b64_json.
- Eventos de progreso paso a paso mediante streaming (stream: true).
- Sin capacidad de tool calling, agentes, razonamiento multi-paso ni visión de entrada; es exclusivamente generación de imágenes.
- Capacidades multilingües: no disponibles (no se documenta el soporte de idiomas del text encoder en esta ficha).

## Casos de uso

- Generación de imágenes bajo demanda en producción: el modelo sirve peticiones HTTP con la API de OpenAI y latencias de calentamiento de 2,67 s a 1024x1024 con 8 pasos, adecuado para backends de aplicaciones web que necesitan imágenes en pocos segundos.
- Prototipado rápido de conceptos visuales: con 8 pasos y opción de streaming de progreso, un equipo de diseño puede iterar prompts y ver resultados intermedios sin esperar a pipelines de difusión más lentos.
- Generación de assets para marketing y redes sociales: las resoluciones 1280x768 y 768x1280 cubren formatos apaisado y vertical con latencias de 2,47 s y 2,46 s respectivamente.
- Reproducibilidad en pipelines de CI/CD: el ruido determinista indexado por seed y la paridad verificada frente a diffusers (PSNR 26,35 dB) permiten tests de regresión de imágenes estables en integración continua.
- Despliegue en estaciones de trabajo con GPU consumer: cabe en una RTX 5090 de 32 GiB (30,92 GiB de VRAM cargada), lo que permite ejecutar el modelo localmente sin infraestructura de centro de datos.
- Evaluación y benchmarking de runtimes de difusión: al ser un núcleo Flare nativo con métricas de latencia medidas, sirve como referencia para comparar el rendimiento de Flare frente a diffusers sobre hardware Blackwell SM120.
- Generación de imágenes por lotes con concurrencia: la receta de reproducción usa --max-concurrency 2, orientada a servir varias peticiones simultáneas en una sola GPU.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Latencia en frío (1024x1024, 8 pasos, SM120) | 2,73 s |
| Latencia en caliente (1024x1024, 8 pasos, SM120) | 2,67 s |
| Latencia en caliente (1280x768, 8 pasos, SM120) | 2,47 s |
| Latencia en caliente (768x1280, 8 pasos, SM120) | 2,46 s |
| Paridad frente a diffusers (PSNR) | 26,35 dB |
| Paridad frente a diffusers (similitud coseno) | 0,991608 |
| VRAM cargada en BF16 | 30,92 GiB |
| Tamaño del núcleo en disco | 18,98 GiB |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 30,92 GiB cargado en BF16 para el pipeline completo (text encoder Qwen3-4B + DiT + VAE).
- GPU recomendadas: RTX 5090 (32 GiB, SM120) y RTX PRO 6000 Blackwell (96 GiB, SM120). El paquete está compilado específicamente para sm_120 / gb202-tp1.
- GPU consumer: sí, cabe en una RTX 5090 de 32 GiB; no cabe en GPUs de 24 GiB o menos en esta configuración BF16.
- GPUs no soportadas: arquitecturas anteriores a Blackwell SM120 (por ejemplo, Ada o Ampere) no están contempladas por este núcleo compilado.
- Opciones de despliegue: runtime Flare >= 0.7.4 (flare inspect, flare run), servidor HTTP con API compatible con OpenAI en el puerto 8000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son runtimes de LLM, no aplicables a este núcleo de difusión).
- Latencia y throughput: 2,46-2,73 s por imagen a 8 pasos según resolución; la receta de reproducción configura --max-concurrency 2. No se publica throughput agregado (imágenes por segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Resoluciones | Latencia | Licencia | Runtime |
|---|---|---|---|---|---|---|
| Z-Image-Turbo-FLARE-gb202 | DiT text-to-image (núcleo Flare) | 11.967.900 (safetensors) | 1024x1024, 1280x768, 768x1280 | 2,46-2,73 s (8 pasos, SM120) | Apache 2.0 | Flare >= 0.7.4, solo SM120 |
| Tongyi-MAI/Z-Image-Turbo (base) | DiT text-to-image | no disponible | no disponible | no disponible | Apache 2.0 | diffusers y otros |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada no incluye datos de otros modelos de difusión comparables (por ejemplo, Flux o SDXL) que permitan una comparación cuantitativa fiable; por tanto, la comparativa se limita al modelo base del que deriva este paquete.

## Limitaciones y advertencias

- Dependencia de hardware: el núcleo está compilado exclusivamente para Blackwell SM120 (gb202); no funciona en GPUs de generaciones anteriores ni en otras arquitecturas sin recompilar.
- Dependencia de runtime: requiere Flare >= 0.7.4; no es compatible con diffusers, ComfyUI u otros ecosistemas de difusión convencionales.
- Sin datos de sesgos: la información disponible no documenta sesgos conocidos del modelo base; deben evaluarse antes de uso en producción.
- Riesgo de alucinación visual: como todo modelo generativo de imágenes, puede producir contenido incoherente o no fiel al prompt; no se publican métricas de fidelidad en esta ficha.
- Idiomas: no se documenta el soporte multilingüe de prompts; el text encoder es Qwen3-4B, pero no hay confirmación de cobertura idiomática.
- Sin datos de calidad de imagen: no se publican FID, CLIP score ni evaluaciones humanas, solo paridad técnica frente a diffusers.
- Licencia: Apache 2.0 permite uso comercial, pero se debe mantener la atribución a Tongyi-MAI/Z-Image-Turbo y al empaquetado de LocalInferenceLab.
- Métricas de latencia medidas únicamente en hardware SM120 con 8 pasos; el rendimiento en otras configuraciones no está documentado.
- El repositorio no tiene descargas ni likes, y el autor no es el desarrollador original del modelo base; conviene verificar la integridad del núcleo mediante el digest publicado.

## Enlaces

- Hugging Face: https://huggingface.co/jcartu/Z-Image-Turbo-FLARE-gb202
- Modelo base: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- Runtime Flare (NVIDIA hyperflare-inference): https://github.com/NVIDIA/hyperflare-inference
- No se han encontrado otros enlaces (papers, blogs, demos) en la información disponible.
