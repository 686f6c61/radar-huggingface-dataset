# AbstractPhil/unified-flow-dit-base-coco256-lucia-2b

## Resumen

`unified-flow-dit-base-coco256-lucia-2b` es un checkpoint de investigación de generación de imágenes de texto a imagen (text-to-image) desarrollado por AbstractPhil (AbstractEyes) dentro de la librería de difusión geométrica `geofractal`. Se trata de un Diffusion Transformer (DiT) de flujo rectificado (rectified flow) que opera sobre el espacio latente del VAE de FLUX.2-klein-4B y se condiciona mediante un text encoder Qwen3.5-2B con un LoRA específico. El modelo se entrena sobre COCO 2017 a resolución 256×256 y se distribuye con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

El modelo es relevante por su enfoque arquitectónico poco habitual: combina atención híbrida alternando mecanismos chordal y softmax (`Golden_HybridChordal`), RoPE axial 2D basado en proporciones irracionales áureas (`GoldenIrrational`) y una atención cruzada rotatoria denominada `FIND` que permite control geométrico explícito mediante bounding boxes. Además, incorpora un mecanismo de abstención KL (`kl-abstention`) y un especialista "zero-born" que garantiza que el tronco congelado no se desvía cuando se desactivan los módulos opcionales (error máximo medido de 0.0).

Con 255.497.652 parámetros totales y un repositorio de 1.0 GB, es un modelo compacto orientado a investigación más que a producción comercial. Su licencia Apache 2.0 y la publicación de ablaciones controladas (FIND_ON/OFF, WRONG_PHASE, SCENE_OFF) lo convierten en una referencia útil para estudiar control espacial en difusión geométrica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer de flujo rectificado) con atención híbrida `Golden_HybridChordal` y cross-attention rotatoria `FIND` |
| Parámetros totales | 255.497.652 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por tokens de texto; 256 tokens latentes de imagen × 128-d) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (el text encoder Qwen3.5-2B es multilingüe, pero no se documenta el alcance efectivo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 16 capas con dimensión `d=768` y 12 cabezas de atención. Emplea RoPE axial 2D `GoldenIrrational` (basado en proporciones irracionales áureas) y alterna capas de atención chordal y softmax (`Golden_HybridChordal`). La atención cruzada hacia el condicionamiento textual usa `FIND` (Unit-Carrier Rotary) en las capas `[1, 3, 5, 7, 9, 11, 13, 15]`, un mecanismo que permite inyectar fases geométricas derivadas de bounding boxes para control espacial. La imagen se procesa en el espacio latente del VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 → 256 tokens × 128-d). El condicionamiento textual proviene de `Qwen/Qwen3.5-2B` más el LoRA `qwen3.5-2b-think-symbolic-image`, con `cond_dim=2048`.

El entrenamiento usa optimizador Scoped Matrix AdamW (weight decay 0.1 en transporte/readout, 0.0 en normas, sesgos y compuertas), EMA con `pHEMA (g=8)` y GEMMs en bf16 con logits de atención estrictamente en fp32. El dataset es COCO 2017 (`detection-datasets/coco`) a 256×256. Se documenta una innovación de "zero-born specialist": el tronco congelado permanece idéntico (error máximo 0.0) cuando los módulos opcionales se desactivan, lo que permite ablaciones limpias. También se menciona un mecanismo de abstención KL (`kl-abstention`) para regular la confianza del condicionamiento.

## Capacidades

- Generación de imágenes de texto a imagen a 256×256 píxeles RGB sobre el VAE de FLUX.2-klein-4B.
- Condicionamiento por documento de escena ("Lucia Scene Doc") con o sin bounding boxes.
- Control espacial explícito mediante bounding boxes a través de la atención `FIND` (mejora medible de grounding CLIP: 0.1439 frente a 0.1215 en el control FIND_OFF).
- Expansión de prompts sin imagen ("SPEC_T2I", picture-free prompt expansion).
- Ablación controlada de módulos (FIND_ON/OFF, SCENE_ON/OFF, WRONG_PHASE) con garantía de no desviación del tronco congelado.
- Integración nativa con `transformers` vía `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- No se documentan capacidades de tool calling, agentes, audio ni visión de entrada (el modelo es generativo de imagen, no multimodal de entrada).

## Casos de uso

- Investigación en difusión geométrica: replicar las ablaciones FIND_ON/OFF y WRONG_PHASE para estudiar cómo la fase rotatoria afecta al grounding espacial, usando el error máximo 0.0 del tronco congelado como control limpio.
- Control espacial por bounding boxes en generación de escenas: usar `FIND_ON` con fases de bbox emparejadas para colocar objetos en posiciones concretas; el modelo documenta una mejora de grounding CLIP de 0.1439 frente a 0.1215 sin FIND.
- Generación condicionada por documento de escena: alimentar descripciones estructuradas ("Lucia Scene Doc") con o sin cajas para generar composiciones multiobjeto coherentes a 256×256.
- Expansión de prompts sin imagen: usar la ruta `SPEC_T2I` para generar imágenes a partir de descripciones textuales puras (FID 136.136, CLIP 23.03).
- Benchmarking de arquitecturas DiT alternativas: comparar atención chordal/softmax híbrida frente a softmax puro en el mismo VAE y dataset COCO, con métricas FID/KID/CLIP publicadas.
- Prototipado de pipelines de difusión geométrica: servir como checkpoint base para experimentos de la librería `geofractal` antes de escalar a resoluciones mayores o datasets más amplios.
- Estudio de abstención y calibración: analizar el efecto del mecanismo `kl-abstention` en la distribución de condicionamiento y en la fidelidad de generación.

## Benchmarks y rendimiento

Evaluación medida sobre condicionamiento secundario Lucia Scene Doc, muestreo Midpoint de 25 pasos con CFG=3.0:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 136.819 | 0.00254 | 23.037 | 0.1162 |
| SPEC_T2I (picture-free, 0 img, 0 BBox) | 136.136 | 0.00272 | 23.03 | 0.1144 |
| SCENE_OFF (tronco congelado, scale=0.0) | 132.833 | 0.00146 | 22.769 | 0.1207 |
| Zero-Birth / Toggle-Off Max Err | 0.0 / 0.0 | — | — | — |

Comparaciones adicionales con FIND_ON y FLAN-T5 emparejado:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON + FIND_ON | 128.622 | 0.00145 | 23.278 | 0.1303 |
| SPEC_T2I + FIND_ON | 128.75 | 0.00149 | 23.331 | N/A |
| FLAN-T5 (0 BBox) | N/A | N/A | N/A | N/A |
| FLAN-T5 + FIND_ON | N/A | N/A | N/A | N/A |

Control causal de bbox con FIND (fotos reales multiobjeto):

| Condición | Held-Out Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases bbox emparejadas) | 0.93588 | 0.1439 |
| FIND_OFF (control fallido) | 0.94078 | 0.1215 |
| WRONG_PHASE (control fallido) | 0.93988 | 0.1242 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 255.497.652 parámetros; en bf16 son aproximadamente 0.51 GB de pesos, más el VAE de FLUX.2-klein-4B y el text encoder Qwen3.5-2B (que dominan el consumo total). Con ambos componentes cargados, se estima un rango de 8-12 GB en bf16; no se dispone de cifras oficiales publicadas.
- GPU recomendadas: no disponible de forma explícita. Por tamaño, cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y probablemente en GPUs de 12 GB con cuantización del text encoder; para lotes grandes o fp32 se recomienda A100/H100.
- Cabe en GPU de consumo: sí, presumiblemente en RTX 4090 y RTX 4080; verificar con el script `example_inference.py` del repositorio.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; decodificación vía `AutoencoderKLFlux2`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el modelo requiere código personalizado y no publica GGUF).
- Latencia y throughput: no disponible. El muestreo documentado es de 25 pasos Midpoint con CFG=3.0, lo que implica al menos 25 evaluaciones del tronco más las del VAE.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-base-coco256-lucia-2b` | 255.497.652 | 256×256, latente 256 tokens × 128-d | FID 128.622 (FIND_ON), CLIP 23.278 | Apache 2.0 | Hugging Face, `trust_remote_code` |
| `black-forest-labs/FLUX.2-klein-4B` | ~4B (VAE y modelo upstream) | no disponible en la información | no disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-2B` (solo text encoder) | ~2B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| `AbstractPhil/qwen3.5-2b-think-symbolic-image` (LoRA) | adapter sobre Qwen3.5-2B | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros DiT de texto a imagen (por ejemplo, variantes de DiT o PixArt) en la información proporcionada; los únicos modelos comparables documentados son los componentes upstream usados por este checkpoint.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo describe como "research checkpoint"; no está validado para producción comercial.
- Resolución limitada a 256×256 píxeles RGB; no se documenta soporte de resoluciones mayores.
- Entrenado sobre COCO 2017: hereda sesgos de composición, demografía y anotaciones del dataset; las imágenes están sujetas a los Términos de Flickr.
- Riesgo de alucinación visual y de fallo en el grounding espacial cuando no se usa FIND o cuando las fases de bbox no están emparejadas (grounding CLIP baja de 0.1439 a 0.1215 en FIND_OFF).
- Idiomas soportados no documentados; el comportamiento multilingüe efectivo del condicionamiento no está medido.
- Requiere `trust_remote_code=True`: implica ejecutar código personalizado del autor, con el riesgo de seguridad asociado.
- No se publican pesos en formatos alternativos (GGUF, ONNX) ni cuantizaciones oficiales; el despliegue en llama.cpp u Ollama no está soportado.
- Las métricas FID/KID reportadas son relativamente altas (FID > 128) para el estándar de texto a imagen moderno; interpretar en el contexto de un dataset y resolución concretos (COCO 256×256), no como comparable directo con modelos de mayor escala.
- Dependencia de componentes upstream (FLUX.2-klein-4B y Qwen3.5-2B) cuyas licencias Apache 2.0 deben respetarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-base-coco256-lucia-2b
- Repositorio de la librería: https://github.com/AbstractEyes/geofractal
- Ruta del código del modelo: `src/geofractal/model/unified_flow_dit/`
- Modelo base (text encoder): https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Script de inferencia: `example_inference.py` en el repositorio del modelo
