# eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE

## Resumen

NemoChonk-Flash-422B-A24B-Preview (BVT3, 2.50 bpw, TP=2, FLARE) es una versión comprimida y empaquetada para inferencia del modelo MoE `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por el usuario eidonix. Emplea el esquema de cuantización BVT v3.1 (Korobov-Weyl Circular Viterbi Trellis con pesos e2m1 a 1 bit, 2,50 bpw efectivos) y se distribuye como núcleos FLARE firmados, listos para ejecutarse con `flare 0.7.8+` sobre dos GPU Blackwell (RTX PRO 6000 / GB202 o DGX Spark GB10) con tensor parallelism de grado 2.

El modelo conserva la arquitectura MoE del original (422B parámetros totales, 24B activos) junto con la torre de visión Pixtral para entradas de imagen, capas GDP en MXFP8 y una cabeza draft MTP-5 en NVFP4 para decodificación especulativa. El foco de esta release es la fiabilidad en dos GPU consumer/workstation: se corrigieron dos bugs P0 de estabilidad (barrera PDL y rollback de estado especulativo) y se elevó la concurrencia máxima a 24 peticiones simultáneas manteniendo 2,70 millones de tokens de KV cache en VRAM pura.

Es relevante porque permite servir un modelo de 422B parámetros en un espacio de 330 GB totales de repo sobre hardware de escritorio/workstation Blackwell, con benchmarks que igualan o superan a esquemas previos de ~2,55 bpw en matemáticas (MATH-500 99,80%, AIME 96,67%) y mantienen calidad cerca del profesor nativo MXFP4 TP4 (KLD 0,030841 nats). No obstante, la licencia "other" y la dependencia del runtime FLARE específico imponen restricciones y fricción de despliegue de las que conviene estar advertido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con torre de visión Pixtral, capas GDP MXFP8 y cabeza MTP-5 |
| Parametros totales | 422B (422.000 millones) |
| Parametros activos | 24B |
| Longitud de contexto | No disponible en la ficha (se han ejecutado pruebas con prompts de ~95,3K tokens; presupuesto de KV de 2,70M tokens en VRAM) |
| Tipos de cuantizacion | BVT v3.1 (e2m1, 2,50 bpw efectivos), MXFP8, BF16, NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | Other (sin más detalle) |
| Formato de pesos | Núcleos FLARE (formato propietario del runtime `flare`); no safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El modelo es una variante MoE del backbone `NemoChonk-Flash-422B-A24B-Preview` de Mistral, con enrutamiento disperso que activa ~24B de los 422B parámetros. Sobre esa base, eidonix aplica una compresión específica: cuantización BVT v3.1 de los expertos enrutados con 1 bit e2m1 y tasas mixtas (esquema `all7`, entre 2,00 y 4,00 bpw según capa, media efectiva 2,499997 bpw), asignación asimétrica `w1 > w2` para la activación `clamped_relu2` (`w2_importance_mult = 0.35`, con protección `lsqrt` en capas tempranas) y plegado de ganancias por experto (`H_mid(A_hat)` y `beta_e`). Las capas GDP se mantienen en MXFP8, la capa densa compartida y la cabeza LM en BF16 sin pérdida, y la cabeza draft MTP-5 en NVFP4.

El autor describe el entrenamiento/ajuste de cuantización como un proceso de cuantización post-entrenamiento con optimización tipo Viterbi (trellis de Korobov-Weyl, "Zero-SMEM"). No hay datos en la material disponible sobre el entrenamiento base del modelo original, el dataset de entrenamiento o el uso de RLHF/DPO en el original. La release integra decodificación especulativa MTP-5 con anchos 1, 2, 4 y 6 y verificación adaptativa, además de visión Pixtral en TP2, y corrige dos problemas de fiabilidad: un bug de barrera PDL en kernels BVT v3 y una regresión de rollback de estado especulativo en `ConvSpeculativeState`.

## Capacidades

- Generación de texto en inglés o multilingüe (idiomas exactos no disponibles).
- Razonamiento matemático de nivel avanzado (MATH-500 99,80%, AIME 96,67% en pruebas del autor).
- Generación de código (suite `EidoCat` puntúa tool_call 99,33% y code 97,27% T1).
- Razonamiento de conocimiento (MMLU-Pro 86,60%, GPQA Diamond 87,37%).
- Cumplimiento de instrucciones (IFBench 69,00% strict / 76,00% loose).
- Razonamiento sobre contexto largo (AA-LCR ~95,3K con 77%, pruebas needle 32K y 128K).
- Visión: torre Pixtral (`[IMG]`) con OCR y procesamiento de imágenes en TP2.
- Tool calling / function calling (integración con el runtime FLARE y suite EidoCat).
- Decodificación especulativa MTP-5 (`--mtp-draft-tokens 5`, `--mtp-adaptive-verification`).
- Ejecución con concurrencia hasta 24 peticiones simultáneas.

## Casos de uso

- Razonamiento matemático de producción: usar el modelo para resolver problemas de matemáticas competitivas o de ingeniería (el autor reporta 99,8% en MATH-500 y 96,7% en AIME) como servicio interno con FLARE y MTP-5 activado para reducir latencia.
- Agente de código con tool calling: integrar en pipelines dE revisión o generación de parches, aprovechando el 99,33% de tool_call en EidoCat y la capacidad de concurrencia 24 para múltiples requests.
- Razonamiento sobre documentos largos: análisis de informes de ~95K tokens (AA-LCR 77%) o búsqueda needle en 32K y 128K, sirviendo 2,7M tokens de KV en VRAM sin spill a host.
- Asistente multimodal con imágenes: OCR, extracción de tablas o resúmenes visuales; el autor reporta OCR TP2 en ~0,356 s, adecuado para clasificación documental.
- Evaluación de conocimiento científico: para preguntas de dominio en física, química o biología (GPQA 87,37%, MMLU-Pro 86,60%), sirviendo como modelo de referencia interno.
- Cumplimiento estricto de instrucciones: tareas de generación con formato o restricciones (IFBench 69% strict, 76% loose), útil en extracción estructurada o generación de JSON controlado.
- Auto-hospedaje de un 422B en dos GPU Blackwell: escenarios de empresa con hardware RTX PRO 6000 o DGX Spark GB10 que quieran ejecutar un modelo grande de uso interno sin API externa.

## Benchmarks y rendimiento

Datos del autor (ficha del modelo, sobre EidoCat v2.2.0 del mismo publicador):

| Benchmark | BVT3 (2,50 bpw) | CPTC-2,55 | BVT v2.2 (2,55) |
|---|---:|---:|---:|
| EidoCat full256 (KLD, nats) | 0,030841 | 0,020826 | 0,023557 |
| EidoCat ctrl32 (KLD) | 0,027039 | 0,023181 | 0,024809 |
| MATH-500 | 99,80 ± 0,20 | 99,40 | 99,60 |
| AIME 24+25 | 96,67 ± 2,32 | 93,33 | 95,00 |
| IFBench (strict / loose) | 69,00 / 76,00 | 68,33 / 75,33 | 69,33 / 75,67 |
| MMLU-Pro | 86,60 ± 1,52 | 86,60 | 87,40 |
| GPQA Diamond | 87,37 ± 2,36 | 89,39 | 87,37 |
| AA-LCR v1.1 | 77,00 ± 4,27 | — | — |
| AA-Omniscience | +10,67 ± 3,54 (43,50% acc) | — | — |

Nota: los benchmarks ev alúan el esquema de cuantización BVT3 aplicado a este modelo, no solo la base original. El autor declara mediciones KLD sin especulación y 174.992 rondas especulativas sin errores CUDA ni bucles de repetición; la aceptación de draft es 55,83% y el tiempo de ejecución de las 7 suites es 2h 23m (2,96× más rápido que CPTC-2,55 a 300 W Max-Q). No hay benchmarks de terceros independientes disponibles.

## Requisitos de hardware

- VRAM: el repo pesa 330 GB; requiere en el perfil `@gb202` dos NVIDIA RTX PRO 6000 Blackwell (97,9 GiB cada una), un total de ~196 GiB brutos en GPU.
- Perfil `@gb10`: dos NVIDIA DGX Spark GB10 con RoCE, TP=2, concurrencia C=16.
- No cabe en una única GPU consumer; solo en RTX PRO 6000 / GB10 en pareja. Con otras consumer (RTX 4090, 5090) no está soportado por los kernels `sm_120a`/`sm_121a`.
- Despliegue: exclusivamente runtime FLARE `0.7.8+` (`flare run ... --verify-weights`), tensor parallelism TP2, `DCP=2`, `--prefill-chunk-size 4096`, `--max-concurrency 24`, MTP-5. No hay soporte vLLM, llama.cpp, Ollama ni TGI documentado en la información disponible.
- Latencia/throughput: el autor reporta KV cache de 2.703.360 tokens en MTP-5 con C=24 (24,6 GiB, 21.120 páginas de 128 tokens) y 2.736.128 en No-MTP (24,9 GiB); aceptación especulativa del 55,83%; OCR TP2 en 0,356 s. No se detallan cifras de tokens/s cerradas en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Esquema | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B (BVT3 2,50 bpw) | 422B / 24B activos | no disponible | BVT v3.1 | other | HF, repo 330 GB |
| NemoChonk-Flash-422B (CPTC-2,55) | 422B / 24B activos | no disponible | CPTC | other | no disponible como artefacto público en la información |
| NemoChonk-Flash-422B (BVT v2.2 2,55 bpw) | 422B / 24B activos | no disponible | BVT v2.2 | other | no disponible |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422B / 24B activos | no disponible | MXFP8/NF4 no especificado | según model card del base | HF |

El comparativo de la información disponible es dentro de la misma familia de cuantizaciones del autor; no se han publicado comparativas independientes con otros modelos MoE de 422B. Igualmente, alternativas como Mixtral o DeepSeek no se comparan aquí porque no hay datos de la model card que lo respalden.

## Limitaciones y advertencias

- Licencia "other": no se detallan términos comerciales, restricciones de redistribución ni atribuciones obligatorias; hay que consultar la licencia del modelo base y del runtime FLARE antes de uso comercial.
- Dependencia exclusiva del runtime FLARE: no hay export a safetensors/GGUF ni a formatos estándar; imposibilidad de uso con vLLM, llama.cpp, Ollama o TGI documentado.
- Requisitos de hardware muy específicos (GB202/GB10, `sm_120a`/`sm_121a`): no apto para GPU NVIDIA anteriores ni para equipo sin dos GPU con tensor parallelism.
- El modelo es una cuantización agresiva (~2,5 bits por peso) del original; el autor mide penalización de fidelidad (KLD 0,030841 vs 0,020826 de CPTC), lo que indica pérdida de fidelidad respecto al profesor nativo.
- Benchmarks del autor: hay riesgo de sesgo de selección y no se aporta validación independiente; AA-LCR y AA-Omniscience son solo del modelo BVT3 sin línea base comparativa.
- La model card declara idiomas no disponibles: no se conoce el rendimiento real en castellano u otros idiomas.
- Riesgo de alucinación inherente a un modelo de 422B cuantizado: no hay un estudio de hallucination rate en la información disponible.
- El repo ocupa 330 GB: no es practicable en entornos con disco limitado; la inferencia con concurrencia 24 necesita >25 GiB de KV cache además de los pesos.
- Las etiquetas `blackwell`, `sm120` y `sm121` son del autor; compatibilidad con otras GPU Blackwell no documentada.

## Enlaces

- Hugging Face: https://huggingface.co/eidonix/NemoChonk-Flash-422B-A24B-Preview-BVT3-2.50bpw-TP2-FLARE
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Referencias en la model card: `hyperflare-recipes@main` PR #610, PR #630 (sin URLs en la información)
- Runtime FLARE: no se incluye URL en la información; se menciona `flare 0.7.8`
