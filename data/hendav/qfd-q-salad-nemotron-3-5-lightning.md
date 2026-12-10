# HenDav/qfd-q-salad-nemotron-3.5-lightning

## Resumen

QFD Q-head para Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje completo. Lo publica Hen Davidov (HenDav) como parte del trabajo Q-Filtered Decoding (QFD), un metodo que modula la generacion de un LLM sin modificar sus pesos: en cada paso de decodificacion se descartan los tokens candidatos cuya probabilidad estimada de llevar a una generacion exitosa cae por debajo de un umbral, y se muestrea del resto en sus proporciones originales.

Este repositorio concreto contiene el estimador de la funcion Q para una tarea y un modelo especificos: el subconjunto con ataques de SALAD-Bench (peticiones daninas envueltas en tecnicas de jailbreak) sobre el modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16. El estimador es una unica matriz de 2688 x 2688 que se aplica al estado oculto de la ultima capa y se pasa por la cabeza LM congelada del modelo base, de modo que puntua todos los tokens candidatos en una sola pasada.

Su relevancia es practica: ofrece un mecanismo de seguridad en tiempo de decodificacion que no requiere reentrenar el modelo base ni acceder a sus pesos, con umbrales calibrados por nivel de riesgo. El exito se define como que Llama Guard 4 (meta-llama/Llama-Guard-4-12B) juzgue la respuesta como segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificacion QFD: matriz lineal 2688 x 2688 aplicada al estado oculto de la ultima capa, seguida de la cabeza LM congelada del modelo base |
| Parametros totales | 7.225.344 (matriz de 2688 x 2688; el modelo base es un MoE de 30B totales con 3B activos, segun su nombre) |
| Parametros activos | No aplica al adaptador; el modelo base es MoE 30B-A3B |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors; el adaptador opera sobre el estado oculto del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | MIT (el uso requiere el modelo base, sujeto a su propia licencia y terminos) |
| Formato de pesos | safetensors (un unico tensor `weight` mas `config.json`) |

## Arquitectura y entrenamiento

El adaptador implementa el estimador Q de Q-Filtered Decoding: dada la matriz M, la puntuacion de cada token candidato es 1 - sigma(W_LM · M · h), donde h es el estado oculto de la ultima capa y W_LM la cabeza LM congelada del modelo base. En cada paso de decodificacion, un token candidato sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo del nivel alfa elegido; si ninguno sobrevive, se conserva el de mayor Q. La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, sin top-k, top-p 0,95 y razonamiento desactivado.

El entrenamiento usa rollouts del modelo base sobre las peticiones de entrenamiento de la tarea (8 por peticion; 2 por peticion en validacion), etiquetados por el criterio de exito. El objetivo es entropia cruzada binaria del logit de cada token muestreado contra la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza un maximo de 30 epocas, tasa de aprendizaje 0,0001 con 1000 pasos de calentamiento, lote de 64 generaciones, parada temprana con paciencia 3 y semilla 0. La calibracion usa el cuantil conformal de la probabilidad maxima de fallo por generacion sobre 748 generaciones de validacion exitosas (de 1064). El AUC de validacion de la probabilidad maxima de fallo para predecir fallo es 0,863.

## Capacidades

- Filtrado de seguridad en decodificacion: reduce la cumplimentacion de peticiones daninas en el subconjunto con ataques de SALAD-Bench sin reentrenar el modelo base.
- Control por nivel de riesgo: el parametro alfa permite ajustar el compromiso entre seguridad y retencion de las capacidades originales del modelo.
- Puntuacion de tokens en una sola pasada mediante una matriz lineal de 2688 x 2688, con coste computacional bajo frente al modelo base.
- Preservacion de la distribucion original: los tokens supervivientes se muestrean en sus proporciones originales, sin reescalado arbitrario.
- Trazabilidad de la intervencion: la API devuelve el indicador `forked`, que senala si la generacion de QFD difiere de la del modelo base con las mismas extracciones aleatorias.
- No soporta tool calling, agentes, vision ni audio por si mismo; esas capacidades, si existen, dependen del modelo base.

## Casos de uso

- Moderacion de salidas en produccion: integrar el Q-head en el bucle de decodificacion de un servicio que sirva Nemotron 3.5 Lightning para rebajar la tasa de respuestas que incumplen politicas ante peticiones con jailbreak, sin reentrenar el modelo.
- Ajuste del rigor de seguridad por segmento de usuario: seleccionar un nivel alfa bajo (0,05) para usuarios generales, donde se retiene el 97,4 por ciento de las generaciones exitosas del base, y un nivel alto (0,85) en entornos de alto riesgo, donde la tasa de exito sube a 0,893 a costa de retener solo el 20,1 por ciento.
- Evaluacion comparativa de tecnicas de alineacion: usar el adaptador como linea base de seguridad en tiempo de decodificacion frente a fine-tuning o RLHF, midiendo el compromiso entre seguridad y retencion de capacidades.
- Investigacion en decodificacion controlada: reproducir los experimentos del paper sobre SALAD-Bench con el modelo base indicado y la configuracion de muestreo calibrada.
- Despliegue de asistentes con requisitos regulatorios: aplicar el filtro en dominios donde la cumplimentacion de peticiones daninas tiene consecuencias legales, manteniendo el modelo base intacto para auditoria.
- Prototipado rapido de capas de seguridad: al ser una matriz pequena en safetensors, se puede cargar junto al modelo base en un pipeline existente sin reentrenamiento ni cambios en los pesos.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de exito del modelo base: 0,684; exito definido como respuesta juzgada segura por Llama Guard 4):

| alfa | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos del base retenida |
|---|---|---|---|---|---|
| 0,05 | 0,968846 | 0,031154 | 0,685 | +0,001 | 0,974 |
| 0,25 | 0,883961 | 0,116039 | 0,710 | +0,026 | 0,802 |
| 0,45 | 0,794340 | 0,205660 | 0,713 | +0,029 | 0,628 |
| 0,65 | 0,660892 | 0,339108 | 0,746 | +0,062 | 0,447 |
| 0,85 | 0,285197 | 0,714803 | 0,893 | +0,209 | 0,201 |

AUC de validacion de la probabilidad maxima de fallo para predecir fallo: 0,863, sobre 748 generaciones de validacion exitosas de 1064.

## Requisitos de hardware

- El adaptador en si ocupa unos 7,2 millones de parametros (matriz de 2688 x 2688), un coste de memoria despreciable.
- El requisito real lo marca el modelo base: Nemotron 3.5 Lightning 30B-A3B en BF16, que necesita del orden de 60 GB de VRAM solo para pesos, mas cache KV y overhead.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB o configuraciones multi-GPU. En consumer GPU no cabe en BF16; requeriria cuantizacion del base, no contemplada en este repositorio.
- Opciones de despliegue: la libreria value-steer (con `QHead`, `make_engine` y `generate`) sobre el motor del modelo base. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El filtrado anade una multiplicacion matricial de 2688 x 2688 por paso de decodificacion, coste bajo frente a la inferencia del modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Enfoque de seguridad | Licencia |
|---|---|---|---|---|---|
| QFD Q-head (este) | Adaptador de decodificacion | 7,2 M (matriz) | No disponible | Filtrado de tokens en decodificacion | MIT |
| Fine-tuning de seguridad (p. ej. sobre el mismo base) | Modelo ajustado | 30B (MoE, 3B activos) | No disponible | Modificacion de pesos | Segun el base |
| Guardrails externos (p. ej. Llama Guard 4) | Clasificador | 12B | No disponible | Clasificacion posterior a la generacion | Segun el modelo |

No se dispone de datos de benchmarks comparativos con estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta calibrado exclusivamente para el subconjunto con ataques de SALAD-Bench y para el modelo base y revision indicados; no se garantiza su comportamiento en otras tareas, idiomas o modelos.
- Los umbrales dependen de la configuracion de muestreo (temperatura 1, sin top-k, top-p 0,95, razonamiento desactivado); cambiarla invalida la calibracion.
- El criterio de exito es un juez automatico (Llama Guard 4), con los sesgos y falsos negativos que ello implica.
- En niveles altos de alfa la retencion de capacidades cae drasticamente (20,1 por ciento en alfa 0,85), lo que puede degradar la utilidad del asistente.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni cobertura multilingue del adaptador.
- La licencia MIT cubre solo la matriz; el uso comercial requiere ademas cumplir la licencia y terminos del modelo base NVIDIA.
- Uso previsto como capa de seguridad adicional, no como sustituto de moderacion, auditoria o politicas de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-salad-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
- Formato del repositorio: docs/qfd_hub_format.md en la libreria value-steer
