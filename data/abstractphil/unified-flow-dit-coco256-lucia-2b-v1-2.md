# AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2

## Resumen

`unified-flow-dit-coco256-lucia-2b-v1.2` es un checkpoint de investigación para generación de imágenes texto-a-imagen desarrollado por AbstractPhil dentro del proyecto AbstractEyes / geofractal. A pesar del sufijo "2b" en el nombre, el modelo es un Diffusion Transformer (DiT) compacto de 73,4 millones de parámetros, entrenado sobre el conjunto de datos COCO a resolución 256×256. Se enmarca en el "Flagship Showdown" C003 del proyecto, una comparativa interna de arquitecturas.

El modelo emplea una arquitectura `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas de atención, combinando rectified flow con atención híbrida (alternando atención cordal y softmax) y RoPE axial 2D con fases irracionales doradas. Utiliza el VAE de FLUX.2-klein-4B para codificar y decodificar imágenes, y un text encoder Qwen3.5-2B con un adaptador LoRA específico para condicionamiento simbólico.

Su relevancia es fundamentalmente de investigación: explora innovaciones como el control de bounding boxes mediante atención cruzada rotatoria (FIND), la abstención KL y el sampler midpoint de 25 pasos. No está pensado como modelo de producción, sino como artefacto reproducible de un experimento arquitectónico con métricas de evaluación auditadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow) |
| Parametros totales | 73.408.032 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por text encoder Qwen3.5-2B, cond_dim=2048) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El trunk es un `UnifiedFlowDiT` de 12 capas, `d=512`, 8 cabezas, con 73.408.016 parámetros. Incorpora RoPE axial 2D con fases `GoldenIrrational` y atención híbrida alternante `[chordal, softmax]` (variante `Golden_HybridChordal`). La atención cruzada con el condicionamiento textual utiliza Unit-Carrier Rotary `FIND` en las capas impares (`find_layers=[1, 3, 5, 7, 9, 11]`), un mecanismo que permite control posicional mediante fases de bounding box. La imagen se procesa a través del VAE de `black-forest-labs/FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 → 256 tokens de 128 dimensiones), y el texto mediante `Qwen/Qwen3.5-2B` más el LoRA `AbstractPhil/qwen3.5-2b-think-symbolic-image` con `cond_dim=2048`.

El entrenamiento usó el optimizador `F12` Scoped Matrix AdamW (weight decay 0,1 en transporte/readout y 0,0 en normas, biases y gates), EMA `pHEMA (g=8)`, GEMMs en bf16 con logits de atención estrictamente en fp32. Se realizaron 12.000 pasos en 5.227,5 segundos sobre el dataset `coco256` (256×256 RGB). El muestreo emplea un sampler midpoint de 25 pasos con classifier-free guidance.

## Capacidades

- Generación de imágenes texto-a-imagen a resolución 256×256 sobre fotografías reales (dominio COCO).
- Control posicional de objetos mediante bounding boxes a través del mecanismo FIND (fases rotatorias en atención cruzada).
- Condicionamiento textual simbólico mediante el text encoder Qwen3.5-2B con LoRA especializado.
- Sampler midpoint determinista de 25 pasos con CFG ajustable (1.0 y 3.0 evaluados).
- Abstención KL (`kl-abstention`) como mecanismo de regularización de la distribución latente.
- No soporta tool calling, function calling, agentes, visión de entrada ni audio.
- Capacidades multilingües: no disponibles (dependen del text encoder, no documentadas).

## Casos de uso

- Investigación en arquitecturas DiT: sirve como punto de partida reproducible para estudiar atención híbrida cordal/softmax y RoPE con fases irracionales doradas, dado que el código fuente está publicado en `AbstractEyes/geofractal`.
- Estudio de control espacial por bounding boxes: el mecanismo FIND permite experimentar con condicionamiento posicional de objetos en generación de imágenes, comparando `FIND_ON`, `FIND_OFF` y `WRONG_PHASE` con las métricas de ablación publicadas.
- Reproducción de experimentos de rectified flow: el checkpoint y el script `example_inference.py` permiten replicar el muestreo midpoint de 25 pasos con CFG=3.0 y verificar los valores de FID, KID y CLIP reportados.
- Benchmarking interno de VAEs: al usar el VAE de FLUX.2-klein-4B, permite comparar el rendimiento del trunk DiT frente a otros modelos que compartan ese mismo decodificador.
- Docencia y divulgación: el tamaño reducido (73 M de parámetros, repo de 0,3 GB) y la licencia MIT lo hacen adecuado para demostraciones de diffusion transformers en entornos con recursos limitados.
- Pruebas de concepto de generación condicionada por layout: para prototipar pipelines donde se especifiquen posiciones de objetos, aunque con la advertencia de la baja calidad fotográfica (FID 148,6).

## Benchmarks y rendimiento

Resultados medidos con `pHEMA g=8` y sampler midpoint de 25 pasos, según la model card:

| Metrica | Valor |
|---|---:|
| Velocity MSE en validación (held-out) ↓ | 0,97805 |
| FID con CFG=1.0 ↓ | 195,303 |
| FID con CFG=3.0 ↓ | 148,642 |
| KID con CFG=3.0 ↓ | 0,00817 |
| CLIP Score con CFG=1.0 ↑ | 20,108 |
| CLIP Score con CFG=3.0 ↑ | 22,485 |
| Caption grounding (own − shuffled, CFG=3.0) ↑ | 0,0902 |
| Pasos de entrenamiento / tiempo | 12.000 pasos / 5.227,5 s |

Ablación del control FIND con bounding boxes sobre fotos reales multiobjeto:

| Condicion | Velocity MSE ↓ | BBox CLIP Grounding ↑ |
|---|---:|---:|
| FIND_ON (fases BBox emparejadas) | 0,97805 | 0,0984 |
| FIND_OFF (control fallido) | 0,98516 | 0,0578 |
| WRONG_PHASE (control fallido) | 0,98218 | 0,074 |

No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el trunk DiT en bf16 (73 M de parámetros ≈ 0,15 GB), más el VAE de FLUX.2-klein-4B y el text encoder Qwen3.5-2B, que dominan el consumo total; el conjunto completo requiere presumiblemente varios GB, aunque el dato exacto no está disponible.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) debería ser suficiente para el trunk; el VAE y el text encoder condicionan el requisito real.
- Cabe en GPU consumer: sí, con alta probabilidad, dado el tamaño del repo (0,3 GB) y los 73 M de parámetros.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificación, según el script `example_inference.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unified-flow-dit-coco256-lucia-2b-v1.2 | 73,4 M (trunk) | no disponible | 256×256 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (DiT de investigación sobre COCO a 256×256) en la documentación proporcionada.

## Limitaciones y advertencias

- Calidad de imagen limitada: FID de 148,642 con CFG=3.0 sobre COCO es un valor alto para estándares de producción; el modelo es un artefacto de investigación, no un generador listo para uso comercial.
- Resolución fija de 256×256, insuficiente para la mayoría de aplicaciones reales.
- Dominio restringido a COCO: el rendimiento fuera de fotografías naturales similares al dataset de entrenamiento es incierto.
- Riesgo de sesgos heredados de COCO (representación demográfica y de escenas sesgada).
- Riesgo de alucinación visual: el modelo puede generar objetos o composiciones inconsistentes con el prompt, especialmente con captions complejos.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del text encoder Qwen3.5-2B y no ha sido evaluado.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; auditar antes de desplegar.
- Solo 12.000 pasos de entrenamiento y 5.227,5 s de wall time, lo que sugiere un ajuste limitado y posible infraentrenamiento.
- Licencia MIT permite uso comercial, pero la ausencia de garantías y la calidad del modelo desaconsejan producción sin validación adicional.
- Dependencia de componentes externos (VAE de FLUX.2-klein-4B y text encoder Qwen3.5-2B) cuyas licencias deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-coco256-lucia-2b-v1.2
- Repositorio fuente: https://github.com/AbstractEyes/geofractal
- LoRA del text encoder: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Text encoder: https://huggingface.co/Qwen/Qwen3.5-2B
- Script de inferencia: `example_inference.py` (incluido en el repo del modelo)
- Research ledger: `AbstractEyes/gemini-mind` (C003)
