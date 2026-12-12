# AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2

## Resumen

`unified-flow-dit-coco256-lucia-0.8b-v1.2` es un checkpoint de investigación de generación de imágenes texto-a-imagen desarrollado por AbstractPhil dentro del proyecto geofractal / AbstractEyes. Se trata de un modelo de difusión con arquitectura DiT (Diffusion Transformer) denominada `UnifiedFlowDiT`, entrenado con rectified flow sobre el dataset COCO a resolución 256×256. A pesar del sufijo "0.8b" en el nombre, el tronco del modelo tiene 67.110.432 parámetros, y el total del sistema incluye un VAE FLUX.2-klein-4B y un text encoder Qwen3.5-0.8B con un adaptador LoRA.

El modelo resuelve el problema de la generación de imágenes condicionada por texto a baja resolución, incorporando innovaciones técnicas poco habituales: RoPE axial 2D con offsets irracionales ("GoldenIrrational"), atención híbrida que alterna mecanismos chordal y softmax, y una cross-attention rotatoria denominada FIND (Unit-Carrier Rotary) que permite control de bounding boxes mediante fases. Incorpora además un esquema de EMA denominado pHEMA con grupo g=8.

Es relevante ahora por su carácter de catálogo de investigación reproducible: publica métricas de evaluación medibles (FID, KID, CLIP Score, velocity MSE) y ablaciones causales del mecanismo FIND, lo que lo convierte en una referencia útil para investigadores que estudian atención híbrida, control espacial en difusión y entrenamiento con rectified flow en transformers. No está pensado como modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `UnifiedFlowDiT` (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8 |
| Parámetros totales | 67.110.432 (tronco DiT) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por 256 tokens de imagen latente × 128 dimensiones; longitud de prompt no especificada) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp32; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (el text encoder Qwen3.5-0.8B es multilingüe, pero el modelo no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco es un Diffusion Transformer de 12 capas con dimensión 512 y 8 cabezas de atención, que opera sobre latentes del VAE `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 que producen 256 tokens de 128 dimensiones). La atención es híbrida: alterna capas de atención chordal y softmax, con RoPE axial 2D basado en offsets irracionales ("GoldenIrrational"). La cross-attention con el texto usa el mecanismo FIND (Unit-Carrier Rotary) en las capas [1, 3, 5, 7, 9, 11], que codifica fases de bounding boxes para control espacial. El condicionamiento textual proviene de Qwen3.5-0.8B con el LoRA `qwen3.5-0.8b-think-symbolic-image` (cond_dim=1024).

El entrenamiento usa rectified flow con 12.000 pasos (5.081,4 s de tiempo de pared) sobre el track `coco256` (imágenes RGB de 256×256). El optimizador es un AdamW con alcance matricial auditado ("F12 Scoped Matrix"): weight decay 0,1 en transporte y readout, 0,0 en normas, sesgos y compuertas. Se emplea EMA con pHEMA (g=8) y GEMMs en bf16 con logits de atención estrictamente en fp32. No se documenta RLHF ni DPO (es un modelo de difusión, no de lenguaje). El muestreo de referencia es un sampler Midpoint de 25 pasos con CFG=3,0.

## Capacidades

- Generación de imágenes texto-a-imagen a 256×256 píxeles RGB.
- Control espacial de objetos mediante bounding boxes a través del mecanismo FIND (fases rotatorias en cross-attention).
- Condicionamiento textual multilingüe potencial vía Qwen3.5-0.8B (no declarado oficialmente).
- Abstención calibrada ("kl-abstention") y especialización "zero-born" como rasgos de diseño del checkpoint.
- Inferencia nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificación con `AutoencoderKLFlux2`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta visión de entrada, audio ni modo thinking.

## Casos de uso

- Investigación en atención híbrida: el modelo permite reproducir y extender experimentos sobre la alternancia chordal/softmax y medir su efecto en FID y velocity MSE con el script `example_inference.py`.
- Estudio de control espacial en difusión: el mecanismo FIND con fases de bounding boxes sirve para investigar condicionamiento posicional en cross-attention, comparando las condiciones FIND_ON, FIND_OFF y WRONG_PHASE documentadas en la model card.
- Benchmarking de rectified flow a baja resolución: con métricas publicadas (FID 152,783 con CFG=3,0; KID 0,01049) sirve como línea base reproducible en el dataset coco256 para comparar nuevos samplers o schedules.
- Docencia y divulgación: su tamaño compacto (67 M de parámetros en el tronco, repo de 0,3 GB) permite ejecutar el pipeline completo en una sola GPU consumer para demostrar el funcionamiento interno de un DiT.
- Prototipado de pipelines texto-a-imagen con VAE FLUX.2: útil para validar integraciones de `AutoencoderKLFlux2` y del text encoder Qwen3.5 con LoRA antes de escalar a modelos mayores.
- Estudio de calibración y abstención: los rasgos kl-abstention y zero-born permiten investigar comportamientos de abstención en modelos generativos y su impacto en la fidelidad al prompt (caption grounding 0,0808 con CFG=3,0).

## Benchmarks y rendimiento

Evaluación medida con pHEMA g=8 y sampler Midpoint de 25 pasos, según la model card:

| Métrica | Valor |
|---|---:|
| Velocity MSE en validación retenida (↓) | 0,97845 |
| FID con CFG=1,0 (↓) | 198,746 |
| FID con CFG=3,0 (↓) | 152,783 |
| KID con CFG=3,0 (↓) | 0,01049 |
| CLIP Score con CFG=1,0 (↑) | 19,791 |
| CLIP Score con CFG=3,0 (↑) | 21,992 |
| Caption grounding (propio − barajado, CFG=3,0) (↑) | 0,0808 |

Ablación causal del mecanismo FIND (fotos reales multiobjeto):

| Condición | Velocity MSE (↓) | BBox CLIP grounding (↑) |
|---|---:|---:|
| FIND_ON (fases de bbox emparejadas) | 0,97845 | 0,0856 |
| FIND_OFF (control fallido) | 0,98615 | 0,0553 |
| WRONG_PHASE (control fallido) | 0,98256 | 0,0658 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a un modelo de imagen) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 0,3 GB y el tronco tiene 67 M de parámetros, pero hay que sumar el VAE FLUX.2-klein-4B y el text encoder Qwen3.5-0.8B con LoRA, que dominan el consumo.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GPU consumer reciente (RTX 3090, RTX 4090) debería bastar para el pipeline completo en bf16.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del tronco, aunque el VAE y el text encoder externos condicionan el requisito real.
- Opciones de despliegue: `transformers` con `AutoModel` y `trust_remote_code=True`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el muestreo de referencia es de 25 pasos Midpoint con CFG=3,0, lo que implica dos pasadas por paso (condicional y no condicional).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. A modo orientativo por categoría (DiT texto-a-imagen de baja resolución para investigación), podrían considerarse alternativas como DiT original (Peebles y Xie) o modelos pequeños de rectified flow, pero no se han proporcionado métricas de estos para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| unified-flow-dit-coco256-lucia-0.8b-v1.2 | 67.110.432 (tronco) | no disponible | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolución limitada a 256×256 píxeles; no apto para producción de imágenes de alta calidad.
- FID de 152,783 con CFG=3,0, muy por encima de modelos generativos actuales; la calidad visual es propia de un checkpoint de investigación.
- Riesgo elevado de alucinación visual y de desalineación con el prompt; el caption grounding medido es bajo (0,0808).
- Sesgos del dataset COCO (composición demográfica, sesgos de anotación) transferibles al modelo; no se documentan mitigaciones.
- Idiomas soportados no declarados; el comportamiento multilingüe depende del text encoder externo y no está evaluado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; auditar `modeling_*.py` antes de usar en entornos sensibles.
- Depende de pesos externos (VAE FLUX.2-klein-4B y Qwen3.5-0.8B con LoRA), con sus propias licencias y requisitos de descarga.
- Licencia MIT permite uso comercial, pero el modelo no está validado para producción y las dependencias externas pueden imponer restricciones adicionales.
- Sin descargas ni likes en el momento de la ficha; comunidad y soporte inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-0.8b-v1.2
- Repositorio del código fuente: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Ledger de investigación: `AbstractEyes/gemini-mind` (C003)
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA del text encoder: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Script de inferencia: `example_inference.py` en el repositorio del modelo
