# AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl

## Resumen

`AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl` es un checkpoint de investigación de difusión geométrica para generación de imágenes de caras a 256×256 píxeles, desarrollado por AbstractPhil dentro de la biblioteca AbstractEyes/geofractal. Implementa una arquitectura `UnifiedFlowDiT` (Diffusion Transformer con rectified flow) de 12 capas y dimensión 512, con 86 millones de parámetros totales, que combina un VAE de FLUX.2-klein-4B para codificar latentes de 32×32×32 y un codificador de texto FLAN-T5-XL (cond_dim=2048) para el condicionamiento.

El modelo se entrena sobre latentes derivados del dataset Flickr-Faces-HQ (FFHQ) reparados, y destaca por incorporar innovaciones como RoPE axial 2D con constantes irracionales áureas, atención híbrida alternando chordal y softmax, y cross-attention rotacional tipo FIND en capas impares. Además, incluye una etapa de especialización congelada (zero-born specialist) para la característica "glasses" con mecanismo de abstención KL que reduce el drift fuera de dominio.

Es relevante como ejemplo de investigación abierta sobre arquitecturas DiT alternativas, no como modelo de producción: su licencia CC BY-NC-SA 4.0 restringe el uso comercial y su dominio está acotado a caras sintéticas de 256×256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8, RoPE axial 2D GoldenIrrational, atención híbrida [chordal, softmax], cross-attention FIND en capas [1,3,5,7,9,11] |
| Parametros totales | 86.015.520 (trunk 73.408.016 + componentes asociados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (condicionamiento por FLAN-T5-XL, 256 tokens latentes de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (condicionamiento textual vía FLAN-T5-XL) |
| Licencia | CC BY-NC-SA 4.0 para pesos; Apache 2.0 para archivos de código |
| Formato de pesos | safetensors |
| Resolucion de salida | 256×256 RGB |
| VAE | black-forest-labs/FLUX.2-klein-4B (latente 32×32×32, parches 2×2 → 256 tokens × 128-d) |
| Codificador de texto | google/flan-t5-xl (cond_dim=2048) |
| Dataset de entrenamiento | AbstractPhil/ffhq_flux_latents_repaired (derivado de FFHQ) |
| Tamano del repo | 0.3 GB |

## Arquitectura y entrenamiento

El trunk `UnifiedFlowDiT` consta de 12 capas transformer con dimensión 512 y 8 cabezas de atención, y emplea un esquema de rectified flow en lugar de difusión DDPM clásica. La codificación posicional usa RoPE axial 2D con constantes irracionales áureas (`GoldenIrrational`), y la atención alterna entre mecanismos chordal y softmax (`Golden_HybridChordal`). Las capas impares incorporan cross-attention rotacional tipo `FIND` sobre el condicionamiento textual de FLAN-T5-XL. El VAE de FLUX.2-klein-4B comprime imágenes 256×256 a latentes 32×32×32 que se parchean en 2×2 para producir 256 tokens de dimensión 128.

El entrenamiento se realizó durante 10.000 pasos (4.261 segundos de reloj) con AdamW de matriz con alcance (wd=0.1 en transporte/readout, wd=0.0 en normas, sesgos y gates), EMA con `pHEMA (g=8)` y GEMM en bf16 con logits de atención estrictamente en fp32. Sobre este checkpoint se añadió una etapa 2 de especialista congelado (`E10`, zero-born) para la característica "glasses", con abstención KL que reduce el drift fuera de dominio 13,78× respecto al control sin abstención.

## Capacidades

- Generación de imágenes de caras sintéticas a 256×256 RGB condicionadas por texto.
- Muestreo con rectified flow mediante sampler Midpoint de 25 pasos y guidance CFG (evaluado a CFG=1.0 y CFG=3.0).
- Condicionamiento textual en lenguaje natural vía FLAN-T5-XL.
- Especialización toggleable para la característica "glasses" con zero-birth exacto (error máximo 0.0 al activar y al desactivar con scale=0).
- Abstención fuera de dominio mediante KL con drift medido de 0.000164 MSE.
- Carga nativa vía `AutoModel.from_pretrained(..., trust_remote_code=True)`.
- No soporta tool calling, agentes, visión de entrada, audio ni modo thinking.

## Casos de uso

- Investigación en arquitecturas DiT alternativas: el checkpoint permite reproducir y comparar mecanismos de atención chordal/softmax, RoPE áureo y cross-attention FIND frente a DiT estándar sobre un dataset acotado como FFHQ.
- Estudio de rectified flow y samplers midpoint: útil para analizar trade-offs entre pasos de muestreo, CFG y métricas FID/KID en un régimen de 256×256.
- Evaluación de especialización congelada con abstención KL: el diseño zero-born specialist con toggles permite estudiar cómo añadir atributos (gafas) sin degradar el dominio base, con métricas de drift cuantificadas.
- Generación de caras sintéticas para aumentación de datos de investigación: siempre que se respete la licencia CC BY-NC-SA 4.0 y la atribución a FFHQ, puede usarse en pipelines académicos de reconocimiento facial no comercial.
- Benchmark de condicionamiento textual débil: al usar FLAN-T5-XL como codificador, sirve para estudiar límites de caption grounding (0.1154 medido) en modelos texto-a-imagen pequeños.
- Prototipado de decodificación con VAE de FLUX.2: permite integrar el VAE de FLUX.2-klein-4B en flujos de generación latente a 256×256 y validar su reconstrucción.
- Docencia y formación: ejemplo compacto (86M parámetros, repo de 0.3 GB) para explicar DiT, rectified flow y cross-attention rotacional con código abierto Apache 2.0.

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE ↓ | 0.88955 |
| FID (CFG=1.0 / CFG=3.0) ↓ | 82.24 / 83.003 |
| KID (CFG=3.0) ↓ | 0.00709 |
| CLIP Score (CFG=1.0 / CFG=3.0) ↑ | 21.592 / 24.843 |
| Caption Grounding (own - shuffled, CFG=3.0) ↑ | 0.1154 |
| Pasos de entrenamiento / tiempo | 10000 / 4261.0 s |

Etapa 2 (especialista zero-born `E10`, "glasses"):

| Metrica | Con abstención KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Zero-Birth Max Err | 0.0 | 0.0 |
| Toggle-Off (scale=0) Max Err | 0.0 | 0.0 |
| In-Domain v_MSE (Trunk → Spec) ↓ | 0.85405 → 0.85395 | 0.85405 → 0.85538 |
| Off-Domain Drift MSE ↓ | 0.000164 (13.78× menor) | 0.00226 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de generación de imagen; las métricas anteriores son las únicas disponibles en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 86M parámetros en bf16 el trunk ocupa aproximadamente 0,17 GB, más el VAE de FLUX.2-klein-4B y el codificador FLAN-T5-XL (que dominan el consumo). El repo completo ocupa 0,3 GB.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, el trunk cabe en cualquier GPU consumer moderna; el cuello de botella será el VAE y el text encoder.
- Cabe en consumer GPU: sí, previsiblemente en RTX 3090/4090 o superiores, aunque no hay cifras oficiales.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un DiT de difusión).
- Latencia y throughput: no disponibles. El entrenamiento reporta 10.000 pasos en 4.261 s, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl | 86M (trunk 73,4M) | 256×256, condicionamiento FLAN-T5-XL | FID 82,24 (CFG=1), KID 0,00709 | CC BY-NC-SA 4.0 | Hugging Face, 70 descargas |
| DiT-XL/2 (referencia) | ~675M | 256×256 / 512×512 | FID ~2,27 en ImageNet 256 | MIT (código) | Repositorios de investigación |
| PixArt-α | ~600M | 1024×1024 | FID competitivo en COCO | OpenRAIL-M | Hugging Face |
| FLUX.2-klein-4B (base del VAE) | ~4B | Múltiples resoluciones | No comparable directamente | Apache 2.0 | Hugging Face |

La comparativa es orientativa: los modelos de referencia no se han evaluado sobre FFHQ con las mismas métricas, por lo que las cifras no son directamente comparables. No hay alternativas equivalentes publicadas con la misma arquitectura híbrida chordal/softmax.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohíbe el uso comercial y obliga a compartir bajo la misma licencia. Los archivos de código son Apache 2.0, pero el checkpoint no.
- Entrenado sobre FFHQ, que a su vez tiene licencia CC BY-NC-SA 4.0 y licencias individuales de Flickr; los usuarios deben respetar los términos de atribución aguas abajo.
- Dominio muy acotado: solo caras sintéticas a 256×256. No generaliza a otras categorías ni resoluciones.
- FID elevado (82,24 en CFG=1.0; 83,003 en CFG=3.0) para los estándares actuales de generación de imagen; calidad visual limitada.
- Caption grounding bajo (0.1154): el condicionamiento textual es débil, con FLAN-T5-XL como codificador y sin datos de idiomas declarados.
- Riesgo de alucinación visual y artefactos propios de un modelo pequeño entrenado solo 10.000 pasos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del autor; revisar antes de desplegar.
- Sin cuantizaciones publicadas, sin datos de latencia y sin soporte documentado de tool calling, agentes o multimodalidad de entrada.
- Checkpoint de investigación con 70 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-flan-t5-xl
- Biblioteca fuente: https://github.com/AbstractEyes/geofractal
- Dataset de entrenamiento: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Modelo base (VAE): https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Modelo base (text encoder): https://huggingface.co/google/flan-t5-xl
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: example_inference.py (incluido en el repositorio del modelo)
