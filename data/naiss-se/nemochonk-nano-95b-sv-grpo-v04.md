# naiss-se/nemochonk-nano-95b-sv-grpo-v04

## Resumen

NemoChonk-Nano-95B Swedish-GRPO v0.4 es un checkpoint de post-entrenamiento desarrollado por naiss-se sobre el modelo base `naiss-se/nemochonk-nano-95b-culture-v03`. Se trata de la segunda etapa de un pipeline SFT → GRPO orientado a reforzar el conocimiento cultural y factual en sueco mediante aprendizaje por refuerzo con recompensas verificables (RLVR). El modelo se distribuye en formato nativo Mistral 5 con cuantización MXFP4 combinada con módulos FFN en BF16 puro (32 módulos), lo que explica el tamaño del repositorio de 63,3 GB.

La relevancia de este checkpoint radica en su enfoque: aplicar GRPO on-policy con entornos RLVR deterministas (recuerdo cultural cerrado y un banco de dominio sobre derecho, finanzas y gestión municipal suecas) para mejorar el rendimiento en tareas factuales sin degradar otras capacidades lingüísticas. Los resultados publicados muestran mejoras de hasta +5,6 puntos porcentuales en el benchmark cultural `sv-kulturkanon-bench-v1` y +14,06 pp en `swedish-facts` de EuroEval respecto al modelo base, manteniendo intactas las comprobaciones deterministas de calidad lingüística.

El modelo está orientado exclusivamente al idioma sueco (código `sv`) y se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un checkpoint de investigación reciente y poco difundido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral 5 (transformer denso, formato nativo Mistral 5 con MXFP4 + BF16 en módulos FFN) |
| Parametros totales | 95B (según denominación del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (nativo) + BF16 en 32 módulos FFN puros |
| Idiomas soportados | sueco (`sv`) |
| Licencia | no disponible |
| Formato de pesos | Formato nativo Mistral 5 (carga con `--load-format mistral` en vLLM); safetensors/GGUF no confirmado |

## Arquitectura y entrenamiento

El modelo parte de `naiss-se/nemochonk-nano-95b-culture-v03`, un checkpoint SFT previo, y aplica una etapa de GRPO on-policy con recompensas verificables. La arquitectura subyacente es Mistral 5 en formato nativo, con cuantización MXFP4 y 32 módulos FFN mantenidos en BF16 puro, lo que sugiere un diseño híbrido de precisión para preservar capacidad de representación en las capas feed-forward mientras se reduce el coste de memoria en el resto.

El protocolo de entrenamiento GRPO emplea 4 rollouts por prompt con temperatura 0,7, normalización de ventajas por grupo y omisión de grupos con varianza cero. Se aplica un ancla KL a nivel de token con `kl_beta = 0.15`, tasa de aprendizaje `8e-6`, rango de LoRA `r = 32`, `alpha = 64` y 9 pasos de optimización, con un cambio relativo de pesos (`rel_dW`) de 0,00013. Los entornos RLVR combinan recuerdo cultural sueco cerrado (hechos disjuntos de SOU 2025:92) con el banco `naiss-se/sverige-domain-bench-v1` sobre derecho, finanzas y gestión municipal. El checkpoint de partida declara 0% de contaminación exacta/n-grama frente a `EuroEval/swedish-facts`.

## Capacidades

- Generación de texto en sueco con énfasis en conocimiento cultural y factual (literatura, economía, religión, derecho, invenciones, arte, cine, música).
- Razonamiento de bajo esfuerzo (modo "Low reasoning" usado en las evaluaciones) y soporte de modo de razonamiento configurable mediante el parser de razonamiento de Mistral en vLLM.
- Reconocimiento de entidades nombradas (NER) en sueco, evaluado con SUC3.
- Comprensión lectora y respuesta a preguntas multilingüe sobre Wikipedia en sueco (MultiWikiQA-sv).
- Corrección gramatical y aceptabilidad lingüística en sueco (ScaLA-sv).
- Capacidad de recuperación factual de fuentes abiertas suecas (Kolada, SCB) en tareas de datos abiertos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistentes de conocimiento cultural sueco: el modelo puede responder preguntas sobre literatura, economía, religión y derecho suecos con una tasa de acierto del 45% en el benchmark cultural Tier 1, útil como base para sistemas de consulta temática en sueco.
- Sistemas de atención ciudadana municipal: el banco de dominio `sverige-domain-bench-v1` cubre gestión municipal, derecho y finanzas, lo que permite integrar el modelo en flujos de consulta administrativa en sueco.
- Procesamiento de entidades en documentos suecos: con un F1 de 83,02% en SUC3 NER, es adecuado para pipelines de extracción de entidades en corpus administrativos o periodísticos suecos.
- Corrección y normalización ortográfica: las comprobaciones deterministas de colación y `LIX_MAE` (0,03) indican que el modelo mantiene la calidad lingüística necesaria para tareas de revisión de texto en sueco.
- Respuesta a preguntas sobre datos abiertos: con un 85% en `sv-open-data` (Kolada y SCB), puede emplearse en sistemas de consulta sobre estadísticas públicas suecas.
- Evaluación comparativa de modelos suecos: el checkpoint sirve como referencia en investigaciones sobre RLVR y GRPO aplicados a idiomas de bajos recursos, dado el detalle del protocolo y las métricas publicadas.
- Generación de contenido con razonamiento de bajo coste: el modo Low reasoning y la temperatura determinista (T=0.0) permiten usarlo en pipelines de generación reproducible donde se prioriza consistencia sobre creatividad.

## Benchmarks y rendimiento

| Benchmark / Métrica | Base Nano-95B | v0.3 (SFT) | v0.4 (SFT → GRPO) | v0.4 vs Base |
|---|---|---|---|---|
| `sv-kulturkanon-bench-v1` Tier 1 (n=109, 1×) | 39,4% (43/109) | 40,4% (44/109) | 45,0% (49/109) | +5,6 pp |
| EuroEval `swedish-facts` Accuracy (n=64, 1×) | 48,44% | 68,75% | 62,50% | +14,06 pp |
| EuroEval `SUC3` NER F1 (sin MISC, 1×) | — | 79,34% | 83,02% | +3,68 pp vs SFT |
| EuroEval `ScaLA-sv` Macro F1 (1×) | — | 86,72% | 85,16% | -1,56 pp vs SFT |
| EuroEval `MultiWikiQA-sv` F1 / EM (1×) | — | 68,69% / 48,68% | 68,30% / 48,68% | preservado |
| `sv-open-data` (60 ítems Kolada & SCB) | 85,0% (51/60) | 85,0% (51/60) | 85,0% (51/60) | 0,0 pp |
| Comprobaciones deterministas (LIX_MAE / ADD / Colación) | 0,03 / 100% / 100% | 0,03 / 100% / 99% | 0,03 / 100% / 100% | 100% preservado |

Desglose por dominio de `sv-kulturkanon-bench-v1` (v0.4 GRPO): Literatura (prosa) 77,8% (7/9); Economía 60,0% (6/10, subida desde 30%); Religión 60,0% (6/10); Ley y derecho 50,0%; Inventos 50,0%; Arte y forma 40,0%; Cine y artes escénicas 40,0%; Aprendizaje y no ficción 40,0%; Literatura (lírica) 30,0%; Esfera pública 30,0%; Música 20,0%.

Todas las métricas corresponden a pasadas deterministas únicas (`T = 0.0`, `max_tokens = 2048`, Low reasoning, EuroEval `--num-iterations 1`). Las evaluaciones con múltiples iteraciones (3–5×) y AstridBeta/AstridCulture están pendientes según el autor.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Un modelo de 95B en MXFP4 con 32 módulos FFN en BF16 requiere aproximadamente 50–60 GB de VRAM en inferencia, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, se requiere hardware de clase A100 80GB, H100 o similar con múltiples GPUs.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en su configuración nativa.
- Opciones de despliegue: vLLM con el comando documentado por el autor (`--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral --trust-remote-code`). No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor no incluye comparativas frente a otros modelos suecos o multilingües de tamaño similar. Como referencia interna, el propio modelo base `naiss-se/nemochonk-nano-95b-culture-v03` actúa como punto de comparación en la ablación publicada.

| Modelo | Parámetros | Contexto | Benchmark cultural Tier 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B v0.4 (GRPO) | 95B | no disponible | 45,0% | no disponible | Hugging Face (0 descargas) |
| NemoChonk-Nano-95B v0.3 (SFT) | 95B | no disponible | 40,4% | no disponible | Hugging Face |
| NemoChonk-Nano-95B base | 95B | no disponible | 39,4% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos: el modelo está entrenado exclusivamente en sueco y sobre conocimiento cultural sueco; su uso fuera de ese dominio no está evaluado.
- Riesgo de alucinación: aunque el entrenamiento RLVR reduce errores factuales en dominios cubiertos, las tasas de acierto en `sv-kulturkanon-bench-v1` (45%) y `swedish-facts` (62,5%) indican que una fracción significativa de las respuestas puede ser incorrecta.
- Limitaciones de contexto: la longitud de contexto no está documentada, lo que impide planificar usos con documentos largos.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: las métricas publicadas provienen de una única pasada determinista (`1×`); no hay evaluaciones multi-iteración ni de robustez. El modelo tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- El modelo depende de `--trust-remote-code` en vLLM, lo que implica ejecutar código del repositorio del autor.
- La regresión de -1,56 pp en `ScaLA-sv` respecto al checkpoint SFT indica que el GRPO puede degradar ligeramente tareas lingüísticas no objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/nemochonk-nano-95b-sv-grpo-v04
- Modelo base: https://huggingface.co/naiss-se/nemochonk-nano-95b-culture-v03
- Repositorio de benchmarks culturales (referenciado en la model card, URL no confirmada): `naiss-se/sv-kulturkanon-bench-v1`
- Repositorio de dominio sueco (referenciado, URL no confirmada): `naiss-se/sverige-domain-bench-v1`
- EuroEval (referenciado en las evaluaciones): https://github.com/EuroEval/EuroEval
