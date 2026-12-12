# HenDav/qfd-q-faitheval-nemotron-3.5-lightning

## Resumen

QFD Q head para FaithEval sobre Nemotron 3.5 Lightning es un adaptador de decodificacion, no un modelo de lenguaje autonomo. Lo publica Hen Davidov (HenDav) como parte del trabajo Q-Filtered Decoding (QFD), que modifica el proceso de generacion de un LLM sin tocar sus pesos: en cada paso de decodificacion elimina los tokens candidatos cuya probabilidad estimada de conducir a una generacion fallida cae por debajo de un umbral, y muestrea del resto en sus proporciones originales.

El artefacto concreto es una unica matriz M de 2688 x 2688 (7.225.344 parametros) que se aplica al estado oculto de la ultima capa del modelo base, NVIDIA Nemotron 3.5 Lightning 30B-A3B, y se pasa por su LM head congelada. La tarea objetivo es FaithEval en sus variantes contrafactual, inconsistente y sin respuesta: el modelo debe elegir la opcion que el contexto respalda, senalar el conflicto o abstenerse.

Su relevancia es metodologica: demuestra que se puede orientar un modelo hacia un criterio de exito medible (fidelidad contextual) con un unico tensor entrenado y sin reentrenar el modelo base, manteniendo una fraccion controlada de sus aciertos previos. El nivel alpha permite calibrar el equilibrio entre ganancia de fidelidad y retencion de las generaciones correctas originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezal Q (matriz lineal 2688 x 2688) sobre el estado oculto de la ultima capa del modelo base, seguido de la LM head congelada del mismo |
| Parametros totales | 7.225.344 (solo el cabezal Q; el modelo base no se incluye en el repo) |
| Parametros activos | no disponible (el modelo base es MoE, pero el adaptador no es un MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el adaptador se aplica en el espacio del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (el modelo base tiene su propia licencia y terminos de uso) |
| Formato de pesos | safetensors (un unico tensor `weight` y `config.json`) |

## Arquitectura y entrenamiento

El mecanismo es un estimador de la funcion Q: dado el estado oculto h de la ultima capa del modelo base, calcula Q(s,·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada y W_LM es la LM head congelada del modelo base. Con ello puntua en una sola pasada todos los tokens candidatos con su probabilidad estimada de exito. Durante la decodificacion, un token sobrevive si su probabilidad estimada de fallo queda por debajo del umbral de fallo del nivel alpha elegido; si ninguno sobrevive, se conserva el de mayor Q.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de FaithEval (8 por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito. El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion (media sobre los tokens de una generacion y luego sobre el lote). Se optimiza un maximo de 30 epocas, tasa de aprendizaje 0,0001 con 1000 pasos de calentamiento, lote de 16 generaciones, parada temprana con paciencia 3 y semilla 0. La calibracion usa la cuantila conforme de la probabilidad maxima de fallo por generacion sobre las generaciones correctas de validacion del modelo base (759 de 923). El AUC de validacion de la probabilidad maxima de fallo como predictor de fallo es 0,978.

## Capacidades

- Filtrado de decodificacion orientado a fidelidad contextual en tareas FaithEval: contextos contrafactuales, inconsistentes y sin respuesta.
- Seleccion de la opcion respaldada por el contexto, senalizacion explicita del conflicto o abtencion cuando la pregunta no es respondible.
- Puntuacion de todos los tokens candidatos en una sola pasada mediante el cabezal Q.
- Control del compromiso entre ganancia de fidelidad y retencion de generaciones correctas previas mediante el nivel alpha.
- Compatibilidad con el razonamiento previo del modelo base (la configuracion de muestreo asume razonamiento activado).
- Integracion con la libreria value-steer mediante la API QHead, make_engine y generate.
- No aporta capacidades nuevas de generacion, codigo, matematicas, vision, audio ni tool calling por si mismo; depende enteramente del modelo base.

## Casos de uso

- Moderacion de respuestas sobre documentos: aplicar QFD con alpha 0,45 sobre Nemotron 3.5 Lightning para que, ante contextos que contradicen la pregunta, el modelo elija la opcion respaldada por el texto en lugar de la mas plausible.
- Atencion al cliente con base de conocimiento: usar el cabezal para reducir respuestas que ignoran el contexto recuperado, manteniendo el 73,9 % de las generaciones correctas originales con alpha 0,45.
- Deteccion de preguntas sin respuesta: con alpha 0,85 el sistema favorece la abtencion cuando el contexto no permite responder, util en asistentes documentales donde una respuesta inventada es costosa.
- Senalizacion de conflictos documentales: en pipelines de revision de contratos o normativa, el modelo puede marcar incoherencias entre fuentes en lugar de resolverlas arbitrariamente.
- Evaluacion comparativa de decodificacion: usar el cabezal como referencia para medir cuanto se puede mejorar la fidelidad de un LLM sin reentrenarlo, en experimentos de investigacion reproducibles con semilla fija.
- Despliegue en produccion con salvaguardas graduables: elegir el nivel alpha segun el coste relativo de un fallo frente a la perdida de respuestas correctas, con umbrales ya calibrados para temperatura 1, top-p 0,95 y sin top-k.
- Investigacion sobre alineacion en decodificacion: reutilizar la metodologia QFD para entrenar cabezales analogos en otras tareas con criterio de exito verificable.

## Benchmarks y rendimiento

Resultados de FaithEval para este modelo y tarea, con tasa de exito del modelo base de 0,811:

| Alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de aciertos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,995470 | 0,004530 | 0,809 | -0,001 | 0,973 |
| 0,25 | 0,962011 | 0,037989 | 0,811 | +0,001 | 0,862 |
| 0,45 | 0,894179 | 0,105821 | 0,819 | +0,009 | 0,739 |
| 0,65 | 0,755705 | 0,244295 | 0,825 | +0,015 | 0,595 |
| 0,85 | 0,541877 | 0,458123 | 0,833 | +0,022 | 0,408 |

AUC de validacion de la probabilidad maxima de fallo como predictor de fallo: 0,978. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM: el cabezal Q ocupa unos 29 MB en BF16 (7,2 M de parametros), pero la inferencia requiere cargar el modelo base Nemotron 3.5 Lightning 30B-A3B completo; el requisito dominante es el del modelo base, no el del adaptador.
- GPU recomendadas: no disponible en la informacion proporcionada; dependen del modelo base y de su cuantizacion.
- GPU de consumo: no disponible; el adaptador cabe en cualquier GPU, el modelo base condiciona la viabilidad.
- Despliegue: la ruta documentada es la libreria value-steer (QHead, make_engine, generate); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el cabezal anade una multiplicacion matricial de 2688 x 2688 por paso de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QFD Q head FaithEval x Nemotron 3.5 Lightning (este) | 7,2 M (adaptador) | no disponible | 0,833 de exito en FaithEval con alpha 0,85 | MIT | Hugging Face, 71 descargas |
| Modelo base Nemotron 3.5 Lightning 30B-A3B | 30B totales (MoE) | no disponible | 0,811 de exito en FaithEval sin QFD | la del modelo base | Hugging Face, NVIDIA |
| Otros cabezales QFD del mismo autor | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de otros metodos de decodificacion contrastada (decodificacion especulativa, contrastive decoding) aplicados a esta misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base NVIDIA Nemotron 3.5 Lightning 30B-A3B (revision a9904d24bcc1) el adaptador no funciona.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, sin top-k, top-p 0,95, razonamiento activado); cambiarla invalida la calibracion.
- La ganancia es modesta: en el mejor caso, +0,022 de tasa de exito a costa de retener solo el 40,8 % de las generaciones correctas originales.
- Especifico de FaithEval: no hay evidencia de transferencia a otras tareas de fidelidad, idiomas o dominios.
- Riesgo de alucinacion: el cabezal estima exito, no verifica hechos; puede filtrar respuestas correctas y no elimina todos los fallos.
- Idiomas soportados no declarados; el comportamiento multilingue depende del modelo base y no ha sido evaluado.
- La licencia MIT cubre solo la matriz; el uso comercial queda sujeto a la licencia y terminos del modelo base.
- AUC de validacion de 0,978 indica buena separacion, pero la validacion procede de 759 generaciones correctas de 923, una muestra limitada.
- Sin datos publicados de latencia, throughput ni consumo de memoria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-nemotron-3.5-lightning
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Paper en arXiv: https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog del autor: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
