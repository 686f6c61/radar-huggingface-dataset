# naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow

## Resumen

Borta Bra NemoChonk Flow v0.2 es un ajuste fino post-entrenamiento en sueco del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview`, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). El modelo tiene 95,2 mil millones de parámetros totales con 6,7 mil millones activos, 512 expertos enrutados y pesos nativos en formato Mistral MXFP4. El objetivo es mejorar la calidad del sueco en tareas de redacción clara (*klarspråk*), fidelidad factual y conocimiento cívico-cultural sueco.

La relevancia técnica está en su método de entrenamiento: un único LoRA de rango 64 en BF16 sobre la cabeza de salida (`output.weight`), entrenado con GRPO on-policy durante 100 pasos y fusionado de vuelta a MXFP4, sin SFT off-policy. Combina verificadores deterministas de RLVR en sueco (extracción de JSON, recuento de frases, selección multi-región) con una recompensa de flujo de prosa sueca. Es un caso poco habitual de post-entrenamiento directo sobre pesos cuantizados nativos sin tocar los expertos enrutados.

La evaluación es interna (H200, vLLM con fork de Mistral 5) y no ha pasado por leaderboards públicos. El modelo está orientado a despliegue en clúster y no a GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 512 expertos enrutados, formato nativo Mistral MXFP4 |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (pesos del modelo base); LoRA entrenado en BF16 y fusionado a MXFP4 |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MXFP4 nativo Mistral (`params.json` + `tekken.json`), repositorio de 63,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `NemoChonk-Nano-95B-A7B-Preview`, un MoE de 95,2B totales y 6,7B activos con 512 expertos enrutados, tokenizador `tekken.json` y modo de razonamiento integrado mediante etiquetas think. El post-entrenamiento se realizó con Task-Gated Flow GRPO on-policy en una sola GPU: se entrenó un LoRA de rango 64 en BF16 sobre la cabeza de salida (`output.weight`) durante 100 pasos (`beta = 0.06`, `lr = 3e-5`, `flow_weight = 0.25`), manteniendo intactos los 512 expertos MXFP4, y después se fusionó y exportó de nuevo a MXFP4. No se usó SFT off-policy.

La señal de recompensa combina verificadores deterministas de RLVR en sueco (recuento estricto de frases para *klarspråk*, extracción de JSON sin procesar, selección equilibrada multi-región y multi-perspectiva, conocimiento cívico y cultural sueco) con una recompensa de flujo de prosa sueca calculada únicamente sobre el texto visible tras las etiquetas think. El resultado es un ajuste centrado en estilo y fidelidad en sueco sin degradar el conocimiento del modelo base.

## Capacidades

- Generación de texto en sueco e inglés con énfasis en redacción clara (*klarspråk*) y prosa natural.
- Modo de razonamiento integrado mediante etiquetas think, heredado del modelo base.
- Extracción de JSON sin procesar verificada de forma determinista.
- Conocimiento cívico y cultural sueco, con verificación sobre datos de Kolada y SCB.
- Cumplimiento de reglas de ordenación y colación sueca (a–z, å, ä, ö) verificado al 100%.
- Control de longitud y legibilidad (métrica LIX con MAE de 0,03).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Redacción administrativa en sueco: el modelo puede generar textos de comunicación pública con frases controladas y estilo *klarspråk*, gracias a los verificadores deterministas de recuento de frases y la recompensa de flujo entrenada específicamente para ello.
- Extracción estructurada de datos: su capacidad verificada de producción de JSON sin procesar lo hace adecuado para pipelines que convierten texto sueco en registros estructurados con validación posterior.
- Consultas sobre datos públicos suecos: el entrenamiento con RLVR sobre Kolada y SCB (85,0% en `sv-open-data`, 51/60) permite responder preguntas sobre estadísticas y datos cívicos suecos con trazabilidad.
- Generación de contenido editorial y cultural en sueco: con 4,78/5 en rúbrica de *klarspråk* y buen rendimiento en fidelidad y gramática, encaja en redacción de artículos, descripciones y textos divulgativos.
- Ordenación y normalización de datos suecos: la colación a–z, å, ä, ö verificada al 100% lo hace útil en procesos de ordenación de registros y catálogos en sueco.
- Despliegue en clúster académico o de investigación: con 6,7B parámetros activos y pesos MXFP4, puede servirse en vLLM en GPUs Hopper (H200) para cargas internas de investigación en NAISS.
- Evaluación comparativa de metodologías de post-entrenamiento: como referencia reproducible de GRPO on-policy sobre pesos cuantizados sin SFT, sirve para estudiar el efecto de LoRA en la cabeza de salida.

## Benchmarks y rendimiento

Todos los datos son de evaluación interna en Berzelius Hopper (NVIDIA H200) con vLLM (fork de Mistral 5). No hay evaluación independiente en leaderboards públicos.

| Benchmark / metrica | Base NemoChonk-Nano-95B-A7B | Borta Bra NemoChonk Flow v0.2 |
|---|---:|---:|
| Pairwise Swapped-Order Judge (`gemma-4-31B-it`, n=18 × 2 órdenes) | 33,3% (3W / 9L / 6T) | 66,7% (9W / 3L / 6T) |
| Rúbrica *klarspråk* 18 prompts (`gemma-4-31B-it`) | 4,73/5 (94,7/100, 2 slips) | 4,78/5 (95,6/100, 3 slips) |
| ↳ *Klarspråk* | 4,72 | 4,83 |
| ↳ *Trohet & saklighet* | 4,78 | 4,89 |
| ↳ *Grammatik & kongruens* | 4,78 | 4,83 |
| ↳ *Koncishet & flöde* | 4,67 | 4,72 |
| ↳ *Språkkänsla & idiom* | 4,72 | 4,61 |
| Rúbrica *klarspråk* 60 prompts (56 no vacíos) | 4,98/5 (99,6/100, 3 slips) | 4,97/5 (99,5/100, 5 slips) |
| `sv-open-data` (60 ítems Kolada & SCB, RLVR) | 85,0% (51/60) | 85,0% (51/60) |
| Chequeos deterministas (`ADD` / colación a–z, å, ä, ö / LIX MAE) | 100% / 100% / 0,03 | 100% / 100% / 0,03 |

Referencia del modelo base en EuroEval-Quick-SV (1 iteración, antes del post-entrenamiento): SUC3 76,51, ScaLA-SV 69,10, MultiWikiQA-SV 68,11, swedish-facts 48,44. Las ejecuciones completas de EuroEval / AstridEval tras el post-entrenamiento están pendientes.

Nota: en el conjunto de 18 prompts, el intervalo de confianza de Wilson al 95% para 66,7% es [43,7%, 83,7%]. El modelo mejora en 4 de 5 dimensiones de la rúbrica, con un descenso en *Språkkänsla & idiom* (4,72 → 4,61) por ejemplos menos idiomáticos en el prompt de expresiones suecas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 63,3 GB en MXFP4, por lo que la inferencia requiere al menos esa cantidad de memoria más overhead de KV cache.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación interna con vLLM); por tamaño, también H100 o A100 de 80 GB o superiores.
- GPU de consumo: no cabe en tarjetas consumer por el tamaño de pesos (63,3 GB en MXFP4).
- Despliegue: vLLM con soporte para Mistral 5 nativo MXFP4 (`params.json` + `tekken.json`) y `runai-model-streamer`; se recomienda `--tokenizer-mode mistral` y `--config-format mistral`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Borta Bra NemoChonk Flow v0.2 | 95,2B totales / 6,7B activos | no disponible | Pairwise 66,7% vs base; klarspråk 4,78/5 | mistral-5-ecosystem-open-weight-license | Hugging Face (59 descargas) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | no disponible | Pairwise 33,3%; klarspråk 4,73/5 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modelos suecos comparables de otro tamaño | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos de la misma categoría (MoE suecos de ~95B) en la información proporcionada.

## Limitaciones y advertencias

- Evaluación exclusivamente interna: no ha pasado por leaderboards públicos y las cifras provienen de un juez LLM (`gemma-4-31B-it`) y verificadores propios.
- Muestra pequeña en la comparación pairwise (n=18), con intervalo de confianza amplio [43,7%, 83,7%].
- Regresión en *Språkkänsla & idiom* (4,72 → 4,61) en el conjunto de 18 prompts.
- En la rúbrica de 60 prompts hay más *slips* que en el base (5 frente a 3), aunque la puntuación media es prácticamente idéntica.
- Idiomas limitados a sueco e inglés; no hay datos sobre rendimiento en otros idiomas.
- Licencia `mistral-5-ecosystem-open-weight-license`: conviene revisar `LICENSE.md` antes de uso comercial, ya que las condiciones de la licencia del ecosistema Mistral pueden imponer restricciones.
- Requiere un fork específico de vLLM con soporte de Mistral 5 MXFP4 y `runai-model-streamer`, lo que limita las opciones de despliegue estándar.
- Riesgo de alucinación en conocimiento cívico y cultural sueco: el 85,0% en `sv-open-data` implica un 15% de fallos en ese conjunto.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- El modelo está orientado a clúster (H200/H100), no a entornos de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- NAISS: https://www.naiss.se
- Berzelius (clúster de evaluación): https://www.naiss.se/berzelius
- vLLM: https://github.com/vllm-project/vllm
- runai-model-streamer: https://github.com/run-ai/runai-model-streamer
- EuroEval: https://euroeval.com
- Enlace de licencia: https://huggingface.co/naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow/blob/main/LICENSE.md
