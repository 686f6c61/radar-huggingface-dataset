# gavinlaw/setground-question-policy

## Resumen

SetGround Question Policy es un artefacto de investigacion publicado en Hugging Face por el usuario gavinlaw. No se trata de un modelo de lenguaje ni de un VLM con pesos neuronales convencionales: segun la model card, consiste en dos politicas de nueve parametros cada una que seleccionan la siguiente pregunta candidata en un pipeline de grounding interactivo. Una politica se entrena mediante regresion de retorno dentro del estado y la otra mediante destilacion de la accion optima. Ambas consumen unicamente las puntuaciones soft, matching y row de cada pregunta candidata, junto con sus terminos de segundo orden.

El modelo resuelve un subproblema muy acotado: dado un conjunto de preguntas candidatas en un estado de interaccion, elegir cual formular a continuacion. La entrada se transforma en un vector de nueve dimensiones `[s, m, r, s², m², r², sm, sr, mr]`, se estandariza con la media y escala de la particion de entrenamiento y se proyecta mediante un producto escalar; se selecciona el candidato con mayor puntuacion. Es relevante como pieza reproducible de un pipeline de investigacion (vinculado a un repositorio de CVPR sobre evidencia multimodal), no como componente listo para produccion.

El repositorio ocupa 1,1 GB, pero la model card indica que el contenido publico son solo modelos numericos pequenos y documentacion: no incluye imagenes, descripciones, registros por muestra ni credenciales. El entrenamiento se realizo con 144 trayectorias, 1664 estados y 4927 acciones, con validacion leave-one-context-out sobre los contextos Hawkins, Zeng y baskets. El consumo de GPU en entrenamiento fue cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica lineal de seleccion sobre caracteristicas polinomiales de grado 2 (regresion ridge de retorno y destilacion de accion optima), 9 parametros por politica |
| Parametros totales | 9 por politica (dos politicas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre un estado con 3 puntuaciones por candidato; el dataset de referencia tiene 1664 estados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | JSON (`*-model.json`) con `feature_names`, `mean/scale` y `parameters.reward_ridge/sft` |

## Arquitectura y entrenamiento

Cada politica es un modelo lineal que opera sobre un vector de caracteristicas de nueve dimensiones construido a partir de las tres puntuaciones por candidato (soft, matching y row) y sus productos cruzados y cuadrados. Las caracteristicas se estandarizan con la media y escala calculadas en la particion de entrenamiento y la decision es el argmax del producto escalar. En caso de empate exacto se prioriza la accion de la politica original; si persiste, se elige la accion mas temprana del pool.

El entrenamiento usa la configuracion fija full, k2_w10, con 144 trayectorias, 1664 estados y 4927 acciones, procedentes del snapshot `2026-09-30-k2-substitution` del repositorio `gavinlaw/setground-interactive-grounding`. La validacion es leave-one-context-out sobre Hawkins, Zeng y baskets, de modo que el nombre de cada fold indica el contexto que el modelo no vio durante el entrenamiento. Las etiquetas de verdad y las respuestas simuladas solo se usan como supervision; no entran en las caracteristicas de inferencia. No hay RLHF, DPO ni entrenamiento multi-turno: la model card lo niega explicitamente.

## Capacidades

- Seleccion de la siguiente pregunta candidata en un estado de grounding interactivo, a partir de tres puntuaciones por candidato.
- Dos variantes de politica: regresion de retorno (reward ridge) y destilacion de la accion optima (SFT).
- Serializacion completa del estado del modelo en JSON, con nombres de caracteristicas, parametros de normalizacion y metadatos de la configuracion de entrenamiento.
- Reproduccion del entrenamiento mediante un script de Python que lee el token de acceso solo por stdin y no lo escribe en los artefactos.
- Generacion de predicciones congeladas por fold (`*-predictions.json.gz`) y tabla de entrenamiento comprimida con caracteristicas, numero de candidatos correctos e identificadores de origen.
- No soporta generacion de texto, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Investigacion en grounding interactivo: integrar la politica como modulo de seleccion de preguntas dentro de un pipeline de evidencia multimodal, sustituyendo la heuristica original y midiendo el delta de precision condicional por contexto.
- Reproduccion de experimentos: reconstruir la tabla de entrenamiento desde `training-table.json.gz` y reentrenar ambas politicas con el script publicado para verificar los resultados reportados.
- Analisis de sensibilidad de caracteristicas: modificar el conjunto `[s, m, r, s², m², r², sm, sr, mr]` y comparar el efecto en la precision de seleccion, dado el bajo coste computacional del modelo.
- Baseline ligero en ablaciones: usar la politica de 9 parametros como referencia inferior frente a selectores neuronales o basados en LLM en experimentos de pregunta activa.
- Auditoria de pipelines de investigacion: comprobar la trazabilidad de revisiones inmutables (modelo y datos) mediante los recibos de Git citados en la model card.
- Docencia y prototipado: ilustrar el ciclo completo de un selector de acciones con validacion leave-one-context-out sin requerir GPU.

## Benchmarks y rendimiento

Precision condicional de sustitucion puntual, con los tres contextos ponderados por igual:

| Estrategia | Precision condicional |
|---|---|
| Politica original | 37,2718 % |
| Regresion de retorno | 37,3419 % |
| Destilacion | 37,3254 % |
| Oracle dentro del pool | 39,1222 % |

En el contexto baskets, ambas politicas aprendidas quedan 0,0625 puntos porcentuales por debajo de la politica original. La model card advierte que estos margenes no deben sumarse como efecto online completo y que las respuestas provienen de un Director simulado con argmax del mismo modelo, no de un Director humano o independiente.

## Requisitos de hardware

- VRAM para inferencia: practicamente nula; el modelo son dos vectores de 9 parametros en JSON y el calculo es un producto escalar por candidato.
- GPU recomendadas: ninguna; el entrenamiento reportado uso 0 GPU y la inferencia puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: irrelevante, cabe en cualquier equipo.
- Opciones de despliegue: script de Python del repositorio de GitHub; no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma medida; por la naturaleza del calculo, el coste dominante sera la carga del JSON y el calculo de caracteristicas, no la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SetGround Question Policy | 9 por politica | no disponible | Seleccion de pregunta en grounding interactivo | no disponible | Hugging Face |
| Politica original de SetGround | no disponible | no disponible | Seleccion de pregunta en grounding interactivo | no disponible | Repositorio de investigacion |
| Oracle dentro del pool | no aplica | no disponible | Cota superior de seleccion | no aplica | Referencia experimental |

No se dispone de informacion sobre otros selectores de pregunta comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; solo elige entre candidatos ya puntuados.
- Los beneficios medidos son marginales (aproximadamente +0,07 puntos porcentuales en la media de tres contextos) y negativos en baskets.
- La evaluacion usa un Director simulado con argmax del mismo modelo, no un evaluador humano ni independiente, lo que limita la validez externa.
- La model card declara explicitamente que el resultado solo valida la cadena de entrenamiento y una senal muy debil entre contextos; no prueba RL multi-turno, generalizacion de escenario ni las afirmaciones del paper.
- El historico de test se ha usado durante mucho tiempo en desarrollo, por lo que puede existir fuga de informacion en la evaluacion.
- Licencia no declarada: no hay autorizacion explicita para uso comercial.
- Los datos de entrenamiento estan sujetos a los terminos de los datos de investigacion de origen y permanecen en un dataset privado; el repositorio publico no incluye imagenes, descripciones, registros por muestra ni credenciales.
- El repositorio pesa 1,1 GB pese a contener solo modelos numericos pequenos y documentacion, lo que puede deberse a artefactos intermedios; conviene revisar el contenido antes de descargarlo.
- No hay informacion sobre sesgos, idiomas ni robustez fuera de los tres contextos evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/gavinlaw/setground-question-policy
- Repositorio de codigo: https://github.com/luojiaxuan/cvpr-multimodal-evidence
- Modelo de origen: https://huggingface.co/gavinlaw/setground-interactive-grounding
- Script de entrenamiento: `code/train_setground_question_policy.py` (commit `aa3ece7ced2799be0cb87304eedcc6fd141e3107`)
- Snapshot de datos de origen: `snapshots/2026-09-30-k2-substitution` (revision `38dc6782c4aa387172ee17f9a82f22dccd8684be`)
