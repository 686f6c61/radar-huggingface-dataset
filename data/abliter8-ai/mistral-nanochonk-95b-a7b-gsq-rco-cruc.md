# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc es un paquete de overlays de cuantización y drafters especulativos publicado por abliter8-ai para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un transformer MoE de Mistral con 95.000 millones de parámetros totales y 7.000 millones activos. No es un modelo completo, sino un conjunto de pesos complementarios (1,76 GB en la variante C4 recomendada) que se superponen a los pesos originales en tiempo de carga, evitando redistribuir el checkpoint completo de 95B.

El objetivo es acelerar la inferencia en sistemas de memoria unificada como AMD Strix Halo (gfx1151 con ROCm), donde la velocidad de decodificación está limitada por el ancho de banda de memoria (unos 210 GB/s prácticos) y no por los FLOPS. Para ello combina cuantización GSQ (Gumbel-Softmax Quantization) y asignación de bits RCO (Riemannian Constrained Optimization) sobre las capas densas y compartidas, manteniendo los expertos enrutados en el formato nativo MXFP4 de Mistral, junto con drafters MTP de profundidad 5 calibrados para decodificación especulativa.

Su relevancia radica en que demuestra una mejora medible de rendimiento (más de 100 tok/s en el panel de 59 prompts con la variante C4) sin degradar la calidad, y en que documenta técnicas reproducibles de optimización de kernels MoE de bajo bit para hardware AMD.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), basado en Mistral NemoChonk-Nano |
| Parámetros totales | 95B (modelo base) |
| Parámetros activos | 7B (A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GSQ-RCO en capas densas/compartidas; expertos enrutados en MXFP4 nativo; overlay experimental Wave 4 con expertos híbridos Q3/Q2 |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (overlays y drafters); GGUF disponible en repo compañero |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B de parámetros totales y 7B activos por token, lo que permite ejecutar una ventana de cómputo pequeña por token pero con una capacidad de conocimiento muy superior a la de un modelo denso de 7B. Sobre esa base, este repo aplica dos técnicas de cuantización procedentes de ISTA-DASLab: GSQ (arXiv:2604.18556), que aprende asignaciones discretas de grid de bajo bit y escalas por grupo mediante relajación de Gumbel-Softmax, y RCO (arXiv:2605.00649), que resuelve la asignación mixta de bits por capa bajo un presupuesto exacto sobre una variedad riemanniana suave.

La variante C4 (recomendada para servir) cuantiza 124 tensores densos y compartidos y deja intactos los expertos enrutados en MXFP4 nativo. La variante Wave 4 (experimental, para investigación de kernels sub-4-bit) añade 2.688 expertos enrutados "hot" en Q3/Q2. Además, se incluyen drafters MTP (Multi-Token Prediction) de profundidad 5 con 18 tensores, incluido el sesgo del router en FP32; la calibración de mtp_norm.weight (escala 1,25× en C4 y 1,35× en Wave 4) eleva la tasa de aceptación especulativa entre un 5,0 % y un 5,7 % sin alterar predicciones ni sesgos del router byte a byte. Un despacho estático por experto (W4-hot-dispatch) recupera el 95,8 % de la penalización de formato mixto (+13,54 % de velocidad, 32,54 a 28,66 ms por pasada, idéntico en SHA de token-ID en 59/59 prompts).

## Capacidades

- Generación de texto autoregresiva con el modelo base NemoChonk-Nano 95B-A7B.
- Decodificación especulativa acelerada mediante drafters MTP de profundidad 5 calibrados para el modelo.
- Inferencia MoE con enrutado de expertos y soporte de kernels de bajo bit (Q3/Q2) para los expertos "hot" en la variante Wave 4.
- Ejecución optimizada en AMD Strix Halo (gfx1151) con ROCm mediante la librería crucible-strix-halo.
- Compatibilidad con el ecosistema llama.cpp a través del repo compañero en formato GGUF.
- Soporte de tool calling, agentes, visión, audio o capacidades multilingües: no disponible en la información proporcionada (depende del modelo base, no documentado aquí).

## Casos de uso

- Servicio de inferencia local en AMD Strix Halo: cargar el overlay C4 sobre los pesos de Mistral NemoChonk-Nano 95B-A7B-Preview con crucible-strix-halo para servir un modelo MoE de 95B en memoria unificada a más de 100 tok/s, aprovechando que solo 7B parámetros están activos por token.
- Investigación en cuantización de bajo bit: usar la variante Wave 4 (expertos híbridos Q3/Q2) como artefacto experimental para desarrollar y medir kernels MoE sub-4-bit en ROCm/gfx1151, comparando su rendimiento frente a MXFP4 nativo.
- Desarrollo de decodificación especulativa con MTP: emplear los drafters c4-mtp-d5-s125.safetensors y c4-mtp-d5-raw.safetensors para estudiar el efecto de la calibración de mtp_norm.weight en la tasa de aceptación y en la profundidad del árbol de borradores de PlanTree2.
- Despliegue en entornos con memoria unificada: integrar el overlay C4 en pipelines de inferencia donde el cuello de botella es el ancho de banda de memoria (210 GB/s), reduciendo los bytes leídos por token sin tocar los expertos enrutados.
- Benchmarking de kernels MoE: reproducir el panel de 59 prompts y las pruebas C=8 all-decode para validar mejoras de throughput (100,07 vs 97,52 tok/s en C4, 162,02 vs 156,92 tok/s en C=8) en hardware AMD.
- Experimentación portable con llama.cpp: usar el repo compañero en GGUF para ejecutar el mismo modelo cuantizado en CPU/GPU heterogéneas fuera de Strix Halo, manteniendo la misma receta GSQ-RCO.

## Benchmarks y rendimiento

| Prueba | C4 (recomendado) | Wave 4 (experimental) |
|---|---:|---:|
| Panel de 59 prompts (tok/s) | 100,07 | 97,52 |
| orig_prose (tok/s) | 108,74 | 79,75 |
| C=8 all-decode (tok/s) | 162,02 | 156,92 |
| Tasa de aceptación especulativa (calibrada vs sin calibrar) | 74,75 % vs 69,76 % | 75,26 % vs 69,60 % |
| ms por pasada (W4-hot-dispatch vs kernel mixto inicial) | no aplica | 28,66 vs 32,54 (+13,54 %) |
| Held-out tree2 (tok/pass, drafter raw) | 3,852 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo base tiene 95B parámetros totales; el overlay C4 ocupa 1,76 GB y el drafter 154,2 MB adicionales. El peso completo del modelo base en MXFP4 más el overlay requiere memoria unificada o VRAM suficiente para 95B en formato mixto (no se especifica cifra exacta en la información).
- GPU objetivo: AMD Strix Halo (gfx1151) con ROCm, sistema de memoria unificada de unos 210 GB/s de ancho de banda práctico.
- GPU consumer: no se documenta compatibilidad con RTX 4090, A100, H100 u otras; el paquete está específicamente construido para Strix Halo.
- Opciones de despliegue: librería crucible-strix-halo (fork abliter8/gsq-rco-v049); versión portable en llama.cpp GGUF en repo compañero; build empaquetado FastAsFuck con drafter Depth-5 fusionado.
- Latencia y throughput: 100,07 tok/s en el panel de 59 prompts con C4; 162,02 tok/s en C=8 all-decode; 28,66 ms por pasada en Wave 4 con despacho estático.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc (este) | 95B totales / 7B activos | no disponible | 100,07 tok/s (C4, Strix Halo) | mistral-5-ecosystem-open-weight-license | Hugging Face (overlay) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO (GGUF) | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf | 95B totales / 7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere cargar los pesos base mistralai/NemoChonk-Nano-95B-A7B-Preview para funcionar; el repo solo contiene overlays y drafters.
- Específico de hardware: optimizado para AMD Strix Halo (gfx1151) y ROCm; el rendimiento en otras GPU no está documentado.
- La variante Wave 4 es experimental y resulta más lenta que C4 en Strix Halo (97,52 vs 100,07 tok/s en el panel de 59 prompts); no debe usarse para servir en producción.
- Licencia "other" (mistral-5-ecosystem-open-weight-license): las condiciones de uso comercial dependen de los términos de Mistral y no se detallan en la información proporcionada.
- Riesgo de alucinación, sesgos y limitaciones idiomáticas: no documentados en la información disponible; dependen del modelo base.
- Longitud de contexto no especificada en la información proporcionada.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Colección GSQ-RCO: https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco
- Repo GGUF portable: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Build FastAsFuck: https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
- Fork Crucible: https://github.com/abliter8-ai/crucible-strix-halo/tree/abliter8/gsq-rco-v049
- Hub GitHub compañero: https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO
- Pull request de prefix caching: https://github.com/jaedync/crucible-strix-halo/pull/173
- Paper GSQ: https://arxiv.org/abs/2604.18556
- Paper RCO: https://arxiv.org/abs/2605.00649
