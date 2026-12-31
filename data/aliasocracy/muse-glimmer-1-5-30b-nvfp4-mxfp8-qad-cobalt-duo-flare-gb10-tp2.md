# aliasocracy/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-Cobalt-DUO-Flare-GB10-TP2

## Resumen

Muse-Glimmer 1.5 30B NVFP4-MXFP8 QAD + Cobalt DUO es un core de inferencia nativo para un cluster de 2× NVIDIA DGX Spark (arquitectura GB10, SM 121) con paralelismo tensorial TP=2 sobre RoCEv2 directo. El paquete no es un modelo entrenado desde cero: empaqueta el checkpoint cuantizado `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` (ronda 3, step-00010590, 361,60 M tokens de destilación, 20,39 GB) junto con un runtime Hyperflare firmado con Ed25519 y un sidecar de steering de la variante Cobalt DUO de JMNI-Labs.

El problema que resuelve es la brecha entre la cuantización mixta agresiva (W4A4 NVFP4 en MLPs y embeddings, MXFP8 en atención y torre de visión, FP8 per-tensor en `lm_head`) y el rendimiento real en hardware Blackwell consumer/datacenter de gama DGX Spark. La optimización de ronda 3 logra `-2,5 ms/por ronda` frente al baseline mediante cabezal draft NVFP4, fusión de QK-norm + RoPE + scatter FP8 de KV y cuantización MSE online del asistente draft, además de eliminar los 10 AllGathers RoCE por ronda.

Es relevante porque demuestra despliegue multimodal (52 capas de atención MXFP8, torre de visión de 50 capas MXFP8) con caché KV FP8 calibrada de 30,56 M tokens en VRAM pura sobre un par de GB10, un escenario de coste mucho menor que nodos H100/H200. El autor reporta 85,9 % de puntuación combinada en 7 suites, por encima del modelo BF16 de referencia (85,5 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención gated (52 capas) y torre de visión (50 capas); runtime Hyperflare con decodificación especulativa (draft assistant + DFlash2) |
| Parametros totales | 30B (según nomenclatura del modelo base; desglose exacto no disponible) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K evaluado en prefill (3.035 tok/s); el modelo base declara contexto extendido, valor máximo exacto no disponible |
| Tipos de cuantizacion | W4A4 NVFP4 (MLPs, embeddings, `group_size=16`), MXFP8 (atención y visión), FP8 per-tensor en `lm_head`, KV cache FP8 `e4m3` calibrada por capa, draft assistant cuantizado a NVFP4 con MSE online |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`25,66 GiB` en la rama `gb10`; repositorio total `54,5 GB`) |

## Arquitectura y entrenamiento

El checkpoint base procede de `meta-models/Muse-Glimmer-1.5-30B` y fue destilado con `local-inference-lab/quatrain` mediante Quantization-Aware Distillation hasta `step-00010590`, con 361,60 M tokens acumulados. La arquitectura resultante mantiene 52 capas de atención con proyección gated en MXFP8, 50 capas de torre de visión en MXFP8 y MLPs en NVFP4 W4A4. El `lm_head` se conserva en FP8 nativo per-tensor sin cuantizar más, mientras que el cabezal propuesto del draft se pasa a NVFP4 (`--draft-head-quantization nvfp4`), lo que reduce `-1,33 ms/por ronda` sin alterar la calidad del objetivo.

Sobre ese checkpoint, aliasocracy aplica el "Round 3 GB10 Optimization Pass" (recipes #804–#807): embeddings NVFP4, fusión Triton de Q/K-norm + NeoX RoPE + scatter FP8 de KV calibrado (`-0,65 ms/por ronda` en decode y `-88,5 %` en preparación de prefill a 4K), cuantización MSE-NVFP4 online del asistente BF16 `meta-models/Muse-Glimmer-1.5-30B-assistant` con proyecciones grouped-conv replicadas que eliminan los AllGathers RoCE, y slippers de tuning SM121 sobre flashinfer (#800, #823, #829, #830, #833, #835) más fusions de Muse-Glimmer (#785, #788: sandwich de 4 normas, `PreparedMLP`, compact spars…). Se añade el sidecar Cobalt Schema-v2 DUO con `core_parameters.steering_scale ∈ [0,0; 1,0]`, bit-exacto en 0,0, y un arranque en frío de 21,8 s.

## Capacidades

- Generación de texto en múltiples dominios (prosa, Rust, JSON, Python, tareas de conteo) con decodificación especulativa integrada.
- Razonamiento matemático y de código de alto nivel: el checkpoint base reporta 96,7 % en AIME 2025 y 84,6 % en LiveCodeBench v6.
- Capacidades multimodales: torre de visión de 50 capas MXFP8 con `image_concurrency=4` y OCR con 220 ms de TTFT.
- Tool calling y agents: se menciona 2/2 en evaluación de herramientas y `-77,5 %` de KLD en `tools-eval-200` en la ronda 3.
- Razonamiento multi-paso mediante decodificación especulativa (draft assistant + DFlash2) y, presumiblemente, etiquetas think en el modelo base (no confirmado explícitamente en la información disponible).
- Steering runtime ajustable mediante sidecar DUO (`steering_scale` con activación LDA en capas 14–42) sin recargar el modelo.
- Paralelismo tensorial TP=2 sobre 2× GB10 con RoCEv2 one-shot directo.

## Casos de uso

- Inferencia en clúster DGX Spark: desplegar un modelo multimodal 30B cuantizado en dos GB10 con TP=2 y RoCE directo, aprovechando los 3.035 tok/s de prefill a 128K para alimentar conversaciones largas sin mover el modelo a VRAM externa.
- Atención al cliente con contexto largo: la caché KV FP8 calibrada de 30,56 M tokens en VRAM pura permite sostener hilos multi-turno de decenas de miles de tokens con 180,4 tok/s agregados a C=32 sobre 4K.
- Generación de código en producción: el checkpoint base marca 84,6 % en LiveCodeBench v6; el modelo puede integrarse en pipelines CI/CD con tool calling y decodificación especulativa para reducir latencia en generación de parches y tests.
- OCR y extracción documental: torre de visión MXFP8 con `image_concurrency=4` y 220 ms de TTFT habilita procesado de documentos a varias imágenes concurrentes en un solo nodo.
- Razonamiento matemático y análisis cuantitativo offline: con 96,7 % en AIME 2025, adecuado para pipelines de generación de soluciones verificables en batch, aprovechando 3.466 tok/s de prefill y 54–55 tok/s de decode a 64K.
- Serving concurrente de baja latencia: a C=32 @ 0K reporta 509,9/610,4 tok/s, útil para backends de chat con muchos usuarios y respuestas cortas.
- Ajuste de estilo o comportamiento en caliente: el sidecar DUO permite modificar la intensidad de steering entre 0,0 y 1,0 sin recargar el core, útil para A/B testing de tono en producción.

## Benchmarks y rendimiento

| Metrica | Este modelo | Referencia |
|---|---|---|
| Puntuación combinada 7 suites | 85,9 % | BF16: 85,5 % |
| MMMU-Pro | 80,0 % | — (+14,0 pp sobre el base original) |
| AIME 2025 | 96,7 % | — |
| LiveCodeBench v6 | 84,6 % | — |
| Prefill en frío 128K | 3.035 tok/s | — |
| Prefill en frío 32K | 3.599 tok/s | — |
| Prefill en frío 8K | 3.494 tok/s | — |
| C=32 @ 4K (wall aggregate) | 180,4 tok/s (post-TTFT 479,4) | 128,3 tok/s con checkpoint Meta NVFP4 (+40,6 %) |
| C=32 @ 0K | 509,9 / 610,4 tok/s | +15,1 % vs Meta |
| C=1 (media) | 144,0 tok/s (51,2 prosa, 177,4 Rust, 139,4 JSON, 108,2 Python, 243,6 Count) | =51,3 ms/por ronda |
| Prefill/decode a 64K | 3.466 tok/s / 54,3 (t=1,0) y 55,5 (t=0,0) | — |
| Decode base sin MTP | 23,8 / 23,7 tok/s | — |
| KLD `eval-400` | -46,7 % | — |
| KLD `tools-eval-200` | -77,5 % | — |

## Requisitos de hardware

- VRAM: payload del core de `25,66 GiB` repartido como TP=2 entre dos DGX Spark (`gb10`, SM 121). El repo completo ocupa 54,5 GB.
- GPU objetivo: 2× NVIDIA DGX Spark (GB10). No hay datos de funcionamiento en otras GPU.
- GPU consumer: teóricamente compatible con la arquitectura Blackwell consumer (SM 121), pero no se proporciona soporte ni configuración para RTX 5090/RTX PRO.
- Despliegue: runtime Flare 0.7.6 y v0.7.10+, rama `gb10` del repositorio. Debe pasarse `--max-concurrency 32` para desbloquear los 32 slots (por defecto hay tope de 8 slots en memoria unificada) y dejar `--roce-ring` desactivado (RoCEv2 one-shot directo).
- Latencia y throughput: 21,8 s de cold boot; 51,3 ms/por ronda en C=1; 509,9/610,4 tok/s C=32 @ 0K; 180,4 tok/s C=32 @ 4K; 3.035–3.599 tok/s de prefill en frío según longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este core (Muse-Glimmer 1.5 30B QAD + Cobalt DUO) | 30B (NVFP4/MXFP8/FP8) | Hasta 128K evaluado | 85,9 % combinado; 80 % MMMU-Pro; 96,7 % AIME 2025 | Apache 2.0 | Hugging Face (aliasocracy/...) |
| `meta-models/Muse-Glimmer-1.5-30B-NVFP4` | 30B | No disponible | Referencia base; ~40 % más lento que la ronda 3 en C=32 @ 4K | No disponible | Hugging Face |
| `original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD` (ronda 3) | 30B | No disponible | 85,9 % combinado; sin optimizaciones GB10 ronda 3 | No disponible | Hugging Face |
| `meta-models/Muse-Glimmer-1.5-30B` BF16 | 30B | No disponible | 85,5 % combinado | No disponible | Hugging Face |

## Limitaciones y advertencias

- El core está específicamente compilado y firmado para `sm_121` (GB10): no es portable a otras arquitecturas sin recompilar cubins.
- Requiere runtime Flare 0.7.6 o v0.7.10+ y configuración explícita (`--max-concurrency 32`, `--roce-ring` desactivado). Un despliegue incorrecto limita a 8 slots concurrentes.
- El steering DUO es dependiente de la capa de runtime; el modo bit-exacto solo se garantiza en `steering_scale=0.0`. A valores intermedios la calidad y el comportamiento pueden desviarse sin garantías cuantificadas.
- La cuantización NVFP4 W4A4 y MXFP8 puede degradar la fidelidad en tareas de razonamiento no cubiertas por las 7 suites reportadas; las cifras de rendimiento proceden del autor sin evaluación independiente.
- El modelo base es multimodal (torre de visión MXFP8), pero no se documenta el comportamiento ante escenarios sin visión a nivel de prompt (p. ej. telemetría de errores por entrada de imagen).
- Licencia Apache 2.0 permite uso comercial, pero el repositorio incluye sidecar específico de terceros (`JMNI-Labs` Cobalt DUO) cuyos términos no se detallan por separado.
- Repo con 0 descargas y 0 likes en el momento de redactar: no hay señales comunitarias de validación ni informes independientes.
- No se publica la composición del dataset de distilación, los idiomas reales soportados ni los parámetros activos exactos.

## Enlaces

- Hugging Face: https://huggingface.co/aliasocracy/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD-Cobalt-DUO-Flare-GB10-TP2
- Modelo base cuantizado: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Asistente draft: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante Cobalt FLARE: https://huggingface.co/JMNI-Labs/Muse-Glimmer-1.5-30B-Cobalt-FLARE
- Librería de runtime: no disponible (el repo declara `library_name: flare`, sin URL en la información proporcionada)
