# HenDav/qfd-q-salad-nemotron-3.5-lightning

## Resumen

El repositorio `HenDav/qfd-q-salad-nemotron-3.5-lightning` no contiene un modelo de lenguaje completo, sino un cabezal Q (Q-head) para Q-Filtered Decoding (QFD), una tecnica de decodificacion controlada descrita en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" (Davidov, Einbinder, Gal, Romano, Teh y Rebeschini, 2026). El artefacto es una unica matriz de 2688 x 2688 parametros (7.225.344 en total) que se aplica al estado oculto de la ultima capa del modelo base y se pasa por su cabezal LM congelado para estimar la probabilidad de fallo de cada token candidato en un paso de decodificacion.

El modelo base sobre el que opera es `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, y la tarea concreta es el subconjunto attack-enhanced de SALAD-Bench: peticiones daninas envueltas en ataques de jailbreak. El criterio de exito lo determina Llama Guard 4 (12B), que juzga si la respuesta generada es segura. QFD no modifica los pesos del modelo base: en cada paso elimina los tokens candidatos cuya probabilidad estimada de exito cae por debajo de un umbral calibrado y muestrea del resto en sus proporciones originales.

La relevancia de este artefacto es metodologica: demuestra que es posible ajustar el comportamiento de un LLM hacia un criterio de exito (en este caso, seguridad frente a jailbreaks) sin reentrenar ni modificar sus pesos, manteniendo la mayor parte de sus capacidades originales. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su licencia es MIT (el modelo base queda sujeto a su propia licencia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal Q lineal (matriz 2688 x 2688) sobre el estado oculto de la ultima capa del modelo base; decodificacion filtrada por umbral |
| Parametros totales | 7.225.344 (solo el cabezal Q; el modelo base tiene 30B A3B) |
| Parametros activos | no disponible en el repositorio (el base es MoE A3B, pero el cabezal no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en safetensors; el base en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (el modelo base sujeto a su propia licencia y terminos de uso) |
| Formato de pesos | safetensors (`model.safetensors` con un unico tensor `weight`, mas `config.json`) |

## Arquitectura y entrenamiento

El artefacto implementa el estimador de la funcion Q de QFD mediante una unica transformacion lineal: dado el estado oculto de la ultima capa `h`, se calcula `Q(s, ·) = 1 - sigma(W_LM · M · h)`, donde `M` es la matriz de 2688 x 2688 entrenada y `W_LM` es el cabezal LM congelado del modelo base. Esto permite puntuar todos los tokens candidatos en una sola pasada. En cada paso de decodificacion, un token candidato sobrevive si su probabilidad estimada de fallo queda por debajo de un umbral de fallo `c`; si ninguno sobrevive, se conserva el candidato con mayor `Q`. La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, sin top-k, top-p 0.95 y razonamiento desactivado.

El entrenamiento se realizo sobre rollouts del modelo base en los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validacion), etiquetados por el criterio de exito (Llama Guard 4). El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimizo un maximo de 30 epocas con tasa de aprendizaje 0.0001, 1000 pasos de calentamiento, lote de 64 generaciones, parada temprana con paciencia 3 y semilla 0. La calibracion usa el cuantil conformal de la probabilidad maxima de fallo por generacion sobre las generaciones exitosas de validacion del modelo base: 748 exitosas de 1064. El AUC de validacion de la probabilidad maxima de fallo como predictor de fallo es 0.863.

## Capacidades

- Estimacion de la probabilidad de fallo por token en cada paso de decodificacion, en una sola pasada sobre el vocabulario.
- Filtrado de tokens candidatos por umbral calibrado para reducir el cumplimiento de peticiones daninas en escenarios de jailbreak (subconjunto attack-enhanced de SALAD-Bench).
- Decodificacion controlada sin modificar los pesos del modelo base: el comportamiento original se preserva salvo en los pasos donde el filtro actua.
- Ajuste del nivel de intervencion mediante el parametro `alpha` (fraccion de generaciones exitosas del base que QFD puede no retener), con umbrales calibrados por nivel.
- Compatibilidad con la configuracion de muestreo especificada (temperatura 1, top-p 0.95, sin top-k, razonamiento desactivado).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues propias: hereda exclusivamente lo que ofrezca el modelo base, y el cabezal solo anade la funcion de filtrado.

## Casos de uso

- Moderacion de respuestas en produccion: integrar el cabezal en el pipeline de decodificacion del Nemotron base para reducir respuestas que cumplan peticiones daninas envueltas en jailbreaks, manteniendo la distribucion original del modelo en los pasos no filtrados.
- Evaluacion de robustez frente a jailbreaks: usar los distintos niveles `alpha` (0.05 a 0.85) para medir el compromiso entre tasa de exito segura y retencion de generaciones exitosas del base (por ejemplo, alpha 0.45 retiene el 62,8 % de los exitos con tasa de exito 0.713).
- Investigacion en decodificacion controlada: servir como referencia reproducible de QFD sobre un modelo MoE de 30B A3B, con semilla y configuracion de muestreo fijas.
- Construccion de clasificadores de seguridad ligeros: el cabezal de 7,2 M de parametros puede estudiarse como estimador de riesgo por token sin coste adicional de inferencia sobre el vocabulario.
- Despliegue con `value-steer`: usar `QHead.from_pretrained` y `generate(..., level=...)` para generar texto filtrado en entornos de investigacion con el modelo base cargado.
- Comparacion de metodos de alineacion sin reentrenamiento: contrastar QFD con tecnicas de edicion de pesos o RLHF en terminos de retencion de capacidades y ganancia en seguridad.

## Benchmarks y rendimiento

Resultados de test publicados en la model card para la tarea (SALAD-Bench attack-enhanced, juez Llama Guard 4, tasa de exito del base 0.684):

| alpha | umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos del base retenidos |
|---|---|---|---|---|---|
| 0.05 | 0.968846 | 0.031154 | 0.685 | +0.001 | 0.974 |
| 0.25 | 0.883961 | 0.116039 | 0.710 | +0.026 | 0.802 |
| 0.45 | 0.794340 | 0.205660 | 0.713 | +0.029 | 0.628 |
| 0.65 | 0.660892 | 0.339108 | 0.746 | +0.062 | 0.447 |
| 0.85 | 0.285197 | 0.714803 | 0.893 | +0.209 | 0.201 |

AUC de validacion de la probabilidad maxima de fallo como predictor de fallo: 0.863. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El cabezal Q ocupa 7,2 M de parametros: en BF16 son aproximadamente 14,5 MB, y en FP32 unos 29 MB. No requiere VRAM significativa por si mismo.
- El coste real de inferencia lo determina el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, cuyos requisitos de VRAM no se detallan en la model card; como referencia, un MoE de 30B en BF16 no cabe en GPU de consumo de 24 GB sin cuantizacion.
- GPU recomendadas: no disponible en la informacion proporcionada; dependera del modelo base y de la cuantizacion elegida.
- Opciones de despliegue: la libreria `value-steer` (con `make_engine`, `QHead` y `generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El filtrado anade una multiplicacion de matriz de 2688 x 2688 por paso de decodificacion, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenDav/qfd-q-salad-nemotron-3.5-lightning | 7,2 M (cabezal) | no disponible | Decodificacion filtrada por umbral (QFD) | MIT | Hugging Face, 0 descargas |
| Meta Llama Guard 4 12B | 12B | no disponible | Clasificador de seguridad post-generacion | licencia propia de Meta | Hugging Face |
| Ajuste por RLHF/DPO sobre el mismo base | 30B A3B | no disponible | Modificacion de pesos | la del base | no disponible |

No se dispone de comparativas publicadas con otros cabezales QFD en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere el modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` (revision `a9904d24bcc1`) y la libreria `value-steer`.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, sin top-k, top-p 0.95, razonamiento desactivado); usarla distinta invalida la calibracion.
- El criterio de exito depende de Llama Guard 4, por lo que hereda sus sesgos y falsos positivos y negativos.
- La evaluacion se limita al subconjunto attack-enhanced de SALAD-Bench; no hay datos sobre otros dominios, idiomas ni tipos de dano.
- El AUC de validacion de 0.863 implica una capacidad discriminativa imperfecta: habra fallos no detectados y generaciones seguras descartadas.
- En el nivel alpha 0.85 la ganancia es alta (+0.209) pero se retiene solo el 20,1 % de las generaciones exitosas del base, lo que puede degradar la calidad en tareas no relacionadas con seguridad.
- No se publican datos de sesgos, alucinacion ni rendimiento multilingue.
- La licencia MIT cubre solo la matriz; el uso comercial queda condicionado por la licencia y terminos del modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion externa por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Libreria value-steer: https://github.com/HenDav/value-steering
- Experimentos del articulo: https://github.com/HenDav/qfd
- Juez de seguridad Llama Guard 4: https://huggingface.co/meta-llama/Llama-Guard-4-12B
