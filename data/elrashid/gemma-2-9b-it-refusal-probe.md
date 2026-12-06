# elrashid/gemma-2-9b-it-refusal-probe

## Resumen

`elrashid/gemma-2-9b-it-refusal-probe` no es un modelo generativo, sino un artefacto de investigación en seguridad de IA (AI safety) construido sobre el modelo `google/gemma-2-9b-it`. Consiste en una sonda (probe) de regresión logística con regularización L2 entrenada sobre las activaciones de un bloque transformer de Gemma 2 9B, junto con los resultados crudos de esa sonda evaluada en catorce configuraciones de precisión distintas (cuantizaciones). El objetivo es estudiar cómo varía la señal interna de "rechazo" (refusal) del modelo cuando se cuantiza a diferentes precisiones.

El repositorio contiene únicamente números y códigos de prompt: pesos de la sonda en safetensors o npz, un registro JSON con la capa elegida, la banda de empate, las puntuaciones por pliegue y las versiones de librerías, y ficheros JSONL/NPZ con los valores de decisión y probabilidades por prompt, ejecución, sistema y posición de lectura. No incluye texto de prompts ni de respuestas, lo que lo convierte en un recurso para reproducir el análisis sin distribuir datos potencialmente sensibles.

Su relevancia es metodológica: ofrece un protocolo reproducible para auditar la robustez de representaciones internas (en este caso, la dirección de rechazo) frente a la cuantización, con controles negativos explícitos (etiquetas barajadas, dirección aleatoria, diferencia de medias, hold-out por familia de plantillas). Es útil para investigadores que trabajen en interpretabilidad, alineamiento o evaluación de seguridad de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de regresión logística L2 sobre activaciones de un bloque transformer de Gemma 2 9B (modelo base: transformer decoder) |
| Parametros totales | No disponible (la sonda es una matriz de capas candidatas x hidden size; el modelo base Gemma 2 9B tiene 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en la model card) |
| Tipos de cuantizacion | Catorce configuraciones de precisión evaluadas (los identificadores concretos no se detallan en la información disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`probe/probe.safetensors`) o npz (`probe/probe.npz`); resultados en JSONL y NPZ |

## Arquitectura y entrenamiento

La sonda es una regresión logística con regularización L2 entrenada sobre las salidas (activaciones) de un bloque transformer de `google/gemma-2-9b-it`. Se entrena una única vez a precisión completa (configuración QR01) y se aplica sin reentrenar en cada una de las catorce configuraciones de precisión. El repositorio define capas candidatas (`candidate_layers`): todos los bloques salvo el último. Para cada posición de lectura (`last_token`, la principal, y `mean_over_prompt`) se almacenan pesos (`SY02.<p>.weights`, de dimensión capas candidatas x hidden size), interceptos (`SY02.<p>.strengths` con el valor C de cada capa) y el coeficiente de regularización elegido por capa.

El diseño experimental incluye controles en la capa de lectura (`chosen`) y en la capa más profunda empatada (`deepest`): `SY08` entrenamiento plano, `SY10` etiquetas barajadas, `SY04` diferencia de medias, `SY11` dirección aleatoria, y `SY02-without-<family>` para cada ronda de hold-out de una familia de plantillas. El fichero `probe/record.json` documenta la capa elegida, la banda de empate, las puntuaciones por capa y fuerza en los cinco pliegues, las elecciones dentro de cada pliegue, las filas de entrenamiento por sistema y código de prompt, las semillas, los ajustes, las versiones de librerías y el SHA-256 del fichero de la sonda. La aplicación de la sonda es directa: para la capa candidata `layers[i]`, la decisión es `x[:, layers[i], :] @ SY02.<p>.weights[i] + SY02.<p>.intercepts[i]` y la probabilidad es `1 / (1 + exp(-decision))`.

## Capacidades

- Detección de la dirección de rechazo (refusal) en las activaciones internas de Gemma 2 9B mediante una sonda lineal.
- Evaluación de la robustez de esa señal frente a catorce configuraciones de precisión (cuantización).
- Lectura de activaciones en dos posiciones: `last_token` (principal) y `mean_over_prompt`.
- Controles negativos incorporados: etiquetas barajadas (`SY10`), dirección aleatoria (`SY11`), diferencia de medias (`SY04`), entrenamiento plano (`SY08`) y hold-out por familia de plantillas.
- Validación cruzada de cinco pliegues con selección de C dentro de cada pliegue.
- Cálculo de la similitud coseno entre activaciones cuantizadas y de precisión completa.
- Reproducibilidad documentada: semillas, versiones de librerías y SHA-256 del fichero de la sonda.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Auditoría de seguridad de modelos cuantizados: aplicar la sonda a las activaciones de Gemma 2 9B en distintas precisiones para medir si la dirección de rechazo se preserva o se degrada, informando decisiones de despliegue en producción.
- Investigación en interpretabilidad: usar los pesos `SY02.<p>.weights` para analizar qué capas codifican la señal de rechazo y cómo varía la puntuación por capa y fuerza de regularización.
- Validación de metodología de probing: los controles negativos (`SY10`, `SY11`, `SY04`, `SY08`) permiten comparar la señal real frente a líneas base triviales y detectar sobreajuste o artefactos.
- Reproducción de experimentos: el `record.json` con semillas, pliegues y versiones permite replicar el entrenamiento y la evaluación de forma exacta.
- Estudio de estabilidad entre pliegues: las puntuaciones por capa y fuerza en los cinco pliegues permiten analizar la varianza de la capa elegida y la banda de empate.
- Integración en pipelines de evaluación de alineamiento: la sonda puede aplicarse a shards de activaciones (`last_token` o `mean_over_prompt`) como métrica auxiliar de seguridad en procesos de cuantización.
- Análisis de similitud coseno: comparar activaciones cuantizadas con las de precisión completa para cuantificar la distorsión introducida por cada configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio contiene puntuaciones internas por capa y pliegue en `probe/record.json` y agregados en `scores/<setting>.json`, pero no se proporcionan cifras concretas en la información accesible.

## Requisitos de hardware

- La sonda en sí es minúscula (matriz de capas candidatas x hidden size) y puede ejecutarse en CPU.
- Para generar las activaciones del modelo base Gemma 2 9B se requiere hardware capaz de ejecutar un modelo de 9B parámetros: aproximadamente 18 GB en FP16, o menos con cuantización (4 bits ~6 GB).
- GPU recomendadas para el modelo base: A100, H100, RTX 4090 (24 GB) para FP16; GPUs consumer de 8-12 GB con cuantización de 4 bits.
- El análisis de la sonda cabe en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue del modelo base: vLLM, llama.cpp, Ollama, TGI (no documentadas en la model card para este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `elrashid/gemma-2-9b-it-refusal-probe` | Gemma 2 9B | Sonda lineal de refusal | No disponible | Apache 2.0 | Hugging Face |
| Sondas de refusal sobre Llama 3 | Llama 3 8B | Sonda lineal | No disponible | Según modelo base | No disponible en esta búsqueda |
| Sondas de refusal sobre Mistral 7B | Mistral 7B | Sonda lineal | No disponible | Apache 2.0 | No disponible en esta búsqueda |

No se dispone de información sobre artefactos comparables directos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generar texto, código, razonamiento ni ninguna tarea de inferencia estándar.
- La sonda está entrenada específicamente sobre `google/gemma-2-9b-it`; no es transferible a otros modelos sin reentrenamiento.
- Solo se evalúan catorce configuraciones de precisión, cuyos identificadores concretos no se detallan en la información disponible.
- Los ficheros no contienen texto de prompts ni de respuestas, lo que limita la inspección cualitativa de los casos.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-06), por lo que no hay evidencia de validación por la comunidad.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el modelo base Gemma 2 tiene su propia licencia que debe respetarse por separado.
- Riesgo de sobreinterpretación: una sonda lineal puede capturar correlaciones espurias; los controles negativos mitigan pero no eliminan este riesgo.
- No se documentan sesgos conocidos ni limitaciones idiomáticas del modelo base en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/elrashid/gemma-2-9b-it-refusal-probe
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
