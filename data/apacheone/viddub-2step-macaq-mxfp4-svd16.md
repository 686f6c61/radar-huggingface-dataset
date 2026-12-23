# ApacheOne/VidDub-2step-MACaQ-MXFP4-SVD16

## Resumen

VidDub-2step-MACaQ-MXFP4-SVD16 es una version cuantizada del modelo AIPeanutman/VidDub, un sistema de doblaje de video con sincronizacion labial (video-to-video) que opera en dos pasos y con contexto completo. Lo publica el usuario ApacheOne y aplica la receta de cuantizacion MACaQ en formato OCP MXFP4 (W4A4) con una descomposicion SVD de rango 16 en BF16, reduciendo el peso activo total a 2,260 GB.

El objetivo es claro: hacer viable la inferencia de un modelo de doblaje de video sobre una GPU de 8 GB, en concreto orientada a los Tensor Cores FP4 nativos de Blackwell (sm_120) mediante `tl.dot_scaled`. Para ello se eliminan componentes no necesarios en inferencia, como el codificador umt5-xxl (11,36 GB), el DiT base Wan2.1-VACE sin usar (7,1 GB) y el decodificador/vocabulario de Whisper (0,62 GB), y se cuantizan las 466 capas lineales del DiT (300) y del VACE (166).

Es relevante porque demuestra que un pipeline de video-to-video con VAE y adaptador de audio puede comprimirse en un cuantizado agresivo de 4 bits manteniendo fidelidad visual medida (PSNR de 34,21 a 39,03 dB frente a la referencia) y sin tocar los pixeles fuera de la mascara facial (MAE 0,0 frente al video original).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT + VACE (Wan2.1) con VAE, adaptador de audio y codificador Whisper; cuantizacion MACaQ MXFP4 W4A4 + SVD rango 16 |
| Parametros totales | No disponible (peso activo empaquetado de 2,260 GB; 466 capas lineales cuantizadas) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el modelo base usa contexto completo en 2 pasos; sin cifra publicada) |
| Tipos de cuantizacion | OCP MXFP4 W4A4 (bloque 32, escalas uint8 sin padding) + SVD-16 en BF16; capas no lineales en BF16; adaptador de audio, encoder de Whisper y VAE en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | viddub-individual-commercial-research-1.0 (etiquetada como "other") |
| Formato de pesos | safetensors (dit_macaq, vace_macaq, audio_adapter_bf16, whisper_encoder_bf16, wan_vae_bf16) + empty_context.pt |

## Arquitectura y entrenamiento

El modelo parte de AIPeanutman/VidDub (variante FULL2_DMD_R4@100, doblaje de video en dos pasos con contexto completo). La arquitectura combina un DiT y un modulo VACE derivados de Wan2.1, un VAE (Wan2.1_VAE), un adaptador de audio de 287M en BF16 y un codificador Whisper-small solo-encoder en BF16. El prompt de texto se sustituye por un embedding vacio cacheado (`empty_context.pt`, 9,9 KB), lo que elimina la necesidad de cargar el codificador T5 de 11,36 GB.

La cuantizacion sigue la receta MACaQ (arXiv:2611.10649): MXFP4 con `hadamard_block=32`, `mxfp4_block=32`, `svd_rank=16`, `flips=256`, `ridge=1.0`, `pre_mode=balance`, `pre_alpha=0.75` y `exp_offsets=[1, 0, -1]`. Se calibró sobre 8 casos disjuntos (case_09 a case_16, 2 pasos = 16 llamadas con propagacion secuencial VACE->DiT) y se evaluó sobre 4 casos retenidos (case_05 a case_08). El proceso completo se ejecutó en una NVIDIA L4 (cc=8.9) en 15,07 minutos con menos de 8 GB de RAM de host. Se verifico la paridad del dequantizador Triton MXFP4->BF16 con `max_abs = 0.0` frente a la referencia de MACaQ. Los tensores exportados usan el layout sin padding de OCP MXFP4 (`W_packed`, `W_scales`, `pre_scale`, `B_inv_T`, `svd_down`, `svd_up`, `bias`) para los Tensor Cores FP4 de Blackwell.

## Capacidades

- Doblaje de video con sincronizacion labial (video-to-video) en dos pasos y contexto completo.
- Reemplazo de audio y armonizacion de la zona inferior del rostro mediante `harmonize_lower_face()` y `paste_back()`.
- Deteccion de landmarks faciales de 468 puntos con MediaPipe Tasks (`face_landmarker.task`).
- Preservacion exacta de los pixeles fuera de la mascara facial (MAE 0,0 frente al video fuente).
- Inferencia con pesos cuantizados en FP4 nativo en Blackwell (sm_120) y fallback Triton simulado en Ada, Ampere y Hopper.
- Capacidades multilingues: no disponibles.
- Tool calling, agentes y razonamiento multi-paso: no aplicables ni disponibles (modelo de video, no de texto).

## Casos de uso

- Doblaje automatico de contenido audiovisual: el modelo sustituye el audio original y regenera la zona labial para sincronizar con el nuevo idioma, manteniendo intacto el resto del fotograma gracias a la mascara facial.
- Localizacion de videos para plataformas de streaming: con 2,260 GB de pesos activos y unos 6,3 GB de VRAM libre en una GPU de 8 GB, permite procesar material en equipos modestos sin depender de un cluster.
- Postproduccion en estaciones de trabajo con GPU consumer: al caber en una GPU de 8 GB, se puede integrar en un flujo de edicion local para doblaje de clips cortos.
- Evaluacion de tecnicas de cuantizacion W4A4: el repositorio incluye `reproduce_quant_and_eval.py`, `eval_report.json` y videos comparativos, lo que lo convierte en un caso de estudio reproducible de MACaQ con SVD.
- Investigacion en video-to-video con modelos de difusion: sirve como base cuantizada para experimentar con variantes de armonizacion facial y de propagacion VACE->DiT.
- Prototipado de pipelines de doblaje en entornos con restricciones de memoria: la eliminacion del codificador T5 y del decodificador de Whisper reduce la huella de memoria de forma sustancial.

## Benchmarks y rendimiento

Evaluacion controlada sobre 4 videos retenidos (demos oficiales):

| Caso | Resolucion nativa | PSNR vs cross.mp4 del paper | Full MAE | Mask MAE | Outside MAE vs fuente | Exact vs L4 BF16 (misma mascara/seed) |
|---|---|---|---|---|---|---|
| case_05 | 512x512 | 35,0 dB | 2,46 | 6,76 | 0,0 | 40,83 dB (mask 32,99 dB, L2 0,0855) |
| case_06 | 1344x768 | 39,03 dB | 1,28 | 7,79 | 0,0 | no disponible |
| case_07 | 1344x768 | 38,61 dB | 1,17 | 8,29 | 0,0 | no disponible |
| case_08 | 1344x768 | 34,21 dB | 2,53 | 11,93 | 0,0 | no disponible |

Nota del autor: las pequenas diferencias de MAE fuera de mascara (0,94-2,11) frente al `cross.mp4` oficial se deben a diferencias de borde de caja entre MediaPipe Tasks y el antiguo `mp.solutions`, mas la recodificacion H.264.

## Requisitos de hardware

- VRAM estimada: unos 6,3 GB libres en una GPU de 8 GB (pesos activos de 2,260 GB mas activaciones y buffers).
- GPU objetivo: Blackwell sm_120 con Tensor Cores FP4 nativos (`tl.dot_scaled`).
- GPUs no Blackwell (Ada, Ampere, Hopper, cc < 10): se usa un fallback Triton simulado; en L4 el denoise tarda unos 19,5 s por 81 fotogramas frente a 12,6 s en BF16.
- Cuantizacion realizada en NVIDIA L4 (cc=8.9) con menos de 8 GB de RAM de host.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el repositorio proporciona `reproduce_quant_and_eval.py` para reproducir cuantizacion, exportacion y evaluacion.
- Latencia y throughput: solo se conoce el dato de denoise en L4 (19,5 s en fallback Triton, 12,6 s en BF16 para 81 fotogramas).

## Comparativa con modelos similares

| Modelo | Parametros / peso | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VidDub-2step-MACaQ-MXFP4-SVD16 | 2,260 GB activos (466 capas lineales en MXFP4 + SVD-16) | no disponible | PSNR 34,21-39,03 dB vs referencia; outside MAE 0,0 | viddub-individual-commercial-research-1.0 | Hugging Face (ApacheOne) |
| AIPeanutman/VidDub (base, BF16) | no disponible (incluye umt5-xxl de 11,36 GB y DiT base de 7,1 GB) | no disponible | Referencia de fidelidad; 12,6 s de denoise en L4 para 81 fotogramas | no disponible | Hugging Face (AIPeanutman) |
| Wan2.1-VACE (componente base) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos de doblaje cuantizados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica que VidDub asume un rostro mayoritariamente frontal; la model card esta truncada en ese punto, por lo que el alcance exacto de la limitacion no esta completo.
- La licencia viddub-individual-commercial-research-1.0 restringe el uso comercial; conviene revisar el archivo LICENSE antes de desplegar en produccion.
- El rendimiento en GPUs no Blackwell depende de un fallback Triton simulado, con mayor latencia (19,5 s frente a 12,6 s en BF16 en L4).
- Los pesos estan empaquetados para el layout MXFP4 sin padding de MACaQ; no son directamente compatibles con otros runtimes sin adaptacion.
- Riesgo de alucinacion visual y de artefactos en la zona de la mascara facial: el Mask MAE llega a 11,93 en case_08.
- Los benchmarks se limitan a 4 videos retenidos; no hay evaluacion a gran escala ni datos multilingues.
- No se documentan sesgos conocidos ni idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/ApacheOne/VidDub-2step-MACaQ-MXFP4-SVD16
- Modelo base: https://huggingface.co/AIPeanutman/VidDub
- Repositorio MACaQ: https://github.com/huawei-csl/MACaQ
- Paper MACaQ: arXiv:2611.10649
- Paper adicional citado en tags: arXiv:2611.03404
- Demos: `demos/case_05_compare.mp4` a `demos/case_08_compare.mp4` en el repositorio de Hugging Face
- Script de reproduccion: `reproduce_quant_and_eval.py` en el repositorio de Hugging Face
