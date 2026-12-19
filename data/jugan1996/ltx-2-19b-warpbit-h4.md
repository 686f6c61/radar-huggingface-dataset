# Jugan1996/LTX-2-19B-WarpBit-H4

## Resumen

LTX-2-19B-WarpBit-H4 es una cuantización de 4 bits del modelo Lightricks/LTX-2, un transformer de difusión (DiT) de doble flujo que genera vídeo y audio sincronizados a partir de texto. Lo publica el usuario Jugan1996 en Hugging Face y utiliza la técnica WarpBit v0.6 en su variante H4-Chirp, que comprime los 19.000 millones de parámetros del transformer original (~36 GiB en BF16) hasta 9,50 GiB en disco y 9,64 GiB residentes en VRAM, con un pico medido de 10,74 GiB.

El modelo está pensado para ejecutarse en GPUs de consumo con 12 GB de VRAM sin descarga de bloques a CPU (zero-offload), lo que permite sintetizar vídeo de 768×512 píxeles con 49 fotogramas y audio estéreo sincronizado en 6,62 segundos por pasada sobre una RTX 3060 de 12 GB. La cuantización es 100 % data-free (sin calibración ni destilación), lo que evita la necesidad de un dataset de calibración y mantiene las capas de sincronización audio-vídeo en BF16 sin pérdida.

Es relevante porque acerca un modelo de generación conjunta de audio y vídeo de 19B parámetros a hardware de consumo, un escenario que normalmente exige GPUs de 24 GB o superiores, y porque el runtime WarpBit soporta tanto NVIDIA (sm_80 a sm_120) como AMD ROCm/HIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) de doble flujo audio+vídeo con bloques dual-stream |
| Parametros totales | 19B (en el transformer; el modelo base completo incluye además text encoder, VAE de vídeo y vocoder de audio) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (es un modelo text-to-video, no un LLM) |
| Tipos de cuantizacion | INT4 simétrico por grupos de 128 con pre-rotación ortogonal F2-Chirp (4,125 b/w); capas AdaLN, time_embed, conectores audio-vídeo y proyecciones de entrada/salida en BF16 sin pérdida |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (pesos upstream personalizados de Lightricks/LTX-2; runtime WarpBit AGPL-3.0 o comercial) |
| Formato de pesos | safetensors (3 shards, 9,50 GiB en disco) |

## Arquitectura y entrenamiento

El modelo base Lightricks/LTX-2 es un transformer de difusión de doble flujo que procesa conjuntamente tokens de vídeo y de audio, con capas de sincronización cruzada entre ambas modalidades. La cuantización WarpBit v0.6 H4-Chirp aplica una pre-rotación ortogonal F2-Chirp (H_128 D_F2 H_128) antes de una cuantización INT4 simétrica por grupos de 128 con criterio de error cuadrático medio óptimo, organizando los pesos en tiles Warp-Major para Tensor Cores. El proceso es completamente data-free: no requiere calibración ni destilación, y las tablas AdaLN de escala/desplazamiento, time_embed, conectores audio-vídeo y proyecciones de entrada/salida se mantienen en BF16 para preservar la sincronización de fase entre movimiento de vídeo y efectos de sonido.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. El text encoder, el VAE de vídeo y el vocoder de audio no se cuantizan y se cargan desde el repositorio upstream Lightricks/LTX-2 en BF16/FP16.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con resolución de 768×512 y 49 fotogramas.
- Generación de audio nativo sincronizado con el vídeo (efectos de sonido estéreo), con capas de sincronización cruzada en BF16.
- Pipeline conjunto audio+vídeo en una sola pasada del transformer.
- Ejecución en GPUs de consumo de 12 GB sin offload de bloques a CPU.
- Soporte de cuantización INT4 con pre-rotación ortogonal que mantiene la fidelidad respecto al modelo BF16 (coseno de similitud reportado en la variante T2.5: 0,999858 en vídeo y 0,999937 en audio).
- Compatibilidad con diffusers y ComfyUI.
- Soporte de runtime en NVIDIA (sm_80, sm_86, sm_89, sm_90, sm_120) y AMD ROCm/HIP (gfx1100, gfx1201).
- Idiomas de prompt: inglés y chino.
- No se indica soporte de tool calling, agentes ni modo de razonamiento (no aplica a un modelo de difusión).

## Casos de uso

- Generación de vídeo corto en estaciones de trabajo con GPU de 12 GB: el modelo permite crear clips de 768×512×49f con audio sincronizado en una RTX 3060 sin necesidad de offload, lo que habilita prototipado local de contenido audiovisual.
- Creación de efectos de sonido sincronizados con vídeo: al mantener los conectores audio-vídeo en BF16, el modelo genera efectos de sonido alineados con la acción del vídeo, útil para doblaje o foley automatizado.
- Integración en ComfyUI para flujos de trabajo de generación audiovisual: el modelo está etiquetado como compatible con ComfyUI, lo que permite incorporarlo a pipelines nodales de postproducción.
- Investigación en cuantización de modelos de difusión: el checkpoint sirve como referencia reproducible de cuantización INT4 data-free sobre un DiT de 19B, con telemetría publicada en JSON.
- Despliegue en hardware AMD ROCm: el mismo checkpoint funciona en GPUs AMD (RX 7900 XTX, W7900D, RX 9070 XT) mediante el build HIP de WarpBit, útil para entornos sin NVIDIA.
- Generación de material audiovisual para prototipos de videojuegos o animación: la resolución 768×512 y 49 fotogramas son adecuadas para previsualizaciones y storyboards animados.
- Evaluación comparativa de precisión de cuantización: permite medir el impacto de 4,125 b/w frente a BF16 en calidad visual y de audio en un caso real de doble modalidad.

## Benchmarks y rendimiento

| Metrica (768×512×49f, audio+vídeo conjunto) | BF16 original | WarpBit v0.6 H4-Chirp |
|---|---|---|
| Tamano del transformer en disco | ~36,0 GiB | 9,50 GiB (3 shards, 3,79× reducción) |
| Precisión efectiva | 16,0 b/w (BF16) | 4,125 b/w H4-Chirp + BF16 sin pérdida en AdaLN/conectores |
| VRAM residente / pico | ~36,0 GiB (OOM en 12–24 GB) | 9,64 GiB / 10,74 GiB (3,73× reducción) |
| Latencia por pasada | OOM | 6,62 s/pasada (2,2× más rápido que v0.2 a 14,5 s/pasada) |

La variante T2.5 del mismo autor reporta coseno de similitud de 0,999858 en vídeo y 0,999937 en audio respecto al modelo de referencia, con 6,22 GiB residentes y 6,86 GiB de pico en GPUs de 8 GB. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de generación de vídeo.

## Requisitos de hardware

- VRAM estimada: 9,64 GiB residentes y 10,74 GiB de pico para el transformer cuantizado; el text encoder, VAE y vocoder se cargan aparte en BF16/FP16.
- GPU recomendadas: NVIDIA RTX 3060 12 GB (medido), GPUs con sm_80/sm_86/sm_89/sm_90/sm_120; AMD RX 7900 XTX / W7900D 48 GB (gfx1100) y RX 9070 XT (gfx1201) verificadas a nivel de kernel.
- Cabe en GPU de consumo de 12 GB sin offload; para 8 GB existe la variante T2.5 del mismo autor (6,22 GiB residentes).
- Opciones de despliegue: runtime WarpBit (build propio con `warpbit build` o `csrc/build_hip.sh`), diffusers, ComfyUI.
- Latencia y throughput: 6,62 s por pasada en RTX 3060 12 GB a 768×512×49f con audio; la variante T2.5 alcanza 4,30 s por pasada en modo Full-Turbo.
- Requisitos de software: Linux o WSL2, CUDA Toolkit (nvcc), PyTorch ≥ 2.3, diffusers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LTX-2-19B-WarpBit-H4 (este) | 19B (transformer) | 768×512×49f, audio+vídeo | 9,64 GiB residente / 10,74 GiB pico | other (upstream Lightricks + runtime AGPL/comercial) | Hugging Face, ModelScope |
| Lightricks/LTX-2 (BF16) | 19B | 768×512×49f, audio+vídeo | ~36 GiB | upstream Lightricks | Hugging Face |
| Jugan1996/LTX-2-19B-WarpBit-T2.5 | 19B | 768×512×49f, audio+vídeo | 6,22 GiB residente / 6,86 GiB pico | other | Hugging Face |
| FP8 de LTX-2 (referencia citada) | 19B | 768×512×49f | ~19 GiB | según upstream | no disponible como repo específico |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de otros modelos de generación conjunta audio+vídeo de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- La licencia es "other": los pesos derivan de Lightricks/LTX-2 con licencia personalizada y el runtime WarpBit tiene licencia AGPL-3.0 o comercial; es necesario revisar ambas antes de uso comercial.
- El modelo está etiquetado como cuantizado en 4 bits; aunque la pérdida de fidelidad reportada es baja en la variante T2.5, no se han publicado métricas de calidad perceptual (FVD, CLIP score) para H4-Chirp en la información disponible.
- La cuantización es data-free, por lo que no hay garantía de que el comportamiento sea óptimo en dominios muy alejados de la distribución del modelo base.
- Los idiomas de prompt soportados son inglés y chino; no se indica soporte para castellano.
- El rendimiento medido (6,62 s/pasada) corresponde a una RTX 3060 12 GB; en GPUs AMD ROCm solo se verifica el kernel, no el throughput end-to-end en esta tarjeta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente sin validación comunitaria extensa.
- No se dispone de información sobre sesgos del modelo base ni sobre riesgos de alucinación visual o auditiva.
- Requiere compilar el runtime WarpBit (CUDA o HIP), lo que añade complejidad de despliegue frente a un checkpoint estándar de diffusers.

## Enlaces

- Hugging Face: https://huggingface.co/Jugan1996/LTX-2-19B-WarpBit-H4
- Modelo base: https://huggingface.co/Lightricks/LTX-2
- Runtime WarpBit: https://github.com/Lishu-Technologies/WarpBit
- Licencia comercial de WarpBit: https://github.com/Lishu-Technologies/WarpBit/blob/main/COMMERCIAL_LICENSE.md
- Telemetría JSON v0.6: https://github.com/Lishu-Technologies/WarpBit/blob/main/results/v0.6/README.md
- Documentación de hardware: https://github.com/Lishu-Technologies/WarpBit/blob/main/docs/HARDWARE.md
- Espejo en ModelScope: https://modelscope.cn/models/jugan96/LTX-2-19B-WarpBit-H4
- Variante T2.5 para 8 GB: https://huggingface.co/Jugan1996/LTX-2-19B-WarpBit-T2.5
