# FujitsuPolycom/FLUX.2-klein-4B-Jetson-Flare

## Resumen
FLUX.2-klein-4B-Jetson-Flare es una exportación cuantizada y compilada para su ejecución nativa en dispositivos NVIDIA Jetson Orin del modelo de difusión texto-a-imagen FLUX.2-klein-4B, desarrollado originalmente por Black Forest Labs. La distribuye el usuario FujitsuPolycom bajo el runtime Hyperflare (NVIDIA/hyperflare-inference) con soporte de difusión, y está orientada a generar imágenes en placas embebidas con tan solo 8 GB de memoria unificada, sin Python ni PyTorch en tiempo de ejecución.

El modelo base es un diffusion transformer (DiT) de aproximadamente 4 000 millones de parámetros que incluye un codificador de texto Qwen3-4B y el decodificador VAE `AutoencoderKLFlux2`. Esta variante cuantiza los pesos a Q4_0 con bloques alineados de 16 bytes (grupo 32) y usa un GEMM W4A16 fusionado para Tensor Cores SM87 (`HMMA.16816`), lo que reduce el core a 4,1 GiB en disco y 5,55 GiB fijos en GPU. Genera imágenes en tan solo 4 pasos de muestreo, lo que facilita la inferencia local en un Jetson Orin Nano Super de 8 GB con cero swap y latencias de entre 6,9 y 31,6 segundos según la resolución.

Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de difusión de última generación en hardware de borde con presupuesto de memoria muy ajustado, sin dependencias pesadas de framework y con 11 resoluciones integradas (cuadradas, escritorio, ultrapanorámicas y móviles), lo que abre casos de uso en robótica, quioscos y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (FLUX.2-klein-4B) con codificador de texto Qwen3-4B y VAE `AutoencoderKLFlux2`, cuantizado en Q4_0 y compilado con grafos CUDA estáticos para SM87 |
| Parametros totales | ~4 000 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de texto máximo |
| Tipos de cuantizacion | Q4_0 grupo 32 alineado a 16 bytes (`hyperflare_q4_0_aligned_v1`); VAE en bfloat16 |
| Idiomas soportados | no disponibles (no se documentan) |
| Licencia | Apache-2.0 |
| Formato de pesos | Empaquetado propietario de Hyperflare (`kernels.safetensors` de 1,3 MiB y `graphs.safetensors` de 629 KiB); pesos empaquetados de 3,984 GiB, no safetensors estándar |
| Pasos de inferencia | 4 pasos (`1..4`, con desplazamiento `mu` destilado empírico) |
| Resoluciones soportadas | 11 formas integradas: 512x512, 768x768, 1024x1024, 1280x720, 720x1280, 1344x768, 768x1344, 640x1408, 1344x576, 1536x864, 864x1536 |
| Hardware objetivo | NVIDIA Jetson Orin Nano 8 GB (SM87 / ga10b), TP=1, C=1; compatible con AGX Orin 32/64 GB |
| Tamaño en disco | 4,1 GiB (descarga de 4,1–4,4 GiB según el repo) |
| Memoria GPU fija | 5,55 GiB |

## Arquitectura y entrenamiento
El modelo base FLUX.2-klein-4B sigue una arquitectura de diffusion transformer con bloques DiT dobles y simples (en la exportación se cuantizan 5 bloques dobles y 20 simples), un `context_embedder` y un codificador de texto Qwen3-4B (capas 0 a 26 más `embed_tokens`). La generación se realiza en 4 pasos de muestreo gracias a un ajuste destilado del desplazamiento `mu`, lo que reduce el coste computacional en comparación con muestreos estándar de 20–50 pasos. El decodificador VAE `AutoencoderKLFlux2` opera en bfloat16, con unnormalize de BatchNorm y unpatchify 2x2, y utiliza decodificación por mosaicos intercalados (tiled) con solapamiento de 128 px y bloques de 512 px para las resoluciones grandes; 512x512 se decodifica sin mosaicos.

La exportación de FujitsuPolycom aplica una cuantización Q4_0 con grupos de 32 pesos alineados a 16 bytes, y compila 20 grafos CUDA estáticos y 134 kernels distribuidos en 64 módulos. El GEMM fusionado `q4_0_gemm_bf16` usa instrucciones `HMMA.16816` W4A16 con workspace de dequantización BF16 de tamaño cero, alcanzando 8,5–9,36 TFLOPS en `ga10b`. El runtime `flare` (Hyperflare) ejecuta el grafo sin Python ni PyTorch y sin compilaciones JIT `nvcc` en tiempo de ejecución. No se documentan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) ni innovaciones como decodificación especulativa; el modelo base es de Black Forest Labs (revisión `e7b7dc27f91deacad38e78976d1f2b499d76a294`).

## Capacidades
- Generación de imágenes texto-a-imagen de alta resolución (hasta 1536x864 o 1024x1024) en 4 pasos.
- Soporte de 11 relaciones de aspecto y resoluciones: cuadradas (512/768/1024), escritorio 16:9 (1280x720, 1344x768, 1536x864), ultrapanorámica 21:9 (1344x576) y móviles 9:16/9:20 (720x1280, 768x1344, 640x1408, 864x1536).
- Integración con API HTTP compatible con `/v1/images/generations` (respuesta en `b64_json`), con parámetros de `size`, `steps`, `seed` y `prompt`.
- Ejecución nativa sin Python ni PyTorch en Jetson Orin Nano 8 GB, con cero swap.
- No se documentan capacidades de edición de imagen, inpainting, img2img, tool calling, agentes, visión ni otras modalidades.
- Soporte multilingüe de prompts: no disponible en la información.

## Casos de uso
- Generación de fondos de escritorio personalizados en dispositivos de borde: un quiosco o un panel industrial con Jetson Orin Nano puede generar imágenes 1536x864 en unos 31,6 s con el prompt recibido por API, útil para señalización digital dinámica sin conexión a la nube.
- Prototipos de robótica y visión artificial: generación sintética de imágenes de entrenamiento o de escenarios para calibrar pipelines de percepción en el propio robot, aprovechando que el modelo cabe en 8 GB de memoria unificada.
- Sistemas de cartelería y marketing en tienda: paneles embebidos generan creatividades 1024x1024 en ~25,4 s usando semillas fijas para reproducibilidad y sin dependencias de Python.
- Aplicaciones móviles o de escritorio con aceleración local: la compatibilidad con resoluciones verticales (864x1536, 640x1408) permite generar fondos de móvil desde un dispositivo Orin empotrado.
- Automatización de generación de ilustraciones en placas AGX Orin de 32/64 GB: el modelo funciona sobre JetPack estándar y aprovecha más recursos para mayor concurrencia o resolución.
- Experimentación educativa e investigación en difusión con recursos limitados: los usuarios pueden ejecutar FLUX.2-klein-4B cuantizado y medir rendimiento real (6,91 s a 512x512 hasta 31,56 s a 1536x864) para estudiar el impacto de Q4_0 y la cuantización de grupo 32 en la calidad de salida.
- Sistemas de generación on-device en entornos sin conectividad (ferrocarriles, aviación, campo): el runtime `flare` no requiere Python ni PyTorch, lo que simplifica el mantenimiento y reduce la superficie de fallos en producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP, etc.) en la información disponible. Se documentan únicamente métricas de rendimiento de inferencia en Jetson Orin Nano Super 8 GB (`SM87`, 8 SMs, `MAXN_SUPER`, `flare run` `0ee77488b`, `--memory-limit 1.0`, 4 pasos, `CmaTotal=16 MiB`):

| Resolucion | Categoria | Tiempo de pared (4 pasos) | VmSwap estable |
|---|---|---:|---:|
| 512x512 | Cuadrada (VAE sin mosaicos) | 6,91 s (6,93 s en frío) | 0 kB |
| 1024x1024 | Cuadrada HD (1,0 MP) | 25,41 s | 0 kB |
| 1536x864 | Escritorio 16:9 HD+ (1,33 MP) | 31,56 s | 0 kB |
| 864x1536 | Movil 9:16 HD+ (1,33 MP) | 31,52 s | 0 kB |

Otras métricas: arranque en frío hasta HTTP 200 en 4,63 s; memoria GPU fija de 5,55 GiB; `MemAvailable` entre 1 086 y 1 135 MiB; `VmRSS` de 6 730 MiB; 0 kB de `VmSwap`; 0 llamadas JIT `nvcc`; throughput GEMM W4A16 de 8,5–9,36 TFLOPS en `ga10b`.

## Requisitos de hardware
- VRAM/unified memory estimada: 5,55 GiB fijos en GPU y `VmRSS` de ~6,73 GiB; requiere un Jetson Orin Nano de 8 GB como mínimo.
- GPUs compatibles: NVIDIA Jetson Orin Nano Super 8 GB (`SM87`/`ga10b`) y AGX Orin de 32/64 GB con JetPack estándar; no se mencionan GPUs de escritorio (RTX 4090, A100, H100).
- Cabe en GPUs de consumo/jetson: sí en Jetson Orin Nano de 8 GB con `CmaTotal=16 MiB` (imagen `jetson-orin-slim` recomendada) y `MAXN_SUPER` a 25 W; en AGX Orin funciona con JetPack estándar.
- Almacenamiento: SSD NVMe local con 4,1 GiB de descarga.
- Despliegue: CLI nativo `flare` (commit `0ee77488b` o posterior con soporte de difusión), servidor HTTP con endpoint `/v1/images/generations`; no aplica vLLM, llama.cpp, Ollama ni TGI (modelo de difusión, runtime propietario).
- Latencia y throughput documentados: 6,91 s a 512x512, 25,41 s a 1024x1024, ~31,5 s a 1,33 MP (4 pasos), con `--max-concurrency 1` y `--gpus 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FLUX.2-klein-4B-Jetson-Flare | ~4B (base) | 512 tokens de texto | Hyperflare Q4_0 alineado (4,1 GiB), grafos CUDA SM87 | Apache-2.0 | Hugging Face (repo FujitsuPolycom) |
| black-forest-labs/FLUX.2-klein-4B | ~4B | 512 tokens de texto | Pesos originales (BF16/FP16) | Apache-2.0 | Hugging Face oficial |
| Otros difusión texto-a-imagen cuantizados (p. ej. FLUX.1-schnell GGUF) | 12B (FLUX.1) | no comparable (prompt sin límite fijo documentado) | GGUF Q4 (llama.cpp) | Apache-2.0 (schnell) | Comunidad |
| Stable Diffusion 3.5 Medium | ~2,5B MMDiT | no disponible | Safetensors, sin cuantización Jetson oficial | Stability Community | Hugging Face |

Nota: la comparación en rendimiento de calidad de imagen no está disponible porque no se han publicado benchmarks en la información proporcionada.

## Limitaciones y advertencias
- La longitud máxima de prompt es de 512 tokens; prompts largos o con muchas instrucciones detalladas se truncarán.
- Solo 4 pasos de muestreo: aunque está destilado, la calidad puede ser inferior a la de configuraciones multi-paso del modelo base; no hay benchmarks que lo verifiquen.
- Idiomas soportados no documentados; no se garantiza el rendimiento con prompts en castellano u otros idiomas.
- Es una exportación cuantizada a Q4_0: probable pérdida de fidelidad de detalle fino en texturas y texto renderizado frente al modelo base en BF16.
- No se documentan sesgos conocidos; al tratarse de un modelo texto-a-imagen generativo, persiste el riesgo de sesgos de los datos originales y de contenido no deseado.
- Licencia Apache-2.0 del modelo base, pero las herramientas de empaquetado (`hyperflare-inference`, `jetson-orin-slim`) tienen sus propias licencias que deben revisarse antes de uso comercial.
- Runtime propietario `flare`: no hay soporte para otros motores; requiere el commit `0ee77488b` o posterior y pasar `@ga10b` explícitamente hasta que llegue la autodetección de GPU Tegra NVML.
- En Orin Nano 8 GB es necesario vaciar cachés de página de Linux antes del lanzamiento (`echo 3 > /proc/sys/vm/drop_caches`) y usar `--memory-limit 1.0`; solo se soporta concurrencia 1 (`C=1`, `TP=1`).
- La model card está truncada en la sección "Scope: P"; pudiera haber acceso a contenido adicional no visible.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación de la comunidad.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/FujitsuPolycom/FLUX.2-klein-4B-Jetson-Flare
- Modelo base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Organización Black Forest Labs: https://huggingface.co/black-forest-labs
- Runtime Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Imagen Jetson Orin Slim: https://github.com/local-inference-lab/jetson-orin-slim
- Perfil del autor: https://huggingface.co/FujitsuPolycom
- Exportación CLI: `ignition-diffusion export flux2-klein-4b-q4-sm87` (incluida en la model card)
