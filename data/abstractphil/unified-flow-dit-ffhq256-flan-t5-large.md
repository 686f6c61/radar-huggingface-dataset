# AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large` es un checkpoint de investigación de generación de imágenes reales de 256×256 píxeles, desarrollado por AbstractPhil (AbstractEyes) dentro de la biblioteca geométrica de difusión `geofractal`. Implementa un `UnifiedFlowDiT` (Diffusion Transformer) entrenado con rectified flow sobre latentes del VAE de `black-forest-labs/FLUX.2-klein-4B`, condicionado por embeddings de texto de `google/flan-t5-large` (dimensión 1024). El modelo está orientado a la generación de caras humanas realistas a partir de descripciones textuales, usando el dataset FFHQ a resolución 256×256.

El checkpoint destaca por su arquitectura experimental: 12 capas transformer con `d=512`, 8 cabezas de atención, RoPE axial 2D con codificación `GoldenIrrational`, atención híbrida alternando `[chordal, softmax]` (`Golden_HybridChordal`) y cross-attention rotatoria `FIND` en las capas impares. Incluye además una etapa de especialización `zero-born` con abstención KL (`kl-abstention`) para un especialista de gafas, y un optimizador `pHEMA (g=8)` con AdamW de alcance matricial.

Con 79,7 millones de parámetros totales y un repositorio de solo 0,3 GB, es un modelo pequeño y ligero pensado para investigación en arquitecturas de difusión geométrica, no para producción comercial (licencia CC BY-NC-SA 4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer) con rectified flow |
| Parametros totales | 79.717.920 (trunk: 67.110.416) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt de texto, sin ventana de contexto definida; 256 tokens latentes de 128 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | no disponible (condicionamiento vía flan-t5-large, multilingüe por herencia del encoder, pero no documentado) |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (código `*.py`) |
| Formato de pesos | safetensors (librería transformers, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El trunk `UnifiedFlowDiT` consta de 12 capas con dimensión `d=512` y 8 cabezas de atención (67.110.416 parámetros). Utiliza RoPE axial 2D con codificación `GoldenIrrational`, atención alternando entre mecanismo `chordal` y `softmax` estándar (`Golden_HybridChordal`), y cross-attention rotatoria `FIND` (Unit-Carrier Rotary) en las capas `[1, 3, 5, 7, 9, 11]`. El VAE es el de `FLUX.2-klein-4B` (latente 32×32×32, parches 2×2 → 256 tokens de 128 dimensiones) y el encoder de texto es `google/flan-t5-large` con `cond_dim=1024`.

El entrenamiento se realizó sobre latentes derivados de FFHQ a 256×256 (`AbstractPhil/ffhq_flux_latents_repaired`) durante 10.000 pasos en 4.148,9 segundos. Se usó AdamW de alcance matricial (`wd=0.1` en transporte/readout, `wd=0.0` en normas/sesgos/gates), `pHEMA (g=8)`, GEMMs en bf16 con logits de atención estrictamente en fp32, y muestreo Midpoint de 25 pasos. La etapa 2 añade un especialista `E10` de gafas con trunk congelado y abstención KL (`flow-KL abstention`), que reduce la deriva fuera de dominio a 0,000151 (15,11× menor que el control sin abstención).

## Capacidades

- Generación de imágenes fotorrealistas de caras a 256×256 píxeles condicionada por texto.
- Generación con classifier-free guidance (CFG configurable, evaluado a 1.0 y 3.0).
- Muestreo rectified flow con sampler Midpoint de 25 pasos.
- Especialización de dominio (etapa 2): especialista de gafas con abstención KL para evitar deriva fuera de dominio.
- Condicionamiento textual vía `flan-t5-large` (potencialmente multilingüe por herencia del encoder, no verificado en la model card).
- No se documenta soporte de tool calling, función calling, agentes, visión de entrada ni audio.

## Casos de uso

- Investigación en arquitecturas de difusión geométrica: el modelo sirve como banco de pruebas reproducible para comparar atención `chordal` frente a `softmax`, RoPE `GoldenIrrational` y cross-attention `FIND` en un pipeline de rectified flow con latentes de FLUX.2.
- Generación de caras sintéticas para aumento de datos en investigación de visión por computador: con 256×256 y FFHQ como dominio, es adecuado para experimentos de privacidad o balanceo de datasets no comerciales.
- Estudio de especialización zero-born: la etapa 2 con abstención KL permite investigar cómo añadir un atributo (gafas) sin degradar la distribución base, útil para trabajos sobre edición controlada y evitar olvido catastrófico.
- Validación de samplers y CFG: los valores medidos de FID/KID/CLIP a CFG=1.0 y 3.0 permiten reproducir curvas de calidad frente a coste de guiado en un modelo pequeño (79,7 M de parámetros).
- Prototipado de pipelines text-to-image con VAE de FLUX.2: al reutilizar el VAE de `FLUX.2-klein-4B`, sirve para probar integraciones con `AutoencoderKLFlux2` y el ecosistema `transformers` con `trust_remote_code=True`.
- Docencia y demostraciones de difusión: su tamaño reducido (repo de 0,3 GB) y script de inferencia incluido (`example_inference.py`) lo hacen manejable en entornos académicos con GPU de gama media.

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---|
| Held-Out Validation Velocity MSE ↓ | 0.88788 |
| FID (CFG=1.0 / CFG=3.0) ↓ | 82.522 / 81.128 |
| KID (CFG=3.0) ↓ | 0.00652 |
| CLIP Score (CFG=1.0 / CFG=3.0) ↑ | 21.325 / 24.702 |
| Caption Grounding (own - shuffled, CFG=3.0) ↑ | 0.1156 |
| Training Steps / Wall Time | 10000 pasos / 4148.9 s |

Etapa 2 (especialista `E10` de gafas, trunk congelado):

| Metrica | Con abstención KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Zero-Birth Max Err | 0.0 | 0.0 |
| Toggle-Off (scale=0) Max Err | 0.0 | 0.0 |
| In-Domain v_MSE (Trunk → Spec) ↓ | 0.85149 → 0.85119 | 0.85149 → 0.85267 |
| Off-Domain Drift MSE ↓ | 0.000151 (15.11× menor) | 0.002281 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 79,7 M de parámetros en bf16 (≈160 MB de pesos) más el VAE de FLUX.2 y el encoder flan-t5-large, el consumo dominante proviene de los componentes auxiliares, no del trunk.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer con ≥8 GB de VRAM debería poder ejecutar el pipeline completo con el VAE y el encoder en memoria.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060/4060 o superiores, aunque no hay cifras publicadas.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificar; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de difusión).
- Latencia y throughput: no disponibles; el entrenamiento de 10.000 pasos tardó 4.148,9 s, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large` | 79,7 M (trunk 67,1 M) | 256×256, cond. flan-t5-large | CC BY-NC-SA 4.0 | Hugging Face (77 descargas) |
| `black-forest-labs/FLUX.2-klein-4B` | 4 B (modelo base del VAE) | no disponible | Apache 2.0 | Hugging Face |
| `google/flan-t5-large` | no disponible (encoder) | texto | Apache 2.0 | Hugging Face |

No se dispone de comparativas publicadas frente a otros modelos de difusión de tamaño similar en la información proporcionada. La comparación con FLUX.2-klein-4B no es directa: este checkpoint solo reutiliza su VAE como codificador de latentes, no el modelo generativo completo.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: uso comercial prohibido; además obliga a compartir bajo la misma licencia y a atribuir.
- Entrenado sobre FFHQ, dataset con términos CC BY-NC-SA 4.0 y licencias individuales de Flickr; los usuarios deben respetar las condiciones originales de FFHQ.
- Dominio muy restringido: caras humanas a 256×256; no es un modelo generalista de text-to-image.
- Riesgo de alucinación y artefactos propio de modelos de difusión pequeños (FID ≈ 81–82 en validación), sin garantías de fidelidad al prompt más allá del CLIP Score medido (24,7 a CFG=3.0).
- Idiomas soportados no documentados; el condicionamiento depende de flan-t5-large, pero no se verifica calidad multilingüe.
- Requiere `trust_remote_code=True` y código personalizado (`custom_code`), lo que implica revisar el código antes de ejecutarlo en producción.
- Sesgos de FFHQ (composición demográfica del dataset) se heredan en las generaciones.
- No se documentan cuantizaciones ni optimizaciones de despliegue; el soporte en motores de inferencia estándar (vLLM, TGI) no está verificado.
- Es un checkpoint de investigación (`Real-image research checkpoint`), sin garantías de estabilidad para uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-flan-t5-large
- Repositorio de la biblioteca: https://github.com/AbstractEyes/geofractal
- Modelo base (VAE): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base (encoder): https://huggingface.co/google/flan-t5-large
- Dataset de latentes: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` (en el repositorio de Hugging Face)
