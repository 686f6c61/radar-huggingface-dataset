# AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3

## Resumen

El modelo `unified-flow-dit-coco256-lucia-2b-scene-doc-v3` es un checkpoint de investigación de generación de imagen a texto desarrollado por AbstractPhil (AbstractEyes) dentro de la librería geométrica de difusión geofractal. Se trata de un Diffusion Transformer (DiT) de flujo rectificado que opera sobre latentes del VAE de FLUX.2-klein-4B y se condiciona mediante un codificador de texto Qwen3.5-2B con un LoRA específico de "scene document". El objetivo es explorar la condicionalidad geométrica y la atención híbrida cordal en un pipeline de text-to-image a resolución 256×256 sobre el conjunto COCO 2017.

A pesar de la etiqueta "2b" en el nombre, el trunk DiT real contiene 91.274.276 parámetros (12 capas, dimensión 512, 8 cabezas), por lo que es un modelo compacto orientado a experimentación, no a producción. La innovación principal reside en su esquema de atención `Golden_HybridChordal` (alternancia de atención cordal y softmax), el uso de RoPE axial 2D con proporción áurea (`GoldenIrrational`), la atención cruzada rotatoria `FIND` en capas alternas y el mecanismo de abstención `pHEMA` con EMA agrupado.

Es relevante ahora porque documenta de forma medible cómo la condicionalidad de "scene document" (VISION_ON) y la activación de FIND mejoran FID, KID, CLIP y grounding frente a un trunk congelado o a un codificador FLAN-T5 emparejado, con un error de "zero-birth" de 0.0 al desactivar el especialista, lo que lo convierte en una referencia útil para investigar control de condicionamiento en DiT pequeños.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer de flujo rectificado) con atención híbrida chordal/softmax y RoPE axial 2D |
| Parámetros totales | 91.274.276 (trunk DiT); el repo completo pesa 0,4 GB |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento de texto vía Qwen3.5-2B + LoRA, `cond_dim=2048`) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos y código `AutoModel`) |
| Formato de pesos | safetensors (librería transformers, `trust_remote_code=True`) |
| Resolución de imagen | 256×256 RGB |
| VAE | FLUX.2-klein-4B (`AutoencoderKLFlux2`), latente 32×32×32, parches 2×2 → 256 tokens × 128-d |
| Codificador de texto | Qwen3.5-2B + LoRA `qwen3.5-2b-think-symbolic-image` |
| Trunk | 12 capas, d=512, h=8, RoPE axial 2D `GoldenIrrational`, atención alterna `[chordal, softmax]` |
| Cross-attention FIND | capas `[1, 3, 5, 7, 9, 11]` |
| Optimizador | AdamW matricial con alcance (wd=0.1 transport/readout, wd=0.0 norms/biases/gates), pHEMA (g=8), GEMMs bf16 con logits de atención fp32 |
| Dataset | detection-datasets/coco (COCO 2017) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo es un Diffusion Transformer de flujo rectificado que predice el campo de velocidad sobre latentes del VAE de FLUX.2-klein-4B. El trunk consta de 12 bloques con dimensión 512 y 8 cabezas, e incorpora RoPE axial 2D con frecuencias basadas en la proporción áurea (`GoldenIrrational`). La atención alterna entre un mecanismo cordal y softmax estándar (`Golden_HybridChordal`), y la atención cruzada hacia el condicionamiento textual utiliza un esquema rotatorio `FIND` activo en las capas impares (1, 3, 5, 7, 9, 11). El condicionamiento proviene de Qwen3.5-2B con un LoRA de "think-symbolic-image" que proyecta a `cond_dim=2048`.

El entrenamiento emplea un optimizador AdamW con alcance matricial (weight decay 0.1 en transporte/readout, 0.0 en normas, sesgos y compuertas), EMA agrupado `pHEMA` con g=8, y GEMMs en bf16 manteniendo los logits de atención en fp32 estricto. Se entrena sobre COCO 2017 a 256×256. El muestreo de referencia usa 25 pasos con integrador Midpoint y CFG=3.0. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplica habitualmente a difusión).

## Capacidades

- Generación de imagen text-to-image a 256×256 RGB condicionada por texto.
- Condicionamiento de "scene document" (VISION_ON) con descripción estructurada de escena, sin bounding boxes.
- Expansión de prompt sin imagen (`SPEC_T2I`), es decir, generación puramente textual sin condicionamiento visual.
- Atención cruzada rotatoria `FIND` activable o desactivable por capas, con mejora medible de FID/KID/CLIP/grounding.
- Mecanismo de abstención `KL-abstention` / `zero-born-specialist`: al desactivar el especialista (scale=0.0) el error máximo medido es 0.0, lo que permite ablaciones limpias.
- Soporte nativo de `AutoModel` de Hugging Face con `trust_remote_code=True`.
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en atención híbrida: permite comparar directamente atención cordal frente a softmax en un DiT pequeño, con métricas FID/KID/CLIP publicadas y ablaciones controladas.
- Estudio de condicionamiento geométrico: el par VISION_ON / SPEC_T2I facilita medir cuánto aporta una descripción de escena frente a una expansión de prompt puramente textual en la misma arquitectura.
- Ablaciones de atención cruzada: la activación selectiva de FIND en capas impares permite aislar el efecto de la atención rotatoria sobre el grounding (0.0676 → 0.0951 en grounding con FIND_ON).
- Reproducción de pipelines de difusión con VAE de FLUX.2: sirve como referencia para integrar `AutoencoderKLFlux2` y latentes 32×32×32 en flujos rectificados propios.
- Benchmarking de codificadores de texto: la comparación emparejada con FLAN-T5 (FID 187.716 frente a 168.791 sin FIND) permite evaluar el impacto del codificador de condicionamiento.
- Docencia y prototipado: al ser un checkpoint de 91 M de parámetros y 0,4 GB, es viable para experimentar en una sola GPU consumer con fines educativos o de validación de ideas antes de escalar.
- Validación de esquemas de EMA y optimización: el uso de pHEMA y AdamW matricial con alcance puede reproducirse como receta en otros DiT pequeños.

## Benchmarks y rendimiento

Resultados medidos por el autor con 25 pasos, Midpoint, CFG=3.0, sobre condicionamiento "Secondary Lucia Scene Document":

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 168,791 | 0,01221 | 21,881 | 0,0676 |
| SPEC_T2I (Picture-Free Prompt Expansion) | 169,384 | 0,01303 | 21,847 | 0,0658 |
| SCENE_OFF (trunk base congelado, scale=0.0) | 191,063 | 0,02681 | 19,291 | 0,0451 |
| Zero-Birth / Toggle-Off Max Err | 0,0 / 0,0 | — | — | — |

Comparaciones adicionales con FIND y con FLAN-T5 emparejado:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON + FIND_ON | 150,467 | 0,00792 | 23,188 | 0,0951 |
| SPEC_T2I + FIND_ON | 151,091 | 0,00837 | 23,208 | 0,0938 |
| FLAN-T5 (0 BBox) | 187,716 | 0,02359 | 19,969 | 0,0424 |
| FLAN-T5 + FIND_ON | 144,763 | 0,00557 | 23,298 | 0,1016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de generación de imagen; los datos anteriores son las únicas métricas disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: el trunk DiT ocupa unos 0,35 GB en bf16 (91 M de parámetros); el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B dominan el consumo. No se dispone de cifras oficiales de VRAM total; estimación orientativa no publicada por el autor.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido tamaño del trunk y la resolución 256×256, aunque el VAE y el codificador de texto añaden carga; no confirmado por el autor.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificar; el autor proporciona `example_inference.py`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el muestreo de referencia es de 25 pasos con Midpoint y CFG=3.0.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | FID (referencia del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unified-flow-dit-coco256-lucia-2b-scene-doc-v3 | 91,3 M (trunk) | 256×256 | 168,791 (VISION_ON) / 150,467 (+FIND) | Apache 2.0 | Hugging Face |
| Variante con FLAN-T5 (emparejada por el autor) | no disponible | 256×256 | 187,716 / 144,763 (+FIND) | Apache 2.0 (upstream) | Referencia interna del autor |
| FLUX.2-klein-4B (solo VAE usado aquí) | 4 B (aprox.) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (solo codificador usado aquí) | 2 B (aprox.) | no disponible | no aplica (LLM) | Apache 2.0 | Hugging Face |

La comparación directa con DiT de generación de imagen de propósito general no está disponible en la información proporcionada; el autor solo ofrece la comparación emparejada con FLAN-T5 y las ablaciones internas.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe explícitamente como "research checkpoint", no como modelo listo para producción.
- Resolución limitada a 256×256 RGB, insuficiente para la mayoría de aplicaciones comerciales de imagen.
- FID elevado (150-169 en las mejores condiciones), muy por encima de los modelos de difusión de referencia actuales.
- El nombre incluye "2b" pero el trunk real es de 91 M de parámetros; conviene no confundir el tamaño nominal con el real.
- Entrenado sobre COCO 2017: las imágenes están sujetas a los términos de Flickr y las anotaciones a CC BY 4.0; pueden existir sesgos de composición, demografía y vocabulario propios del dataset.
- Riesgo de alucinación visual y de desalineación prompt-imagen, especialmente en SPEC_T2I sin condicionamiento de escena.
- Idiomas soportados no documentados; el codificador Qwen3.5-2B es multilingüe, pero no se confirma el comportamiento del pipeline en idiomas distintos del inglés.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en entornos sensibles.
- No se documentan cuantizaciones ni soporte en runtimes de inferencia populares (vLLM, llama.cpp, Ollama).
- Licencia Apache 2.0 permite uso comercial de los pesos y del código propio, pero los componentes upstream (FLUX.2-klein-4B, Qwen3.5-2B) deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3
- Modelo base (trunk previo): https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Repositorio de la librería: https://github.com/AbstractEyes/geofractal
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3/blob/main/example_inference.py
- Licencia: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3/blob/main/LICENSE
