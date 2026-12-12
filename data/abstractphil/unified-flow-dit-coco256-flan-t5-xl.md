# AbstractPhil/unified-flow-dit-coco256-flan-t5-xl

## Resumen

`unified-flow-dit-coco256-flan-t5-xl` es un checkpoint de investigación de generación de imágenes texto-a-imagen desarrollado por AbstractPhil dentro del proyecto geofractal / AbstractEyes. Se trata de un Diffusion Transformer (DiT) de 73,4 millones de parámetros entrenado sobre el conjunto COCO a resolución 256×256, que combina un tronco `UnifiedFlowDiT` de 12 capas con un codificador de texto Flan-T5-XL congelado y el VAE de FLUX.2-klein-4B para la decodificación de latentes.

El modelo no busca competir con generadores de imágenes de gran escala, sino servir como banco de pruebas reproducible para técnicas de atención y control estructural: incorpora RoPE axial bidimensional con frecuencias irracionales (GoldenIrrational), atención híbrida alternada entre variantes chordal y softmax (`Golden_HybridChordal`), y una atención cruzada rotatoria denominada FIND aplicada en las capas impares. El checkpoint se publica con soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`.

Es relevante ahora por su enfoque en el control de cajas delimitadoras (bbox) mediante fases rotatorias en la atención cruzada, un mecanismo poco habitual que el autor evalúa con ablaciones explícitas frente a controles fallidos. El modelo se distribuye bajo licencia MIT y su tamaño reducido (0,3 GB de repositorio) lo hace accesible para experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer, rectified flow) |
| Parametros totales | 73.408.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por Flan-T5-XL, `cond_dim=2048`) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (el codificador Flan-T5-XL es multilingüe, pero el modelo no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 12 capas con dimensión oculta `d=512` y 8 cabezas de atención, entrenado con formulación de rectified flow. La atención utiliza RoPE axial 2D con frecuencias irracionales basadas en la proporción áurea (`GoldenIrrational`) y alterna entre atención chordal y softmax capa a capa (`Golden_HybridChordal`). Las capas `[1, 3, 5, 7, 9, 11]` incorporan atención cruzada rotatoria Unit-Carrier `FIND`, que codifica fases rotatorias para el control de cajas delimitadoras sobre las características de texto.

El condicionamiento textual proviene de `google/flan-t5-xl` (dimensión 2048) y la decodificación latente usa el VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2, 256 tokens de 128 dimensiones). El entrenamiento empleó el optimizador AdamW con decaimiento de peso diferenciado (0,1 para transporte/readout, 0,0 para normas, sesgos y puertas), EMA por bloques `pHEMA (g=8)` y GEMMs en bf16 con logits de atención estrictamente en fp32. Se realizaron 12.000 pasos en 5.221,6 segundos sobre el conjunto `coco256`. No se documenta el número de tokens de entrenamiento ni si hubo RLHF o DPO (no aplicable en un modelo de difusión).

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 sobre dominio fotorrealista (COCO).
- Control espacial mediante cajas delimitadoras a través de la atención cruzada rotatoria FIND (fases coincidentes con bbox objetivo).
- Muestreo con classifier-free guidance (evaluado a CFG=1.0 y CFG=3.0) y sampler Midpoint de 25 pasos.
- Aceptación de condicionamiento textual de Flan-T5-XL, lo que hereda cierta cobertura multilingüe del codificador.
- Integración con `transformers` mediante `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificación con `AutoencoderKLFlux2`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión de entrada ni audio.

## Casos de uso

- Investigación en control espacial de difusión: el modelo permite reproducir la ablación FIND_ON / FIND_OFF / WRONG_PHASE para estudiar cómo las fases rotatorias de atención cruzada afectan al anclaje de objetos en cajas delimitadoras.
- Banco de pruebas de atención híbrida: sirve para comparar atención chordal frente a softmax en un DiT pequeño y reproducible, con métricas de velocidad MSE y FID ya publicadas.
- Prototipado académico de rectified flow: su tamaño (73 M de parámetros) permite entrenar y evaluar variantes en una sola GPU consumer en horas, no días.
- Generación de imágenes sintéticas a baja resolución para aumentación de datasets de visión por computador (256×256, dominio COCO).
- Estudio de decodificadores VAE: al usar el VAE de FLUX.2-klein-4B, permite aislar el efecto del decodificador frente al tronco generativo en experimentos controlados.
- Docencia y reproducción de resultados: el checkpoint incluye script de inferencia (`example_inference.py`) y muestras decodificadas, lo que facilita la verificación independiente de las métricas declaradas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocity MSE en validación (held-out) ↓ | 0,97695 |
| FID (CFG=1.0) ↓ | 194,786 |
| FID (CFG=3.0) ↓ | 144,705 |
| KID (CFG=3.0) ↓ | 0,00611 |
| CLIP Score (CFG=1.0) ↑ | 20,402 |
| CLIP Score (CFG=3.0) ↑ | 23,159 |
| Caption grounding (propia − barajada, CFG=3.0) ↑ | 0,1015 |

Ablación de control FIND sobre fotos reales multiobjeto:

| Condición | Velocity MSE ↓ | BBox CLIP grounding ↑ |
|---|---:|---:|
| FIND_ON (fases bbox coincidentes) | 0,97695 | 0,1111 |
| FIND_OFF (control fallido) | 0,98382 | 0,0595 |
| WRONG_PHASE (control fallido) | 0,98157 | 0,0781 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tronco ocupa unos 0,3 GB en safetensors; sumando el VAE de FLUX.2-klein-4B y Flan-T5-XL, la inferencia completa requiere del orden de varios GB, aunque el autor no publica una cifra exacta (no disponible).
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM debería bastar para el tronco; el cuello de botella es el codificador de texto y el VAE (no confirmado por el autor).
- Cabe en GPU consumer (RTX 3060/4060/4090) con margen para el tronco; el VAE de FLUX.2-klein-4B puede requerir más memoria si se carga en fp32.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModel`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de difusión).
- Latencia y throughput: no publicados; el entrenamiento de 12.000 pasos tardó 5.221,6 s, pero no se indica el hardware empleado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unified-flow-dit-coco256-flan-t5-xl | 73,4 M | 256×256 | FID 144,7 (CFG=3.0), KID 0,00611 | MIT | Hugging Face |
| Alternativas de la misma categoría (DiT pequeños para investigación) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Resolución fija de 256×256; no se documenta soporte para otras resoluciones.
- Entrenado exclusivamente sobre COCO (`coco256`), lo que limita la diversidad de dominio y favorece sesgos del dataset (escenas cotidianas, sesgos demográficos y geográficos propios de COCO).
- FID de 144,7 es alto en términos absolutos; la calidad visual es propia de un modelo de investigación, no de producción.
- Riesgo de alucinación visual y de desalineación con el prompt fuera de las distribuciones de COCO.
- El control por cajas delimitadoras depende de la fase rotatoria FIND; con fases incorrectas el anclaje cae (grounding 0,0781 frente a 0,1111).
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; auditar antes de usar en entornos sensibles.
- No se declaran idiomas soportados ni se evalúa el multilingüismo, aunque el codificador Flan-T5-XL sea multilingüe.
- Licencia MIT permite uso comercial, pero el VAE de FLUX.2-klein-4B y Flan-T5-XL tienen sus propias licencias que deben verificarse por separado.
- Sin datos de latencia, throughput ni VRAM exacta publicados; no apto para planificación de producción sin medición previa.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-flan-t5-xl
- Repositorio fuente: https://github.com/AbstractEyes/geofractal (`src/geofractal/model/unified_flow_dit/`)
- Ledger de investigación: `AbstractEyes/gemini-mind` (`C003`)
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Codificador de texto: https://huggingface.co/google/flan-t5-xl
- Script de inferencia: `example_inference.py` en el repositorio del modelo
