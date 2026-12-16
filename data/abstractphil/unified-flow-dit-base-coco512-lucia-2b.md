# AbstractPhil/unified-flow-dit-base-coco512-lucia-2b

## Resumen

`AbstractPhil/unified-flow-dit-base-coco512-lucia-2b` es un checkpoint de investigación de generación de imágenes texto-a-imagen desarrollado por AbstractPhil (AbstractEyes) dentro de la biblioteca geométrica de difusión `geofractal`. Se trata de un Diffusion Transformer (DiT) de flujo rectificado (`UnifiedFlowDiT`) entrenado sobre imágenes reales de COCO 2017 a resolución 256×256, con 271 millones de parámetros en el tronco y un VAE latente de 32×32×32 procedente de FLUX.2-klein-4B.

El modelo combina una arquitectura de atención híbrida (`Golden_HybridChordal`, que alterna atención chordal y softmax con RoPE axial 2D de irracionales áureos) con una atención cruzada rotatoria `FIND` controlada por fases de bounding boxes, y un codificador de texto Qwen3.5-2B con un LoRA simbólico (`cond_dim=2048`). Su relevancia radica en que explora mecanismos de condicionamiento geométrico y control espacial explícito (BBox) en modelos de difusión pequeños, con evaluación causal publicada.

Es un modelo claramente orientado a investigación, no a producción: licencia CC BY-NC-SA 4.0, requiere `trust_remote_code=True` y su rendimiento FID (~168-171) está lejos del estado del arte en generación de imágenes realistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con flujo rectificado); 16 capas, d=768, h=12; RoPE axial 2D GoldenIrrational; atención alterna [chordal, softmax]; cross-attention rotatoria FIND |
| Parametros totales | 271.239.348 (tronco: 271.239.332) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por 256 tokens latentes × 128-d) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (código .py) |
| Formato de pesos | safetensors (repo de 1.2 GB) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 16 capas con dimensión 768 y 12 cabezas de atención, que opera sobre latentes de 32×32×32 producidos por el VAE de `black-forest-labs/FLUX.2-klein-4B` (parches 2×2 → 256 tokens de 128 dimensiones). La atención alterna capas de atención chordal con capas de softmax estándar (`Golden_HybridChordal`), e incorpora RoPE axial 2D basado en irracionales áureos. La atención cruzada con el texto usa un mecanismo rotatorio `FIND` activo en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11, 13, 15]`) que permite condicionamiento por fases de bounding boxes.

El condicionamiento textual proviene de `Qwen/Qwen3.5-2B` con un LoRA (`AbstractPhil/qwen3.5-2b-think-symbolic-image`, `cond_dim=2048`). El entrenamiento usa optimizador AdamW con decaimiento de peso diferenciado (wd=0.1 en transporte/readout, wd=0.0 en normas/sesgos/puertas), EMA `pHEMA (g=8)`, GEMMs en bf16 con logits de atención estrictamente en fp32, y muestreo de 25 pasos con midpoint y CFG=3.0. El dataset es COCO 2017 (`detection-datasets/coco`). No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF/DPO (en un modelo de difusión no aplica directamente).

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 (latentes 32×32×32 decodificados con el VAE de FLUX.2-klein-4B).
- Condicionamiento por documento de escena ("Lucia Scene Doc") con o sin bounding boxes (`VISION_ON` / `SPEC_T2I`).
- Control espacial causal mediante `FIND` con fases de BBox alineadas (mejora el grounding CLIP de 0.126 a 0.1549 en fotos multiobjeto).
- Decodificación con 25 pasos midpoint y CFG=3.0.
- Modo "SPEC_T2I" de expansión de prompt sin imagen de referencia.
- Soporte nativo de `AutoModel` con `trust_remote_code=True`.
- Capacidades multilingües: no disponibles (no se documenta el conjunto de idiomas del codificador de texto).

## Casos de uso

- Investigación en atención híbrida chordal/softmax: el modelo permite estudiar empíricamente el efecto de alternar atención chordal y softmax con RoPE áureo en difusión latente, comparando contra ablaciones (`SCENE_OFF`, `FIND_OFF`).
- Control espacial con bounding boxes: útil para prototipos de generación condicionada por cajas (`FIND_ON` con fases alineadas reduce el MSE de velocidad de 0.91356 a 0.91106 y mejora el grounding CLIP a 0.1549), aplicable a investigación en composición multiobjeto.
- Benchmark de condicionamiento de escena: los documentos de escena "Lucia" permiten medir el efecto de la condición textual estructurada frente a prompts libres (`VISION_ON` vs `SPEC_T2I`).
- Experimentos de abstención KL (`kl-abstention`) y especialistas "zero-born": el checkpoint está etiquetado con estas técnicas, por lo que sirve para reproducir estudios de especialización con error de nacimiento cero (max err 0.0).
- Prototipado de pipelines texto-a-imagen con VAE de FLUX.2: al reutilizar el VAE de FLUX.2-klein-4B, se puede integrar en flujos existentes que ya usen ese autoencoder.
- Docencia y reproducción de resultados: el script `example_inference.py` permite ejecutar el pipeline completo (codificación, muestreo 25 pasos, decodificación a PNG 256×256) en un entorno de investigación.

## Benchmarks y rendimiento

Evaluación medida con condicionamiento de documento de escena "Lucia", 25 pasos midpoint y CFG=3.0:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 169.117 | 0.00174 | 22.241 | 0.1184 |
| SPEC_T2I (expansión de prompt, 0 Img, 0 BBox) | 170.937 | 0.00118 | 22.119 | 0.1166 |
| SCENE_OFF (tronco base congelado, scale=0.0) | 171.47 | 1e-05 | 22.106 | 0.1162 |
| VISION_ON + FIND_ON | 168.1 | 0.00117 | 22.651 | 0.1352 |
| SPEC_T2I + FIND_ON | 168.037 | 0.00115 | 22.626 | 0.1345 |
| FLAN-T5 (0 BBox) | N/A | N/A | N/A | N/A |
| FLAN-T5 + FIND_ON | N/A | N/A | N/A | N/A |

Control causal de BBox con `FIND` en fotos multiobjeto reales:

| Condición | Held-Out Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases BBox alineadas) | 0.91106 | 0.1549 |
| FIND_OFF (control fallido) | 0.91356 | 0.126 |
| WRONG_PHASE (control fallido) | 0.91409 | 0.1334 |

Error máximo de nacimiento cero / apagado de toggle: 0.0 / 0.0.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 271 M de parámetros en bf16 (~0,54 GB de pesos) más el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B (2 B de parámetros), la huella total ronda varios GB, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible; por tamaño, cabe en GPUs de consumo con ≥8-12 GB si se carga el codificador de texto en bf16, aunque no se documenta.
- Cabe en consumer GPU: presumiblemente sí (RTX 3060/4060 en adelante), sin confirmación del autor.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificación; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (es un modelo de difusión, no de texto).
- Latencia y throughput estimados: no disponibles; el muestreo usa 25 pasos midpoint con CFG=3.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unified-flow-dit-base-coco512-lucia-2b | 271 M (tronco) | 256×256 latente 32×32×32 | FID 168-171, CLIP 22.1-22.7 | CC BY-NC-SA 4.0 | Hugging Face (76 descargas) |
| FLUX.2-klein-4B (VAE y base referenciado) | 4 B (aprox.) | No disponible en la ficha | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (codificador de texto) | 2 B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros DiT de tamaño similar (p. ej. modelos de ~270 M parámetros) en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: uso comercial prohibido; además, ~69 % de las fotos de COCO 2017 tienen licencias Creative Commons no comerciales, lo que refuerza la restricción a investigación.
- Resolución limitada a 256×256 (aunque el nombre del repo menciona "coco512", la configuración documentada indica 256×256 RGB).
- FID de ~168-171, muy alejado del estado del arte en generación realista; no es apto para producción de imágenes de calidad.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), con riesgo de seguridad asociado.
- Idiomas soportados no documentados; el comportamiento multilingüe del codificador Qwen3.5-2B no está validado en este checkpoint.
- Sesgos heredados de COCO 2017 (distribución de objetos, escenas y anotaciones de Flickr).
- Riesgo de alucinación visual y de fallo en composición multiobjeto sin `FIND_ON` (grounding CLIP cae a 0.126 con `FIND_OFF`).
- Los resultados con FLAN-T5 aparecen como N/A, por lo que la comparativa con ese codificador no es concluyente.
- Checkpoint de investigación con 0 likes y 76 descargas; sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco512-lucia-2b
- Repositorio de la biblioteca: https://github.com/AbstractEyes/geofractal
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto upstream: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Modelo base previo: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco256-lucia-2b
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` en el repositorio de Hugging Face del modelo.
