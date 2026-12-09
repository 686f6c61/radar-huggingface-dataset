# anxbrt/gpt-oss-20b-token-diet-ckpt250

## Resumen

`anxbrt/gpt-oss-20b-token-diet-ckpt250` es un adaptador LoRA de atención sobre el modelo base `unsloth/gpt-oss-20b-BF16`, desarrollado por el usuario anxbrt para la competición White Circle Halo (pista `ft-gpt-oss`). El adaptador no modifica el modelo base: se carga como PEFT sobre GPT-OSS-20B y su objetivo es reducir el número de tokens generados en respuestas de razonamiento matemático sin sacrificar precisión.

El modelo resuelve un problema concreto de eficiencia en inferencia: en tareas de matemáticas con modo de razonamiento, el modelo base genera una media de 830,87 tokens por respuesta. Tras el ajuste con GRPO online, el checkpoint 250 reduce esa media a 647,43 tokens manteniendo la precisión global dentro del intervalo de confianza (variación de −1,50 a +1,44 puntos porcentuales). Es relevante para quienes despliegan GPT-OSS-20B en producción y buscan abaratar coste por consulta sin reentrenar el modelo completo.

El adaptador es de rango 16 con alpha 32 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`, entrenado con el toolkit Halo y publicado bajo licencia Apache 2.0. El repositorio no incluye pesos completos, solo el adaptador en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atencion (rank 16, alpha 32) sobre GPT-OSS-20B (transformer) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base GPT-OSS-20B tiene 20B) |
| Parametros activos | no disponible (el modelo base GPT-OSS-20B es MoE; el adaptador no altera el enrutamiento) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT / LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 16 con alpha 32 aplicado exclusivamente a las proyecciones de query, key, value y output (`q_proj`, `k_proj`, `v_proj`, `o_proj`) del modelo base `unsloth/gpt-oss-20b-BF16` en la revisión `5a6fe4c0c1a86147cb9dc1bb99486e61d12a3c9e`. No se modifican las capas MLP ni el enrutamiento MoE del modelo base.

El entrenamiento utiliza GRPO online con el toolkit Halo. La función de recompensa otorga crédito por una respuesta final correcta y un bonus pequeño por completaciones correctas más cortas. Durante el entrenamiento los attention sinks permanecieron activos. El dataset de entrenamiento es `anxbrt/gpt-oss-20b-token-diet` y el adaptador corresponde al checkpoint 250. El SHA-256 de `adapter_model.safetensors` es `39fca7b840547bd370027429b3ae895f9bdef0e10260345e11e4ca82b00d258a`. Se entrenó con una única semilla.

## Capacidades

- Generación de texto y razonamiento matemático: el adaptador se entrenó específicamente sobre problemas de matemáticas y reduce la longitud de las completaciones correctas.
- Modo de razonamiento con esfuerzo bajo: la evaluación se realizó con `low reasoning effort`, por lo que el adaptador está calibrado para ese régimen de decodificación.
- Generación más concisa: mantiene la precisión global reduciendo la media de tokens generados de 830,87 a 647,43 y el percentil 95 de 2.442 a 2.108.
- No se han medido capacidades de código, tool calling, agentes ni multilingüismo en este adaptador.
- No se han medido capacidades de visión ni audio (dependen del modelo base, no documentadas aquí).

## Casos de uso

- Razonamiento matemático en producción con coste controlado: el adaptador reduce un 22% la media de tokens generados (de 830,87 a 647,43) manteniendo la precisión global, lo que abarata cada consulta en pipelines de resolución de problemas matemáticos.
- Evaluación de eficiencia en competiciones de fine-tuning: sirve como referencia para la pista `ft-gpt-oss` de White Circle Halo, con un script de evaluación reproducible (`score_model.sh`) y semillas fijas.
- Servicio de tutoría matemática con respuestas más breves: al acortar las completaciones correctas, encaja en interfaces donde la concisión es un requisito (explicaciones paso a paso acotadas).
- Despliegue sobre GPT-OSS-20B existente: se carga como adaptador PEFT sobre el modelo base ya desplegado, sin necesidad de reemplazar los pesos completos ni reconfigurar el serving.
- Investigación sobre control de longitud en RL: el par recompensa-precisión y el bonus por brevedad son un caso de estudio reproducible para quienes investigan penalizaciones de longitud en GRPO.
- Generación con presupuesto de tokens acotado: el checkpoint 250 mejora la tasa de acierto dentro de un presupuesto de 913 tokens (de 38,33% a 41,67%), útil en entornos con límites estrictos de salida.

## Benchmarks y rendimiento

Evaluación en SmallMath, 600 preguntas, una respuesta por pregunta en las semillas de decodificación 101, 202 y 303, `low reasoning effort`, temperatura y top-p 1, 8.192 tokens de salida.

| Metrica | Base | Checkpoint 250 |
|---|---:|---:|
| Correctas dentro de 913 tokens generados | 690/1.800 (38,33%) | 750/1.800 (41,67%) |
| Correctas a cualquier longitud | 849/1.800 (47,17%) | 848/1.800 (47,11%) |
| Media de tokens generados | 830,87 | 647,43 |
| Percentil 95 de tokens generados | 2.442 | 2.108 |

El presupuesto de 913 tokens es el 110% de la media del modelo base, redondeado a la baja. El intervalo de confianza pareado al 95% para el cambio en precisión global es de −1,50 a +1,44 puntos porcentuales: el adaptador responde en menos tokens con la misma precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base GPT-OSS-20B (20B parámetros) y de la cuantización elegida.
- GPU recomendadas: no disponible en la información proporcionada; el adaptador añade una sobrecarga mínima sobre el modelo base.
- ¿Cabe en GPU de consumo? No disponible en la información proporcionada; depende de la cuantización del modelo base.
- Opciones de despliegue: carga como adaptador PEFT sobre `unsloth/gpt-oss-20b-BF16`; el toolkit de la competición ofrece `competition/token_diet/score_model.sh` para evaluación. No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles como medidas absolutas; el adaptador reduce la media de tokens generados un 22%, lo que reduce proporcionalmente el tiempo de decodificación en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión SmallMath (cualquier longitud) | Media de tokens | Licencia |
|---|---|---:|---:|---:|---|
| Base `unsloth/gpt-oss-20b-BF16` | 20B (MoE) | no disponible | 47,17% | 830,87 | apache-2.0 |
| `gpt-oss-20b-token-diet-ckpt250` | 20B (MoE) + LoRA r16 | no disponible | 47,11% | 647,43 | apache-2.0 |
| Otros adaptadores de la competición White Circle Halo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con una única semilla; la robustez del resultado no está validada con múltiples ejecuciones.
- Solo se midieron capacidades matemáticas (SmallMath); no se evaluaron código, tool calling, agentes ni capacidades generales.
- El adaptador está calibrado para `low reasoning effort` con temperatura y top-p 1; su comportamiento en otros regímenes de decodificación no está documentado.
- El intervalo de confianza de la precisión global incluye valores negativos (−1,50 puntos), por lo que la mejora de precisión no es concluyente; la ganancia demostrada es de eficiencia, no de exactitud.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específico de este adaptador.
- Licencia Apache 2.0: permite uso comercial, pero debe respetarse también la licencia del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validación externa de la comunidad.
- El tamaño del repositorio es de 0.0 GB, coherente con un adaptador LoRA, no con pesos completos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/anxbrt/gpt-oss-20b-token-diet-ckpt250
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Dataset de entrenamiento: https://huggingface.co/datasets/anxbrt/gpt-oss-20b-token-diet
- Toolkit Halo: https://github.com/whitecircle/halo
- Competición White Circle Halo: no disponible en la información proporcionada (referenciada como "White Circle Halo Competition", pista `ft-gpt-oss`)
