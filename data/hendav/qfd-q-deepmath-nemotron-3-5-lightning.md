# HenDav/qfd-q-deepmath-nemotron-3.5-lightning

## Resumen

QFD Q head: DeepMath × Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje completo. Se trata de la cabeza estimadora de la funcion Q del metodo Q-Filtered Decoding (QFD), descrito en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" de Hen Davidov, Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El adaptador se aplica sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1) para la tarea DeepMath de razonamiento matematico.

El artefacto consiste en una unica matriz M de 2688 × 2688 (7.225.344 parametros) que se aplica al estado oculto de la ultima capa del modelo base y se pasa por su LM head congelada. En cada paso de decodificacion, QFD elimina los tokens candidatos cuya probabilidad estimada de exito queda por debajo de un umbral calibrado y muestrea del resto en sus proporciones originales, sin modificar los pesos del modelo base.

Su relevancia es metodologica: demuestra que es posible orientar un LLM hacia un criterio de exito (aqui, respuesta matematicamente equivalente a la de referencia) mediante un filtrado en decodificacion de bajo coste, con un incremento de la tasa de exito del 0,605 al 0,706 en el nivel α=0,85 en los experimentos del articulo. El repositorio tiene 31 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza Q lineal (matriz M de 2688 × 2688) aplicada al estado oculto de la ultima capa del modelo base, seguida de la LM head congelada del mismo |
| Parametros totales | 7.225.344 (solo el adaptador; el modelo base no se incluye en el repo) |
| Parametros activos | no aplica al adaptador; el modelo base es MoE con 30B totales y 3B activos segun su denominacion |
| Longitud de contexto | no disponible (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16 del adaptador; el modelo base es BF16) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (el adaptador); el modelo base esta sujeto a su propia licencia y terminos de uso |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador implementa un estimador de la funcion Q de la forma Q(s, ·) = 1 − σ(W_LM · M · h), donde h es el estado oculto de la ultima capa del modelo base, M es la matriz entrenada y W_LM es la LM head congelada del modelo. Asi, una sola pasada puntua todos los tokens candidatos del vocabulario. En decodificacion, un token candidato sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo del nivel α elegido; si ninguno sobrevive se conserva el de mayor Q. Los umbrales se calibran mediante cuantil conformal sobre las generaciones exitosas de validacion del modelo base (280 de 398 generaciones exitosas).

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito (respuesta final matematicamente equivalente a la referencia). El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion, promediada primero sobre los tokens de una generacion y luego sobre el lote. La optimizacion usa como maximo 30 epocas, tasa de aprendizaje 0,0001 con 1000 pasos de warm-up, lote de 8 generaciones, early stopping con paciencia 3 y semilla 0. La AUC de validacion de la probabilidad maxima de fallo como predictor de fallo es 0,891.

La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, sin top-k, top-p 0,95 y razonamiento activado (el modelo razona antes de responder).

## Capacidades

- Filtrado de decodificacion orientado a exito en tareas de razonamiento matematico (DeepMath), sin reentrenar el modelo base.
- Puntuacion de todos los tokens candidatos del vocabulario en una sola pasada mediante la matriz M y la LM head congelada.
- Control del compromiso entre tasa de exito y retencion de las generaciones exitosas del modelo base mediante el nivel α.
- Generacion con semilla reproducible (parametro `seed`) y deteccion de generaciones divergentes respecto al modelo base (`forked`).
- No aporta por si mismo capacidades de generacion, tool calling, agentes, vision ni audio: hereda exclusivamente las del modelo base Nemotron 3.5 Lightning.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico con mayor tasa de exito: aplicar QFD con nivel α=0,45 o 0,65 sobre el modelo base para elevar la tasa de acierto en problemas de matematicas manteniendo una fraccion alta de las respuestas correctas originales, segun los resultados del articulo.
- Evaluacion de metodos de decodificacion guiada: usar este adaptador como referencia reproducible para comparar QFD con otras tecnicas de filtrado o de ajuste en decodificacion sobre el mismo modelo base y la misma configuracion de muestreo.
- Investigacion en calibracion conformal: el adaptador y sus umbrales calibrados sirven para estudiar garantias de retencion de exito a nivel α y su coste en diversidad de generacion.
- Generacion de soluciones matematicas con trazabilidad: el campo `forked` de la salida permite identificar que generaciones se desviaron del modelo base bajo las mismas extracciones aleatorias, util en auditoria de experimentos.
- Prototipado de tutores o asistentes de matematicas: integrar el filtrado en un pipeline de generacion de soluciones paso a paso, aceptando el coste de una pasada adicional de puntuacion por token.
- Reproducibilidad de articulos: el formato del repositorio (un tensor `weight` y `config.json`, especificado en `docs/qfd_hub_format.md` de la libreria value-steer) facilita replicar los experimentos del paper con la misma semilla y configuracion.

## Benchmarks y rendimiento

Resultados del articulo para esta tarea y modelo (tasa de exito del modelo base: 0,605):

| α | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,999174 | 0,000826 | 0,607 | +0,002 | 0,978 |
| 0,25 | 0,984713 | 0,015287 | 0,619 | +0,014 | 0,813 |
| 0,45 | 0,941177 | 0,058823 | 0,639 | +0,034 | 0,641 |
| 0,65 | 0,847214 | 0,152786 | 0,675 | +0,070 | 0,483 |
| 0,85 | 0,628650 | 0,371350 | 0,706 | +0,101 | 0,261 |

Dato adicional: AUC de validacion de la probabilidad maxima de fallo como predictor de fallo, 0,891. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 14,5 MB en BF16 (7.225.344 parametros), por lo que su coste de memoria es despreciable.
- El requisito real lo impone el modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B en BF16: no cabe en GPU de consumo; requiere GPU de datacenter o servicio remoto.
- GPU recomendadas: no disponibles en la informacion proporcionada para el modelo base; por el tamano en BF16 se necesitan aceleradores con memoria amplia (A100/H100 o equivalentes), aunque no se confirma en la model card.
- Cabe en GPU de consumo: el adaptador si; el modelo base no en BF16.
- Opciones de despliegue: libreria value-steer (`make_engine`, `QHead.from_pretrained`, `generate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El filtrado anade una pasada de puntuacion por token sobre el vocabulario.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de adaptadores o metodos de decodificacion comparables (por ejemplo, otras cabezas Q, filtros de decodificacion alternativos o variantes sobre el mismo modelo base) en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1) y la libreria value-steer.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, sin top-k, top-p 0,95, razonamiento activado); usarla con otra configuracion invalida las garantias de retencion.
- La garantia de retencion es a nivel α sobre generaciones exitosas de validacion del modelo base, no una garantia por consulta individual.
- Especifico de la tarea DeepMath: no se ha validado su comportamiento en otros dominios, idiomas o tareas.
- A niveles α altos se retiene solo una fraccion pequena de los exitos originales (0,261 en α=0,85), lo que puede reducir la diversidad de las respuestas.
- Sesgos conocidos: no disponibles en la informacion proporcionada; el adaptador hereda los del modelo base.
- Riesgo de alucinacion: heredado del modelo base; el filtrado reduce fallos medidos por equivalencia matematica, no garantiza correccion logica.
- Licencia: el adaptador es MIT, pero el uso del modelo base queda sujeto a su propia licencia y terminos, que pueden restringir el uso comercial.
- El repositorio es de investigacion (31 descargas, 0 likes) y no se documenta soporte de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Articulo: https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
