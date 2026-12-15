# AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3

## Resumen

`AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3` es un checkpoint de investigación de generación de imagen a partir de texto (text-to-image) desarrollado por AbstractPhil / AbstractEyes dentro de la biblioteca geométrica de difusión `geofractal`. Se trata de un modelo `UnifiedFlowDiT` de 91,3 millones de parámetros que combina un tronco DiT con atención híbrida (alternando atención cordal y softmax), RoPE axial 2D de tipo `GoldenIrrational`, cross-attention rotatoria `FIND` y un VAE de FLUX.2 (submuestreo 32×32×32, parches 2×2 que producen 256 tokens de dimensión 128).

El modelo está entrenado sobre imágenes de 256×256 RGB de COCO 2017 y utiliza como codificador de texto `Qwen/Qwen3.5-2B` con un LoRA específico (`qwen3.5-2b-think-symbolic-image`) que proyecta la condición a `cond_dim=2048`. Su relevancia actual radica en que documenta de forma medible una técnica de "condicionamiento escénico" (scene document) con ablaciones controladas (VISION_ON, SPEC_T2I, SCENE_OFF) y una comparación directa con un codificador FLAN-T5 emparejado, lo que lo convierte en una referencia útil para investigar arquitecturas DiT híbridas y métodos de abstención (KL-abstention) en difusión.

Es un checkpoint de nicho, con 60 descargas y 0 likes en el momento de la consulta, orientado a investigación y no a producción. La licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer): 12 capas, d=512, h=8, RoPE axial 2D GoldenIrrational, atención alterna [chordal, softmax] (Golden_HybridChordal), cross-attention rotatoria FIND en capas [1, 3, 5, 7, 9, 11] |
| Parametros totales | 91.274.276 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condición de texto vía Qwen3.5-2B; 256 tokens latentes de imagen) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; entrenamiento en bf16 con logits de atención en fp32) |
| Idiomas soportados | no disponible (prompts en inglés según el dataset COCO; no se declaran idiomas) |
| Licencia | CC BY-NC-SA 4.0 para pesos; Apache 2.0 para archivos de código (*.py) |
| Formato de pesos | safetensors (repo de 0,4 GB) |
| VAE | black-forest-labs/FLUX.2-klein-4B (subfolder="vae", latente 32×32×32, parches 2×2 → 256 tokens × 128-d) |
| Codificador de texto | Qwen/Qwen3.5-2B + LoRA AbstractPhil/qwen3.5-2b-think-symbolic-image (cond_dim=2048) |
| Resolución de entrenamiento | 256×256 RGB |
| Dataset | detection-datasets/coco (COCO 2017) |
| Optimizador | Scoped Matrix AdamW (wd=0.1 en transporte/readout, wd=0.0 en normas/sesgos/gates) + pHEMA (g=8), GEMM en bf16, logits de atención en fp32 |
| Muestreo | 25 pasos, Midpoint, CFG=3.0 |
| Librería | transformers (custom_code, requiere trust_remote_code=True) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El tronco es un Diffusion Transformer (`UnifiedFlowDiT`) de 12 capas con dimensión 512 y 8 cabezas de atención. La innovación principal es la atención híbrida `Golden_HybridChordal`: alterna capas de atención cordal (una variante geométrica de atención) con capas de atención softmax estándar, y aplica RoPE axial 2D con frecuencias de tipo `GoldenIrrational`. Además, en las capas impares (1, 3, 5, 7, 9, 11) se inserta cross-attention rotatoria `FIND` (Unit-Carrier Rotary FIND) para inyectar la condición de texto. El modelo se entrena con flujo rectificado (rectified flow) y un esquema de optimización "scoped matrix" que separa la regularización por tipo de parámetro, junto con EMA `pHEMA` con grupo g=8.

La condición textual se obtiene de `Qwen/Qwen3.5-2B` con un LoRA `qwen3.5-2b-think-symbolic-image` que produce un vector de dimensión 2048. La decodificación latente usa el VAE de `black-forest-labs/FLUX.2-klein-4B`, que comprime la imagen 256×256 a un latente 32×32×32 y lo parchea en 2×2 para dar 256 tokens de 128 dimensiones. El entrenamiento se realizó sobre COCO 2017 (anotaciones CC BY 4.0, imágenes sujetas a términos de Flickr). El autor documenta técnicas de "zero-born specialist" (el tronco parte de un estado donde los módulos nuevos contribuyen cero, de modo que el error máximo al desactivarlos es 0.0) y "KL-abstention" (abstención basada en divergencia KL), aunque la model card no detalla sus hiperparámetros.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 256×256 RGB.
- Condicionamiento escénico ("scene document"): acepta una descripción estructurada de escena, incluyendo opcionalmente cajas delimitadoras (BBox) de COCO, y también funciona sin ellas (0 BBox).
- Expansión de prompt sin imagen (`SPEC_T2I`): genera a partir de una expansión de prompt sin imagen de referencia ni BBox.
- Cross-attention rotatoria `FIND` activable o desactivable, que mejora el anclaje (grounding) entre texto e imagen.
- Modo de abstención (`KL-abstention`) y control de escala de la rama escénica (`scale=0.0` desactiva la rama y recupera el tronco base congelado).
- Soporte nativo de `AutoModel` de Hugging Face con `trust_remote_code=True`.
- No se declaran capacidades de vision-language, tool calling, agentes ni audio; el pipeline es exclusivamente text-to-image.

## Casos de uso

- Investigación en arquitecturas DiT híbridas: el checkpoint permite reproducir las ablaciones documentadas (VISION_ON vs SPEC_T2I vs SCENE_OFF, FIND_ON vs FIND_OFF) para estudiar el efecto de la atención cordal y de la cross-attention rotatoria en FID/KID/CLIP.
- Estudio de condicionamiento con anotaciones COCO: al aceptar BBox de COCO, sirve para experimentos de generación condicionada por layout o por documento de escena, comparando con y sin cajas delimitadoras.
- Benchmark de codificadores de texto para difusión: el autor compara Qwen3.5-2B+LoRA con FLAN-T5 emparejado (FID 144.763 con FIND_ON frente a 168.791/150.467 del modelo con Qwen), lo que lo hace útil como referencia en estudios de codificadores de condición.
- Prototipado de técnicas de abstención en difusión: el modo KL-abstention y el control de escala permiten investigar cómo el modelo decide no generar o degradar a un modo base cuando la condición es ambigua.
- Generación de imágenes sintéticas de baja resolución para aumento de datos en tareas de visión (detección, segmentación) en entornos de investigación no comerciales, dado el dominio COCO.
- Validación de pipelines de inferencia con `transformers` y `AutoencoderKLFlux2`: el script `example_inference.py` sirve como plantilla para integrar el VAE de FLUX.2 en flujos de muestreo Midpoint con CFG.
- Docencia y divulgación sobre flujo rectificado y RoPE 2D: el tamaño reducido (91 M de parámetros, repo de 0,4 GB) permite ejecutar experimentos en hardware modesto.

## Benchmarks y rendimiento

Evaluación medida por el autor (condicionamiento de documento de escena Lucia secundario, 25 pasos Midpoint, CFG=3.0):

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Paired Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON (Lucia Scene Doc, 0 BBox) | 168.791 | 0.01221 | 21.881 | 0.0676 |
| SPEC_T2I (expansión de prompt sin imagen, 0 Img, 0 BBox) | 169.384 | 0.01303 | 21.847 | 0.0658 |
| SCENE_OFF (tronco base congelado, scale=0.0) | 191.063 | 0.02681 | 19.291 | 0.0451 |
| Zero-Birth / Toggle-Off Max Err | 0.0 / 0.0 | — | — | — |

Comparaciones adicionales (FIND_ON y FLAN-T5 emparejado):

| Condición | FID ↓ | KID ↓ | CLIP ↑ | Grounding ↑ |
|---|---:|---:|---:|---:|
| VISION_ON + FIND_ON | 150.467 | 0.00792 | 23.188 | 0.0951 |
| SPEC_T2I + FIND_ON | 151.091 | 0.00837 | 23.208 | 0.0938 |
| FLAN-T5 (0 BBox) | 187.716 | 0.02359 | 19.969 | 0.0424 |
| FLAN-T5 + FIND_ON | 144.763 | 0.00557 | 23.298 | 0.1016 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo no es de lenguaje sino de generación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El tronco tiene 91,3 M de parámetros (unos 183 MB en bf16) y el repo completo ocupa 0,4 GB; a ello hay que sumar el codificador de texto Qwen3.5-2B (unos 4-5 GB en bf16) y el VAE de FLUX.2-klein-4B. En la práctica, la carga completa en bf16 requiere del orden de 8-12 GB de VRAM, aunque el autor no publica la cifra.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabe en GPUs consumer de gama alta (RTX 3090/4090 de 24 GB) y en GPUs de datacenter (A100, H100) con holgura.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 y similares con 24 GB, dado el tamaño del tronco y del codificador; no se confirma en la model card.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para el VAE; el script `example_inference.py` documenta el flujo de 25 pasos Midpoint con CFG=3.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de difusión).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto / condición | Rendimiento (FID, FIND_ON) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| unified-flow-dit-coco256-lucia-2b-scene-doc-v3 | 91,3 M (tronco) | 256×256 | Qwen3.5-2B + LoRA, cond_dim=2048 | 150.467 (VISION_ON+FIND_ON); 168.791 sin FIND | CC BY-NC-SA 4.0 | Hugging Face (60 descargas) |
| Variante con FLAN-T5 emparejado (mismo tronco) | 91,3 M (tronco) | 256×256 | FLAN-T5 | 144.763 (FIND_ON); 187.716 sin FIND | CC BY-NC-SA 4.0 (según autor) | Referencia interna del autor |
| unified-flow-dit-coco256-lucia-2b-v1.2 | no disponible | 256×256 | no disponible | no disponible | no disponible | Modelo base declarado en el Hub |
| FLUX.2-klein-4B (solo VAE usado aquí) | 4 B (modelo completo) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada; la única comparación cuantitativa publicada es la del propio autor entre su codificador Qwen3.5-2B+LoRA y FLAN-T5 sobre el mismo tronco.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe el uso comercial. El autor justifica esta restricción porque aproximadamente el 69 % de las fotos de COCO tienen licencias Creative Commons no comerciales.
- Entrenado sobre COCO 2017: hereda los sesgos de composición, demografía y anotaciones del dataset, y las imágenes están sujetas a los términos de uso de Flickr.
- Resolución fija de 256×256: no es adecuado para aplicaciones que requieran imágenes de alta resolución sin un pipeline de superresolución adicional.
- Riesgo de alucinación y de generación fuera de dominio: es un checkpoint de investigación con FID en el rango 144-191, muy por encima de los modelos de difusión de producción; las imágenes generadas pueden ser incoherentes o no fieles al prompt.
- Idiomas no declarados: la condición textual proviene de COCO (inglés); no hay evidencia de soporte multilingüe.
- Requiere `trust_remote_code=True`: la carga ejecuta código personalizado del autor, lo que implica un riesgo de seguridad en entornos de producción.
- Uso de etiquetas think: el LoRA de condición (`qwen3.5-2b-think-symbolic-image`) sugiere que el codificador emplea etiquetas think en su razonamiento; el autor no documenta el impacto en la reproducibilidad.
- Checkpoint de nicho: 60 descargas y 0 likes; no hay garantía de mantenimiento ni de soporte de la comunidad.
- Los archivos de código (*.py) tienen licencia Apache 2.0, distinta de la de los pesos; hay que respetar ambas por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3
- Modelo base 1: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2
- Modelo base 2: https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base 3 (LoRA de condición): https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- Modelo base 4 (VAE): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset: https://huggingface.co/datasets/detection-datasets/coco
- Biblioteca fuente (geofractal): https://github.com/AbstractEyes/geofractal
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3/blob/main/example_inference.py
- Licencia del código: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-scene-doc-v3/blob/main/LICENSE
