# AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2

## Resumen

`unified-flow-dit-ffhq256-lucia-2b-v1.2` es un checkpoint de investigación de generación de imagen a partir de texto desarrollado por AbstractPhil (AbstractEyes) dentro de la librería geométrica de difusión `geofractal`. Se trata de un `UnifiedFlowDiT` de 12 capas y dimensión 512 entrenado sobre latentes de FFHQ a 256×256 píxeles, con un VAE de FLUX.2-klein-4B y un codificador de texto basado en Qwen3.5-2B con un LoRA específico (`qwen3.5-2b-think-symbolic-image`). El modelo resuelve el problema de generar retratos realistas de 256×256 condicionados por texto mediante rectified flow y un muestreador midpoint de 25 pasos.

Lo relevante de este checkpoint no es su calidad absoluta (FID de 81,9 con CFG=3.0), sino su carácter experimental: introduce innovaciones como RoPE axial 2D con constantes irracionales áureas (`GoldenIrrational`), atención híbrida alternando `chordal` y `softmax` (`Golden_HybridChordal`), cross-attention rotatoria `FIND` en capas impares y un especialista `zero-born` con abstención KL (`pHEMA`) que permite añadir capacidades (en este caso, gafas) sin degradar el dominio original. Es un banco de pruebas para arquitecturas de difusión geométrica más que un modelo listo para producción.

El repositorio ocupa 0,3 GB y declara 86.015.520 parámetros totales en el Hub, aunque el tronco DiT por sí solo tiene 73.408.016; el resto corresponde a componentes auxiliares empaquetados. La licencia es CC BY-NC-SA 4.0 por herencia del dataset FFHQ, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UnifiedFlowDiT (transformer de difusión con rectified flow), 12 capas, d=512, h=8 |
| Parametros totales | 86.015.520 (metadatos Hub); tronco DiT: 73.408.016 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (condicionamiento por prompt; sin ventana de contexto textual especificada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se menciona entrenamiento con GEMM en bf16 y logits de atención en fp32) |
| Idiomas soportados | no disponible (el codificador Qwen3.5-2B es multilingüe, pero no se documenta el soporte del pipeline) |
| Licencia | CC BY-NC-SA 4.0 (pesos); Apache 2.0 para los ficheros `.py` |
| Formato de pesos | safetensors (librería `transformers`, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El tronco es un `UnifiedFlowDiT` de 12 capas con dimensión 512 y 8 cabezas, entrenado con rectified flow sobre latentes de 32×32×32 del VAE de FLUX.2-klein-4B, que se parchean en bloques de 2×2 para producir 256 tokens de dimensión 128. El condicionamiento textual proviene de Qwen3.5-2B con un LoRA (`qwen3.5-2b-think-symbolic-image`) que proyecta a `cond_dim=2048`. Las innovaciones técnicas incluyen RoPE axial 2D con constantes irracionales (`GoldenIrrational`), atención alternante `[chordal, softmax]` (`Golden_HybridChordal`) y cross-attention rotatoria `FIND` en las capas `[1, 3, 5, 7, 9, 11]`.

El entrenamiento se realizó durante 10.000 pasos en 4.262,8 segundos con AdamW de matriz con alcance (`wd=0.1` en transporte y readout, `wd=0.0` en normas, biases y gates), EMA `pHEMA (g=8)` y GEMM en bf16 con logits de atención estrictamente en fp32. Sobre ese tronco congelado se entrenó una segunda etapa: un especialista `zero-born` (`E10`) para gafas en fotos reales, con abstención Flow-KL. Los datos de entrenamiento son latentes derivados de FFHQ (`AbstractPhil/ffhq_flux_latents_repaired`), un dataset de caras de Flickr bajo CC BY-NC-SA 4.0.

## Capacidades

- Generación de imagen a partir de texto (text-to-image) a 256×256 píxeles RGB, orientada a retratos realistas del dominio FFHQ.
- Muestreo con rectified flow mediante muestreador midpoint de 25 pasos y classifier-free guidance (CFG=1.0 y CFG=3.0 evaluados).
- Condicionamiento textual mediante Qwen3.5-2B con LoRA simbólico; el prompt se codifica a un vector de dimensión 2048.
- Especialización opcional en un atributo concreto (gafas) mediante el especialista `zero-born` con abstención KL, activable o desactivable con `scale=0` sin alterar la salida del tronco.
- Capacidad de extracción de características (`feature-extraction` en los tags del Hub).
- No se documenta soporte de tool calling, agentes, visión de entrada, audio ni modo de razonamiento.

## Casos de uso

- Investigación en arquitecturas de difusión geométrica: el modelo sirve para reproducir y comparar variantes de RoPE irracional, atención chordal y cross-attention rotatoria `FIND` frente a baselines estándar de DiT, gracias a que el código de la librería `geofractal` está publicado.
- Estudio de especialización modular con abstención KL: el par tronco + especialista `E10` (gafas) permite medir cómo añadir un atributo sin degradar el dominio original (drift off-domain de 0,000159 frente a 0,00228 sin abstención), útil para investigar edición controlada de atributos.
- Generación de caras sintéticas para aumento de datos en investigación no comercial: con FID de 81,932 y KID de 0,00775 a CFG=3.0, puede usarse para prototipos de pipelines de datos faciales siempre que se respete la licencia CC BY-NC-SA.
- Evaluación de codificadores de texto en pipelines de difusión: al usar Qwen3.5-2B + LoRA como condicionador, el checkpoint permite estudiar el impacto de codificadores LLM en la fidelidad prompt-imagen (CLIP Score de 24,68 y caption grounding de 0,1145 a CFG=3.0).
- Benchmark de muestreadores: el muestreador midpoint de 25 pasos está integrado en `example_inference.py`, por lo que el modelo sirve como banco de pruebas para comparar esquemas de integración de rectified flow.
- Docencia y divulgación técnica: el repositorio incluye script de inferencia ejecutable con `AutoModel.from_pretrained(..., trust_remote_code=True)` y muestras decodificadas (`samples_cfg1.png`, `samples_cfg3.png`, `val_ground_truth.png`), adecuado para explicar pipelines DiT + VAE + text encoder de extremo a extremo.

## Benchmarks y rendimiento

Evaluación medida con `pHEMA g=8` y muestreador midpoint de 25 pasos:

| Metrica | Valor |
|---|---:|
| Held-Out Validation Velocity MSE (↓) | 0,89149 |
| FID (CFG=1.0 / CFG=3.0) (↓) | 84,466 / 81,932 |
| KID (CFG=3.0) (↓) | 0,00775 |
| CLIP Score (CFG=1.0 / CFG=3.0) (↑) | 21,413 / 24,68 |
| Caption Grounding `own - shuffled` (CFG=3.0) (↑) | 0,1145 |
| Pasos de entrenamiento / tiempo | 10.000 / 4.262,8 s |

Etapa 2, especialista `E10` (gafas) con tronco congelado:

| Metrica | Con abstención Flow-KL | Control sin abstención (λ=0) |
|---|---:|---:|
| Zero-Birth Max Err | 0,0 | 0,0 |
| Toggle-Off (`scale=0`) Max Err | 0,0 | 0,0 |
| In-Domain `v_MSE` (tronco → especialista) (↓) | 0,85602 → 0,85589 | 0,85602 → 0,85738 |
| Off-Domain Drift MSE (↓) | 0,000159 (14,34× menor) | 0,00228 |

No se han publicado comparaciones con modelos externos (FID frente a StyleGAN, DDPM o DiT estándar sobre FFHQ) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 86 M de parámetros totales y pesos en bf16, el tronco ocupa del orden de cientos de MB, pero hay que sumar el VAE de FLUX.2-klein-4B y el codificador Qwen3.5-2B, que dominan el consumo.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU consumer con 8 GB o más debería poder cargar los componentes, aunque la memoria real depende del VAE y del text encoder.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay cifras publicadas.
- Opciones de despliegue: `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)` y `AutoencoderKLFlux2` para decodificar; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (el modelo es de difusión, no un LLM).
- Latencia y throughput: no disponible; el autor solo reporta 4.262,8 s para 10.000 pasos de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `unified-flow-dit-ffhq256-lucia-2b-v1.2` | 86 M totales (DiT 73,4 M) | 256×256, prompt sin ventana documentada | FID 81,932 (CFG=3.0) | CC BY-NC-SA 4.0 | Hugging Face, `trust_remote_code` |
| DiT (Peebles & Xie) sobre FFHQ | no disponible | 256×256 | no disponible en esta ficha | según implementación | código abierto |
| StyleGAN2 / StyleGAN3 (NVIDIA) | no disponible | 256×256 sin condicionamiento textual | no disponible en esta ficha | CC BY-NC-SA 4.0 (FFHQ) | código y pesos públicos |
| FLUX.2-klein-4B (VAE usado aquí) | 4 B | alta resolucion | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación directa con baselines de generación condicionada sobre FFHQ no está publicada por el autor; los datos de esta tabla reflejan únicamente lo disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente sobre FFHQ, un dataset de caras de Flickr con sesgo demográfico y de iluminación; no se documentan análisis de sesgo ni de diversidad.
- Riesgo de alucinación: como todo modelo generativo de imagen, puede producir caras no realistas o atributos no solicitados; el FID de 81,932 indica calidad limitada frente a modelos de producción.
- Limitaciones de dominio: solo genera 256×256 y solo retratos del dominio FFHQ; no hay soporte documentado para otras resoluciones, escenas, objetos o estilos fuera de ese dominio.
- Restricciones de licencia: pesos bajo CC BY-NC-SA 4.0, por lo que el uso comercial está prohibido; además, el dataset FFHQ impone atribución y respeto a las licencias individuales de Flickr. Los ficheros `.py` son Apache 2.0, pero eso no levanta la restricción sobre los pesos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del autor; conviene auditar los ficheros antes de desplegar.
- El modelo es un checkpoint de investigación con 79 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.
- El especialista `zero-born` solo cubre el atributo `glasses`; no hay documentación de otros atributos ni de cómo entrenarlos.
- No se documentan tipos de cuantización ni formato GGUF, por lo que el despliegue en entornos sin `transformers` no está cubierto.

## Enlaces

- Hugging Face: https://huggingface.co/AbstractPhil/unified-flow-dit-ffhq256-lucia-2b-v1.2
- Librería `geofractal`: https://github.com/AbstractEyes/geofractal (ruta `src/geofractal/model/unified_flow_dit/`)
- Modelo base de condicionamiento: https://huggingface.co/Qwen/Qwen3.5-2B
- LoRA simbólico: https://huggingface.co/AbstractPhil/qwen3.5-2b-think-symbolic-image
- VAE: https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- Dataset de latentes: https://huggingface.co/datasets/AbstractPhil/ffhq_flux_latents_repaired
- Licencia CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Script de inferencia: `example_inference.py` en el repositorio del modelo
