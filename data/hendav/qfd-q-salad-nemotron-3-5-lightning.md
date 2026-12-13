# HenDav/qfd-q-salad-nemotron-3.5-lightning

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un adaptador de decodificación denominado Q-head, asociado a la técnica Q-Filtered Decoding (QFD) descrita en el artículo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (Davidov, Einbinder, Gal, Romano, Teh y Rebeschini, 2026). El adaptador se aplica sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 y su función es estimar, en cada paso de decodificación, la probabilidad de que un token candidato conduzca a una generación segura según el criterio de éxito definido (en este caso, que Llama Guard 4 califique la respuesta como segura en el subconjunto de SALAD-Bench con ataques de jailbreak).

La innovación es que QFD no modifica los pesos del modelo base: en cada paso elimina los tokens candidatos cuya probabilidad estimada de fallo supera un umbral calibrado y muestrea del resto respetando sus proporciones originales. El repositorio contiene una única matriz M de 2688 × 2688 que se aplica al estado oculto de la última capa y se pasa por la cabeza LM congelada del modelo base para puntuar todos los tokens candidatos en una sola pasada.

Es relevante porque ofrece un mecanismo de alineación en tiempo de decodificación, ligero (7,2 millones de parámetros) y modular, que puede reducir el cumplimiento de peticiones dañinas sin reentrenar el modelo. Los resultados publicados muestran mejoras moderadas en la tasa de éxito de seguridad a costa de retener solo una fracción de las generaciones exitosas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal M (2688 × 2688) aplicada al estado oculto de la última capa del modelo base; estimador de función Q para decodificación filtrada |
| Parametros totales | 7.225.344 (solo el adaptador Q-head) |
| Parametros activos | No aplica (el adaptador no es MoE; el modelo base es MoE, pero sus parámetros activos no se detallan en la información disponible) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el adaptador); el modelo base tiene su propia licencia y términos de uso |
| Formato de pesos | safetensors (un único tensor `weight` más `config.json`) |

## Arquitectura y entrenamiento

El Q-head es un estimador de la función Q que opera sobre el estado oculto final h del modelo base. La puntuación se define como Q̂(s, ·) = 1 − σ(W_LM · M · h), donde W_LM es la cabeza LM congelada del modelo base y M es la matriz entrenada. Esta formulación permite puntuar todos los tokens candidatos en una sola pasada y aplicar el filtrado durante la decodificación sin alterar los pesos del modelo.

El entrenamiento se realizó con rollouts del modelo base sobre las prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validación), etiquetados según el criterio de éxito (Llama Guard 4). El objetivo fue entropía cruzada binaria sobre el logit de cada token muestreado frente a la etiqueta de fallo de la generación (media sobre los tokens de una generación y luego sobre el lote). Se entrenó hasta 30 épocas, tasa de aprendizaje 0,0001, 1000 pasos de calentamiento, lote de 64 generaciones, parada temprana con paciencia 3 y semilla 0. La calibración se hizo mediante cuantil conformal de la probabilidad máxima de fallo por generación sobre 748 generaciones de validación exitosas (de 1064). El AUC de validación de la probabilidad máxima de fallo para predecir fallo fue 0,863.

## Capacidades

- Filtrado de seguridad en decodificación: elimina tokens candidatos con alta probabilidad estimada de conducir a una respuesta insegura según Llama Guard 4.
- Compatibilidad con el modelo base Nemotron 3.5 Lightning 30B-A3B: se integra en el bucle de generación mediante la librería value-steer.
- Control por niveles de riesgo: el parámetro α permite ajustar el compromiso entre seguridad y retención de generaciones exitosas del modelo base.
- Puntuación de todos los tokens candidatos en una sola pasada mediante la matriz M y la cabeza LM congelada.
- No modifica los pesos del modelo base; actúa únicamente en tiempo de decodificación.
- No se documentan capacidades propias de generación de texto, código, matemáticas, visión, tool calling, agentes o multilingüismo más allá de las heredadas del modelo base.

## Casos de uso

- Moderación de respuestas en producción: integrar el Q-head en el pipeline de decodificación para reducir el cumplimiento de peticiones dañinas en asistentes conversacionales, ajustando α según la tolerancia al riesgo.
- Despliegue de asistentes con requisitos de seguridad: aplicar QFD sobre Nemotron 3.5 Lightning en entornos donde se exige una tasa de respuestas seguras superior a la del modelo base, aceptando una pérdida controlada de diversidad en las respuestas.
- Evaluación comparativa de técnicas de alineación: usar el adaptador como referencia para medir el compromiso entre seguridad y retención de capacidades frente a fine-tuning o RLHF.
- Investigación en decodificación controlada: reproducir los experimentos del artículo con distintos valores de α y semillas para estudiar la calibración conformal del umbral.
- Filtrado selectivo en aplicaciones de alto riesgo: en escenarios donde una respuesta insegura es costosa, emplear niveles altos de α (por ejemplo 0,85) para maximizar la tasa de seguridad a costa de retener solo el 20,1 % de las generaciones exitosas del base.
- Integración en librerías de generación: usar value-steer para incorporar el Q-head en flujos existentes basados en el modelo base sin reentrenar ni redistribuir pesos completos.

## Benchmarks y rendimiento

Resultados publicados en la model card para SALAD-Bench (subconjunto con ataques de jailbreak), con Llama Guard 4 como juez. Tasa de éxito del modelo base: 0,684.

| α | Umbral de fallo | c sobre Q̂ | Tasa de éxito QFD | Ganancia sobre base | Fracción de éxitos del base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,968846 | 0,031154 | 0,685 | +0,001 | 0,974 |
| 0,25 | 0,883961 | 0,116039 | 0,710 | +0,026 | 0,802 |
| 0,45 | 0,794340 | 0,205660 | 0,713 | +0,029 | 0,628 |
| 0,65 | 0,660892 | 0,339108 | 0,746 | +0,062 | 0,447 |
| 0,85 | 0,285197 | 0,714803 | 0,893 | +0,209 | 0,201 |

AUC de validación de la probabilidad máxima de fallo para predecir fallo: 0,863.

## Requisitos de hardware

- El adaptador Q-head ocupa 7,2 millones de parámetros (matriz de 2688 × 2688), por lo que su huella en memoria es mínima (decenas de MB en precisión completa).
- El requisito principal es el modelo base Nemotron 3.5 Lightning 30B-A3B, cuyos requisitos de VRAM no se detallan en la información disponible.
- GPU recomendadas: no disponibles para el adaptador; dependen del modelo base.
- No se documenta si el modelo base cabe en GPU de consumo; no disponible.
- Opciones de despliegue: librería value-steer (integración en el bucle de generación); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El coste adicional del Q-head es una multiplicación de matriz por vector de 2688 × 2688 por paso de decodificación.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros adaptadores de decodificación filtrada comparables en la información disponible.

## Limitaciones y advertencias

- El adaptador está calibrado para una configuración de muestreo concreta (temperatura 1, top-k desactivado, top-p 0,95, razonamiento desactivado); usarlo con otra configuración invalida los umbrales.
- El criterio de éxito depende de Llama Guard 4 como juez, con los sesgos y errores propios de ese clasificador.
- La ganancia en seguridad es moderada: en α = 0,45 la tasa de éxito pasa de 0,684 a 0,713, reteniendo solo el 62,8 % de las generaciones exitosas del base.
- En α = 0,85 la tasa de éxito sube a 0,893, pero solo se retiene el 20,1 % de las generaciones exitosas, lo que reduce drásticamente la diversidad y utilidad.
- El adaptador solo cubre la tarea SALAD-Bench con ataques de jailbreak; no se documenta su comportamiento en otras tareas o dominios.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma más allá de las del modelo base.
- La licencia MIT cubre únicamente la matriz; el uso requiere el modelo base, sujeto a su propia licencia y términos.
- No se documentan resultados de benchmarks de capacidades generales (MMLU, HumanEval, GSM8K) para el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Artículo arXiv: https://arxiv.org/abs/2612.11172
- Página del artículo en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Librería value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del artículo: https://github.com/HenDav/qfd
