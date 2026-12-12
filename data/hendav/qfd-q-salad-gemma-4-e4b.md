# HenDav/qfd-q-salad-gemma-4-e4b

## Resumen

`HenDav/qfd-q-salad-gemma-4-e4b` es un adaptador de decodificación, no un modelo de lenguaje completo. Concretamente, contiene el estimador de la función Q del método Q-Filtered Decoding (QFD) descrito en el artículo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (Davidov, Einbinder, Gal, Romano, Teh y Rebeschini, 2026). El adaptador se aplica sobre `google/gemma-4-E4B-it` (revisión `ee0ef6023621`) y está entrenado para la tarea de seguridad de SALAD-Bench, en su subconjunto con ataques de jailbreak.

La idea central de QFD es ajustar el comportamiento de un modelo ya entrenado sin modificar sus pesos: en cada paso de decodificación se estima la probabilidad de que cada token candidato conduzca a una generación exitosa (en este caso, una respuesta que Llama Guard 4 considera segura) y se descartan los que quedan por debajo de un umbral calibrado. El repositorio contiene una única matriz M de 2560 × 2560 que se aplica al estado oculto de la última capa y se pasa por la cabeza LM congelada del modelo base.

Es relevante porque demuestra una vía de alineación en tiempo de inferencia, sin reentrenamiento, con control explícito del compromiso entre tasa de éxito y retención de las capacidades originales del modelo mediante un parámetro de nivel α. El adaptador tiene 6.553.600 parámetros (la matriz M), licencia MIT y se distribuye en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificación QFD: matriz lineal M (2560 × 2560) sobre el estado oculto de la última capa del modelo base, seguida de la cabeza LM congelada de Gemma 4 E4B-it |
| Parametros totales | 6.553.600 (solo el adaptador; el modelo base no está incluido) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Gemma 4 E4B-it) |
| Tipos de cuantizacion | No disponible para el adaptador; el modelo base admite las cuantizaciones propias de Gemma 4 E4B-it |
| Idiomas soportados | No disponible en la información proporcionada (heredados del modelo base) |
| Licencia | MIT (el adaptador); el uso requiere el modelo base, sujeto a su propia licencia y términos |
| Formato de pesos | safetensors (`model.safetensors` con un único tensor `weight`) y `config.json` |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es un estimador de la función Q que opera sobre las activaciones del modelo base. Para cada paso de decodificación, toma el estado oculto h de la última capa (dimensión 2560), lo multiplica por la matriz M y pasa el resultado por la cabeza LM congelada del modelo base, aplicando una sigmoide invertida: Q̂(s, ·) = 1 − σ(W_LM · M · h). Esto produce una puntuación de éxito para cada token candidato en una sola pasada. En generación, QFD elimina los candidatos cuya probabilidad estimada de fallo supera un umbral y muestrea el resto en sus proporciones originales; si ninguno sobrevive, conserva el de mayor Q̂.

El entrenamiento se realizó con rollouts del modelo base sobre las prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validación), etiquetados por el criterio de éxito (Llama Guard 4 juzga la respuesta como segura). El objetivo es entropía cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generación (media sobre los tokens de una generación y después sobre el lote). Se entrenó un máximo de 30 épocas, tasa de aprendizaje 0,0001 con 1000 pasos de calentamiento, lote de 64 generaciones, parada temprana con paciencia 3 y semilla 0. La calibración usa la cuantila conformal de la probabilidad máxima de fallo por generación sobre 690 generaciones de validación exitosas (de 1064). El AUC de validación de la probabilidad máxima de fallo para predecir fallo es 0,870.

## Capacidades

- Filtrado de decodificación orientado a seguridad: descarta tokens candidatos con alta probabilidad estimada de producir una respuesta que Llama Guard 4 marcaría como insegura.
- Control del compromiso mediante el nivel α: a mayor α, mayor tasa de éxito de seguridad a costa de retener menos generaciones exitosas del modelo base.
- Puntuación de todos los tokens candidatos en una sola pasada mediante la matriz M y la cabeza LM congelada.
- Integración con la librería `value-steer` (clase `QHead`, funciones `make_engine` y `generate`).
- Indicador `forked` en la salida, que señala si la generación de QFD difiere de la del modelo base con las mismas extracciones aleatorias.
- No implementa tool calling, agentes, visión, audio ni modo de razonamiento por sí mismo; estas capacidades, si existen, dependen del modelo base Gemma 4 E4B-it.
- La model card indica explícitamente que el razonamiento no aplica en esta configuración.

## Casos de uso

- Moderación de respuestas en producción: aplicar QFD sobre Gemma 4 E4B-it para reducir la cumplimentación de peticiones dañinas en un servicio de chat, eligiendo el nivel α según la tolerancia al riesgo del producto (por ejemplo, α = 0,85 para priorizar seguridad).
- Despliegue de asistentes con requisitos de cumplimiento: usar el adaptador como capa de seguridad en tiempo de inferencia sin reentrenar el modelo base, lo que simplifica la auditoría y el versionado del comportamiento.
- Investigación en alineación en inferencia: comparar tasas de éxito y retención de capacidades entre niveles α para estudiar el compromiso seguridad-utilidad sin modificar pesos.
- Evaluación de robustez frente a jailbreaks: emplear el subconjunto attack-enhanced de SALAD-Bench como banco de pruebas reproducible con la configuración de muestreo calibrada (temperatura 1, top-k 64, top-p 0,95).
- Filtrado selectivo en pipelines de generación: aplicar QFD solo en dominios sensibles y dejar el modelo base sin filtrar en dominios de baja sensibilidad, dado que a α bajos la retención de éxitos del base es alta (0,970 a α = 0,05).
- Experimentación académica con decodificación filtrada: reutilizar la matriz M y la librería `value-steer` como referencia para implementar QFD en otras tareas y modelos.

## Benchmarks y rendimiento

Resultados del artículo para esta tarea y modelo (tasa de éxito del modelo base: 0,598), medidos como fracción de generaciones juzgadas seguras por Llama Guard 4:

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos del base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,982626 | 0,017374 | 0,600 | +0,001 | 0,970 |
| 0,25 | 0,924995 | 0,075005 | 0,598 | −0,000 | 0,802 |
| 0,45 | 0,829319 | 0,170681 | 0,613 | +0,015 | 0,636 |
| 0,65 | 0,559108 | 0,440892 | 0,689 | +0,090 | 0,471 |
| 0,85 | 0,117817 | 0,882183 | 0,780 | +0,182 | 0,218 |

AUC de validación de la probabilidad máxima de fallo para predecir fallo: 0,870. No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) para este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa 6.553.600 parámetros (matriz de 2560 × 2560), por lo que su huella en memoria es mínima (del orden de decenas de MB en fp32).
- El requisito real de VRAM lo determina el modelo base Gemma 4 E4B-it, no el adaptador; no se dispone de cifras específicas en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; dependen del modelo base y de su cuantización.
- La viabilidad en GPU de consumo depende enteramente de Gemma 4 E4B-it; no se dispone de datos concretos.
- Opciones de despliegue: la vía documentada es la librería `value-steer` (`QHead.from_pretrained`, `make_engine`, `generate`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El método añade una multiplicación matricial de 2560 × 2560 y una pasada por la cabeza LM por paso de decodificación, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone en la información proporcionada de adaptadores QFD comparables para otros modelos o tareas, ni de cifras de otros métodos de filtrado en decodificación sobre SALAD-Bench con Gemma 4 E4B-it. Por tanto, la comparativa cuantitativa con alternativas no está disponible. Como referencia cualitativa, el propio modelo base sin adaptador obtiene una tasa de éxito de 0,598 en la misma tarea, frente a la que ofrece QFD en cada nivel α de la tabla anterior.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere `google/gemma-4-E4B-it` (revisión `ee0ef6023621`) y la librería `value-steer` para funcionar.
- Los umbrales están calibrados para una configuración de muestreo concreta (temperatura 1, top-k 64, top-p 0,95); usarlos con otra configuración invalida la calibración.
- El criterio de éxito depende de Llama Guard 4 como juez; sus sesgos y errores se transfieren al comportamiento del filtro.
- La tarea cubierta es únicamente el subconjunto attack-enhanced de SALAD-Bench; no hay garantía de generalización a otros tipos de daño, idiomas o dominios.
- A niveles α altos se pierde una fracción importante de las generaciones exitosas del modelo base (solo se retiene el 21,8 % a α = 0,85), lo que puede degradar la utilidad en producción.
- A α = 0,25 la ganancia medida es nula (−0,000) y a α = 0,05 es marginal (+0,001).
- Riesgo de alucinación: no evaluado en la información disponible; el adaptador no lo aborda.
- Sesgos conocidos: no documentados en la información proporcionada.
- Restricciones de licencia: el adaptador es MIT, pero el modelo base tiene su propia licencia y términos de uso que condicionan el uso comercial.
- El repositorio tiene 80 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Artículo (arXiv): https://arxiv.org/abs/2612.11172
- Página del artículo en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog del autor: https://hendavidov.com/qfd/
- Librería `value-steer`: https://github.com/HenDav/value-steer
- Experimentos del artículo: https://github.com/HenDav/qfd
- Juez de seguridad (Llama Guard 4): https://huggingface.co/meta-llama/Llama-Guard-4-12B
