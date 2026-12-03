# artefactory/epr-default

## Resumen

`artefactory/epr-default` no es un modelo generativo, sino un detector de alucinaciones no calibrado publicado por Artefact Research Center. Se distribuye como un artefacto `sklearn` (un `LogisticRegression` serializado con `skops`) que transforma una unica caracteristica, la tasa de produccion de entropia (EPR, Entropy Production Rate), en una puntuacion de incertidumbre mediante una sigmoide. Su funcion es ordenar respuestas de cualquier LLM de caja negra segun su propension a alucinar, sin necesidad de datos etiquetados ni de acceso a los pesos del modelo evaluado.

El detector es intencionadamente trivial desde el punto de vista parametrico: los coeficientes del `LogisticRegression` son la identidad de una sigmoide (coeficiente 1.0, intercepto 0.0), de modo que la puntuacion es exactamente `sigmoid(EPR)`. Toda la complejidad reside en la extraccion de la caracteristica, que no forma parte de este artefacto sino de la libreria `artefactual`, encargada de parsear las log-probabilidades top-k de una respuesta y reducirlas a una entropia truncada media por token.

Su relevancia es metodologica: demuestra que una unica caracteristica basada en entropia de tokens, agregada sobre la respuesta, basta para ordenar respuestas por incertidumbre con una ROC-AUC equivalente a la de un detector EPR calibrado. El trabajo se presento en ECIR 2026 y cuenta con preprint en arXiv. El artefacto no contiene clases personalizadas, por lo que se carga con una lista `trusted` vacia, lo que simplifica su integracion en pipelines de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (sklearn) sobre una unica caracteristica EPR; no es una red neuronal |
| Parametros totales | 2 (coeficiente 1.0 e intercepto 0.0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del LLM evaluado, no del detector) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (agnostico al idioma del LLM evaluado) |
| Licencia | MIT |
| Formato de pesos | artefacto `skops` serializado (libreria `sklearn`) |

## Arquitectura y entrenamiento

El artefacto es un `LogisticRegression` de `scikit-learn` con pesos fijados a la identidad de una sigmoide: coeficiente 1.0 e intercepto 0.0. No ha sido entrenado sobre respuestas de ningun modelo concreto; la model card indica explicitamente que el detector "no se ajusta sobre las respuestas de ningun modelo de lenguaje". La puntuacion de salida es `sigmoid(EPR)`, donde EPR es la entropia truncada `-sum_k p_k ln p_k` calculada sobre las top-k log-probabilidades de cada token y promediada sobre todos los tokens de la respuesta.

La extraccion de caracteristicas vive en la libreria `artefactual` (parser `LogProbParser` y transformador `EPR`), no en este repositorio. El detector se entreno "sin anchura" (no width), lo que significa que puede puntuar respuestas generadas con cualquier valor de `top_logprobs`, no solo con el k usado en la calibracion. La innovacion tecnica es la reduccion de toda la distribucion de tokens a un unico escalar de entropia agregada, lo que permite detectar alucinaciones en LLMs de caja negra usando solo las log-probabilidades expuestas por la API, sin acceso a estados internos ni a pesos.

## Capacidades

- Puntuacion de incertidumbre por respuesta: asigna un valor en `[0.5, sigmoid(ln k)]` (aproximadamente 0.94 con k=15) que ordena las respuestas de menor a mayor propension a alucinar.
- Deteccion de alucinaciones agnostica al modelo: funciona con cualquier LLM que exponga `top_logprobs` en una API compatible con OpenAI (chat completions o responses).
- Funcionamiento sin datos etiquetados: no requiere entrenamiento ni ajuste sobre el modelo evaluado.
- Compatibilidad con cualquier k: al no tener anchura fija, puntua respuestas generadas con cualquier `top_logprobs`.
- Integracion como pipeline de `sklearn`: se compone con `make_pipeline(LogProbParser(k=15), EPR.from_pretrained())`.
- Metricas sin umbral: la ROC-AUC coincide con la de un detector EPR calibrado sobre las mismas respuestas.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un clasificador de incertidumbre.

## Casos de uso

- Monitorizacion de alucinaciones en produccion: integrar el detector en el pipeline de serving para puntuar cada respuesta de un LLM de caja negra y activar alertas o revision humana cuando la puntuacion supere un percentil definido sobre el trafico historico.
- Enrutado selectivo a revision humana: ordenar las respuestas de un asistente virtual y derivar al equipo de soporte solo el tramo superior de incertidumbre, reduciendo el coste de revision manual.
- Evaluacion comparativa de LLMs: puntuar con el mismo detector las respuestas de varios modelos sobre un mismo conjunto de prompts y comparar sus distribuciones de EPR para seleccionar el modelo con menor incertidumbre media en el dominio objetivo.
- Filtrado en generacion aumentada por recuperacion (RAG): descartar o regenerar respuestas con EPR elevada antes de mostrarlas al usuario, como capa adicional a la verificacion de fuentes.
- Investigacion en deteccion de alucinaciones: usar el detector como linea base no calibrada frente a la que comparar metodos supervisados o calibrados, dado que su ROC-AUC es identica a la de un EPR calibrado.
- Construccion de datasets de incertidumbre: etiquetar de forma automatica y sin supervision un corpus de respuestas para priorizar la anotacion humana en los casos de mayor EPR.
- Control de calidad en pipelines de sintesis de datos: filtrar respuestas generadas por LLMs antes de incorporarlas a un dataset de entrenamiento, descartando las que presentan mayor entropia agregada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo afirma que las metricas sin umbral (como ROC-AUC) igualan las de un detector EPR calibrado sobre las mismas respuestas, sin proporcionar cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable; el artefacto es un `LogisticRegression` de dos parametros que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en GPU de consumo: si, aunque no es necesario; el cuello de botella es la llamada al LLM evaluado, no el detector.
- Opciones de despliegue: cualquier entorno Python con `scikit-learn` y `skops`; integrable en pipelines de `sklearn`, servicios FastAPI o jobs por lotes.
- Latencia y throughput estimados: no disponibles; el coste dominante es la generacion de log-probabilidades por parte del LLM evaluado, no la puntuacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Requiere etiquetas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| artefactory/epr-default | Detector EPR no calibrado (sklearn) | 2 | No | MIT | Hugging Face |
| Detector EPR calibrado (artefactual) | Detector EPR con coeficientes ajustados | 2 | Si (para ajuste) | MIT (libreria) | GitHub artefactual |
| Metodos supervisados de deteccion de alucinaciones (p. ej. clasificadores sobre hidden states) | Clasificador neuronal | Millones a miles de millones | Si | Variable | Variable |

No se dispone de datos de rendimiento cuantitativos para establecer una comparacion numerica con alternativas.

## Limitaciones y advertencias

- La puntuacion no es una probabilidad calibrada: EPR es no negativa y como maximo `ln k`, por lo que la salida queda en `[0.5, sigmoid(ln k)]` (aproximadamente 0.94 con k=15). El valor 0.5 no es un umbral de decision y `predict` marca todas las respuestas como alucinacion.
- Solo sirve para ordenar respuestas, no para clasificarlas con un umbral fijo; requiere definir un punto de corte sobre la distribucion de puntuaciones del propio trafico.
- Depende de que el LLM evaluado exponga `top_logprobs`; modelos o APIs que no los proporcionen no pueden puntuarse.
- Se recomienda usar un detector EPR calibrado cuando exista para el modelo objetivo, o ajustar uno propio con datos etiquetados mediante `make_pipeline(LogProbParser(k=15), EPR(k=15)).fit(responses, y)`.
- No se han publicado evaluaciones de sesgo ni de robustez por idioma o dominio en la informacion disponible.
- El artefacto se creo y actualizo en diciembre de 2026 segun los metadatos de Hugging Face; conviene verificar la version de la libreria `artefactual` compatible con el formato de payload esperado.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero no se ofrece garantia alguna sobre el rendimiento del detector.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/artefactory/epr-default
- Libreria artefactual (GitHub): https://github.com/artefactory/artefactual
- Issues y contacto: https://github.com/artefactory/artefactual/issues
- Preprint arXiv: https://arxiv.org/abs/2509.04492
- Publicacion ECIR 2026 (DOI): https://doi.org/10.1007/978-3-032-21289-4_8
