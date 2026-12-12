# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc

## Resumen

`unified-flow-dit-coco256-lucia-0.8b-scene-doc` es un checkpoint de investigación de generación de imágenes texto-a-imagen publicado por AbstractPhil dentro del proyecto AbstractEyes / geofractal. Se trata de un modelo de difusión basado en transformer (DiT) con formulación de rectified flow, entrenado sobre el subconjunto `coco256_lucia_scene_doc` (imágenes RGB de 256×256 píxeles). A pesar del sufijo "0.8b" en el nombre, los pesos reales en safetensors suman 84.451.364 parámetros, es decir, aproximadamente 0,08 mil millones, no 0,8 mil millones: el sufijo parece referirse al codificador de texto asociado (Qwen3.5-0.8B), no al trunk generativo.

El modelo combina un trunk `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas de atención, un VAE de FLUX.2-klein-4B que comprime a latentes de 32×32×32 y un text encoder Qwen3.5-0.8B con un LoRA específico (`qwen3.5-0.8b-think-symbolic-image`) que produce embeddings de condicionamiento de dimensión 1024. La innovación declarada está en el esquema de atención híbrido `Golden_HybridChordal` (alternancia de atención chordal y softmax) con RoPE axial 2D basado en proporciones irracionales áureas, y en una cross-attention rotatoria denominada FIND aplicada en las capas impares.

Es relevante como artefacto de investigación reproducible: el autor documenta la procedencia completa (optimizador, EMA, sampler, pasos de entrenamiento) y publica scripts de inferencia, pero no reporta métricas de calidad (FID, KID, CLIP) en la model card. No es un modelo listo para producción, sino una pieza de un estudio comparativo interno ("Flagship Showdown C003") con cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (transformer de difusion con rectified flow); 12 capas, d=512, h=8; RoPE axial 2D `GoldenIrrational`; atencion alterna `[chordal, softmax]` (`Golden_HybridChordal`); cross-attention rotatoria FIND en capas [1, 3, 5, 7, 9, 11] |
| Parametros totales | 84.451.364 (pesos safetensors del checkpoint) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; el trunk procesa 256 tokens latentes de 128 dimensiones) |
| Tipos de cuantizacion | no disponible (solo se documentan GEMM en bf16 con logits de atencion en fp32) |
| Idiomas soportados | no disponible (condicionamiento textual via Qwen3.5-0.8B; no se declaran idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El trunk es un DiT de 12 capas con anchura 512 y 8 cabezas que opera sobre latentes del VAE de FLUX.2-klein-4B: el VAE produce un latente de 32×32×32 que se parchea en 2×2, resultando en 256 tokens de 128 dimensiones. El condicionamiento textual llega desde Qwen3.5-0.8B con un adaptador LoRA (`qwen3.5-0.8b-think-symbolic-image`) que proyecta a `cond_dim=1024`. La atención alterna capas con atención chordal y capas con softmax convencional, y las capas impares incorporan cross-attention rotatoria FIND ("Unit-Carrier Rotary"). El posicionamiento usa RoPE axial 2D con proporciones irracionales áureas (`GoldenIrrational`).

El entrenamiento se realizó con AdamW con decaimiento de peso diferenciado (0,1 para transporte y readout; 0,0 para normas, sesgos y compuertas), EMA `pHEMA` con grupo g=8, GEMM en bf16 y logits de atención forzados a fp32. La model card declara 4000 pasos y 816,1 segundos de tiempo de pared, lo que sugiere un entrenamiento corto de tipo prueba de concepto más que un entrenamiento a escala. No se documenta el número de tokens de entrenamiento ni la composición completa del dataset más allá del identificador `coco256_lucia_scene_doc` (256×256 RGB). Tampoco se especifica si hubo RLHF, DPO o ajuste por preferencias, algo esperable en un modelo de difusión.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 píxeles mediante muestreo rectified flow.
- Muestreo con sampler Midpoint de 25 pasos y classifier-free guidance (la model card reporta evaluaciones con CFG=1.0 y CFG=3.0).
- Condicionamiento textual a través de embeddings de Qwen3.5-0.8B con LoRA simbólico, lo que permite prompts en lenguaje natural (idiomas no declarados).
- Integración nativa con `transformers` mediante `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- Decodificación de latentes a PNG con `AutoencoderKLFlux2`.
- No se documenta soporte de tool calling, function calling, agentes, visión de entrada, audio ni modo de razonamiento explícito. Las etiquetas think pertenecen al LoRA del text encoder, no al trunk generativo.
- Capacidad de ablación controlada: la model card incluye muestras "on/off" y de intercambio de facetas, pensadas para inspeccionar el efecto del condicionamiento.

## Casos de uso

- Investigación en arquitecturas DiT: el checkpoint sirve para reproducir y estudiar el esquema de atención híbrida chordal/softmax y la cross-attention rotatoria FIND, comparando muestras con y sin cada componente mediante las ablaciones publicadas.
- Experimentos de rectified flow a baja resolución: útil para validar recetas de sampler (Midpoint, 25 pasos) y escalas de CFG en un entorno de 256×256 antes de escalar a resoluciones mayores.
- Estudio de condicionamiento simbólico: el par Qwen3.5-0.8B + LoRA `think-symbolic-image` permite analizar cómo representaciones textuales con estructura simbólica afectan la generación visual.
- Docencia y prototipado rápido: con 84 M de parámetros y un repo de 0,3 GB, se puede cargar en una GPU de consumo para demostraciones de difusión en el aula o en talleres.
- Benchmarking interno de VAEs: al usar el VAE de FLUX.2-klein-4B, sirve para medir la fidelidad de reconstrucción y la calidad de decodificación de ese VAE en latentes de 32×32×32.
- Reproducibilidad de estudios comparativos: encaja en pipelines de evaluación tipo "showdown" donde se comparan variantes de atención y posicionamiento bajo el mismo dataset y presupuesto de pasos.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación medida con pHEMA g=8 y sampler Midpoint de 25 pasos, pero todos los valores de calidad figuran como `N/A`.

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | N/A |
| FID (CFG=1.0 / CFG=3.0) (↓) | N/A / N/A |
| KID (CFG=3.0) (↓) | N/A |
| CLIP Score (CFG=1.0 / CFG=3.0) (↑) | N/A / N/A |
| Caption Grounding (own - shuffled, CFG=3.0) (↑) | N/A |
| Pasos de entrenamiento / tiempo de pared | 4000 pasos / 816,1 s |

No se han publicado resultados de benchmarks cuantitativos en la informacion disponible. Solo se aportan métricas de proceso (pasos, tiempo) y muestras cualitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,3 GB en safetensors; sumando el VAE de FLUX.2-klein-4B y el text encoder Qwen3.5-0.8B más su LoRA, el total en bf16 probablemente se sitúa en el rango de 2-4 GB, aunque el autor no publica una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM debería bastar; una RTX 3060/4060 o superior es suficiente para 256×256.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del trunk y la resolución baja.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModel` (soporte nativo declarado); el script `example_inference.py` del repo muestra el flujo completo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, algo esperable al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. El sampler de 25 pasos con CFG=3.0 implica 50 evaluaciones del trunk por imagen (dos pasadas por paso con guidance), pero no se publican tiempos por imagen.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor. A continuación se contrasta con alternativas de la misma categoría (difusión texto-a-imagen de pequeño tamaño), usando solo datos públicos conocidos; los valores del modelo evaluado proceden de la model card.

| Modelo | Parametros (trunk) | Resolucion | Contexto / tokens latentes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-coco256-lucia-0.8b-scene-doc` | 84,4 M | 256×256 | 256 tokens × 128 d | MIT | Hugging Face (0 descargas) |
| Stable Diffusion 1.5 (UNet) | ~860 M | 512×512 | 64×64×4 latentes | CreativeML OpenRAIL-M | Amplia |
| PixArt-alpha (DiT) | ~610 M | 512×512 | 32×32×4 latentes (T5) | OpenRAIL-M | Hugging Face |
| Sana (DiT lineal) | ~600 M (Sana-0.6B) | 1024×1024 | latentes de 32×32 | Permisiva (revisar variante) | Hugging Face |

La comparación cuantitativa de calidad (FID, CLIP) no es posible porque el modelo evaluado no publica esas métricas. En términos de escala, es aproximadamente un orden de magnitud menor que los DiT de referencia y opera a menor resolución.

## Limitaciones y advertencias

- Ausencia total de métricas de calidad publicadas: FID, KID, CLIP y caption grounding figuran como N/A, por lo que no hay evidencia cuantitativa de que el modelo genere imágenes coherentes.
- Entrenamiento muy corto (4000 pasos, ~13,6 minutos de pared), lo que sugiere un estado de convergencia bajo y riesgo alto de artefactos.
- Resolución fija de 256×256; no se documenta soporte para otras resoluciones ni para aspect ratios distintos.
- Idiomas no declarados: el comportamiento multilingüe del condicionamiento textual es desconocido.
- Riesgo de alucinación visual y de desalineación prompt-imagen no cuantificado; sin caption grounding medido no se puede estimar la fidelidad semántica.
- Sesgos desconocidos: no se documenta la composición del dataset `coco256_lucia_scene_doc` ni filtros de contenido, por lo que se heredan los sesgos de la fuente (probablemente COCO) sin mitigación declarada.
- Requiere `trust_remote_code=True`: ejecuta código personalizado del autor, lo que implica un riesgo de seguridad en entornos de producción y obliga a auditar el repositorio antes de usarlo.
- Licencia MIT permite uso comercial, pero al depender del VAE de FLUX.2-klein-4B y del text encoder Qwen3.5-0.8B, deben respetarse las licencias de esos componentes, que no se detallan en la model card.
- Cero descargas y cero likes: no hay validación comunitaria ni reportes de terceros sobre su funcionamiento.
- No apto para producción: es un checkpoint de investigación con fines de ablación, sin garantías de estabilidad, latencia ni calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-scene-doc
- Repositorio de código fuente (geofractal): https://github.com/AbstractEyes/geofractal
- Ruta del trunk en el repo: `src/geofractal/model/unified_flow_dit/`
- Ledger de investigación: `AbstractEyes/gemini-mind` (C003), referenciado en la model card sin URL pública
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B (subfolder `vae`)
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA del text encoder: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Script de inferencia: `example_inference.py` dentro del repositorio del modelo
