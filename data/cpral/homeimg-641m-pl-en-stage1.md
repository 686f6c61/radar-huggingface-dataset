# cpral/HomeIMG-641M-PL-EN-stage1

## Resumen

HomeIMG-641M-PL-EN-stage1 es un modelo de generación de imágenes texto-a-imagen de 641 millones de parámetros desarrollado por el usuario independiente cpral. Se trata de la primera versión bilingüe (polaco-inglés) de la familia HomeIMG, un proyecto que entrena generadores de imágenes de resolución 256×256 desde cero sobre hardware doméstico (8 tarjetas RTX 3090 Ti). El modelo combina un denoiser DiT con un text encoder basado en un modelo de lenguaje MoE polaco-inglés de 4B parámetros, Poziomka-Baza, más un refiner de 72,1M entrenado específicamente para este propósito.

La relevancia de este lanzamiento radica en su enfoque: demuestra que es posible construir un pipeline texto-a-imagen bilingüe funcional con recursos limitados, reutilizando un modelo de lenguaje como codificador de texto en lugar de un CLIP o T5 convencional. El modelo está diseñado para generar imágenes de 256×256 píxeles y está pensado para su uso en aplicaciones móviles (existe una app Android, Nightmare Mobile).

Este repositorio corresponde al **etapa 1 de 2** del entrenamiento bilingüe: solo se entrenó el refiner mientras el denoiser permaneció congelado. El objetivo era que el refiner aprendiera a traducir prompts polacos y ingleses al "lenguaje" que el denoiser ya conocía de la versión anterior (Slayer149). La etapa 2 entrenará el modelo completo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con text encoder MoE y refiner transformer |
| Parámetros totales | 641.104.896 (denoiser) + 72,1M (refiner) + ~450M activos del text encoder MoE |
| Parámetros activos | ~450M del text encoder (8 de 32 expertos activos por token, de 128 totales) |
| Longitud de contexto | Hasta 255 tokens de prompt |
| Tipos de cuantización | Ekspertos del text encoder en int8 (escala por experto y columna, multiplicaciones en bf16); resto en bf16 |
| Idiomas soportados | Polaco (pl), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (diffusers), custom_code |

## Arquitectura y entrenamiento

El modelo se compone de tres bloques principales. El **denoiser** (641,1M) es un Diffusion Transformer (DiT) con 6 bloques de anchura 2560, 20 cabezas de atención, activación SwiGLU de 6912 y cross-attention hacia el texto con anchura 1280. En esta etapa permaneció congelado, usando los pesos EMA del paso 86.997 del entrenamiento de HomeIMG-641M-epoch15. El **text encoder** es Poziomka-Baza, un modelo de lenguaje MoE basado en BailingMoeV2 con 16 capas de anchura 2048 y 128 expertos, del cual se activan 8 de 32 expertos por token (~450M parámetros activos en lugar de ~1,16B). Sus pesos de expertos se almacenan en int8 (4,2 GB en lugar de 7,7 GB). Se utiliza la salida de la última capa como características de texto. El **refiner** (72,1M), entrenado desde cero en esta etapa, es una proyección 2048→1280 seguida de 4 bloques transformer bidireccionales (anchura 1280, 20 cabezas q / 5 kv, RoPE 1D, SwiGLU 3456) con RMSNorm y un prompt vacío aprendido para CFG. El **decoder** es el FLUX.2 small decoder congelado, con latentes de 128×16×16.

El entrenamiento de esta etapa utilizó el dataset QLNI/FLUX-Reason-6M-flux2-latents (5,88 millones de imágenes). Para cada imagen se seleccionó un caption aleatorio, en el 50% de los casos traducido al polaco mediante Index-Translate-2B (las traducciones defectuosas, ~0,3%, se sustituyeron por el original inglés). Se realizó 1 época con 5.743 pasos × 1024 = 5,88 millones de muestras (~2,9 millones de prompts polacos). El objetivo fue rectified flow con un 10% de prompts sustituidos por vacío. Solo se entrenó el refiner, usando MuLoCo (promediado de 8 réplicas cada 64 pasos), Muon (CMuon) con lr 3e-3 y AdamW para el resto, sin REPA. El entrenamiento se ejecutó en 8× RTX 3090 Ti a ~650 imágenes/s durante ~2,5 horas.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 píxeles.
- Soporte bilingüe de prompts: polaco e inglés, con el mismo pipeline.
- Generación de escenas fotorrealistas, arte digital, acuarela, ilustración y composiciones con texto (por ejemplo, letreros con la palabra "OPEN").
- Control de generación mediante CFG (guidance scale) y pasos de inferencia configurables (50 pasos de Euler, CFG 3,0 en los ejemplos).
- Reproducibilidad mediante semilla (seed) en el generador de torch.
- Integración con la librería diffusers mediante `DiffusionPipeline` con `custom_pipeline` y `trust_remote_code=True`.
- Uso en aplicación móvil Android (Nightmare Mobile para HomeIMG).
- No se ha documentado soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- **Generación de imágenes para aplicaciones móviles**: el modelo está empaquetado en el repositorio completo (incluye text encoder y tokenizer) y requiere ~8 GB de VRAM, lo que permite desplegarlo en la app Android Nightmare Mobile para generar imágenes 256×256 en el dispositivo o en un servidor doméstico.
- **Prototipado rápido de pipelines texto-a-imagen bilingües**: al soportar polaco e inglés con el mismo modelo, sirve para experimentar con generación de imágenes en entornos donde el polaco es el idioma principal, sin necesidad de un modelo separado por idioma.
- **Investigación en codificadores de texto alternativos**: el uso de un modelo de lenguaje MoE (Poziomka-Baza) en lugar de CLIP/T5 lo convierte en una plataforma para estudiar cómo afecta el text encoder a la calidad de generación en modelos de difusión pequeños.
- **Educación y experimentación con difusión desde cero**: el proyecto documenta el entrenamiento completo (1 época, 5.743 pasos, 8 GPUs domésticas) y publica el código en GitHub, lo que permite reproducir y estudiar el proceso de entrenamiento de un generador de imágenes a pequeña escala.
- **Generación de imágenes de bajo coste en hardware consumer**: con ~8 GB de VRAM, el modelo puede ejecutarse en GPUs de consumo (por ejemplo, RTX 3090 Ti, RTX 4090) para generar imágenes de 256×256 en aplicaciones de demostración o entornos con recursos limitados.
- **Creación de contenido visual para blogs o redes**: aunque limitado a 256×256, el modelo puede generar ilustraciones, escenas y composiciones (por ejemplo, "rudy kot śpiący na parapecie, fotografia") para uso editorial rápido y con licencia Apache 2.0.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son de validación (velocity MSE en un conjunto reservado con captions en inglés, ruido y t fijos, misma evaluación que en los logs de entrenamiento). Menos es mejor:

| Modelo | Text encoder | val/loss |
|---|---|---|
| HomeIMG-641M-epoch15 (EMA, punto de partida) | Slayer149 + refiner 35,7M | 0,6304 |
| HomeIMG-641M-PL-EN-stage1 (EMA) | Poziomka-Baza + refiner 72,1M | 0,6316 |

La métrica FD-DINOv2 se medirá después de la etapa 2. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo de generación de imágenes y no de lenguaje.

## Requisitos de hardware

- **VRAM estimada para inferencia**: ~8 GB (según la model card).
- **GPU recomendadas**: RTX 3090 Ti (usada en el entrenamiento), RTX 4090, A100, H100. Cabe en GPUs de consumo con al menos 8 GB de VRAM.
- **Opciones de despliegue**: diffusers con `DiffusionPipeline` y `custom_pipeline`, `trust_remote_code=True`; requiere `AutoencoderKLFlux2` de diffusers. También se usa en la app Android Nightmare Mobile.
- **Latencia y throughput**: no disponibles en la información proporcionada. El entrenamiento reportó ~650 imágenes/s en 8× RTX 3090 Ti, pero no se especifican cifras de inferencia.
- **Almacenamiento**: el repositorio ocupa 7,7 GB; el text encoder en int8 ocupa 4,1 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Se puede comparar estructuralmente con la versión anterior de la misma familia:

| Modelo | Parámetros denoiser | Text encoder | Refiner | Idiomas | Licencia |
|---|---|---|---|---|---|
| HomeIMG-641M-epoch15 | 641M | Slayer149 + refiner 35,7M | 35,7M | Inglés (implícito) | Apache 2.0 |
| HomeIMG-641M-PL-EN-stage1 | 641M (congelado) | Poziomka-Baza + refiner 72,1M | 72,1M | Polaco, inglés | Apache 2.0 |

No se conocen modelos comparables de la misma categoría (generación texto-a-imagen bilingüe polaco-inglés de 641M) en la información disponible.

## Limitaciones y advertencias

- **Resolución limitada**: el modelo genera imágenes de 256×256 píxeles, insuficiente para la mayoría de aplicaciones de producción que requieren mayor resolución.
- **Etapa 1 de 2**: solo se entrenó el refiner; el denoiser está congelado y el rendimiento global puede mejorar en la etapa 2. La métrica FD-DINOv2 aún no se ha medido.
- **Idiomas limitados**: solo polaco e inglés; no se ha documentado soporte para otros idiomas.
- **Contexto de prompt corto**: máximo 255 tokens, lo que limita la complejidad de las descripciones.
- **Riesgo de alucinación visual**: como todo modelo generativo, puede producir imágenes incoherentes o inexactas respecto al prompt, especialmente en composiciones complejas o con texto.
- **Sesgos**: no se documentan sesgos específicos, pero al entrenarse sobre FLUX-Reason-6M (dataset de imágenes y captions), puede heredar sesgos de representación del dataset original y de las traducciones automáticas al polaco.
- **Licencia Apache 2.0**: permite uso comercial, pero el modelo base Poziomka-Baza y el decoder FLUX.2 tienen sus propias licencias que deben verificarse; la model card no detalla restricciones adicionales.
- **Dependencia de código personalizado**: requiere `trust_remote_code=True` y versiones específicas de diffusers con `AutoencoderKLFlux2`, lo que puede complicar el despliegue en entornos controlados.
- **Madurez**: modelo con pocas descargas (46) y likes (2), publicado en noviembre de 2026; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-641M-PL-EN-stage1
- Modelo base (Poziomka-Baza): https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Versión anterior (HomeIMG-641M-epoch15): https://huggingface.co/cpral/HomeIMG-641M-epoch15
- Dataset de latentes: https://huggingface.co/datasets/QLNI/FLUX-Reason-6M-flux2-latents
- Dataset de captions en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- App Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
