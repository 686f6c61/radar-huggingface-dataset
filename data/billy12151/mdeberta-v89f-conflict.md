# billy12151/mdeberta-v89f-conflict

## Resumen

mDeBERTa v89f conflict es un modelo de clasificación de pares de texto (text-pair classification) especializado en detección de conflictos entre dos afirmaciones. Lo desarrolla el usuario billy12151 en el contexto del proyecto "mini-clash", con fecha de generación 2026-11-29. Dado un par de enunciados (text_a / text_b), el modelo emite una decisión binaria `conflict` / `no_conflict` aplicando una sigmoide sobre el logit de la clase 0. No es un modelo generativo: es un cabezal de clasificación sobre una base mDeBERTa afinada.

La relevancia del modelo es acotada y muy específica: sustituye a la generación anterior de producción dentro del mismo proyecto (v82kd-s47_ep2) y se publica junto con tres checkpoints alternativos (ep3, ep5, ep6) más un artefacto de rollback. La model card documenta métricas internas de un conjunto de evaluación propietario de 2.460 filas con doble anotación ciega, lo que permite comparar variantes con precisión, aunque no hay resultados sobre benchmarks públicos estándar.

Arquitectura: mDeBERTa-v3 (transformer encoder multilingüe). El tamaño exacto de parámetros no se declara en la información disponible, aunque por la familia base se trata de un modelo de escala BERT-base. El contexto máximo tampoco se especifica. La licencia es Apache 2.0 y los pesos se distribuyen en fp16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mDeBERTa-v3 (transformer encoder) con cabezal de clasificación binaria |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos publicados en fp16; otras cuantizaciones no disponibles |
| Idiomas soportados | multilingüe (declarado), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (checkpoint PyTorch fp16, `load_state_dict` + `copy_`) |

## Arquitectura y entrenamiento

El modelo parte de una base mdeberta-nli-start (linaje XNLI) y se entrena en frío durante 6 épocas sobre un pool final denominado pool_v89_final, compuesto por 13.000 ejemplos: 6.141 de "preguntas antiguas", 387 de S10, 6.405 de S11 y 67 de v89f, con proporción conflict:no_conflict de 1:1,5. No se emplea destilación de conocimiento (KD) ni pesos de clase; sí se aplican pesos de muestra en 921 filas (dos niveles: 1,5 y 2,0) y una rotación determinista de dirección (dir-shuffle).

La innovación técnica documentada no está en la arquitectura sino en el contrato de despliegue: el checkpoint incluye metadatos `_meta_labels` y `_meta_objective` que el sistema mema usa al cargar, y la conversión a fp16 es "de precio cero" porque al cargar con `load_state_dict→copy_` los pesos se elevan automáticamente a fp32. La model card reporta una verificación de paridad fp16 sobre 101 casos crossuser con max|ΔP(conflict)| ≤ 0,0012 y cero cambios de argmax. No se mencionan RLHF ni DPO.

## Capacidades

- Clasificación binaria de pares de texto: `conflict` frente a `no_conflict` sobre dos enunciados.
- Detección de contradicciones y conflictos factuales entre afirmaciones.
- Soporte multilingüe declarado, con foco explícito en chino.
- Salida probabilística (sigmoide sobre el logit de la clase 0), apta para umbralización configurable.
- Cabezal de mecanismo adicional presente pero declarado ignorable (`_meta_objective=binary`).
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Verificación de hechos en pipelines de contenido: dado un par (afirmación de la fuente, afirmación de la base de conocimiento), el modelo marca conflicto con una probabilidad que se umbraliza en T=0,80 para disparar una revisión humana.
- Moderación de respuestas contradictorias en asistentes conversacionales: comparar la respuesta generada con la respuesta de referencia para detectar inconsistencias antes de publicar.
- Control de calidad en bases de datos documentales: detectar pares de registros que afirman cosas incompatibles sobre la misma entidad (por ejemplo, fechas o cifras divergentes).
- Deduplicación semántica con conflicto: en un corpus multilingüe, distinguir pares que son paráfrasis (no conflicto) de pares que se contradicen, evitando fusiones erróneas.
- Auditoría de traducciones o resúmenes: comparar el texto original con la versión derivada para localizar afirmaciones que se han invertido o alterado.
- Señalización previa en sistemas de retrieval aumentado (RAG): antes de inyectar un fragmento recuperado en el contexto del generador, comprobar que no contradice el contexto ya presente.
- Anotación asistida en proyectos de etiquetado: pre-etiquetar pares con probabilidad de conflicto y reservar el esfuerzo humano para la franja cercana al umbral.

## Benchmarks y rendimiento

Los datos son internos del proyecto (conjunto de evaluación propietario de 2.460 filas, doble anotación ciega y arbitraje del owner), no benchmarks públicos. Se reproducen tal cual los reporta la model card.

| Checkpoint | Acierto@0,5 (800 casos) | FP5/14/28 | Centinela S11 (440) | Falsos positivos en sonda de producción@0,8 |
|---|---|---|---|---|
| ep6_fp16 (producción actual) | 755 (0,9437) | 378/435/435 | 430 | 16 |
| ep3_fp16 (alternativa conservadora) | 759 (0,9487) | 374/438/438 | 427 | 10 |
| ep5_fp16 (mejor en dev, 94,3 %) | 752 | 363/432/433 | 429 | 17 |
| kd2e2_fp16 (rollback, generación anterior) | 744 | 348/406/431 | 362 | 4 |

Datos adicionales: en heldout c, ep6 obtiene 28/28 en la puerta y 0/28 en la prueba de inversión; en dev 279, ep5 alcanza 93,9 %, ep6 93,5 % y ep3 91,8 %. No se han publicado resultados de benchmarks públicos (MMLU, GLUE, XNLI, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión al no declararse el número de parámetros; para una base tipo BERT-base en fp16 el orden de magnitud sería de 0,5-1 GB de pesos, más overhead de activaciones y batch.
- GPU recomendadas: no especificadas por el autor; por escala, cualquier GPU con al menos 4-8 GB de VRAM debería acomodar inferencia en fp16 con lotes moderados.
- GPU de consumo: previsiblemente cabe en RTX 3060/4060 y superiores; no confirmado por el autor.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama o TGI no aparecen en la model card); el contrato de carga descrito es PyTorch con `load_state_dict` y `copy_`, integrado en el sistema mema.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mDeBERTa v89f conflict (ep6) | no disponible | no disponible | 0,9437 acierto@0,5 en conjunto interno | Apache 2.0 | Hugging Face |
| kd2e2_fp16 (generación anterior del mismo proyecto) | no disponible | no disponible | 744 aciertos; 4 FP en sonda@0,8 | Apache 2.0 (presumible) | Retirado según la model card |
| mDeBERTa-v3 base (modelo de referencia de Microsoft) | no disponible en esta ficha | no disponible | no evaluado en este conjunto | MIT (según la familia) | Hugging Face |

No se dispone de comparaciones con modelos de detección de contradicción de terceros (por ejemplo, NLI genéricos) sobre el conjunto interno, ni de estos modelos sobre benchmarks públicos. La comparativa queda limitada al linaje interno del proyecto.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado sobre un conjunto propietario de 13.000 ejemplos y 2.460 filas de auditoría; su generalización fuera de ese dominio no está demostrada.
- El umbral de producción T=0,80 está calibrado específicamente para ep6 y la propia model card lo describe como "pendiente de calibración" y "atrevido": 16 falsos positivos frente a 4 del rollback kd2e2.
- El checkpoint ep3 obtiene mejor acierto global (0,9487 frente a 0,9437) y menos falsos positivos en la sonda (10 frente a 16), pero se publica como "alternativa conservadora" en lugar de producción; la elección de ep6 responde a criterios del proyecto no detallados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; la franja cercana al umbral requiere revisión humana.
- Idiomas: se declara multilingüe y chino, pero las métricas reportadas no desglosan por idioma, por lo que el rendimiento real fuera del chino no está cuantificado.
- Sesgos conocidos: no documentados por el autor.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de una base mDeBERTa-v3 cuya licencia conviene verificar por separado.
- La model card indica que 23 repositorios históricos del mismo autor han sido retirados; versiones anteriores no deben usarse como referencia de rendimiento.
- No hay información sobre el pipeline de Hugging Face ni sobre el formato exacto de los pesos más allá de fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/billy12151/mdeberta-v89f-conflict
- Repositorio de la generación anterior (referenciado como rollback, presumiblemente retirado): no disponible
- Paper o blog del proyecto mini-clash: no disponible
- Demos o espacios asociados: no disponible
