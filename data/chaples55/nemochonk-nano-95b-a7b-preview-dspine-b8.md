# chaples55/NemoChonk-Nano-95B-A7B-Preview-DSpine-b8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DSpine-b8 es un modelo borrador (draft model) experimental para decodificación especulativa, desarrollado por chaples55 y publicado como artefacto de investigación. No es un modelo generativo independiente: se acopla al modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` para proponer varios tokens por paso y acelerar la inferencia del modelo objetivo. Emplea la arquitectura DSpine v1 de SpecForge con `block_size=8` (un token ancla y siete propuestas en paralelo) y 616,3 millones de parámetros entrenables.

El checkpoint se entrenó en una única GPU alquilada (Google Colab G4 / RTX PRO 6000 Blackwell) durante aproximadamente 6 horas y 15 minutos, sobre unos 33 millones de tokens on-policy. Su relevancia radica en que demuestra que un borrador DSpine entrenado con un presupuesto reducido puede transferirse a arquitecturas híbridas Gated DeltaProduct + MoE de residuo ancho y superar a DFlash2 en tareas de razonamiento, aunque queda por detrás en throughput global.

El repositorio incluye pesos BF16 completos, cuantizaciones GGUF preconvertidas, el log de entrenamiento y evaluación (`train.jsonl`) y los scripts del pipeline, lo que lo convierte en material útil para estudiar el entrenamiento de borradores especulativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DSpineDraftModel (SpecForge, commit `2dadea10e317842af21c79e2097dc05abe1e2b5a`); backbone de 5 capas causales estilo Qwen3 con contexto cruzado |
| Parametros totales | 616,3 M entrenables + 201,3 M congelados (`transfer_codes` de forma [262144, 768]) |
| Parametros activos | No aplica (no es MoE; es un modelo borrador denso) |
| Longitud de contexto | No disponible como ventana propia; ventana de borrador de 2048 tokens |
| Tipos de cuantizacion | BF16 (checkpoint original), GGUF (preconvertidas en `gguf/`); en benchmarks se usó `Q4_0_Q8cb-FR65k` |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (BF16, 74 tensores, 1 635 273 538 bytes / 1,52 GiB) y GGUF |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DSpine v1 con `block_size=8` (1 ancla + 7 propuestas paralelas), `transfer_rank=768`, `message_size=384`, `top_k=16` y `mask_token_id=11`. El backbone consta de 5 capas causales Qwen3-style de contexto cruzado con `hidden_size=3072`, `intermediate=9216`, 24 cabezas de consulta y 8 de clave/valor, `head_dim=128`, `rms_norm_eps=1e-6` y `rope_theta=1e6`. Comparte los `embed_tokens` y `lm_head` congelados del modelo objetivo (`mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF`, `vocab_size=262144`).

El punto de acoplamiento con el modelo objetivo son las capas `[4, 12, 20, 28, 36]` (indexadas desde 0 sobre las 40 capas del tronco de NemoChonk), concatenadas a `[T, 15360]`. El punto de extracción crítico es `post_wres_read` (antes de `attn_norm`). El entrenamiento se realizó con SpecForge sobre el dataset `chaples55/NemoChonk-Nano-95B-A7B-Preview-OnPolicy-40M`: unas 6000 iteraciones (≈2,4 pasadas, ~33 M tokens on-policy). La mezcla de datos de la etapa 1 sintética estaba sesgada hacia trazas de razonamiento de esfuerzo alto (71,4 %), con solo un 4,1 % de tool calling y un 12,4 % de chat, lo que explica su ventaja en razonamiento y su desventaja en JSON y chat.

## Capacidades

- Generación de propuestas especulativas de tokens para acelerar la decodificación del modelo objetivo NemoChonk-Nano-95B-A7B-Preview.
- Propuesta paralela de hasta 7 tokens por ronda de borrador (`block_size=8`).
- Buen rendimiento relativo en tareas de razonamiento (supera a DFlash2 en esa categoría).
- Soporte de decodificación con temperatura (`T=0.7`) y greedy (`T=0.0`).
- Integración con motores de inferencia compatibles con SpecForge (Valinor / `chaples55/valinor-llm`, rama `dspine-native`).
- No es un modelo conversacional autónomo: no genera respuestas por sí mismo, solo borradores para el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción con NemoChonk-Nano-95B-A7B-Preview: el borrador propone tokens que el modelo objetivo verifica, elevando el throughput a 153,9 t/s (`T=0.7`) y 161,5 t/s (greedy) en 2× RX 7900 XT con cuantización `IQ3_XXS` y contexto de 262k.
- Despliegue en hardware con VRAM limitada: el borrador ocupa solo 721 MiB en `Q4_0_Q8cb-FR65k`, 73 MiB menos que DFlash2, lo que permite reservar más memoria al modelo objetivo.
- Investigación sobre entrenamiento de borradores especulativos: el repositorio incluye `train.jsonl` y los scripts del pipeline, útiles para reproducir o extender experimentos con DSpine.
- Evaluación comparativa de drafters: sirve como referencia para comparar DSpine v1 frente a DFlash2 y MTP en tareas de razonamiento, JSON, edición de ficheros, matemáticas y código.
- Escenarios de razonamiento de alto esfuerzo: al superar a DFlash2 en razonamiento (145,3 vs 143,3 t/s a `T=0.7`; 149,1 vs 146,2 t/s greedy) y alcanzar un 56,2 % de aceptación de tokens frente al 48,7 %, es adecuado cuando la carga dominante es razonamiento.
- Integración en pipelines de inferencia con motores personalizados: al ser compatible con SpecForge y con kernels HIP nativos para RDNA3 Wave32, puede integrarse en despliegues sobre GPU AMD.

## Benchmarks y rendimiento

Mediciones en BetterBench `--quick` (`T=0.7`, `top_p=0.95`, `top_k=20`, caché de prefijo en frío, 100 % de aciertos de caché de expertos), 2× RX 7900 XT con tensor parallelism, modelo objetivo en `IQ3_XXS` y contexto de 262k, en Valinor (`chaples55/valinor-llm`):

| Drafter | Weighted (T=0.7) | Greedy (T=0.0) | JSON | File Edit | Math | Code | Summary | Prose | Reasoning | Chat | tok/upd (T=0.7) | Ronda de borrador | VRAM del drafter |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DFlash2 (TensorFold, B=16, 65k Q4_0_Q8cb) | 173,1 t/s | 173,4 t/s | 211,3 | 181,4 | 197,8 | 179,1 | 184,3 | 149,8 | 143,3 | 141,5 | 2,50 (48,7 % acc) | 1,95 ms | 794 MiB |
| DSpine b=8 (este repo, 65k Q4_0_Q8cb) | 153,9 t/s | 161,5 t/s | 171,9 | 166,4 | 177,5 | 156,5 | 163,6 | 127,0 | 145,3 (149,1 greedy) | 117,9 | 2,07 (56,2 % acc) | 1,83 ms | 721 MiB |
| Stock MTP (mtp-NemoChonk-Nano-MXFP4) | 161,4 t/s | — | — | — | — | — | — | — | — | — | ~2,2 | — | 1700 MiB |

Comprobaciones de corrección del motor (`dspine-native @ db25b6c85`): 100,0 % de paridad del primer borrador frente a la referencia `ggml`, 31/31 kernels HIP sin derrames de registros y 7/7 pasos de refinamiento serial bit-exactos.

## Requisitos de hardware

- VRAM del borrador: 721 MiB en `Q4_0_Q8cb-FR65k`; 794 MiB para DFlash2 en la misma cuantización; 1700 MiB para el MTP de serie.
- Checkpoint BF16 completo: 1,52 GiB en disco (`model.safetensors`).
- GPU recomendadas: el entrenamiento se hizo en una RTX PRO 6000 Blackwell (Colab G4); los benchmarks se ejecutaron en 2× AMD RX 7900 XT con tensor parallelism y kernels HIP nativos RDNA3 Wave32.
- Cabe en GPU de consumo: sí, el borrador cuantizado ocupa menos de 1 GiB, aunque el modelo objetivo (95B-A7B) requiere hardware de gama alta o cuantización agresiva (`IQ3_XXS`).
- Opciones de despliegue: motor Valinor (`chaples55/valinor-llm`, rama `dspine-native`) con kernels HIP; compatibilidad con SpecForge; pesos GGUF preconvertidos en `gguf/`.
- Latencia y throughput: 1,83 ms por ronda de borrador; 153,9 t/s ponderado a `T=0.7` y 161,5 t/s greedy con el modelo objetivo en `IQ3_XXS` y 262k de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Weighted T=0.7) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSpine b=8 (este repo) | 616,3 M entrenables (+201,3 M congelados) | Ventana de borrador 2048 | 153,9 t/s | other | Hugging Face (chaples55) |
| DFlash2 (TensorFold) | No disponible | Ventana de borrador 4096 | 173,1 t/s | No disponible | Hugging Face (TensorFold) |
| Stock MTP (mtp-NemoChonk-Nano-MXFP4) | No disponible | No disponible | 161,4 t/s | No disponible | No disponible |

DSpine b=8 destaca por menor VRAM (721 MiB frente a 794 MiB de DFlash2 y 1700 MiB del MTP), menor latencia por ronda (1,83 ms frente a 1,95 ms) y mayor aceptación de tokens (56,2 % frente a 48,7 %), pero pierde en throughput global y en tokens por actualización (2,07 frente a 2,50).

## Limitaciones y advertencias

- Es un artefacto de investigación, no un modelo listo para producción; el propio autor indica que DFlash2 sigue siendo el drafter de producción para NemoChonk en Valinor.
- No es un modelo generativo autónomo: requiere el modelo objetivo NemoChonk-Nano-95B-A7B-Preview y un motor compatible con SpecForge.
- Presupuesto de entrenamiento reducido (~33 M tokens on-policy frente a más de 100 M en DFlash2) y horizonte menor (`block_size=8`, `top_k=16`, ventana de 2048 frente a `B=16`, `top_k=32`, ventana de 4096), lo que penaliza tareas largas y estructuradas de JSON, código y matemáticas.
- Sesgo de mezcla de datos: 71,4 % de trazas de razonamiento de esfuerzo alto, 4,1 % de tool calling y 12,4 % de chat, lo que explica su bajo rendimiento en chat (117,9 t/s) y JSON (171,9).
- Entrenado con DSpine v1, no con DSpine2 (código aún no público en el momento del entrenamiento).
- Licencia `other`: deben revisarse las condiciones concretas antes de cualquier uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Riesgo de alucinación heredado del modelo objetivo; el borrador solo afecta a la velocidad, no a la calidad de las respuestas verificadas.
- Dependencia de kernels HIP específicos para RDNA3 Wave32 en los benchmarks publicados; el rendimiento en otras GPU no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/chaples55/NemoChonk-Nano-95B-A7B-Preview-DSpine-b8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base (variante HF): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Dataset de entrenamiento: https://huggingface.co/datasets/chaples55/NemoChonk-Nano-95B-A7B-Preview-OnPolicy-40M
- SpecForge: https://github.com/sgl-project/SpecForge
- Motor Valinor: https://github.com/chaples55/valinor-llm
