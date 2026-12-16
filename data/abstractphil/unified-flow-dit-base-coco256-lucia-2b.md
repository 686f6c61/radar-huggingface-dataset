# AbstractPhil/unified-flow-dit-base-coco256-lucia-2b

## Resumen

UnifiedFlowDiT (`AbstractPhil/unified-flow-dit-base-coco256-lucia-2b`) es un checkpoint de investigación de difusión geométrica para generación de imágenes reales a 256×256, desarrollado por AbstractPhil dentro de la biblioteca `geofractal` (AbstractEyes). Se trata de un modelo DiT (Diffusion Transformer) de 16 capas y 768 dimensiones que actúa como tronco de flujo rectificado (rectified flow) y se empaqueta con soporte nativo de Hugging Face `AutoModel` mediante `trust_remote_code=True`.

El modelo combina un VAE de FLUX.2-klein-4B (latente de 32×32×32 con parches 2×2 que producen 256 tokens de 128 dimensiones) con un codificador de texto Qwen3.5-2B más un LoRA de condicionamiento simbólico (`cond_dim=2048`). Su interés técnico reside en las innovaciones arquitectónicas: RoPE axial 2D con frecuencias irracionales áureas, atención híbrida alternando capas chordal y softmax (`Golden_HybridChordal`), y cross-attention rotatoria con portadora unitaria (`FIND`) en capas impares para control de bounding boxes.

Es un checkpoint de nicho, con 54 descargas y 0 likes en el momento de la consulta, orientado a investigación en condicionamiento geométrico y control espacial de la generación, no a producción comercial (licencia CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con flujo rectificado) |
| Parametros totales | 255.497.652 (tronco: 255.497.636) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por 256 tokens latentes × 128-d) |
| Tipos de cuantizacion | No disponible (pesos en bf16/safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponibles (prompts en lenguaje natural vía Qwen3.5-2B) |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (código `*.py`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` consta de 16 capas con `d=768` y `h=12` cabezas de atención. Emplea RoPE axial 2D con frecuencias irracionales áureas (`GoldenIrrational`) y una alternancia de mecanismos de atención entre capas chordal y softmax (`Golden_HybridChordal`). La cross-attention incorpora `FIND` (Unit-Carrier Rotary FIND) en las capas `[1, 3, 5, 7, 9, 11, 13, 15]`, que permite modular la generación mediante fases de bounding boxes. El VAE es el de `black-forest-labs/FLUX.2-klein-4B` (subcarpeta `vae`), con latente 32×32×32 y parches 2×2 que dan 256 tokens de dimensión 128. El codificador de texto es `Qwen/Qwen3.5-2B` con el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` (`cond_dim=2048`).

El entrenamiento usa el dataset `detection-datasets/coco` (COCO 2017, imágenes a 256×256 RGB) en la pista `coco256_flagship_base`. El optimizador es un Scoped Matrix AdamW con weight decay diferenciado (`wd=0.1` para transporte/readout, `wd=0.0` para normas, biases y gates), EMA `pHEMA (g=8)`, GEMMs en bf16 con logits de atención estrictamente en fp32. Se documenta un mecanismo de "zero-born specialist" (error máximo de zero-birth y toggle-off de 0.0) y "kl-abstention" como parte del diseño.

## Capacidades

- Generación de imágenes text-to-image a 256×256 píxeles.
- Condicionamiento por documento de escena (`VISION_ON`, "Lucia Scene Doc") y expansión de prompt sin imagen (`SPEC_T2I`).
- Control espacial mediante bounding boxes a través de `FIND` (fases rotatorias por caja).
- Cross-attention condicionada por embeddings de texto de 2048 dimensiones.
- Muestreo con midpoint a 25 pasos y CFG=3.0 documentado.
- Capacidad de "abstención" (kl-abstention) y modo especialista zero-born.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio.

## Casos de uso

- Investigación en condicionamiento geométrico: usar `FIND` con fases de bounding boxes para estudiar cómo la cross-attention rotatoria controla la ubicación de objetos en la imagen generada; el modelo documenta ablaciones `FIND_ON` vs `FIND_OFF` vs `WRONG_PHASE` con métricas de velocidad MSE y grounding CLIP.
- Experimentos de atención híbrida: comparar capas chordal frente a softmax en el tronco DiT para analizar el efecto en FID/KID sobre COCO 256.
- Reproducción de pipelines de flujo rectificado: servir como referencia de implementación de `UnifiedFlowDiT` con VAE de FLUX.2 y codificador Qwen3.5-2B para validar recetas de entrenamiento con `pHEMA` y AdamW con weight decay diferenciado.
- Generación de imágenes de escena a partir de documentos estructurados (`VISION_ON` con 0 BBox), útil para prototipos de síntesis condicionada por descripciones de escena.
- Evaluación comparativa de codificadores de texto: el checkpoint permite sustituir el par Qwen3.5-2B + LoRA por alternativas (la model card menciona comparaciones con FLAN-T5, aunque sin métricas reportadas).
- Base para fine-tuning académico: al ser un checkpoint de 255M parámetros con licencia no comercial, es adecuado como punto de partida en proyectos de investigación que necesiten un DiT pequeño con control espacial explícito.
- Estudio de "zero-born specialist" y toggle-off: verificar que las ramas especializadas pueden desactivarse sin degradar el tronco base (error máximo documentado de 0.0).

## Benchmarks y rendimiento

Evaluación medida en condicionamiento por documento de escena Lucia (25 pasos, midpoint, CFG=3.0):

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 136.819 | 0.00254 | 23.037 | 0.1162 |
| SPEC_T2I (expansión de prompt sin imagen) | 136.136 | 0.00272 | 23.03 | 0.1144 |
| SCENE_OFF (tronco base congelado, scale=0.0) | 132.833 | 0.00146 | 22.769 | 0.1207 |
| Zero-Birth / Toggle-Off Max Err | 0.0 / 0.0 | — | — | — |

Comparaciones adicionales con `FIND_ON` y FLAN-T5:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON + FIND_ON | 128.622 | 0.00145 | 23.278 | 0.1303 |
| SPEC_T2I + FIND_ON | 128.75 | 0.00149 | 23.331 | no disponible |
| FLAN-T5 (0 BBox) | no disponible | no disponible | no disponible | no disponible |
| FLAN-T5 + FIND_ON | no disponible | no disponible | no disponible | no disponible |

Control causal de `FIND` por fases de bounding box (fotos reales multiobjeto):

| Condición | Held-Out Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases de BBox emparejadas) | 0.93588 | 0.1439 |
| FIND_OFF (control fallido) | 0.94078 | 0.1215 |
| WRONG_PHASE (control fallido) | 0.93988 | 0.1242 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1.0 GB en safetensors; con 255M parámetros en bf16 (≈0,51 GB de pesos) más el VAE de FLUX.2 y el codificador Qwen3.5-2B, se estima un rango de 4-8 GB de VRAM, aunque el dato exacto no está documentado.
- GPU recomendadas: no disponibles explícitamente; por tamaño, cabe en GPUs consumer como RTX 3060/4060/4090 con cuantización o bf16.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥8 GB de VRAM, aunque no se documenta oficialmente.
- Opciones de despliegue: `AutoModel` de Hugging Face con `trust_remote_code=True` (vía `example_inference.py`); decodificación con `AutoencoderKLFlux2`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas formales publicadas con modelos de la misma categoría (DiT text-to-image de ~255M parámetros). La model card menciona FLAN-T5 como codificador alternativo en el diseño experimental, pero sin métricas reportadas. Se indica "no disponible" para una comparativa cuantitativa con alternativas como PixArt, DiT-XL u otros checkpoints de la librería `geofractal`.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe uso comercial y exige compartir bajo la misma licencia; entrenado sobre COCO 2017, donde aproximadamente el 69% de las imágenes tienen licencias Creative Commons no comerciales.
- Resolución fija 256×256: no hay evidencia de soporte para resoluciones superiores.
- Métricas de calidad modestas (FID en torno a 128-137, CLIP cercano a 23), coherentes con un checkpoint de investigación y no con un modelo de producción.
- Riesgo de alucinación y sesgos heredados de COCO 2017 y de Flickr Terms of Use.
- Idiomas soportados no documentados; el condicionamiento depende de Qwen3.5-2B.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar `*.py` antes de usarlo.
- No se documentan cuantizaciones ni despliegues optimizados (GGUF, vLLM), lo que limita su uso en entornos de baja latencia.
- El estado del proyecto es de investigación (54 descargas, 0 likes, creado en diciembre de 2026); la estabilidad de la API y del código no está garantizada.
- El mecanismo `FIND` depende de fases de bounding box emparejadas; con fases incorrectas o desactivado, el grounding cae (0.1215-0.1242 frente a 0.1439).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco256-lucia-2b
- Librería fuente: https://github.com/AbstractEyes/geofractal
- Modelo base de condicionamiento: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento simbólico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia de pesos: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` dentro del repositorio del modelo
