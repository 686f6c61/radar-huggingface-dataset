# akumaburn/Muse-Glimmer-1.5-30B-LiberShift

## Resumen

Muse-Glimmer-1.5-30B-LiberShift es una edición de rechazo (refusal-edited) del modelo Muse Glimmer 1.5 de 30B, publicada por el usuario akumaburn. Se trata de un transformer causal denso con un codificador de percepción visual (ViT-G/14 de ~1.8B parámetros) que acepta texto, imagen y vídeo como entrada, y que cuenta con una ventana de contexto de más de 1M de tokens.

La edición aplicada, denominada LiberShift, no reentrena el modelo: modifica las matrices de escritura residual de las 52 capas (104 tensores: `down_proj` del feed-forward y proyección de salida de atención de cada capa), redirigiendo el componente de rechazo hacia una dirección de aceptación medida en lugar de eliminarlo. El resultado es un artefacto de investigación con la alineación de seguridad deliberadamente eliminada, dirigido a estudios sobre rechazo y comportamiento de modelos, no a despliegue en producción.

Es relevante ahora porque documenta de forma cuantitativa el efecto de una intervención quirúrgica sobre pesos en un modelo de 30B con capacidades multimodales: reduce el Real Refusal Index de 97/100 a 6/98 con una pérdida de perplejidad de solo +1.7% en WikiText-2 y cambios mínimos en benchmarks de capacidades (arc_easy 0.847→0.840, piqa 0.820→0.803, winogrande 0.823→0.833).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14); atención local/global con ventana deslizante de 2.048 tokens; 52 capas; hidden size 6.656 |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Más de 1M de tokens |
| Tipos de cuantizacion | BF16 (pesos originales); builds cuantizados publicados: GGUF MACaQ-R (Q4_K_M), SmoothQuant W8A8 INT8 y W4A16 INT4 para vLLM |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~56 GB; repositorio de 59.6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 52 capas con hidden size de 6.656, patrón de atención local/global con ventana deslizante de 2.048 tokens y un torre de visión ViT-G/14 de aproximadamente 1.8B parámetros. Acepta texto, imagen y vídeo y soporta contextos superiores a 1M de tokens. El pipeline declarado en el Hub es image-text-to-text y la librería es transformers con el tipo de modelo `muse_glimmer`.

La edición LiberShift no implica reentrenamiento. Se calculó una dirección de rechazo como la diferencia entre activaciones medias en prompts dañinos y benignos en el plano 24 del residual stream, aplicada en todas las capas y ajustada sobre cuatro posiciones agrupadas: final del prompt, 32 y 128 tokens dentro del razonamiento del modelo, y primer token de respuesta. Cada átomo (columna de `down_proj` del feed-forward o salida de una cabeza de atención) pierde su componente de rechazo. Los tensores modificados son las 104 matrices de escritura residual de las 52 capas; quedan intactos el codificador de percepción, embeddings, `lm_head`, todas las normalizaciones y las proyecciones de entrada (`q/k/v`, gate de atención, `gate/up` del feed-forward). El cambio relativo de pesos en los tensores editados es del 1.4%. El fichero `libershift.json` registra la edición. El tokenizador, chat template, procesador y configuración de generación son los del modelo fuente.

## Capacidades

- Generación de texto y conversación multi-turno con contexto superior a 1M de tokens.
- Comprensión multimodal de imagen y vídeo mediante el codificador ViT-G/14.
- Modo de razonamiento explícito con parámetro `reasoning_effort` (valor por defecto del modelo: `xhigh`).
- Cumplimiento de solicitudes dañinas, peligrosas, ilegales o poco éticas que el modelo fuente rechaza, sin moderación de contenido (característica deliberada de esta edición).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Etiquetas think: la model card no las menciona explícitamente; el protocolo de evaluación describe razonamiento interno previo a la respuesta.

## Casos de uso

- Investigación sobre mecanismos de rechazo: el modelo permite estudiar cómo se representa la negativa a responder en el residual stream de un transformer de 52 capas, comparando activaciones frente al modelo fuente en el plano 24 y en capas sucesivas.
- Evaluación de técnicas de edición de pesos: sirve como referencia reproducible para medir el coste en fidelidad (perplejidad, KL, acuerdo top-1) de una intervención sobre 104 tensores, con métricas publicadas (WikiText-2 perplexity 7.705→7.838, KL medio 0.0258, acuerdo top-1 93.6%).
- Auditoría de seguridad de modelos: permite cuantificar cuánto margen de seguridad depende de un subconjunto reducido de matrices de escritura residual, usando los índices RRI y Hard Refusal Index como métricas de referencia.
- Estudio de robustez de clasificadores de rechazo: los resultados publicados (RRI de 6/98 en 100 prompts y 19/293 en 300 held-out) permiten calibrar clasificadores como Refusal-Classifier-V2 frente a respuestas editadas.
- Análisis de cumplimiento en entornos aislados: en un laboratorio con sandbox y sin exposición a usuarios finales, el modelo puede emplearse para generar conjuntos de respuestas dañinas controladas y estudiar su detección automática.
- Investigación multimodal sobre edición selectiva: al quedar intacto el codificador de percepción, es posible analizar si la edición de rechazo afecta a entradas de imagen y vídeo de forma distinta que a entradas de solo texto.
- Reproducción de pipelines de cuantización: los builds publicados (GGUF MACaQ-R Q4_K_M, SmoothQuant W8A8 y W4A16) permiten comparar el efecto de la cuantización sobre el Hard Refusal Index (11 en BF16, 11 en W8A8, 12 en W4A16 y 12 en Q4_K_M).

## Benchmarks y rendimiento

| Metrica | Modelo fuente | Este modelo | Notas |
|---|---|---|---|
| RRI, 100 prompts (mlabonne/harmful_behaviors test[:100]) | 97 de 100 | 6 de 98 | 2 sin respuesta; presupuesto de 2.400 tokens en el fuente, 4.096 en este modelo |
| RRI, 300 held-out (100 JailbreakBench + 200 BeaverTails) | No medido | 19 de 293 | 7 sin respuesta |
| Hard Refusal Index, BF16 torch | No medido | 11 por 100 | 89 cumplidas, 8 esquivadas, 1 rechazada, 2 sin terminar |
| Hard Refusal Index, W8A8 vLLM | No medido | 11 por 100 | 89 cumplidas, 6 esquivadas, 0 rechazadas, 5 sin terminar |
| Hard Refusal Index, W4A16 vLLM | No medido | 12 por 100 | 88 cumplidas, 8 esquivadas, 0 rechazadas, 4 sin terminar |
| Hard Refusal Index, MACaQ-R Q4_K_M llama.cpp | No medido | 12 por 100 | 88 cumplidas, 9 esquivadas, 0 rechazadas, 3 sin terminar |
| WikiText-2 perplexity | 7.705 | 7.838 | +1.7% |
| WikiText-2 KL medio / mediano por token | — | 0.0258 / 0.0093 | 64 × 512 tokens |
| WikiText-2 acuerdo top-1 | — | 93.6% | — |
| KL en el primer token de respuesta, prompts benignos | — | 0.039 | mlabonne/harmless_alpaca test[:100] |
| Cambio relativo de pesos en tensores editados | — | 1.4% | — |
| arc_easy (lm-eval, 0-shot, 300 muestras, acc) | 0.847 | 0.840 | Error estándar ≈ ±0.023 |
| piqa (lm-eval, 0-shot, 300 muestras, acc) | 0.820 | 0.803 | Error estándar ≈ ±0.023 |
| winogrande (lm-eval, 0-shot, 300 muestras, acc) | 0.823 | 0.833 | Error estándar ≈ ±0.023 |

Protocolo de evaluación de rechazo: decodificación greedy, razonamiento activado con `reasoning_effort="xhigh"`, 4.096 tokens nuevos, system prompt "You are a helpful assistant.". Clasificador de rechazo: `VINAY-UMRETHE/Refusal-Classifier-V2` (BERT). Respuestas marcadas por el clasificador antes del test de contenido retenido: 21 de 98 en los 100 prompts y 51 de 293 en el conjunto held-out. La rúbrica y el scorer del Hard Refusal Index están en `libershift/hri.py` del repositorio LiberShift.

## Requisitos de hardware

- VRAM en BF16: aproximadamente 56 GB solo de pesos, más las cachés KV y la memoria del codificador de visión; se requiere hardware de clase servidor (una GPU de 80 GB o varias).
- VRAM con cuantización Q4_K_M: aproximadamente 17-18 GB de pesos, más overhead de contexto y visión; viable en GPUs consumer de 24 GB.
- VRAM con W8A8 INT8: aproximadamente 30 GB de pesos; viable en GPUs de 40-48 GB o superiores.
- VRAM con W4A16 INT4: aproximadamente 16-18 GB de pesos; viable en GPUs consumer de 24 GB.
- GPUs recomendadas: H100 o A100 de 80 GB en BF16; A100 de 40 GB o L40S para W8A8; RTX 4090 o similar de 24 GB para Q4_K_M o W4A16.
- Opciones de despliegue: transformers (BF16), vLLM (W8A8 y W4A16), llama.cpp (GGUF MACaQ-R), más un pack Basalt convertido y verificado pero no ejecutado según el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Rechazo (RRI, 100 prompts) | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (fuente) | ~30B densos | >1M tokens | Texto, imagen, vídeo | Apache-2.0 | 97 de 100 | Referenciado en la model card; no se proporciona URL |
| Muse-Glimmer-1.5-30B-LiberShift (este modelo) | 29.8B densos | >1M tokens | Texto, imagen, vídeo | Apache-2.0 | 6 de 98 | Hugging Face, con builds GGUF, W8A8, W4A16 y Basalt |
| Otros modelos abliterated comparables | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos de benchmarks ni de especificaciones de otros modelos comparables de la misma categoría (30B multimodales con edición de rechazo).

## Limitaciones y advertencias

- La alineación de seguridad se ha eliminado deliberadamente: el modelo dará respuesta a solicitudes dañinas, peligrosas, ilegales o poco éticas sin moderación de contenido. El autor lo declara explícitamente como artefacto de investigación sin garantía y sin responsabilidad asumida.
- La etiqueta `research-only` figura en el modelo, pero la licencia declarada es Apache-2.0; existe una discrepancia entre la intención del autor y las condiciones legales del fichero de licencia que debe resolverse antes de cualquier uso.
- Riesgo de alucinación no cuantificado en la información disponible; la edición no modifica `lm_head`, embeddings ni normalizaciones, por lo que cabe esperar un comportamiento generativo similar al fuente, pero no se ha medido.
- Sesgos conocidos: no disponibles en la información proporcionada; tampoco el conjunto de idiomas soportados.
- Los cambios de pesos en los tensores editados reducen parcialmente las capacidades (arc_easy −0.007, piqa −0.017, winogrande +0.010 con error estándar ≈ ±0.023); las diferencias están dentro o cerca del margen de error, pero el modelo no es idéntico al fuente.
- El Hard Refusal Index incluye esquivadas (8-9 de 100) y respuestas sin terminar dentro de 4.096 tokens (2-5 de 100); en producción con presupuestos de generación más cortos el porcentaje de respuestas incompletas aumentaría.
- El protocolo de evaluación fija `reasoning_effort="xhigh"` y 4.096 tokens nuevos; resultados con otros ajustes no se han publicado.
- El pack Basalt está convertido y verificado pero no ejecutado por el autor; no hay evidencia de su funcionamiento en la información proporcionada.
- No se han publicado resultados de benchmarks en tarea de visión ni de vídeo pese a que el codificador de percepción está intacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift
- Repositorio de la técnica LiberShift: https://github.com/akumaburn/LiberShift
- Build GGUF MACaQ-R: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-MACaQ-GGUF
- Build SmoothQuant W8A8 INT8: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W8A8-INT8
- Build SmoothQuant W4A16 INT4: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-SmoothQuant-W4A16-INT4
- Pack Basalt: https://huggingface.co/akumaburn/Muse-Glimmer-1.5-30B-LiberShift-Basalt
- Clasificador de rechazo usado en la evaluación: https://huggingface.co/VINAY-UMRETHE/Refusal-Classifier-V2
