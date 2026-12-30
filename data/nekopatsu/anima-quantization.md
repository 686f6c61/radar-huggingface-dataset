# NekoPatsu/Anima-Quantization

## Resumen

Anima-Quantization es una colección de cuantizaciones de precisión mixta del modelo de generación de imágenes Anima (desarrollado por circlestone-labs), publicada por el usuario NekoPatsu. El repositorio no contiene un modelo original, sino versiones comprimidas y calibradas de los checkpoints oficiales de Anima (Base V1.0, Aesthetic V1.1 y Turbo V1.2b, de 2.000 millones de parámetros) y de la versión no oficial Anima 2.9B Preview V1, pensadas para ejecutarse en GPUs de consumo con ComfyUI y Forge-Neo.

El problema que resuelve es el coste de memoria de los modelos de difusión de texto a imagen: mediante una combinación de rotación Hadamard (ConvRot-256), GPTQ calibrado sobre activaciones y asignación dinámica de precisión por sensibilidad, los ficheros reducen el peso de los checkpoints a entre el 38 % y el 65 % del tamaño en BF16, con cuatro niveles (quality, balanced, compact y fast) que permiten elegir la relación calidad-velocidad según la VRAM disponible.

Ahora es relevante porque el repositorio incorpora además una edición EXL3 Trellis para Forge-Neo (ficheros de 1,45 GiB y 2,05 GiB) y detalla métricas de fidelidad PSNR/dB por semilla, además de incluir módulos de carga sin compilación y bypass de LoRA para checkpoints cuantizados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo de difusión texto a imagen para ComfyUI y Forge-Neo |
| Parámetros totales | 2B (Base V1.0, Aesthetic V1.1, Turbo V1.2b) y 2.9B (Preview V1) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo texto a imagen) |
| Tipos de cuantización | INT8 GPTQ con rotación ConvRot-256, W6A8, W5A8, W4A8, W4A4, precisión mixta BF16 + INT8, y EXL3 Trellis (EXL3 compact) |
| Idiomas soportados | No disponibles (el encoder de texto Qwen3 0.6B a 4B es multilingüe, según los ficheros auxiliares referenciados) |
| Licencia | No disponible |
| Formato de pesos | safetensors (layouts nativos de comfy-kitchen; edición EXL3 compatible con Forge-Neo) |

## Arquitectura y entrenamiento

El modelo base es Anima, un difusor de 2.000 millones de parámetros (o 2.900 millones en la variante Preview) con cadena de texto a imagen que emplea un codificador de texto (Qwen3 0.6B base, con puente opcional a 4B) y el VAE Qwen Image. Sobre esa base, NekoPatsu construye cuantizaciones posteriores al entrenamiento con tres componentes propios: rotación de Hadamard ConvRot-256 sobre las capas lineales para aplanar valores atípicos, GPTQ con calibración sobre activaciones (denominado SafeD008), y una asignación dinámica de precisión guiada por un análisis de sensibilidad extremo a extremo que decide qué capas quedan en BF16, INT8, W6A8, W5A8, W4A8 o W4A4.

Los niveles resultantes se empaquetan en layout nativo de `comfy-kitchen` (>= 0.2.43) sin necesidad de nodos o plugins extra. El nivel `int-quality` mantiene BF16 más ConvRot-GPTQ INT8 (ninguna capa por debajo de 8 bits, con aproximadamente 2,52 GiB para 2B y 3,45 GiB para 2.9B, es decir, menos del 65 % de BF16). `int-balanced` usa BF16 + INT8 + W6A8 con grupo 64 (sin 4/5 bits) y multiplica el tamaño de BF16 por menos del 50 % (1,94 GiB / 2,71 GiB). `int-compact` usa W4A8 con grupo 32 y W5/W6A8 con grupo 64 más anchors BF16 (1,47–1,55 GiB para 2B, 2,06 GiB para 2.9B, un 38–40 % de BF16). `int-fast` usa BF16 + INT8 + ConvRot-W4A4 con Tensor Cores ternarios. La edición EXL3 Trellis, orientada a Forge-Neo, añade ficheros Compact de 1,45 GiB (Turbo V1.2b) y 2,05 GiB (2.9B), con afinidad de tamaño a `int-compact` y fidelidad equivalente a `int-quality` según los datos del autor.

## Capacidades

- Generación texto a imagen: creación de imágenes a partir de prompts de texto, con variantes base, estética (Aesthetic) y rápida (Turbo).
- Soporte de cuantización amplio: INT8 GPTQ, W6A8, W5A8, W4A8, W4A4 y EXL3 Trellis, con calibración de activaciones específica por nivel.
- Integración nativa en ComfyUI mediante `Load Diffusion Model` (weight_dtype default) y `Shift = 3.0`, con `comfy-kitchen >= 0.2.43`.
- Integración en Forge-Neo, incluido el plugin `sd-forge-neo-EXL-Loader` para EXL3 Trellis y la extensión `sd-forge-neo-BetterLoRAforQuantized` con bypass automático de LoRA.
- Compatibilidad con LoRA en checkpoints cuantizados sin truncamiento BF16 ni pérdida sub-LSB, según el fabricante.
- Control de espacio de trabajo INT8 por bloques (variable `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N`) para ajustar el pico de VRAM.
- Requiere ficheros auxiliares: `qwen_3_06b_base.safetensors` (o el puente 0.6B a 4B de NekoPatsu) y `qwen_image_vae.safetensors` (o el decodificador PixelDecoder de NekoPatsu).
- No hay soporte declarado para tool calling, agentes, audio ni razonamiento de tipo LLM; la ficha se refiere a un modelo texto a imagen.

## Casos de uso

- Generación de imágenes en equipos de consumo con 6–8 GB de VRAM: los niveles `int-balanced` (1,94 GiB en 2B) o `int-compact` (1,47–1,55 GiB) más las variables de chunk permiten ejecutar el checkpooint completo en GPUs de gama media sin degradar el pipeline.
- Servicios de creación de imágenes en producción con ComfyUI: usar `int-balanced` como opción diaria y `int-quality` en modos de calidad, con Shift 3.0 y el nodo `Load Diffusion Model`, manteniendo un layout compatible con el ecosistema ComfyUI.
- Prototipado rápido en Forge-Neo con la edición EXL3 Trellis: los ficheros de 1,45 GiB (Turbo) y 2,05 GiB (2.9B) permiten iterar con prompts y semillas sobre una fidelidad cercana a `int-quality` y un tamaño de `int-compact`, según el autor.
- Integración de LoRA de personajes en checkpoints cuantizados: con `sd-forge-neo-BetterLoRAforQuantized` y el modo `Automatic (Bypassed LoRA)` en Forge-Neo, o `Load LoRA (Bypass, Model Only)` en ComfyUI, se mantienen posiciones estilísticas y de personaje sin la pérdida de velocidad del LoRA fp16 estándar.
- Evaluación de calidad de cuantización en pipelines de investigación: los valores de PSNR/dB por semilla y por nivel (`int-quality` 22,2–24,3 dB en 2B, `int-balanced` 20,82–21,20 dB, `int-compact` 18,93–20,04 dB, EXL3 Turbo 22,14–22,24 dB) permiten comparar configuraciones objetivamente antes de desplegar.
- Generación rápida de lotes para prototipos o videojuegos: el nivel `int-fast` (W4A4) reduce la latencia hasta un 31 % en el 2.9B según el autor y está pensado para volúmenes altos donde prima el tiempo sobre la fidelidad.
- Despliegue empaquetado sin dependencias extra: la falta de necesidad de bitsandbytes ni de plugin de compresión Reduce el coste de mantenimiento en entornos contenerizados de ComfyUI, siempre que se fije `comfy-kitchen >= 0.2.43`.

## Benchmarks y rendimiento

| Modelo / nivel | Tamaño | Métrica de fidelidad (PSNR, dB) | Notas |
|---|---|---|---|
| Anima Base 2B `int-quality` | ~2,52 GiB | 22,2–24,3 dB | Coincide o supera FP16 según el autor |
| Anima Base 2B `int-balanced` | ~1,94 GiB | 20,82–21,20 dB | Sin W4A4 |
| Anima Base 2B `int-compact` | ~1,55 GiB | 18,93 dB (Unseen 19,64 dB) | Sin 3 bits ni W4A4 |
| Anima Aesthetic V1.1 `int-compact` | ~1,55 GiB | Unseen 18,99 dB; suelo mínimo 16,28 dB | Mejora de +6,22 dB en peor caso frente a referencia no detallada |
| Anima Turbo V1.2b `int-compact` | ~1,47 GiB | 20,04 dB | |
| EXL3 Turbo V1.2b Compact | 1,45 GiB | 22,14–22,24 dB (suelo 16,86–17,65 dB) | 20 semillas |
| Anima 2.9B Preview V1 `int-quality` | ~3,45 GiB | 23,55 dB / MAE 7,45 | |
| Anima 2.9B Preview V1 `int-balanced` | ~2,71 GiB | 21,94 dB; Unseen 23,40 dB | |
| Anima 2.9B Preview V1 `int-compact` | ~2,06 GiB | 19,30 dB; Unseen 20,39 dB; mínimo 16,28 dB | |
| EXL3 2.9B Preview V1 Compact | 2,05 GiB | 22,22–22,74 dB; V4 32,40–32,41 | 10 semillas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la información disponible; las métricas anteriores son las reportadas por el autor de la cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia (indicativa, según tamaño de fichero más el espacio de trabajo INT8): alrededor de 2,5–3,5 GB para `int-quality` 2B, 2–2,8 GB para `int-balanced` 2B, 1,5–2,1 GB para `int-compact` 2B y aproximadamente 2,1–3,5 GB para las variantes 2.9B; a esto hay que sumar el encoder de texto Qwen3 y el VAE.
- GPU recomendadas: NVIDIA CUDA, RTX 20-series (Turing) o más reciente. No hay soporte declarado para CPU, MPS o XPU en los kernels INT8/INT4.
- Cabe en GPU de consumo de facto: en tarjetas de 6–8 GB se recomiendan `int-balanced`, `int-compact` o los EXL3 Compact; el ajuste `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024` (o 2048) reduce el pico de VRAM del espacio de trabajo hasta unos 100 MB.
- Opciones de despliegue: ComfyUI (nativo con `comfy-kitchen >= 0.2.43`, nodo `Load Diffusion Model`), Forge-Neo (incluido el plugin `sd-forge-neo-EXL-Loader` para EXL3), y `comfy-kitchen` como dependencia base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor indica hasta un 31 % menos de latencia en `int-fast` para el 2.9B; no se publican cifras de imágenes por segundo ni tiempos por paso en el hardware concreto.
- Ficheros auxiliares obligatorios: `qwen_3_06b_base.safetensors` o el puente Qwen3-0.6B-to-4B, y `qwen_image_vae.safetensors` o QwenVAE-to-PixelDecoder.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño de pesos | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima-Quantization (este repositorio) | 2B y 2.9B | 1,45–3,45 GiB según nivel | INT8 GPTQ ConvRot, W4A8/W5A8/W6A8, W4A4, EXL3 Trellis | No disponible | Hugging Face (NekoPatsu/Anima-Quantization) |
| circleestone-labs/Anima (modelo base) | 2B / 2.9B | BF16 sin cuantizar | No aplica | No disponible | Hugging Face (modelo base del pipeline) |
| QwenVAE-to-PixelDecoder / Qwen3-0.6B-to-4B | No aplican (VAE y encoder) | No disponible | — | No disponible | Hugging Face (NekoPatsu) |
| Otras cuantizaciones SVDQ / GGUF / FP8 de Anima | No disponible | No disponible | SVDQ r128, GGUF, FP8 | No disponible | No verificadas en la información |

No se dispone de cifras comparables de FID, CLIP score o latencia de terceros para establecer una comparativa cuantitativa; el autor afirma que `int-compact` supera a SVDQ r128 y que `int-quality` iguala o supera FP16.

## Limitaciones y advertencias

- Licencia no declarada en la model card: antes de uso comercial es necesario confirmar los términos del modelo base circlestone-labs/Anima y del repositorio.
- Los kernels INT8/INT4 solo funcionan en GPU NVIDIA CUDA (Turing o posterior); CPU, MPS y XPU no son compatibles.
- Requiere `comfy-kitchen >= 0.2.43` y ficheros auxiliares oficiales (encoder de texto y VAE); sin ellos el pipeline no arranca.
- Los valores de fidelidad (PSNR en dB) son autoinformados por el autor con 10 o 20 semillas, sin comparación independiente con FID o CLIP score; deben tratarse como orientativos.
- El nivel `int-fast` usa W4A4 y, por tanto, presenta mayor degradación visual que los demás; no se recomienda para produccion final.
- La variante Anima 2.9B Preview V1 es no oficial y sus pesos no proceden de un lanzamiento estable de circlestone-labs.
- El uso de LoRA con checkpoints cuantizados requiere seguir el bypass específico (Forge-Neo o nodo `Load LoRA (Bypass, Model Only)` de ComfyUI); el LoRA fp16 estándar introduce pérdida sub-LSB y puede ralentizar 1,7 veces según el autor.
- En ComfyUI hay que dejar `weight_dtype = default` y no forzar fp8 ni fp16; hacerlo puede degradar o romper la carga del checkpoint cuantizado.
- El repositorio ocupa 65,9 GB en total, aunque cada fichero individual ocupa entre 1,45 y 3,45 GiB; hay que descargar solo el nivel y variante deseados.
- No se documentan sesgos, idiomas de prompt soportados ni riesgos de alucinación específicos; se heredan los del modelo base Anima y el encoder Qwen3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Anima-Quantization
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Plugin EXL3 para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Extensión de bypass de LoRA para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Puente de encoder de texto Qwen3 0.6B a 4B: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Decodificador QwenVAE a PixelDecoder: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- README en chino: ./README_zh.md (referenciado desde la model card)
- Ficheros V1 archivados: ./Old_V1 (ruta relativa dentro del repositorio)
