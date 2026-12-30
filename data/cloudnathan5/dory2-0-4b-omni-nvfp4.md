# cloudnathan5/Dory2.0-4B-Omni-NVFP4

## Resumen

Dory2.0-4B-Omni-NVFP4 es una release cuantizada de forma mixta (NVFP4 + MXFP8) del modelo multimodal any-to-any `Dory2.0-4B-Omni-BF16`, publicada por el usuario `cloudnathan5` como adaptación del backbone LLM de NVIDIA `Nemotron-Labs-Dory2.0-4B`. El modelo original combina un LLM de razonamiento de 4B con towers de visión y audio en BF16, el conjunto total tiene 4.502.965.056 parámetros según los metadatos del Hub. La cuantización reduce el peso en disco de 10,36 GiB (BF16) a 5,97 GiB y la VRAM de inferencia de 10,52 GiB a 6,27 GiB.

La ficha del autor indica que Dory2.0-4B Omni mantiene el rendimiento de razonamiento textual de Dory 2.0 y se compara competitivamente con baselines multimodales de 12B–30B en visión y audio. Se sirve con una rama específica de vLLM (fork `fladhak/vllm`, rama `dory2-rebase-20261103`) y un plugin externo `dory2-omni-vllm` alojado en el repo BF16.

Es relevante para desarrolladores que necesiten multimodal any-to-any (texto, imagen, audio) en GPUs Blackwell con un presupuesto de VRAM inferior a 7 GiB, y para quienes evalúen el impacto de la cuantización NVFP4/MXFP8 en tareas de razonamiento, visión y ASR. El repo tiene 0 descargas y 0 likes a fecha de la última actualización (2026-12-29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM backbone con recurrent loops (`n_recurrent_loops` configurable 1–4) + towers multimodales BF16: visión `C-RADIOv4-H`, audio `Parakeet-TDT-0.6B-v2`, proyecciones `mlp1` y `sound_projection` |
| Parametros totales | 4.502.965.056 (según metadatos del Hub); la model card menciona 5.56B totales |
| Parametros activos | No disponible (no se indica si es MoE) |
| Longitud de contexto | 8192 tokens en la configuración de referencia (`--max-model-len 8192`) |
| Tipos de cuantizacion | Mixta NVFP4 + MXFP8 sobre el backbone: 208 matrices lineales NVFP4, 192 matrices MXFP8, 374 tensores BF16 (embeddings, norms, conv1d, loop conditioning, gates); towers multimodales en BF16 |
| Idiomas soportados | No disponible |
| Licencia | `openmdw-1.1-and-nvidia-open-model-agreement` (backbone LLM bajo OpenMDW-1.1, encoders visión/audio bajo NVIDIA Open Model Agreement) |
| Formato de pesos | safetensors (repo de 6,4 GB; 5,97 GiB en disco) |

## Arquitectura y entrenamiento

La cuantización sigue la asignación de sensibilidad por capa `searched-3p5gb` de NVIDIA, replicada byte a byte sobre el backbone LLM (3.499.500.992 bytes). El backbone tiene 774 tensores: 208 capas lineales en NVFP4, 192 en MXFP8 y 374 en BF16 (embeddings, normalizaciones, conv1d, conditioning de loops y gates de control). Las towers multimodales no se cuantizan y permanecen en BF16. No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La model card menciona una arquitectura con `n_recurrent_loops` (valor por defecto 4 en la configuración de servicio, con opciones 1, 2, 3 o 4) y el uso opcional de decodificación especulativa propia `loop_draft` con `num_speculative_tokens` y `draft_loops`. También permite activar `recurrent_kv_cache_mode: "last_loop"` para mantener la KV cache en el footprint de un solo loop, lo que sugiere que el backbone repite bloques en vez de escalar profundidad. Los detalles internos de la arquitectura híbrida no están documentados en la card.

## Capacidades

- Generación de texto y razonamiento.
- Entrada de imagen con análisis de contenido (el autor reporta 5/5 aciertos en captions MMStar).
- Entrada de audio y transcripción automática (ASR), con WER del 4,08% en LibriSpeech clean según la verificación del autor.
- Pipeline any-to-any: acepta combinaciones de texto, imagen y audio como entrada.
- Compatibilidad con decodificación especulativa `loop_draft` (verificada con K=4 y k=1 en texto, imagen y audio).
- Control de coste de inferencia mediante `n_recurrent_loops` entre 1 y 4.
- Servido como endpoint vLLM con `--speculative-config` para reducir latencia.
- No se documenta soporte explícito de tool calling, function calling ni comportamiento multi-agente en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo procesa mensajes de texto y audios del usuario en el mismo pipeline, gestiona turnos con contexto de hasta 8128 tokens y el plugin de vLLM permite servir múltiples secuencias concurrentes (`--max-num-seqs 16`).
- Transcripción automática de notas de voz o reuniones: el tower `Parakeet-TDT-0.6B-v2` en BF16 convierte audio a texto con WER del 4,08% reportado en LibriSpeech clean, adecuado para dictado y back-office.
- Análisis de imágenes en producción documental: la tower `C-RADIOv4-H` proporciona captions y descripciones; útil en clasificación de tickets, extracción de etiquetas y resúmenes de capturas de pantalla.
- Asistente de razonamiento con bajo presupuesto de VRAM: con 6,27 GiB de VRAM en Blackwell consumer (RTX 5090) se pueden atender cargas de razonamiento y QA sin caer al BF16 de 10,52 GiB.
- Despliegue en estaciones de trabajo de desarrollo: en una DGX Spark GB10 (`SM121`) el modelo cabe con margen, sirviendo como endpoint vLLM local para prototipos multimodal.
- Pipeline mixto texto+imagen+audio con presupuesto de latencia ajustado: la combinación `n_recurrent_loops=2` o `3` y `loop_draft` reduce el coste por token en comparación con 4 loops.
- Evaluación de cuantización: sirve como referencia para comparar con las variantes FP8 (`6,96 GiB`), MXFP4 (`5,90 GiB`) y GGUF del mismo modelo y medir degradación de WER y de razonamiento.

## Benchmarks y rendimiento

| Prueba | Resultado NVFP4/MXFP8 | Baseline BF16 |
|---|---|---|
| GSM8K sanity (N=10) | 9/10 | 3/3 (smoke check) |
| Visión (MMStar captions) | 5/5 | 5/5 |
| Audio WER (LibriSpeech clean, 20 clips) | 4,08% (18/441) | 3,63% (16/441) |
| `loop_draft` self-speculative (K=4, k=1) | PASS (texto, imagen, audio) | PASS |

No se han publicado resultados completos de MMLU, HumanEval ni otros benchmarks estándar en la información disponible; el autor remite a las tablas `k`-scaling en el repo BF16.

## Requisitos de hardware

- VRAM estimada: 6,27 GiB (según la model card), frente a 10,52 GiB en BF16; 5,97 GiB en disco.
- GPUs objetivo primarias: NVIDIA Blackwell `SM100` (B200, GB200), `SM120` (RTX 5090, RTX Pro 6000) y `SM121` (DGX Spark GB10).
- En GPUs consumer Blackwell (RTX 5090, RTX Pro 6000) cabe holgadamente con 6,27 GiB; en consumer con FP4/MXFP8 nativo solamente.
- Para GPUs sin soporte nativo de FP4/MXFP8, la model card recomienda las variantes `Dory2.0-4B-Omni-MXFP4` (Marlin W4A16) o `Dory2.0-4B-Omni-FP8`.
- Motor de despliegue: vLLM con la rama `dory2-rebase-20261103` del fork `fladhak/vllm` (commit `ff70447f1857821d232112f52091037130156fb5`) y el plugin `dory2-omni-vllm` instalado con `pip install --no-deps -e`. Requiere además `soundfile` y `scipy`.
- No se documenta soporte para llama.cpp, Ollama ni TGI en la model card de esta variante; el repo GGUF (8-pack) del mismo autor cubriría el caso llama.cpp.
- Configuración de referencia: `--dtype bfloat16 --max-model-len 8192 --max-num-seqs 16 --hf-overrides '{"n_recurrent_loops": 4}'`.
- Latencia y throughput: no disponibles cifrados. La model card no reporta tokens por segundo ni latencias p50/p99; sí reporta que `loop_draft` con K=4 reduce coste de generación mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamaño en disco |
|---|---|---|---|---|
| Dory2.0-4B-Omni-NVFP4 (esta variante) | 4,50B (metadatos Hub); 5,56B mencionado en card | 8192 | OpenMDW-1.1 + NVIDIA OMA | 5,97 GiB |
| Dory2.0-4B-Omni-BF16 | No disponible | No disponible | OpenMDW-1.1 + NVIDIA OMA | 10,36 GiB |
| Dory2.0-4B-Omni-FP8 | No disponible | No disponible | OpenMDW-1.1 + NVIDIA OMA | 6,96 GiB |
| Dory2.0-4B-Omni-MXFP4 | No disponible | No disponible | OpenMDW-1.1 + NVIDIA OMA | 5,90 GiB |

La model card afirma que el modelo es competitivo con baselines multimodales de 12B–30B en visión y audio, pero no proporciona nombres de modelos ni tablas comparativas detalladas, por lo que no se pueden listar comparaciones cuantitativas fiables.

## Limitaciones y advertencias

- Repo recién creado y sin tracción (0 descargas, 0 likes el 2026-12-29), lo que reduce la madurez de uso en producción.
- No se documentan sesgos ni análisis de seguridad; el modelo base proviene de un LLM de razonamiento y towers de visión/audio heredados de checkpoints NVIDIA, con el sesgo que estos arrastren.
- Riesgo de alucinación típico de LLMs de 4B con cuantización FP4: el autor no ha publicado evaluaciones de fidelidad beyond las pruebas de sanity.
- La cuantización NVFP4/MXFP8 degrada el WER de 3,63% a 4,08% en LibriSpeech clean; en audio con ruido o acentos el efecto puede ser mayor.
- `n_recurrent_loops` predeterminado (4) es el de mayor calidad pero mayor coste computacional; usar 1, 2 o 3 reduce latencia a costa de posible perdida de razonamiento.
- Los idiomas soportados no están documentados; la longitud de contexto de 8192 es reducida frente a la mayoría de modelos actuales.
- Requiere un fork de vLLM específico (rama `dory2-rebase-20261103`, commit fijado) y un plugin externo; el soporte en `vllm-project/vllm` (PR #69214) puede no estar fusionado.
- La licencia combina OpenMDW-1.1 y NVIDIA Open Model Agreement; revisar los términos de reventa y redistribución antes de uso comercial.
- Limitación importante: las GPUs sin FP4/MXFP8 nativo no ejecutan esta variante; hay que pasar a MXFP4 o FP8.
- Las variantes NVFP4, FP8, MXFP4 y GGUF no tienen tamaños de contexto ni requisitos publicados de forma homogénea; la comparativa entre ellas requiere verificar cada model card.

## Enlaces

- Repo NVFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-NVFP4
- Repo base BF16 (con `vllm_plugin/`): https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-BF16
- Variante FP8: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-FP8
- Variante MXFP4: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-MXFP4
- Variante GGUF: https://huggingface.co/cloudnathan5/Dory2.0-4B-Omni-GGUF
- Backbone LLM NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Encoders visión/audio NVIDIA: https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16
- Fork vLLM: https://github.com/fladhak/vllm (rama `dory2-rebase-20261103`, commit `ff70447f1857821d232112f52091037130156fb5`)
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
