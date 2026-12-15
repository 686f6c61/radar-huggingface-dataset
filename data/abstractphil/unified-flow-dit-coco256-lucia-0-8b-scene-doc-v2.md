# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2` es un checkpoint de investigación de generación de texto a imagen desarrollado por AbstractPhil (AbstractEyes) dentro de la biblioteca geométrica de difusión geofractal. Se trata de un modelo `UnifiedFlowDiT` de 84,45 millones de parámetros que combina un tronco DiT de 12 capas con atención híbrida cordal/softmax, un VAE de FLUX.2-klein-4B para decodificar latentes de 32×32×32 y un codificador de texto basado en Qwen3.5-0.8B con un LoRA específico de condicionamiento simbólico-visual.

El modelo está entrenado sobre COCO 2017 a resolución 256×256 en RGB y su rasgo diferencial es el condicionamiento por "documento de escena" (scene document): en lugar de depender solo de una descripción textual, acepta anotaciones estructuradas de la escena (bounding boxes, atributos) para guiar la generación. Es relevante porque explora mecanismos de abstención condicional (KL-abstention) y especialización "zero-born", con métricas de evaluación medidas (FID, KID, CLIP, grounding emparejado) que comparan distintos modos de condicionamiento.

El checkpoint está empaquetado con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True` y se distribuye bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a fines no comerciales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (transformer de difusión con rectified flow, atención híbrida chordal/softmax y RoPE axial 2D) |
| Parámetros totales | 84.451.364 (84,45 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por tokens de texto y escena; 256 tokens latentes de 128 dimensiones) |
| Tipos de cuantización | No disponible (pesos en safetensors; GEMM en bf16 con logits de atención en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 para archivos de código `*.py` |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco `UnifiedFlowDiT` consta de 12 capas con dimensión de modelo d=512 y 8 cabezas de atención. Utiliza RoPE axial 2D con frecuencias irracionales áureas (`GoldenIrrational`) y alterna capas de atención cordal y softmax (`Golden_HybridChordal`). La atención cruzada emplea "Unit-Carrier Rotary FIND" en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11]`). El VAE es el de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32 con parches 2×2, resultando en 256 tokens de 128 dimensiones). El codificador de texto es `Qwen/Qwen3.5-0.8B` con el LoRA `AbstractPhil/qwen3.5-0.8b-think-symbolic-image` y dimensión de condicionamiento de 1024.

El entrenamiento se realizó sobre COCO 2017 (`detection-datasets/coco`) a 256×256 RGB. Se usó un optimizador AdamW con alcance matricial (weight decay 0,1 para transporte y readout; 0,0 para normas, sesgos y puertas), EMA con `pHEMA (g=8)` y GEMM en bf16 con logits de atención estrictamente en fp32. El modelo incorpora mecanismos de KL-abstention y de especialización zero-born, con una condición de "abstención" que permite desactivar el condicionamiento de escena (`SCENE_OFF`) y medir el efecto de cada componente. No se indica el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) a resolución 256×256 RGB.
- Condicionamiento por "documento de escena" estructurado: acepta anotaciones de escena (bounding boxes, atributos) para guiar la composición.
- Modo de expansión de prompt sin imagen (`SPEC_T2I`), que genera a partir de descripciones textuales sin anotaciones.
- Mecanismo de abstención condicional (KL-abstention) que permite desactivar la condición de escena.
- Atención cruzada con mecanismo FIND en capas seleccionadas para integrar la condición textual y de escena.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en difusión geométrica: el modelo sirve como banco de pruebas para estudiar atención híbrida chordal/softmax y RoPE axial 2D en modelos de difusión, con ablaciones medidas (VISION_ON, SPEC_T2I, SCENE_OFF, FIND_ON) que permiten aislar el efecto de cada componente.
- Generación condicionada por anotaciones de escena: en entornos de investigación, permite generar imágenes 256×256 guiadas por bounding boxes y atributos de COCO, útil para estudiar cómo el condicionamiento estructurado mejora el grounding (Paired Grounding de 0,0709 en VISION_ON frente a 0,0429 en SCENE_OFF).
- Estudio de abstención y calibración: el mecanismo KL-abstention permite investigar cómo un modelo de difusión decide ignorar condicionamiento ruidoso o ausente, con la métrica de error máximo de toggle-off igual a 0,0.
- Comparación de codificadores de texto: el checkpoint incluye comparaciones con FLAN-T5 (FID 148,122 con FIND_ON frente a 158,345 del modelo), lo que lo hace útil para evaluar el impacto del codificador de texto en la calidad de generación.
- Prototipado de pipelines de difusión personalizados: al estar empaquetado con `AutoModel` y `trust_remote_code=True`, sirve para validar integraciones de modelos DiT con VAE de FLUX.2 en entornos de investigación.
- Análisis de especialización zero-born: la condición "zero-born specialist" permite estudiar cómo un modelo entrenado desde cero se especializa en una tarea concreta (documento de escena) frente a un tronco congelado.

## Benchmarks y rendimiento

Evaluación medida con condicionamiento de documento de escena Lucia, 25 pasos, midpoint, CFG=3.0:

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 168,843 | 0,01628 | 21,635 | 0,0709 |
| SPEC_T2I (expansión de prompt sin imagen) | 174,878 | 0,02259 | 21,442 | 0,0623 |
| SCENE_OFF (tronco base congelado, scale=0.0) | 191,255 | 0,02815 | 18,938 | 0,0429 |
| Error máximo de zero-birth / toggle-off | 0,0 | — | — | — |

Comparaciones adicionales (FIND_ON y FLAN-T5 emparejado):

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON + FIND_ON | 158,345 | 0,01083 | 22,318 | 0,0803 |
| SPEC_T2I + FIND_ON | 160,059 | 0,01339 | 22,448 | 0,0771 |
| FLAN-T5 (0 BBox) | 187,182 | 0,02366 | 20,067 | 0,0436 |
| FLAN-T5 + FIND_ON | 148,122 | 0,00693 | 22,945 | 0,0988 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 84,45 M de parámetros en el tronco y un VAE de FLUX.2-klein-4B, el consumo depende principalmente del VAE y del codificador de texto Qwen3.5-0.8B. El tamaño del repositorio es de 0,4 GB.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: no se especifica; el tamaño del repositorio (0,4 GB) sugiere que el tronco y los componentes caben en GPUs de gama media, pero no hay confirmación explícita.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificar; el script `example_inference.py` del repositorio muestra el flujo completo de 25 pasos con CFG=3.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2` | 84,45 M (tronco) | No disponible | CC BY-NC-SA 4.0 | Hugging Face |
| `AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2` | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| `black-forest-labs/FLUX.2-klein-4B` | 4 B (VAE y componente) | No disponible | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3.5-0.8B` | 0,8 B | No disponible | Apache 2.0 | Hugging Face |

No se dispone de comparativas directas con modelos de texto a imagen de la misma categoría (por ejemplo, Stable Diffusion o modelos DiT de 256×256) en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: restringe el uso comercial de los pesos. El autor indica que aproximadamente el 69% de las fotos de COCO tienen licencias Creative Commons no comerciales, por lo que los pesos son solo para investigación y uso no comercial.
- Resolución limitada a 256×256 RGB, insuficiente para aplicaciones de producción que requieran mayor detalle.
- Riesgo de alucinación y de generación de imágenes incoherentes con el prompt, dado el tamaño reducido del tronco (84,45 M de parámetros) y las métricas de FID relativamente altas (158-191 según la condición).
- El condicionamiento por documento de escena depende de anotaciones estructuradas; sin ellas, el rendimiento cae (SCENE_OFF: FID 191,255).
- Idiomas soportados no disponibles; el codificador Qwen3.5-0.8B puede tener sesgos lingüísticos no documentados.
- Uso de `trust_remote_code=True` implica ejecutar código personalizado del autor, con los riesgos de seguridad asociados.
- Los archivos de código `*.py` están bajo Apache 2.0, pero los pesos bajo CC BY-NC-SA 4.0; hay que respetar ambas licencias.
- Datos de entrenamiento (COCO 2017) sujetos a los Términos de Uso de Flickr; posibles sesgos de composición y contenido derivados del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc-v2
- Repositorio de la biblioteca geofractal: https://github.com/AbstractEyes/geofractal
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Modelo base (v1.2): https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2
- Codificador de texto: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- VAE de FLUX.2: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset COCO 2017: https://huggingface.co/datasets/detection-datasets/coco
