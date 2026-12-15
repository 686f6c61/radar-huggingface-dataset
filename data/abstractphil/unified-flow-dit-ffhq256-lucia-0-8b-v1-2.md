# AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2

## Resumen

`unified-flow-dit-ffhq256-lucia-0.8b-v1.2` es un checkpoint de investigacion de generacion de imagenes de caras (256x256 RGB) desarrollado por AbstractPhil (AbstractEyes) dentro de la libreria de difusion geometrica `geofractal`. Se trata de un modelo `UnifiedFlowDiT` de tipo Diffusion Transformer entrenado con rectified flow sobre latentes del VAE de FLUX.2-klein-4B, condicionado por texto mediante un encoder Qwen3.5-0.8B con un LoRA especifico.

El modelo resuelve la generacion text-to-image de retratos sinteticos a partir de descripciones en lenguaje natural, con un trunk de 12 capas, dimension 512 y 8 cabezas (67,1 millones de parametros en el trunk; 79,7 millones en pesos completos segun metadatos del Hub). Su interes tecnico radica en innovaciones de arquitectura como `Golden_HybridChordal` (atencion alternada chordal/softmax con RoPE axial 2D irracional), cross-attention rotatoria `FIND` en capas impares y un especialista "zero-born" con abstencion KL que permite anadir capacidades (por ejemplo, gafas) sin degradar el dominio base.

Es relevante ahora como ejemplo reproducible de investigacion abierta en difusion geometrica y especializacion modular de modelos generativos, con evaluacion publicada (FID, KID, CLIP Score) y soporte nativo de `AutoModel` de Hugging Face mediante `trust_remote_code=True`. Su licencia CC BY-NC-SA 4.0 lo restringe a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (Diffusion Transformer con rectified flow), 12 capas, d=512, h=8, RoPE axial 2D GoldenIrrational, atencion alternada chordal/softmax, cross-attention FIND |
| Parametros totales | 79.717.920 (metadatos del Hub); trunk: 67.110.416 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, entrenamiento en bf16 con logits de atencion en fp32) |
| Idiomas soportados | No disponible (condicionamiento textual via Qwen3.5-0.8B + LoRA) |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 (archivos .py) |
| Formato de pesos | safetensors (libreria transformers, custom_code con trust_remote_code=True) |

## Arquitectura y entrenamiento

El trunk es un `UnifiedFlowDiT` de 12 capas con dimension 512 y 8 cabezas, que opera sobre latentes de 32x32x32 del VAE de `black-forest-labs/FLUX.2-klein-4B` (subfolder `vae`), parcheados 2x2 hasta 256 tokens de dimension 128. Usa RoPE axial 2D `GoldenIrrational`, atencion alternada `[chordal, softmax]` bajo el esquema `Golden_HybridChordal`, y cross-attention rotatoria `FIND` en las capas `[1, 3, 5, 7, 9, 11]`. El condicionamiento textual proviene de `Qwen/Qwen3.5-0.8B` con el LoRA `AbstractPhil/qwen3.5-0.8b-think-symbolic-image` (cond_dim=1024).

El entrenamiento se realizo sobre el dataset `AbstractPhil/ffhq_flux_latents_repaired`, derivado de latentes de FFHQ (256x256), durante 10.000 pasos en 4.151,3 segundos. Se uso optimizador AdamW con weight decay diferenciado (0,1 para transporte/readout, 0,0 para normas, biases y gates), EMA `pHEMA (g=8)`, GEMMs en bf16 y logits de atencion estrictamente en fp32. Incluye una etapa 2 de especialista "zero-born" `E10` para fotos reales con gafas, con abstencion Flow-KL que reduce el drift fuera de dominio 14,07 veces respecto al control sin abstencion.

## Capacidades

- Generacion text-to-image de retratos sinteticos a 256x256 RGB condicionada por prompt.
- Muestreo con rectified flow: sampler Midpoint de 25 pasos y classifier-free guidance (CFG) configurable (evaluado a CFG=1.0 y CFG=3.0).
- Especializacion modular zero-born: permite anadir un especialista (por ejemplo, gafas) con error cero al nacer y al desactivarse (scale=0).
- Abstencion Flow-KL para evitar deriva fuera de dominio al activar especialistas.
- Integracion nativa con `AutoModel.from_pretrained(..., trust_remote_code=True)` y decodificacion via `AutoencoderKLFlux2`.
- No dispone de tool calling, agentes, vision de entrada, audio ni modo thinking; no es un modelo de lenguaje general.

## Casos de uso

- Investigacion en difusion geometrica: banco de pruebas reproducible para estudiar atencion chordal frente a softmax, RoPE irracional y cross-attention rotatoria en tareas de generacion de caras a 256x256.
- Generacion de retratos sinteticos para datasets de investigacion: producir caras no reales etiquetadas por prompt para experimentos de privacidad o aumento de datos, respetando la restriccion no comercial de FFHQ.
- Estudio de especializacion modular: evaluar el mecanismo zero-born con abstencion KL anadiendo atributos (gafas, accesorios) sin reentrenar el trunk, midiendo drift fuera de dominio y v_MSE en dominio.
- Validacion de pipelines de rectified flow: comparar samplers (Midpoint 25 pasos), valores de CFG y metricas FID/KID/CLIP en un modelo de menos de 80 millones de parametros.
- Demostraciones educativas de text-to-image: ejemplo ejecutable con `example_inference.py` para ensenar el flujo completo encoder de texto, DiT, VAE y decodificacion.
- Comparativa de VAEs latentes: usar los latentes 32x32x32 de FLUX.2-klein-4B para estudiar el impacto del espacio latente en la calidad de generacion de caras.
- Analisis de grounding de captions: explotar la metrica de caption grounding (own - shuffled) para investigar fidelidad prompt-imagen en modelos pequenos.

## Benchmarks y rendimiento

Evaluacion medida con `pHEMA g=8` y sampler Midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0,88904 |
| FID CFG=1.0 (↓) | 84,0 |
| FID CFG=3.0 (↓) | 80,3 |
| KID CFG=3.0 (↓) | 0,00624 |
| CLIP Score CFG=1.0 (↑) | 21,255 |
| CLIP Score CFG=3.0 (↑) | 24,643 |
| Caption Grounding (own - shuffled, CFG=3.0) (↑) | 0,114 |
| Pasos de entrenamiento / tiempo | 10.000 / 4.151,3 s |

Etapa 2 (especialista zero-born `E10`, gafas):

| Metrica | Con abstencion Flow-KL | Control sin abstencion (lambda=0) |
|---|---:|---:|
| Zero-Birth Max Err | 0,0 | 0,0 |
| Toggle-Off (scale=0) Max Err | 0,0 | 0,0 |
| In-Domain v_MSE (Trunk -> Spec) | 0,85297 -> 0,85277 | 0,85297 -> 0,85426 |
| Off-Domain Drift MSE | 0,000164 (14,07x menor) | 0,002307 |

No se han publicado comparaciones con modelos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB para el trunk en bf16 (79,7 millones de parametros, ~0,16 GB de pesos) mas el VAE de FLUX.2-klein-4B y el encoder Qwen3.5-0.8B; el total depende del VAE y del encoder, no detallado en la model card.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM es suficiente; A100/H100 no son necesarios para inferencia.
- Cabe en GPU consumer: si (RTX 3060, RTX 4060, RTX 4090, etc.), siempre que se carguen VAE y encoder en precision adecuada.
- Opciones de despliegue: transformers con `AutoModel` y `trust_remote_code=True` (unica via documentada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el entrenamiento completo de 10.000 pasos tardo 4.151,3 segundos, dato no extrapolable a inferencia.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes en la informacion proporcionada. Como referencia estructural, el modelo se apoya en componentes upstream conocidos:

| Modelo / componente | Rol | Parametros | Licencia |
|---|---|---|---|
| unified-flow-dit-ffhq256-lucia-0.8b-v1.2 | Generador text-to-image (DiT) | 79,7 M (trunk 67,1 M) | CC BY-NC-SA 4.0 |
| black-forest-labs/FLUX.2-klein-4B (VAE) | Autoencoder latente | No disponible | Apache 2.0 |
| Qwen/Qwen3.5-0.8B (+ LoRA) | Encoder de texto | 0,8 B (aprox.) | Apache 2.0 |

No hay datos de FID/KID/CLIP de esos componentes en tarea equivalente dentro de la informacion disponible.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en los pesos: prohibido el uso comercial; ademas obliga a compartir bajo la misma licencia y atribuir.
- Entrenado sobre FFHQ (NVIDIA, CC BY-NC-SA 4.0): los usuarios deben respetar los terminos originales de FFHQ y las licencias individuales de las imagenes de Flickr.
- Dominio muy restringido: solo caras 256x256; no es un modelo generalista de text-to-image.
- No hay datos de sesgos demograficos publicados; al derivar de FFHQ es esperable el sesgo del dataset original.
- Riesgo de alucinacion visual y de baja fidelidad al prompt: FID de 80,3 y CLIP Score de 24,643 indican calidad moderada, propia de un modelo de investigacion de menos de 80 millones de parametros.
- Requiere `trust_remote_code=True` con codigo personalizado (`custom_code`), lo que implica ejecutar codigo del autor; conviene auditar los archivos `.py`.
- Idiomas soportados no declarados; el condicionamiento depende de Qwen3.5-0.8B y su LoRA, sin garantias multilingues.
- El especialista zero-born solo se ha evaluado para el atributo "gafas"; su generalizacion a otros atributos no esta documentada.
- No apto para produccion sin validacion adicional: checkpoint de investigacion, sin garantias de robustez ni de seguridad frente a generacion de caras realistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-0.8b-v1.2
- Libreria fuente geofractal: https://github.com/AbstractEyes/geofractal
- VAE upstream: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Encoder de texto upstream: https://huggingface.co/Qwen/Qwen3.5-0.8B
- LoRA de condicionamiento: https://huggingface.co/AbstractPhil/qwen3.5-0.8b-think-symbolic-image
- Dataset de latentes: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
