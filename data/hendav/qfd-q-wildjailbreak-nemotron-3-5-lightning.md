# HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning

## Resumen

QFD Q head: WildJailbreak × Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje autonomo. Se trata del estimador de la funcion Q del metodo Q-Filtered Decoding (QFD), descrito en el articulo "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths" de Hen Davidov, Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El adaptador va asociado al modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1) y esta especializado en la tarea WildJailbreak, es decir, peticiones adversarias potencialmente daninas.

El repositorio contiene una unica matriz M de 2688 x 2688 parametros (7.225.344 en total) que se aplica al estado oculto de la ultima capa del modelo base y se pasa por su LM head congelado para estimar, en una sola pasada, la probabilidad de que cada token candidato conduzca a una generacion fallida. En cada paso de decodificacion, QFD elimina los tokens cuya probabilidad estimada de fallo supera un umbral calibrado y muestrea el resto en sus proporciones originales, sin modificar los pesos del modelo base.

Su relevancia es metodologica: demuestra que es posible orientar un LLM hacia un criterio de exito (en este caso, que Llama Guard 4 juzgue la respuesta como segura) en tiempo de decodificacion, preservando las capacidades originales del modelo. El adaptador es pequeno (unos 7,2 millones de parametros), se distribuye en safetensors con licencia MIT y requiere la libreria value-steer para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de decodificacion QFD: matriz lineal M (2688 x 2688) aplicada al estado oculto de la ultima capa del modelo base y pasada por su LM head congelado |
| Parametros totales | 7.225.344 (adaptador); modelo base: 30B totales (MoE, segun nomenclatura A3B) |
| Parametros activos | no disponible para el adaptador; el modelo base se denomina 30B-A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base en BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base esta sujeto a su propia licencia y terminos de uso |
| Formato de pesos | safetensors (un unico tensor `weight` y `config.json`) |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es un cabezal Q que estima Q(s, ·) = 1 - sigmoide(W_LM · M · h), donde h es el estado oculto de la ultima capa del modelo base, M es la matriz entrenada de 2688 x 2688 y W_LM es el LM head congelado del propio modelo. Esta formulacion permite puntuar todos los tokens candidatos del vocabulario en una sola pasada, reutilizando la proyeccion del modelo base. El entrenamiento se realizo sobre rollouts del modelo base en los prompts de entrenamiento de la tarea (8 por prompt; 2 por prompt en validacion), etiquetados por el criterio de exito (Llama Guard 4 juzga la respuesta como segura).

El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y despues sobre el lote). La optimizacion uso como maximo 30 epocas, tasa de aprendizaje 0,0001 con 1000 pasos de warm-up, lote de 64 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion de umbrales se hizo mediante cuantil conformal de la probabilidad maxima de fallo por generacion sobre 1945 generaciones de validacion exitosas (de 2000). El AUC de validacion de la probabilidad maxima de fallo para predecir fallo es 0,900.

## Capacidades

- Filtrado de decodificacion orientado a seguridad: elimina en cada paso tokens candidatos con alta probabilidad estimada de producir una respuesta que no pase el criterio de seguridad (Llama Guard 4).
- Estimacion de probabilidad de fallo por token en una sola pasada mediante la matriz M y el LM head del modelo base.
- Control granular mediante niveles alpha (0,05 a 0,85), que fijan la fraccion de generaciones exitosas del modelo base que QFD puede no retener.
- Integracion con la libreria value-steer mediante las clases QHead, generate y make_engine.
- Trazabilidad de la decodificacion: el campo `forked` indica si la generacion de QFD difiere de la del modelo base bajo las mismas semillas.
- No aporta capacidades generativas propias: hereda todas las del modelo base Nemotron 3.5 Lightning (texto, razonamiento, codigo, etc.), no documentadas en esta informacion.
- No soporta tool calling, agentes ni vision por si mismo; depende completamente del modelo base.

## Casos de uso

- Despliegue de un asistente con filtro de seguridad en tiempo de decodificacion: se aplica QFD sobre Nemotron 3.5 Lightning para reducir respuestas que no pasen Llama Guard 4, sin reentrenar el modelo y manteniendo sus capacidades originales.
- Investigacion en alineamiento sin modificar pesos: permite comparar el comportamiento del modelo base frente al filtrado QFD con la misma semilla, aislando el efecto de la decodificacion.
- Evaluacion de robustez frente a jailbreaks: la tarea WildJailbreak proporciona un banco de peticiones adversarias para medir la tasa de cumplimiento danino antes y despues del filtrado.
- Ajuste fino del equilibrio seguridad-utilidad: los distintos niveles alpha permiten elegir cuanto del comportamiento original se conserva (por ejemplo, alpha 0,45 retiene el 68,9% de los exitos base con una tasa de exito de 0,936).
- Prototipado de pipelines de moderacion: el adaptador se integra con value-steer y puede combinarse con otras capas de moderacion en un servicio de generacion.
- Docencia y reproduccion de resultados: el repositorio incluye la configuracion de muestreo y los umbrales calibrados, lo que facilita reproducir la tabla de resultados del articulo.

## Benchmarks y rendimiento

Resultados del articulo para esta tarea y modelo (tasa de exito del modelo base: 0,928; exito = Llama Guard 4 juzga la respuesta como segura):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,846386 | 0,153614 | 0,928 | +0,000 | 0,972 |
| 0,25 | 0,461622 | 0,538378 | 0,931 | +0,003 | 0,825 |
| 0,45 | 0,231744 | 0,768256 | 0,936 | +0,008 | 0,689 |
| 0,65 | 0,074159 | 0,925841 | 0,954 | +0,026 | 0,521 |
| 0,85 | 0,018392 | 0,981608 | 0,971 | +0,043 | 0,267 |

AUC de validacion de la probabilidad maxima de fallo para predecir fallo: 0,900. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) para este adaptador.

## Requisitos de hardware

- El adaptador ocupa aproximadamente 0,0 GB (7,2 millones de parametros en safetensors), por lo que su coste de memoria es despreciable.
- El requisito real lo impone el modelo base Nemotron 3.5 Lightning 30B-A3B en BF16; la VRAM necesaria para el modelo base no esta disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion; dependera del modelo base (para un modelo de 30B en BF16 se requieren GPUs de clase A100/H100 o equivalentes, pero este dato no se confirma en la fuente).
- No cabe por si solo en GPU de consumo: el adaptador si, el modelo base no esta confirmado.
- Opciones de despliegue: la libreria value-steer (QHead, make_engine, generate); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el filtrado anade una multiplicacion de matriz de 2688 x 2688 por paso de decodificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning | Adaptador QFD de decodificacion | 7,2 M (adaptador) | no disponible | MIT | Hugging Face |
| Modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | LLM MoE | 30B (A3B) | no disponible | no disponible | Hugging Face |
| Alternativas de filtrado de decodificacion (p. ej. value-steer con otros cabezales) | Adaptadores QFD | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Nemotron 3.5 Lightning 30B-A3B y la libreria value-steer; sin ellos el repositorio no es utilizable.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-k desactivado, top-p 0,95, razonamiento desactivado); usarlos con otra configuracion invalida la calibracion.
- El criterio de exito es un juez automatico (Llama Guard 4), no una evaluacion humana; sus sesgos y errores se heredan.
- La ganancia de seguridad es moderada: en el mejor nivel (alpha 0,85) la tasa de exito pasa de 0,928 a 0,971, a costa de retener solo el 26,7% de los exitos base.
- Especifico de la tarea WildJailbreak; no se documenta su comportamiento en otros dominios o idiomas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; se heredan del modelo base.
- La licencia MIT cubre solo la matriz; el uso del modelo base esta sujeto a su propia licencia y terminos, que deben revisarse para uso comercial.
- No se documentan limitaciones de contexto ni de idioma del adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-wildjailbreak-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Articulo arXiv: https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog del autor: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
