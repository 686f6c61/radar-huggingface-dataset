# abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc

## Resumen

Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc es un conjunto de capas de superposición ("overlays") de cuantización GSQ-RCO y de borradores de decodificación especulativa MTP para el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por abliter8-ai. No es un checkpoint completo: el repositorio pesa 8,9 GB y aplica parches sobre los tensores del tronco de texto y los tensores MTP del modelo original en tiempo de carga, por lo que el vision encoder BF16 de 3,11 GiB de Pixtral permanece intacto en el checkpoint base.

La arquitectura del modelo base es un MoE con 95B parámetros totales y 7B activos, con etiquetas think, soporte multimodal (image-text-to-text) y decodificación especulativa mediante un borrador Depth-5 MTP calibrado. El propósito de este repositorio es optimizar el rendimiento de decodificación en sistemas de memoria unificada como el AMD Strix Halo (gfx1151, ROCm), donde la velocidad está limitada por los bytes leídos por token generado y no por los FLOPS.

El repositorio incluye dos variantes: C4 (recomendada para servir en producción, con 100,07 tok/s en el panel de 59 prompts) y Wave 4 (experimental, con expertos híbridos de 3 y 2 bits para investigación de kernels sub-4-bit). La licencia es la Mistral-5-ecosystem-open-weight-license, restringida al ecosistema de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer del modelo base; borrador MTP Depth-5 para decodificación especulativa; vision encoder Pixtral BF16 de 30 capas (1540 px max) |
| Parametros totales | 95B (modelo base) |
| Parametros activos | 7B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO (Gumbel-Softmax Quantization + Riemannian Constrained Optimization); overlay C4; overlay Wave 4 (híbrido 3-bit/2-bit en expertos); expertos routed en MXFP4 nativo de Mistral |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" con restricciones de ecosistema) |
| Formato de pesos | safetensors (overlays); GGUF disponible en repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 95B parámetros totales y 7B activos, con capacidades multimodales (image-text-to-text) mediante un vision encoder Pixtral BF16 de 30 capas y 1540 px de resolución máxima, que permanece intacto al aplicar los overlays. Los overlays de este repositorio aplican cuantización GSQ (Gumbel-Softmax Quantization, arXiv:2604.18556) que aprende asignaciones discretas de grilla de bits bajos y escalas por grupo mediante relajación de Gumbel-Softmax, y RCO (Riemannian Constrained Optimization, arXiv:2605.00649) que resuelve la asignación exacta de bits en precisión mixta por capas sobre una variedad de Riemann suave. Los expertos routed de la variante C4 permanecen en el formato MXFP4 nativo de Mistral.

La decodificación especulativa se apoya en borradores MTP Depth-5 calibrados mediante destilación con objetivos suaves, que elevaron la aceptación real del borrador entre un 5,0% y un 5,7% (74,75% vs 69,76% en C4). El ajuste del escalado de mtp_norm.weight (1,25x en C4, 1,35x en Wave 4) restauró la profundidad óptima del árbol de borradores de Crucible PlanTree2, llevando a C4 por encima de 100 tok/s. En la variante experimental Wave 4, el despachado estático por experto (W4-hot-dispatch) recuperó el 95,8% de la brecha de rendimiento (32,54 → 28,66 ms/pass, +13,54%).

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think).
- Capacidad multimodal de imagen a texto mediante el vision encoder Pixtral del checkpoint base.
- Soporte de MoE con 7B parámetros activos para inferencia eficiente.
- Decodificación especulativa mediante borradores MTP Depth-5 calibrados.
- Compatible con tool calling y function calling (heredado del modelo base).
- Capacidades multilingües: no disponible en la información proporcionada.
- Cuantización mixta GSQ-RCO con overlays que no requieren redistribuir el checkpoint completo de 95B.

## Casos de uso

- Servir modelos MoE de 95B en hardware AMD Strix Halo con ROCm (gfx1151): el overlay C4 está específicamente calibrado para memoria unificada de ~210 GB/s de ancho de banda, donde el rendimiento depende de bytes leídos por token.
- Investigación en cuantización sub-4-bit de kernels MoE: la variante Wave 4 (expertos híbridos 3-bit/2-bit) está pensada como artefacto experimental para trabajo de kernels de baja precisión.
- Despliegue con decodificación especulativa en producción: los borradores MTP Depth-5 calibrados elevan la aceptación al 74,75% y superan los 100 tok/s en C4, reduciendo la latencia por token.
- Integración multimodal con imagen: el vision encoder Pixtral del base carga directamente con `--vision`, permitiendo tareas image-text-to-text sin duplicar el checkpoint.
- Evaluación de modelos Mistral NemoChonk-Nano en pipelines de CI/CD: el setup de euroKitty automatiza la detección de hardware, descarga de pesos, visón, borradores y adaptadores de abliteración.
- Distribución eficiente de pesos cuantizados: los overlays de 8,9 GB se superponen sobre el checkpoint base sin redistribuir el 95B completo.
- Investigación en calibración de árboles de borradores especulativos: el repo documenta el efecto de la calibración de mtp_norm.weight sobre las huellas de aceptación y la profundidad de PlanTree2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento publicados son de throughput en Strix Halo:

| Metrica | C4 (recomendado) | Wave 4 (experimental) |
|---|---|---|
| Panel 59 prompts | 100,07 tok/s | 97,52 tok/s |
| orig_prose | 108,74 tok/s | 79,75 tok/s |
| C=8 all-decode | 162,02 tok/s | 156,92 tok/s |
| Aceptación del borrador (sin calibración) | 69,76% | 69,60% |
| Aceptación del borrador (con calibración) | 74,75% | 75,26% |
| mtp_norm.weight scale | 1,25x | 1,35x |
| ms/pass (Wave 4 hot-dispatch) | — | 32,54 → 28,66 ms/pass (+13,54%) |

## Requisitos de hardware

- GPU recomendada: AMD Strix Halo (gfx1151) con ROCm; memoria unificada con ~210 GB/s de ancho de banda práctico.
- Overlays C4 y Wave 4: repositorio de 8,9 GB (no incluye el checkpoint base completo de 95B).
- Vision encoder Pixtral BF16: 3,11 GiB adicionales del checkpoint base.
- Despliegue: crucible-strix-halo (fork abliter8/gsq-rco-v050 para C4 y Wave 4; upstream v0.51.2+ para borradores con --draft-overlay), faf 2.1.0+ (build empaquetada), y GGUF para llama.cpp en repositorio hermano.
- Latencia/throughput en Strix Halo: hasta 100,07 tok/s (C4, panel de 59 prompts), 162,02 tok/s en C=8 all-decode.
- GPU NVIDIA / CUDA: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc | 95B total / 7B activos | no disponible | safetensors (overlays GSQ-RCO) | mistral-5-ecosystem-open-weight-license | Calibrado para Strix Halo/ROCm; C4 100,07 tok/s |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B total / 7B activos | no disponible | safetensors completo | mistral-5-ecosystem-open-weight-license | Modelo base sin cuantizar ni borradores calibrados |
| abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO | 95B total / 7B activos | no disponible | GGUF | mistral-5-ecosystem-open-weight-license | Build portable para llama.cpp |
| abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf | 95B total / 7B activos | no disponible | faf | mistral-5-ecosystem-open-weight-license | Build empaquetada con drafter Depth-5 para faf 2.1.0+ |

## Limitaciones y advertencias

- No es un checkpoint completo: sin el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview no puede cargarse.
- Licencia mistral-5-ecosystem-open-weight-license: sujeta a restricciones de uso del ecosistema open-weight de Mistral; revisar términos antes de uso comercial.
- Optimal únicamente para AMD Strix Halo (gfx1151, ROCm); el rendimiento en otras GPU no está documentado.
- La variante Wave 4 es experimental y queda por debajo de C4 en Strix Halo; no recomendada para servir en producción.
- El modo de pensamiento usa etiquetas think; los efectos de la calibración de borradores sobre la exactitud del razonamiento no se reportan en la información disponible.
- Idiomas soportados y contexto máximo: no disponibles, lo que impide evaluar cobertura multilingüe o tareas de contexto largo.
- Sin datos de benchmarks de precisión (MMLU, HumanEval, GSM8K) publicados; el rendimiento solo está documentado en throughput Strix Halo.
- Riesgo de alucinación y sesgos heredados del modelo base: no evaluados en esta ficha.
- La aceptación del borrador (74,75%) y la latencia dependen del hardware y de la configuración de PlanTree2; puede variar en otras plataformas.

## Enlaces

- [Hugging Face: abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc](https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-cruc)
- [Modelo base: mistralai/NemoChonk-Nano-95B-A7B-Preview](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Colección: abliter8-ai NanoChonk 95B-A7B GSQ-RCO](https://huggingface.co/collections/abliter8-ai/abliter8-ai-nanochonk-95b-a7b-gsq-rco)
- [GGUF portable: abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO](https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO)
- [Build faf: abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf](https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf)
- [Crucible fork: abliter8-ai/crucible-strix-halo](https://github.com/abliter8-ai/crucible-strix-halo/tree/abliter8/gsq-rco-v050)
- [Upstream Crucible: jaedync/crucible-strix-halo (PR #177)](https://github.com/jaedync/crucible-strix-halo/pull/177)
- [faf: Cheblan/faf](https://github.com/Cheblan/faf)
- [GitHub hub: abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO](https://github.com/abliter8-ai/abliter8-ai-Mistral-NanoChonk-95B-A7B-GSQ-RCO)
- [euroKitty: instalador y tuner de hardware](https://github.com/abliter8-ai/euroKitty)
- [Paper GSQ: arXiv:2604.18556](https://arxiv.org/abs/2604.18556)
- [Paper RCO: arXiv:2605.00649](https://arxiv.org/abs/2605.00649)
- [Showcase interactivo de hardware](https://artifacts.abliter8.ai/reports/nemochonk-nano-e)
