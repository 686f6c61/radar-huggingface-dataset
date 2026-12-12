# AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2` es un checkpoint de investigación de generación de imágenes reales (texto a imagen) publicado por el autor AbstractPhil dentro del catálogo geofractal de AbstractEyes. El modelo se presenta como parte del "Flagship Showdown" (referencia C003) sobre el conjunto de datos ffhq256, con imágenes RGB de 256×256 píxeles. A pesar del sufijo "2b" en el nombre, los pesos reales en safetensors suman 86.015.520 parámetros, muy lejos de los dos mil millones.

La arquitectura es un `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas de atención, que combina rectified flow con un VAE de FLUX.2 (latentes 32×32×32 con parches 2×2 que producen 256 tokens de 128 dimensiones) y un codificador de texto Qwen3.5-2B con un LoRA específico. Incorpora innovaciones como RoPE axial 2D con proporciones irracionales áureas, atención híbrida alternada (chordal y softmax) y cross-attention rotatoria denominada FIND.

El modelo es relevante como artefacto de investigación para estudiar técnicas de flow matching, especialización zero-born con abstención KL y arquitecturas DiT experimentales, no como un modelo de producción para generación de imágenes de propósito general. Su licencia MIT y su empaquetado con `trust_remote_code=True` facilitan la reproducibilidad de los experimentos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (transformer DiT con rectified flow), 12 capas, d=512, h=8 |
| Parámetros totales | 86.015.520 (trunk: 73.408.016) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto vía Qwen3.5-2B + LoRA, cond_dim=2048) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, `custom_code`) |

## Arquitectura y entrenamiento

El trunk `UnifiedFlowDiT` consta de 12 capas con dimensión 512 y 8 cabezas, e implementa un esquema de rectified flow sobre latentes del VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2, 256 tokens de 128 dimensiones). Emplea RoPE axial 2D con proporciones irracionales áureas (`GoldenIrrational`) y atención híbrida alternada entre variantes chordal y softmax (`Golden_HybridChordal`). La cross-attention rotatoria `FIND` se aplica en las capas [1, 3, 5, 7, 9, 11]. El condicionamiento textual proviene de `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (cond_dim=2048).

El entrenamiento se realizó durante 10.000 pasos (4.262,8 s de tiempo de pared) con el optimizador `F12` Scoped Matrix AdamW (weight decay 0,1 en transporte/readout y 0,0 en normas, sesgos y puertas), EMA `pHEMA (g=8)` y GEMMs en bf16 con logits de atención estrictamente en fp32. La etapa 2 introduce un especialista "zero-born" E10 para fotografía real (gafas) con abstención Flow-KL, congelando el trunk. El muestreo de referencia usa un sampler Midpoint de 25 pasos.

## Capacidades

- Generación de imágenes fotorrealistas de 256×256 píxeles condicionadas por texto (dataset ffhq256).
- Decodificación de latentes mediante `AutoencoderKLFlux2` del VAE de FLUX.2-klein-4B.
- Muestreo con classifier-free guidance (CFG) configurable (evaluado a CFG=1.0 y CFG=3.0).
- Especialización zero-born para un dominio concreto (gafas) con abstención KL para limitar la deriva fuera de dominio.
- Carga nativa mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.
- No se documenta un modo de razonamiento explícito más allá del LoRA "think" del codificador de texto.

## Casos de uso

- Investigación en flow matching: reproducir el pipeline de rectified flow con sampler Midpoint de 25 pasos para estudiar la dinámica de transporte y la calidad de las muestras.
- Estudio de atención híbrida: comparar el efecto de la alternancia chordal/softmax y de la cross-attention rotatoria FIND frente a atención estándar en tareas de síntesis de imagen.
- Evaluación de especialización zero-born: analizar cómo un especialista congelado sobre el trunk mejora la métrica en dominio (v_MSE 0,85602 → 0,85589) sin degradar el rendimiento general.
- Investigación sobre abstención KL: medir la reducción de deriva fuera de dominio (0,000159 frente a 0,00228, 14,34× menor) en escenarios de especialización con datos limitados.
- Reproducción de benchmarks controlados: usar el checkpoint como referencia para replicar FID, KID y CLIP Score sobre ffhq256 con CFG fijo.
- Docencia y divulgación: ilustrar arquitecturas DiT experimentales con un checkpoint pequeño (86 M de parámetros) que cabe en hardware modesto.
- Prototipado de pipelines texto-a-imagen a baja resolución: integrar el modelo en un script de inferencia para generar caras de 256×256 en entornos de investigación.

## Benchmarks y rendimiento

Resultados medidos por el autor con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Métrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE ↓ | 0,89149 |
| FID (CFG=1.0) ↓ | 84,466 |
| FID (CFG=3.0) ↓ | 81,932 |
| KID (CFG=3.0) ↓ | 0,00775 |
| CLIP Score (CFG=1.0) ↑ | 21,413 |
| CLIP Score (CFG=3.0) ↑ | 24,68 |
| Caption Grounding (own - shuffled, CFG=3.0) ↑ | 0,1145 |
| Pasos de entrenamiento / tiempo de pared | 10.000 / 4.262,8 s |

Especialista E10 (etapa 2, trunk congelado):

| Métrica | Con abstención Flow-KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Error máximo en zero-birth | 0,0 | 0,0 |
| Error máximo con toggle-off (scale=0) | 0,0 | 0,0 |
| v_MSE en dominio (trunk → especialista) ↓ | 0,85602 → 0,85589 | 0,85602 → 0,85738 |
| Deriva MSE fuera de dominio ↓ | 0,000159 (14,34× menor) | 0,00228 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk de 86 M de parámetros ocupa aproximadamente 0,17 GB en bf16/fp16 y unos 0,35 GB en fp32, pero hay que sumar el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B, que dominan el consumo (varios GB en total).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para cargar el VAE y el codificador de texto; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores, siempre que se gestione la carga del VAE y del text encoder.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (es un modelo de difusión, no un LLM).
- Latencia y throughput: no disponibles; el muestreo de referencia usa 25 pasos Midpoint con CFG=3.0.

## Comparativa con modelos similares

No se dispone de comparaciones directas publicadas en la información proporcionada. Por categoría (DiT de texto a imagen a baja resolución), los candidatos habituales serían DiT original, PixArt-α o modelos basados en rectified flow, pero no se han encontrado datos de rendimiento comparables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unified-flow-dit-ffhq256-lucia-2b-v1.2 | 86 M (trunk 73,4 M) | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El nombre incluye "2b" pero los pesos reales son de 86 M de parámetros; conviene no asumir la escala indicada por el identificador.
- Modelo de investigación: entrenado solo sobre ffhq256 (caras de 256×256), por lo que la generalización a otros dominios es muy limitada.
- Riesgo de alucinación y de artefactos visuales propio de un modelo pequeño con FID en torno a 82.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; auditar antes de usar en producción.
- No se documentan sesgos, idiomas soportados ni evaluación de seguridad; el dataset ffhq tiene sesgos demográficos conocidos.
- La licencia MIT permite uso comercial, pero la ausencia de evaluación de robustez y la naturaleza experimental desaconsejan su uso en producción sin validación adicional.
- El especialista E10 está limitado al dominio "gafas"; fuera de él depende de la abstención KL, que no elimina por completo la deriva.
- No hay soporte documentado para cuantización, despliegue en servidores de inferencia estándar ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2
- Repositorio del código fuente: https://github.com/AbstractEyes/geofractal
- VAE base: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA del codificador: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2/blob/main/example_inference.py
