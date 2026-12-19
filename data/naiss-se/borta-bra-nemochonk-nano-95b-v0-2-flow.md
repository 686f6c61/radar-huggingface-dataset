# naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow

## Resumen

Borta Bra NemoChonk Flow v0.2 es un modelo Mixture-of-Experts (MoE) de 95,2B parámetros totales y 6,7B parámetros activos, desarrollado por NAISS (National Academic Infrastructure for Supercomputing in Sweden). Se construye sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` y aplica un post-entrenamiento en sueco mediante GRPO on-policy con recompensas verificables (RLVR), sin SFT off-policy.

El modelo está orientado a generación de texto en sueco e inglés, con especial énfasis en lenguaje claro (*klarspråk*), conocimiento cívico y cultural sueco, y modo de razonamiento integrado con etiquetas think. Su relevancia radica en que traslada una metodología de post-entrenamiento en sueco a modelos MoE de escala cluster, manteniendo los 512 expertos enrutados en formato MXFP4 nativo de Mistral.

La arquitectura emplea 512 expertos MoE enrutados y tokenizador `tekken.json`, con pesos en formato MXFP4 nativo y despliegue mediante vLLM con soporte para Mistral 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 512 expertos enrutados |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativo (Mistral); LoRA rank-64 BF16 durante post-entrenamiento sobre `output.weight` |
| Idiomas soportados | sueco (sv), inglés (en) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MXFP4 nativo de Mistral (`params.json` + `tekken.json`); tamaño del repo 63,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE con 95,2B parámetros totales y 6,7B activos, 512 expertos enrutados y pesos MXFP4 nativos. El post-entrenamiento se realizó con Task-Gated Flow GRPO en una sola GPU, entrenando una LoRA rank-64 en BF16 sobre la cabeza de salida (`output.weight`) durante 100 pasos on-policy de GRPO (`beta = 0.06`, `lr = 3e-5`, `flow_weight = 0.25`), manteniendo intactos los 512 expertos MXFP4. Posteriormente se fusionó y exportó de vuelta a formato MXFP4 nativo de Mistral. No se utilizó SFT off-policy.

La señal de recompensa combina verificadores deterministas RLVR en sueco (conteo estricto de frases en *klarspråk*, extracción de JSON crudo, selección balanceada multi-región y multi-perspectiva, y conocimiento cívico y cultural sueco) con una recompensa de flujo de prosa sueca calculada únicamente sobre la prosa visible tras la etiqueta think de cierre. El modo de razonamiento integrado usa etiquetas think.

## Capacidades

- Generación de texto en sueco e inglés con énfasis en lenguaje claro (*klarspråk*) y prosa natural.
- Modo de razonamiento integrado mediante etiquetas think.
- Conocimiento cívico y cultural sueco (verificado con RLVR sobre datos de Kolada y SCB).
- Extracción y generación de JSON crudo verificable.
- Selección balanceada multi-región y multi-perspectiva.
- Verificación determinista de operaciones aritméticas (`ADD`), ordenación alfabética sueca (a–z, å, ä, ö) y legibilidad (LIX).
- Soporte de despliegue vía vLLM con parser de razonamiento Mistral.
- Capacidades multilingües limitadas a sueco e inglés.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Generación de texto administrativo en sueco: el modelo está post-entrenado con verificadores de *klarspråk* (conteo de frases y claridad), lo que lo hace adecuado para redactar comunicaciones oficiales, avisos y documentación pública en sueco con estilo claro y conciso.
- Atención ciudadana y consultas cívicas: su conocimiento verificado sobre datos de Kolada y SCB (85,0% en `sv-open-data`) permite responder preguntas factuales sobre datos públicos suecos con menor riesgo de alucinación en ese dominio.
- Extracción estructurada de datos: la verificación RLVR de extracción de JSON crudo y las comprobaciones deterministas de `ADD` y ordenación alfabética sueca lo hacen útil en pipelines que requieren salida estructurada verificable en sueco.
- Redacción de contenido editorial en sueco: los ejemplos de generación (ensayos breves sobre temas cotidianos) muestran capacidad para prosa natural en sueco, aplicable a blogs, boletines y material divulgativo.
- Evaluación y benchmarking de modelos suecos: sirve como referencia de post-entrenamiento RLVR en sueco para comparar metodologías GRPO sobre MoE grandes en entornos académicos (NAISS/Berzelius).
- Despliegue en clúster con vLLM: al mantener formato MXFP4 nativo y soporte de `runai-model-streamer`, es adecuado para servir en infraestructura Hopper (H200) con el fork de vLLM para Mistral 5.
- Razonamiento con trazas visibles: el modo think integrado permite separar razonamiento interno de prosa visible, útil en aplicaciones que requieren auditar el proceso antes de la respuesta final.

## Benchmarks y rendimiento

Evaluación interna en Berzelius Hopper (NVIDIA H200) con vLLM (fork preview de Mistral 5). No evaluado de forma independiente en leaderboards públicos.

| Benchmark / Metrica | Base NemoChonk-Nano-95B-A7B | Borta Bra NemoChonk Flow v0.2 |
|---|---:|---:|
| Pairwise Swapped-Order Judge (`gemma-4-31B-it`, n=18 × 2 órdenes) | 33,3% (3W/9L/6T) | 66,7% (9W/3L/6T; avg 110,6 vs 103,3 palabras; 0 CJK) |
| Rubric Klarspråk sueco 18 prompts (`gemma-4-31B-it`) | 4,73/5 (94,7/100; 2 slips) | 4,78/5 (95,6/100; 3 slips) |
| ↳ Klarspråk / Trohet & saklighet / Grammatik & kongruens | 4,72 / 4,78 / 4,78 | 4,83 (+0,11) / 4,89 (+0,11) / 4,83 (+0,06) |
| ↳ Koncishet & flöde / Språkkänsla & idiom | 4,67 / 4,72 | 4,72 (+0,06) / 4,61 (-0,11) |
| Rubric Klarspråk sueco 60 prompts (`gemma-4-31B-it`, 56 no vacíos) | 4,98/5 (99,6/100; 3 slips) | 4,97/5 (99,5/100; 5 slips; Grammatik 5,00) |
| `sv-open-data` (60 items Kolada & SCB verificados RLVR) | 85,0% (51/60) | 85,0% (51/60) |
| Comprobaciones deterministas suecas (ADD / Collation a–z, å, ä, ö / LIX MAE) | 100% / 100% / 0,03 | 100% / 100% / 0,03 |

Referencia del modelo base (`EuroEval-Quick-SV`, 1 iteración antes del post-entrenamiento): SUC3 76,51; ScaLA-SV 69,10; MultiWikiQA-SV 68,11; swedish-facts 48,44. Las ejecuciones completas de EuroEval / AstridEval tras el post-entrenamiento están pendientes.

Nota sobre regresiones: en el conjunto de 18 prompts (IC Wilson 95% para 66,7% es [43,7%, 83,7%]), v0.2-flow ganó 9–3–6 y mejoró en 4 de 5 dimensiones de la rúbrica, con un descenso en *Språkkänsla & idiom* (4,72 → 4,61) por ejemplos menos idiomáticos en el prompt de modismos suecos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 63,3 GB en MXFP4, por lo que la carga completa de pesos requiere al menos ~64 GB de VRAM más overhead de KV cache y activaciones.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación interna en Berzelius Hopper); por tamaño, también H100/A100 de 80 GB.
- No cabe en GPU consumer (RTX 4090 de 24 GB) en formato MXFP4 completo sin técnicas adicionales no documentadas.
- Opciones de despliegue: vLLM con soporte para Mistral 5 nativo MXFP4 (`params.json` + `tekken.json`) y `runai-model-streamer`, usando `--tokenizer-mode mistral --config-format mistral --load-format mistral --reasoning-parser mistral`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Borta Bra NemoChonk Flow v0.2 | 95,2B totales / 6,7B activos (MoE) | no disponible | Judge 66,7%; sv-open-data 85,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (naiss-se) |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos (MoE) | no disponible | Judge 33,3%; sv-open-data 85,0% | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Modelos de la familia Hemma (mencionada en la model card) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Evaluación exclusivamente interna en Berzelius Hopper con vLLM; sin validación independiente en leaderboards públicos.
- Tamaño muestral reducido en el judge pairwise (n=18 prompts; IC Wilson 95% [43,7%, 83,7%]), lo que limita la significancia estadística de la mejora del 33,3% al 66,7%.
- Regresión observada en *Språkkänsla & idiom* (4,72 → 4,61), con ejemplos menos idiomáticos en el prompt de modismos suecos.
- Aumento de slips en la rúbrica de 60 prompts (3 → 5) y ligerísimo descenso global (4,98 → 4,97).
- Cobertura lingüística limitada a sueco e inglés; no hay evidencia de capacidades en otros idiomas.
- Riesgo de alucinación en dominios no cubiertos por los verificadores RLVR (cívico/cultural sueco, JSON, aritmética, ordenación).
- Licencia `mistral-5-ecosystem-open-weight-license`: es necesario revisar los términos específicos del archivo `LICENSE.md` para uso comercial.
- Requiere un build de vLLM con soporte para Mistral 5 nativo MXFP4 y `runai-model-streamer`, lo que restringe las opciones de despliegue.
- No se documentan capacidades de tool calling, agentes, visión ni audio.
- Longitud de contexto no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia (LICENSE.md en el repo): https://huggingface.co/naiss-se/borta-bra-nemochonk-nano-95b-v0.2-flow/blob/main/LICENSE.md
