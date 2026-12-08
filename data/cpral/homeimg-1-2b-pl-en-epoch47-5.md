# cpral/HomeIMG-1.2B-PL-EN-epoch47.5

## Resumen

HomeIMG-1.2B-PL-EN-epoch47.5 es un generador de imágenes texto-a-imagen bilingüe (polaco e inglés) desarrollado por el usuario independiente cpral. Se trata de un Diffusion Transformer (DiT) de 1,24 mil millones de parámetros entrenado desde cero en hardware doméstico (8 tarjetas RTX 3090 Ti), que utiliza un denoiser DiT condicionado por un codificador de texto congelado (Poziomka-Baza) a través de un refinador entrenable de 72,1 millones de parámetros.

El modelo emplea flow matching con rectified flow como objetivo de entrenamiento y posiciones RoPE en estilo RPE-2D, lo que le permite mantener cierta coherencia compositiva más allá de su resolución de entrenamiento. Esta versión concreta (epoch47.5) supone el primer lanzamiento de HomeIMG orientado a la generación nativa en 512×512 píxeles: parte de los pesos EMA de epoch47 (entrenado de 64 a 384 px) y continúa el entrenamiento media época adicional en 512 px, exclusivamente sobre el dataset FLUX-Reason.

Su relevancia radica en demostrar que es posible entrenar un generador de imágenes competitivo y bilingüe con recursos de consumo, publicando tanto los pesos como el código de entrenamiento bajo licencia Apache-2.0. Es un caso de estudio útil para investigadores interesados en el entrenamiento de modelos de difusión a pequeña escala y en el soporte nativo del polaco en generación visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) con flow matching (rectified flow); denoiser condicionado por codificador de texto congelado y refinador entrenable |
| Parametros totales | 1.246.802.432 (1,24B); incluye denoiser DiT y refinador de 72,1M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | bf16 en el repositorio; expertos del text encoder en int8; no se documentan otras cuantizaciones (GGUF, FP8, etc.) |
| Idiomas soportados | Polaco (pl) e inglés (en) |
| Licencia | Apache-2.0 para refiner, denoiser y código; text_encoder bajo openmdw-1.1 (Poziomka-Baza); VAE FLUX.2 small decoder Apache-2.0 |
| Formato de pesos | safetensors (librería diffusers, pipeline personalizado AuroraIMG2Pipeline) |

## Arquitectura y entrenamiento

El modelo se compone de un denoiser DiT de 1,24B parámetros que opera sobre representaciones latentes y se condiciona mediante un codificador de texto congelado (Poziomka-Baza, con expertos en int8) a través de un refinador entrenable de 72,1M parámetros. El objetivo de entrenamiento es rectified flow con la formulación `z_t = (1−t)·x + t·ε`, objetivo `ε − x`, pérdida MSE y muestreo de t ~ logit-normal(0, 1), sin desplazamiento de horario y con un 10% de prompts sustituidos por vacío. Las posiciones RoPE siguen el estilo RPE-2D (arxiv:2503.18719): durante el entrenamiento se muestrean de forma aleatoria (32 enteros distintos por eje en el rango 0–63) y en inferencia se distribuyen uniformemente sobre un campo de 64.

El entrenamiento parte de los pesos EMA de epoch47 y continúa media época en 512×512 px sobre el dataset LucasFang/FLUX-Reason-6M, con JPEG originales de 1024 px reducidos en vuelo a 512 px (bicúbico con antialiasing) y codificados con el encoder FLUX.2 en cada tarjeta. Los captionos están al 50% en polaco (cpral/FLUX-Reason-6M-captions-pl, traducciones automáticas de un modelo 2B). Se realizaron 1456 pasos × 2016 = 2,94 millones de muestras en unas 13 horas sobre 8× RTX 3090 Ti en bf16: 7 tarjetas entrenan (micro-lote 6, activation checkpointing selectivo) y la octava calcula el codificador de texto. El optimizador es MuLoCo (7 réplicas promediadas cada 64 pasos) con Muon (CMuon, lr 3e-3, momentum en bf16) y AdamW para el resto.

## Capacidades

- Generación de imágenes texto-a-imagen en resoluciones cuadradas múltiplo de 16, con 512×512 como resolución nativa de entrenamiento.
- Comprensión de prompts en polaco e inglés de forma nativa y bilingüe.
- Composición de escenas razonablemente coherente hasta 768 px e incluso 1024 px (extrapolación), aunque con artefactos.
- Generación de estilos variados: fotografía, acuarela, ilustración y escenas imaginativas.
- Control de la generación mediante `num_inference_steps`, `guidance_scale`, `generator` (semilla) y `resolution`.
- Integración con la librería diffusers mediante pipeline personalizado (`AuroraIMG2Pipeline`) con `trust_remote_code=True`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo: es exclusivamente un modelo de imagen.

## Casos de uso

- Generación de ilustraciones para aplicaciones móviles: el autor publica builds de Nightmare Mobile para HomeIMG, de modo que el modelo puede ejecutarse en Android para generar imágenes a partir de prompts en polaco o inglés, aprovechando su tamaño contenido (1,24B) y su resolución nativa de 512 px.
- Creación de contenido para blogs y redes en polaco: al comprender prompts nativos en polaco, permite a redactores no angloparlantes generar imágenes sin traducir previamente, algo poco habitual en modelos abiertos de este tamaño.
- Prototipado rápido de conceptos visuales: con 50 pasos Euler, CFG 3,0 y pesos EMA, se obtienen imágenes nítidas y detalladas en 512 px, adecuadas para maquetas y pruebas de concepto antes de encargar arte final.
- Investigación sobre entrenamiento de difusión a pequeña escala: el repositorio incluye el código de entrenamiento (`train_pp.py`, `prepare_images.py`), lo que permite reproducir o extender el pipeline con MuLoCo/Muon en hardware de consumo.
- Experimentación con posiciones RPE-2D: al emplear RoPE en estilo RPE-2D, el modelo sirve para estudiar la extrapolación de resolución en DiT, comparando calidad a 384, 512, 768 y 1024 px.
- Generación bilingüe en pipelines de contenido: integrable en scripts Python con diffusers para producir lotes de imágenes a partir de listas de prompts en inglés y polaco, con semilla fija para reproducibilidad.
- Docencia y demostraciones: su licencia Apache-2.0 y su tamaño permiten desplegarlo en laboratorios con una sola GPU de 24 GB para enseñar fundamentos de flow matching y DiT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, etc.) en la información disponible. El autor reporta únicamente métricas internas de validación:

| Metrica | Valor |
|---|---|
| EMA val/loss a 512 px (velocity MSE, 4096 imágenes) | 0,5546 |
| val/loss aesthetics-part01 | 0,602 |
| val/loss aesthetics-part02 | 0,573 |
| val/loss imaginative | 0,617 |
| val/loss text | 0,426 |
| FD-DINOv2 | No medido |

El autor advierte que estas cifras no son comparables con val/loss de otras resoluciones. La evaluación cualitativa de las rejillas de imágenes indica resultados nítidos y fieles al prompt a 512 px, buenos a 384 px, composiciones coherentes con extremidades redundantes y posterización a 768 px, y posterización más acusada con extremidades y cabezas duplicadas a 1024 px.

## Requisitos de hardware

- VRAM estimada: 10–12 GB para inferencia a 512 px en bf16; más VRAM a 1024 px.
- GPU recomendadas: RTX 3090 Ti (usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 12 GB de VRAM para 512 px.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080, RTX 4090).
- Opciones de despliegue: diffusers con `DiffusionPipeline.from_pretrained(..., custom_pipeline=REPO, trust_remote_code=True)`; requiere diffusers con `AutoencoderKLFlux2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo). Existe una build para Android (Nightmare Mobile para HomeIMG).
- Latencia y throughput: no disponibles para inferencia; en entrenamiento se reportan 60–68 imágenes/s con 8× RTX 3090 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HomeIMG-1.2B-PL-EN-epoch47.5 | 1,24B | 512 px nativo (384–768 útil, 1024 con artefactos) | pl, en | Apache-2.0 (text_encoder openmdw-1.1) | Hugging Face, diffusers |
| SDXL | ~2,6B (UNet) + text encoders | 1024 px nativo | principalmente en | openrail++ | Hugging Face, diffusers |
| FLUX.1 [schnell] | ~12B | 1024 px nativo | en (multilingüe limitado) | Apache-2.0 | Hugging Face, diffusers |
| SD 1.5 | ~0,86B | 512 px nativo | en | CreativeML OpenRAIL-M | Hugging Face, diffusers |

No se dispone de datos de benchmarks comparativos publicados en la información proporcionada que permitan contrastar rendimiento numérico con estas alternativas. La comparativa se limita a parámetros, resolución, idiomas y licencia.

## Limitaciones y advertencias

- Por encima de 512 px aparecen extremidades y cabezas redundantes, así como posterización (bandas planas de color en superficies lisas como cielo, nieve o sol); es extrapolación, ya que el modelo no entrenó en esas resoluciones.
- El texto renderizado dentro de las imágenes suele ser ilegible (bełkot).
- Las caras y las figuras pequeñas pueden aparecer distorsionadas.
- Los captionos en polaco son traducciones automáticas de un modelo de 2B, lo que introduce ruido y posibles sesgos de traducción.
- Los datos de entrenamiento son imágenes sintéticas de FLUX, por lo que el modelo hereda los sesgos y el estilo de esa distribución.
- Licencia: el denoiser, el refinador y el código son Apache-2.0, pero `text_encoder/` incluye pesos de Poziomka-Baza bajo openmdw-1.1, con condiciones propias que deben revisarse para uso comercial. El VAE es FLUX.2 small decoder de Black Forest Labs (Apache-2.0, sin modificaciones). Los datasets tienen sus propios términos.
- Riesgo de alucinación visual: el modelo puede generar elementos no solicitados en el prompt, especialmente en resoluciones fuera de entrenamiento.
- El pipeline requiere `trust_remote_code=True` y un pipeline personalizado, lo que implica ejecutar código del autor; conviene auditar el repositorio antes de usarlo en producción.
- No se documentan capacidades de edición de imagen, inpainting, ControlNet ni img2img; el uso previsto es exclusivamente texto-a-imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47.5
- Modelo base epoch47: https://huggingface.co/cpral/HomeIMG-1.2B-PL-EN-epoch47
- Codificador de texto Poziomka-Baza: https://huggingface.co/cpral/Poziomka-Baza-2026-09-05
- Dataset FLUX-Reason-6M: https://huggingface.co/datasets/LucasFang/FLUX-Reason-6M
- Dataset de captionos en polaco: https://huggingface.co/datasets/cpral/FLUX-Reason-6M-captions-pl
- Paper RPE-2D: https://arxiv.org/abs/2503.18719
- Código de entrenamiento: https://github.com/adamo1139/trenowanie_generatora_obrazkow
- Aplicación Android Nightmare Mobile para HomeIMG: https://github.com/adamo1139/nightmare-mobile-HomeIMG/releases
