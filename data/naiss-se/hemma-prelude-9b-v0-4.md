# naiss-se/hemma-prelude-9b-v0.4

## Resumen

`naiss-se/hemma-prelude-9b-v0.4` es un modelo de lenguaje de 9.093.567.488 parámetros (aproximadamente 9B) especializado en escritura, *klarspråk* (lenguaje claro administrativo sueco) y resumen en sueco. Lo desarrollan NAISS y Renaissance Labs como parte de la serie Hemma de post-entrenamiento para modelos suecos, y se construye sobre el modelo base `openeurollm/prelude-long`, preentrenado en LUMI.

El modelo resuelve un problema concreto: la falta de modelos compactos con calidad idiomática alta en sueco para comunicación ciudadana, textos administrativos y prosa abierta, sin contaminación de otros idiomas (CJK o inglés). Con una eficiencia de tokenizador de 1,675 tokens por palabra en prosa sueca, permite inferencia local rápida en una sola GPU de 24 GB o en un equipo Apple Silicon de 32 GB.

Es relevante ahora porque combina procedencia europea completa, licencia Apache-2.0 sin restricciones y un pipeline de post-entrenamiento documentado (SFT, DPO, RLVR y GRPO) con ganancias medibles sobre el modelo base en evaluaciones internas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tags del Hub) |
| Parametros totales | 9.093.567.488 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, BF16 en evaluacion) |
| Idiomas soportados | sueco (sv), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `openeurollm/prelude-long`, un modelo preentrenado en el superordenador LUMI, y se post-entrena mediante una combinacion de SFT, DPO, RLVR (aprendizaje por refuerzo con recompensa verificable) y GRPO, segun los tags y la model card. La arquitectura corresponde a la familia Qwen3, con 9.093.567.488 parametros totales y un tamano de repositorio de 18,2 GB.

El post-entrenamiento se realizo exclusivamente sobre datos con licencia abierta o de dominio publico sueco (CC0 / PSI). La model card destaca una mejora de +1,60 puntos porcentuales en AstridEval (1.330 tareas) respecto al modelo base, y de +8,1 puntos porcentuales en StructProxy (de 41,3% a 49,4%). No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto en sueco con prosa natural e idiomatica, sin contaminacion de CJK ni ingles en textos abiertos.
- Escritura reflexiva y ensayistica en sueco (ensayos, reflexiones, comunicacion ciudadana, informacion a pacientes).
- Reescritura a *klarspråk*: conversion de texto administrativo burocratico a lenguaje claro y amable.
- Resumen con control de longitud (la model card muestra un ejemplo de resumen exacto en dos frases).
- Conversacion multi-turno (tag `conversational`).
- Capacidades en ingles (tag `en`), aunque el foco principal es el sueco.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Reescritura de textos administrativos a *klarspråk*: el modelo convierte comunicaciones de organismos publicos suecos a lenguaje claro y directo, como demuestra el ejemplo de la model card que reduce un parrafo burocratico a dos frases comprensibles.
- Comunicacion ciudadana automatizada: generacion de cartas, avisos y respuestas a ciudadanos en sueco natural y calido, adecuado para ayuntamientos y agencias publicas que necesitan tono cercano sin perder precision.
- Informacion a pacientes: redaccion de textos divulgativos sanitarios en sueco claro, aprovechando la capacidad de prosa natural y el control de longitud.
- Resumen de documentos con longitud controlada: la model card muestra resumenes exactos en dos frases, util para resumir actas, informes o correspondencia administrativa.
- Generacion de contenido editorial en sueco: ensayos, reflexiones y articulos de opinion con calidad idiomatica alta y sin mezcla de idiomas, gracias a la eficiencia del tokenizador (1,675 tokens/palabra).
- Inferencia local soberana: despliegue en una sola GPU de 24 GB o Apple Silicon de 32 GB para organizaciones que requieren procesamiento de datos en local con licencia Apache-2.0 sin restricciones.

## Benchmarks y rendimiento

La model card indica que todas las puntuaciones se midieron internamente en Berzelius (BF16) y no han sido verificadas de forma independiente en un leaderboard externo ni mediante evaluacion humana ciega.

| Benchmark | Resultado | Notas |
|---|---|---|
| AstridEval (1.330 tareas) | +1,60 pp sobre `openeurollm/prelude-long` | Mejora respecto al base, con jueces de distintas familias |
| StructProxy | 49,4% (desde 41,3% del base) | +8,1 pp |
| Eficiencia de tokenizador (sueco) | 1,675 tokens/palabra | Frente a Inkling-2-Mini (1,937), Gemma-4-12B (1,962), Qwen4-35B-A3B (2,005) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB para los pesos (9,09B parametros), mas overhead de activaciones y KV cache; encaja en una GPU de 24 GB.
- En cuantizacion de 8 bits: aproximadamente 9-10 GB; en 4 bits: aproximadamente 5-6 GB (estimaciones segun el numero de parametros, no publicadas por el autor).
- GPU recomendadas: una sola GPU de 24 GB (por ejemplo RTX 4090 o A10G) para BF16; GPUs de 16 GB o menos requieren cuantizacion.
- Cabe en Apple Silicon de 32 GB segun la model card.
- Opciones de despliegue: vLLM (usado por el autor en BF16 con `temperature=0.3`, `max_tokens=768`), transformers, text-generation-inference (tag `text-generation-inference`) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hemma-prelude-9b-v0.4 | 9,09B | no disponible | +1,60 pp AstridEval sobre base; 49,4% StructProxy | Apache-2.0 | Hugging Face |
| openeurollm/prelude-long (base) | no disponible | no disponible | Referencia base | no disponible | Hugging Face |
| Inkling-2-Mini | no disponible | no disponible | Tokenizador 1,937 tokens/palabra en sueco | no disponible | no disponible |
| Gemma-4-12B | 12B (segun nombre) | no disponible | Tokenizador 1,962 tokens/palabra en sueco | no disponible | no disponible |
| Qwen4-35B-A3B | 35B (MoE, segun nombre) | no disponible | Tokenizador 2,005 tokens/palabra en sueco | no disponible | no disponible |

La comparativa se limita a los datos de eficiencia de tokenizador citados en la model card; no hay datos de benchmarks comparativos entre estos modelos en la informacion disponible.

## Limitaciones y advertencias

- Las puntuaciones de benchmark son internas y no han sido verificadas de forma independiente ni mediante evaluacion humana ciega.
- El foco es el sueco; el soporte de ingles existe pero no esta cuantificado.
- No se documentan sesgos conocidos, pero el entrenamiento con datos suecos de dominio publico puede reflejar sesgos de esas fuentes.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- La longitud de contexto no esta especificada, lo que limita la planificacion de casos de uso con documentos largos.
- Licencia Apache-2.0 sin restricciones para uso comercial, pero la procedencia de los datos de post-entrenamiento (CC0 / PSI) debe verificarse si se requiere cumplimiento normativo estricto.
- El modelo no documenta soporte de tool calling ni modo de razonamiento, por lo que no es adecuado para pipelines de agentes complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4
- Modelo base: https://huggingface.co/openeurollm/prelude-long
- Paper tecnico (PDF): https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4/blob/main/paper/hemma_swedish_post_training.pdf
- Paper de evaluacion rapida "Kolla Snabbt" (PDF): https://huggingface.co/naiss-se/hemma-prelude-9b-v0.4/blob/main/paper/kolla_snabbt.pdf
- Seguimiento del entrenamiento: https://learn.renaissancelabs.eu/runs/prelude-long-9b-sv-hemma-v0.4-s3c-rl/
