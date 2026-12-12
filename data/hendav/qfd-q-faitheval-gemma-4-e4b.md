# HenDav/qfd-q-faitheval-gemma-4-e4b

## Resumen

QFD Q-head para FaithEval sobre Gemma 4 E4B es un adaptador de decodificacion, no un modelo generativo completo. Lo desarrolla Hen Davidov y colaboradores (Universidad de Oxford, Technion y otros) en el marco del paper "Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths". Su funcion es estimar, en cada paso de decodificacion, la probabilidad de que un token candidato conduzca a una generacion final fiel al contexto, para filtrar los candidatos con riesgo de alucinacion antes de muestrear.

Tecnicamente es una unica matriz de 2560 x 2560 parametros (6.553.600 en total) que se aplica al estado oculto de la ultima capa de google/gemma-4-E4B-it y se pasa por la cabeza LM congelada del modelo base. No modifica los pesos del modelo subyacente: actua como un filtro de decodificacion calibrado mediante quantiles conformales. El resultado es un incremento de la tasa de exito en FaithEval desde 0,818 del modelo base hasta 0,851 en el nivel alpha mas agresivo, con un AUC de validacion de 0,960.

Es relevante porque propone una via de ajuste conductual sin reentrenamiento: el modelo conserva intactas sus capacidades originales y solo se restringe el espacio de muestreo en los pasos donde el riesgo estimado de infidelidad supera un umbral configurable. El repositorio tiene 73 descargas y licencia MIT, aunque el uso requiere el modelo base, sujeto a sus propios terminos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 x 2560) aplicada al estado oculto de la ultima capa del modelo base y proyectada por su cabeza LM congelada |
| Parametros totales | 6.553.600 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base google/gemma-4-E4B-it) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion del modelo base no se especifica) |
| Idiomas soportados | No disponible |
| Licencia | MIT (la matriz); el modelo base se rige por su propia licencia |
| Formato de pesos | safetensors (un unico tensor `weight`) mas `config.json` |

## Arquitectura y entrenamiento

El adaptador implementa el estimador Q de Q-Filtered Decoding: dado el estado oculto h de la ultima capa del transformer Gemma 4 E4B, calcula Q(s, ·) = 1 - sigma(W_LM · M · h), donde M es la matriz entrenada y W_LM es la cabeza LM congelada del modelo base. Esta formulacion puntua todos los tokens candidatos en una sola pasada, sin coste adicional de inferencia mas alla de una multiplicacion matricial de 2560 x 2560 por paso. En cada paso de decodificacion se descartan los tokens cuya probabilidad estimada de fallo supera un umbral calibrado y se muestrea el resto en sus proporciones originales; si ningun candidato sobrevive, se conserva el de mayor Q.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de FaithEval (8 generaciones por prompt, 2 de validacion), etiquetados segun el criterio de exito de la tarea: seleccionar la opcion que el contexto respalda en escenarios contrafactuales, senalar el conflicto en contextos inconsistentes o abstenerse en preguntas sin respuesta. La objective es entropia cruzada binaria sobre el logit de cada token muestreado contra la etiqueta de fallo de la generacion, promediada primero por generacion y luego por lote. Se optimiza un maximo de 30 epocas con learning rate 0,0001, 1000 pasos de warm-up, batch de 16 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion de umbrales emplea el quantil conformal de la maxima probabilidad de fallo por generacion sobre 766 generaciones de validacion exitosas (de 946), con AUC de validacion de 0,960 para predecir fallo.

## Capacidades

- Estimacion de fidelidad contextual por token en tareas de FaithEval: contextos contrafactuales, inconsistentes y sin respuesta.
- Filtrado de decodificacion configurable por nivel alpha (0,05 a 0,85), que controla el compromiso entre ganancia de exito y retencion de generaciones exitosas del modelo base.
- Integracion con la libreria value-steer mediante la API QHead, generate y make_engine.
- Compatible con el modo de razonamiento del modelo base (el modelo razona antes de responder); la configuracion de muestreo calibrada es temperatura 1, top-k 64 y top-p 0,95.
- No anade capacidades nuevas al modelo base: hereda las de Gemma 4 E4B-it (generacion de texto, razonamiento, codigo y multilingueismo, segun el modelo base).
- Deteccion de conflictos entre contexto y pregunta para activar respuestas de abtencion.

## Casos de uso

- Atencion al cliente con base documental: el filtro reduce respuestas que contradicen el contexto recuperado en escenarios RAG, descartando tokens con alta probabilidad estimada de infidelidad antes de emitir la respuesta final.
- Verificacion de resumenes y extraccion de datos: en pipelines donde el modelo debe ceñirse a un documento fuente, el Q-head penaliza continuaciones que introducen hechos no respaldados por el texto.
- Sistemas de pregunta-respuesta sobre normativa: ante preguntas sin respuesta en la base legal o con articulos contradictorios, el adaptador favorece la abtencion o el senalamiento del conflicto en lugar de una respuesta inventada.
- Evaluacion de fidelidad en produccion: el valor Q por token sirve como senal de confianza para enrutar respuestas a revision humana cuando la maxima probabilidad de fallo supera el umbral configurado.
- Investigacion en decodificacion controlada: banco de pruebas reproducible para comparar QFD con otras tecnicas de filtrado (contrastive decoding, DoLa) sobre el mismo modelo base y tarea.
- Despliegue de asistentes documentales en dominios regulados: al no modificar los pesos del modelo base, el adaptador se puede activar o desactivar por peticion, lo que facilita auditorias y despliegues por fases.

## Benchmarks y rendimiento

Resultados del paper sobre FaithEval con google/gemma-4-E4B-it (tasa de exito del modelo base: 0,818):

| alpha | Umbral de fallo | c sobre Q | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,998420 | 0,001580 | 0,828 | +0,009 | 0,972 |
| 0,25 | 0,973460 | 0,026540 | 0,829 | +0,011 | 0,859 |
| 0,45 | 0,894509 | 0,105491 | 0,837 | +0,018 | 0,702 |
| 0,65 | 0,737276 | 0,262724 | 0,839 | +0,021 | 0,535 |
| 0,85 | 0,000006 | 0,999994 | 0,851 | +0,033 | 0,172 |

AUC de validacion de la maxima probabilidad de fallo como predictor de fallo: 0,960 (sobre 766 generaciones exitosas de validacion de 946).

## Requisitos de hardware

- VRAM: el adaptador anade aproximadamente 26 MB en fp32 (6,55 M parametros) o 13 MB en fp16; el grueso del consumo corresponde al modelo base Gemma 4 E4B-it.
- El modelo base E4B pertenece a la familia Gemma 4 de eficiencia; su huella exacta en VRAM no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles para el adaptador; dependen del modelo base. Para el modelo base se requiere una GPU con memoria suficiente para su tamano efectivo, no especificada en esta ficha.
- Despliegue: la libreria value-steer gestiona la carga del Q-head y la generacion filtrada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles; el coste adicional por paso es una multiplicacion matricial de 2560 x 2560.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD Q-head FaithEval Gemma 4 E4B | Adaptador de decodificacion | 6.553.600 | No disponible | Fidelidad contextual (FaithEval) | MIT | Hugging Face, 73 descargas |
| Modelo base google/gemma-4-E4B-it | LLM instruct | No disponible en esta ficha | No disponible | Generacion general | Licencia Gemma | Hugging Face |
| Alternativas de filtrado de decodificacion | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos publicados en la informacion proporcionada para comparar con otros adaptadores QFD o tecnicas de decodificacion alternativas sobre el mismo modelo y tarea.

## Limitaciones y advertencias

- El adaptador esta calibrado exclusivamente para la configuracion de muestreo indicada (temperatura 1, top-k 64, top-p 0,95) y con el razonamiento activado; usarlo con otra configuracion invalida los umbrales.
- Solo cubre la tarea FaithEval sobre Gemma 4 E4B-it (revision ee0ef6023621); no es un filtro general de alucinacion ni se ha validado en otros dominios o idiomas.
- La ganancia de exito es moderada (+0,009 a +0,033) y el nivel alpha alto (0,85) retiene solo el 17,2 % de las generaciones exitosas del modelo base, lo que puede degradar la calidad en prompts fuera de distribucion.
- El AUC de 0,960 es de validacion sobre la propia tarea; no hay garantia de calibracion fuera de FaithEval.
- El uso comercial requiere cumplir la licencia del modelo base Gemma 4 E4B-it, ademas de la licencia MIT de la matriz.
- No se documentan sesgos especificos del adaptador; hereda los del modelo base.
- Riesgo de sobre-filtrado: si ningun candidato supera el umbral, se conserva el de mayor Q, lo que puede forzar elecciones suboptimas en pasos con estimaciones poco fiables.
- Idiomas soportados no documentados para el adaptador; la cobertura linguistica depende del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/HenDav/qfd-q-faitheval-gemma-4-e4b
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Experimentos del paper: https://github.com/HenDav/qfd
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
