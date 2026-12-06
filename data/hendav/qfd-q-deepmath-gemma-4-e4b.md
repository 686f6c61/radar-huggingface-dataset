# HenDav/qfd-q-deepmath-gemma-4-e4b

## Resumen

QFD value head para DeepMath sobre Gemma 4 E4B es un adaptador de decodificacion, no un modelo de lenguaje completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo Q-Filtered Decoding (QFD), un metodo que ajusta el comportamiento de un LLM durante la generacion sin modificar sus pesos. Concretamente, este repositorio contiene una unica matriz M de 2560 x 2560 que estima la probabilidad de fallo de cada token candidato en cada paso de decodificacion, aplicada sobre el estado oculto de la ultima capa del modelo base google/gemma-4-E4B-it y pasada por su LM head congelada.

El problema que resuelve es concreto: mejorar la fiabilidad del razonamiento matematico del modelo base en la tarea DeepMath, donde el criterio de exito es que la respuesta final sea matematicamente equivalente a la referencia. En lugar de reentrenar el modelo, QFD filtra en cada paso los tokens cuya probabilidad estimada de conducir a un fallo supera un umbral calibrado, y muestrea del resto en sus proporciones originales. Esto permite controlar el compromiso entre tasa de exito y retencion del comportamiento original mediante un parametro de nivel alpha.

El interes actual del artefacto es metodologico: demuestra como un cabezal de valor de apenas 6,5 millones de parametros puede modular un modelo de varios miles de millones sin tocar sus pesos, con calibracion conformal y resultados medidos sobre 398 generaciones de validacion. Los pesos se distribuyen en safetensors bajo licencia MIT, aunque su uso requiere el modelo base y la libreria value-steer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal de valor QFD: matriz M (2560 x 2560) sobre estado oculto de la ultima capa + LM head congelada del modelo base |
| Parametros totales | 6.553.600 (solo el adaptador; el modelo base no se incluye) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base google/gemma-4-E4B-it, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base tiene su propia licencia y terminos de uso) |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es un estimador de la funcion Q que opera sobre la representacion interna del modelo base. Dado el estado oculto h de la ultima capa, calcula Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada de 2560 x 2560 y W_LM es la LM head congelada del modelo base. Esto permite puntuar todos los tokens candidatos en una sola pasada. En decodificacion, un token candidato sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo correspondiente al nivel alpha; si ninguno sobrevive, se conserva el de mayor Q. La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, top-k 64, top-p 0.95 y razonamiento activado antes de responder.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito. El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y despues sobre el lote). Se optimiza un maximo de 30 epocas con tasa de aprendizaje 0.0001, 1000 pasos de warm-up, lote de 8 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion emplea la cuantila conformal de la maxima probabilidad de fallo por generacion sobre las generaciones exitosas de validacion del modelo base (286 de 398). La AUC de validacion de la maxima probabilidad de fallo como predictor de fallo es 0.724.

## Capacidades

- Filtrado de decodificacion para razonamiento matematico: elimina tokens candidatos con alta probabilidad estimada de conducir a una respuesta final no equivalente a la referencia.
- Control del compromiso exito/retencion mediante el nivel alpha, con umbrales calibrados por nivel.
- Estimacion de la funcion Q en una sola pasada sobre todos los tokens candidatos.
- Generacion forkable: la API devuelve el indicador `forked`, que senala cuando la generacion QFD difiere de la del modelo base bajo las mismas semillas aleatorias.
- Integracion con la libreria value-steer mediante `QHead`, `make_engine` y `generate`.
- No soporta tool calling, function calling, agentes, vision ni audio por si mismo: esas capacidades, si existen, dependen del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con control de fiabilidad: en un pipeline de resolucion de problemas matematicos, aplicar QFD con alpha 0.45 para elevar la tasa de exito del 0.692 al 0.706 reteniendo el 67,5 por ciento de las generaciones exitosas del modelo base; util cuando se prefiere una mejora moderada sin degradar en exceso el comportamiento original.
- Modo de maxima precision: con alpha 0.85 se alcanza una tasa de exito de 0.727 (ganancia de +0.035), a costa de retener solo el 27,2 por ciento de los exitos base; adecuado para evaluaciones offline donde prima la exactitud sobre la diversidad.
- Modo conservador: con alpha 0.05 la tasa de exito es 0.693 (+0.001) reteniendo el 97,2 por ciento; util para produccion donde cualquier desviacion del comportamiento base es costosa.
- Verificacion de respuestas en tutoria matematica: usar el valor Q como senal de riesgo de fallo por token para marcar generaciones sospechosas antes de mostrarlas a un estudiante.
- Investigacion en decodificacion controlada: comparar QFD con otras tecnicas de steering o filtrado sobre el mismo modelo base, aprovechando que los pesos del LLM no se modifican y la comparacion es limpia.
- Experimentacion con calibracion conformal: reutilizar el esquema de umbrales por nivel alpha como referencia para calibrar garantias de retencion en otras tareas.
- Despliegue de bajo coste adicional: el adaptador anade solo 6,5 millones de parametros y una multiplicacion de matrices por paso, por lo que puede integrarse junto al modelo base sin un segundo modelo de recompensa.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de exito del modelo base: 0.692):

| Nivel alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Retencion de exitos base |
|---|---|---|---|---|---|
| 0.05 | 0.994137 | 0.005863 | 0.693 | +0.001 | 0.972 |
| 0.25 | 0.977745 | 0.022255 | 0.702 | +0.010 | 0.848 |
| 0.45 | 0.953163 | 0.046837 | 0.706 | +0.014 | 0.675 |
| 0.65 | 0.903292 | 0.096708 | 0.712 | +0.020 | 0.448 |
| 0.85 | 0.813288 | 0.186712 | 0.727 | +0.035 | 0.272 |

Ademas, la AUC de validacion de la maxima probabilidad de fallo como predictor de fallo es 0.724. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion; el adaptador en si ocupa 6.553.600 parametros (unos 26 MB en fp32), pero el coste dominante es el modelo base google/gemma-4-E4B-it.
- GPU recomendadas: no disponibles; dependen del modelo base, no especificado en cuanto a requisitos.
- Cabe en GPU de consumo: no disponible; depende del modelo base.
- Opciones de despliegue: la libreria value-steer (Python) con `QHead.from_pretrained`, `make_engine` y `generate`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El filtrado anade una multiplicacion de matrices de 2560 x 2560 por paso de decodificacion sobre el modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenDav/qfd-q-deepmath-gemma-4-e4b | 6,5 M (adaptador) | no disponible | Filtrado de decodificacion QFD sobre Gemma 4 E4B | MIT | Hugging Face, 0 descargas |
| Modelo base google/gemma-4-E4B-it | no disponible | no disponible | LLM completo | propia de Gemma | Hugging Face |
| Otros cabezales de recompensa o value heads para decodificacion | no disponible | no disponible | Puntuacion de tokens o secuencias | variable | no disponible |

No se dispone de datos publicados de otros adaptadores QFD comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con el modelo base google/gemma-4-E4B-it en la revision ee0ef6023621 y en la tarea DeepMath; no es un modelo de proposito general.
- Los umbrales estan calibrados para la configuracion de muestreo concreta (temperatura 1, top-k 64, top-p 0.95, razonamiento activado); usarla con otra configuracion invalida las garantias de nivel alpha.
- La ganancia absoluta es modesta: la mejor tasa de exito reportada es 0.727 frente a 0.692 del base, con una AUC de validacion de 0.724, lo que implica capacidad predictiva limitada del fallo.
- El nivel alpha controla la retencion de exitos del base, no una garantia de exito absoluta; a mayor alpha, mayor perdida de comportamiento original.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el criterio de exito es equivalencia matematica de la respuesta final, no correccion factual general.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; dependen del modelo base.
- Restricciones de licencia: la matriz es MIT, pero el uso requiere el modelo base, sujeto a su propia licencia y terminos; revisar antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0.0 GB; no hay evidencia de uso en produccion ni validacion externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Libreria value-steer: https://github.com/HenDav/value-steering
- Experimentos del paper QFD: https://github.com/HenDav/qfd
- Formato del repositorio: docs/qfd_hub_format.md dentro de la libreria value-steer
- Paper: Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (Davidov, Einbinder, Gal, Romano, Teh, Rebeschini, 2026); no se proporciona URL en la informacion disponible.
