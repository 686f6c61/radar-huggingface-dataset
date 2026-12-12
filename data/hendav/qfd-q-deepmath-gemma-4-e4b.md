# HenDav/qfd-q-deepmath-gemma-4-e4b

## Resumen

QFD Q-head DeepMath × Gemma 4 E4B es un adaptador de decodificacion, no un modelo de lenguaje completo. Lo publica Hen Davidov (usuario HenDav) como parte del trabajo Q-Filtered Decoding: Tuning LLMs While Retaining Their Strengths (arXiv:2612.11172), firmado junto a Bat-Sheva Einbinder, Yarin Gal, Yaniv Romano, Yee Whye Teh y Patrick Rebeschini. El artefacto consiste en una unica matriz de 2560 × 2560 que estima la probabilidad de que un token candidato conduzca a una generacion correcta, aplicada sobre el estado oculto de la ultima capa del modelo base google/gemma-4-E4B-it.

El problema que resuelve es el ajuste fino sin modificar pesos: en cada paso de decodificacion, QFD descarta los tokens cuya probabilidad estimada de exito cae por debajo de un umbral dependiente del nivel α y muestrea del resto en sus proporciones originales. Asi se orienta al modelo hacia un criterio de exito concreto (en este caso, que la respuesta final sea matematicamente equivalente a la de referencia) conservando parte del comportamiento original. Es relevante porque ofrece una via de especializacion ligera y reversible, con garantias calibradas por conformal prediction, sin reentrenar el modelo.

El adaptador esta especializado en DeepMath (razonamiento matematico) y solo tiene sentido combinado con el modelo base, que aporta los 6.553.600 parametros reales del repositorio. La matriz se distribuye en safetensors con licencia MIT, aunque el uso efectivo queda sujeto a la licencia de Gemma 4 E4B-it.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matriz lineal (2560 × 2560) aplicada al estado oculto de la ultima capa y proyectada por el LM head congelado del modelo base |
| Parametros totales | 6.553.600 (matriz del adaptador; el modelo base google/gemma-4-E4B-it se suma aparte) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la hereda del modelo base Gemma 4 E4B-it) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; la cuantizacion aplicaria al modelo base) |
| Idiomas soportados | no disponible |
| Licencia | MIT (adaptador); el modelo base tiene su propia licencia y terminos de uso |
| Formato de pesos | safetensors (un unico tensor `weight` mas `config.json`) |

## Arquitectura y entrenamiento

El adaptador no es un transformer: es un estimador de funcion Q para decodificacion. Concretamente, calcula Q̂(s, ·) = 1 − σ(W_LM · M · h), donde M es la matriz de 2560 × 2560 entrenada, h es el estado oculto de la ultima capa del modelo base y W_LM es el LM head congelado del propio Gemma 4 E4B-it. Con una sola pasada puntua todos los tokens candidatos. En cada paso, QFD elimina los tokens cuya probabilidad estimada de fallo supera un umbral calibrado y muestrea del resto en sus proporciones originales; si ninguno sobrevive, conserva el de mayor Q̂.

El entrenamiento usa rollouts del modelo base sobre los prompts de entrenamiento de DeepMath (8 por prompt; 2 por prompt en validacion), etiquetados segun el criterio de exito (equivalencia matematica de la respuesta final). El objetivo es entropia cruzada binaria entre el logit de cada token muestreado y la etiqueta de fallo de la generacion (media por generacion y luego por lote). Se optimiza un maximo de 30 epocas con tasa de aprendizaje 0,0001, 1000 pasos de warm-up, lote de 8 generaciones, early stopping con paciencia 3 y semilla 0. La calibracion se hace por cuantil conformal de la probabilidad maxima de fallo sobre 286 generaciones de validacion exitosas (de 398), con un AUC de validacion de 0,724 para predecir fallo.

La configuracion de muestreo forma parte de la politica base y los umbrales estan calibrados para ella: temperatura 1, top-k 64, top-p 0,95 y razonamiento activado.

## Capacidades

- Filtrado de decodificacion orientado a exito en razonamiento matematico (tarea DeepMath), con niveles α de 0,05 a 0,85.
- Estimacion de probabilidad de fallo por token en una sola pasada sobre el estado oculto.
- Preservacion parcial del comportamiento del modelo base: a α = 0,05 retiene el 97,2 % de los exitos base; a α = 0,85, el 27,2 %.
- Integracion con la libreria value-steer mediante las clases QHead, make_engine y generate.
- Trazabilidad de la decodificacion: el campo `forked` indica si la generacion difiere de la del modelo base bajo las mismas semillas.
- No aporta capacidades propias de generacion, tool calling, agentes, vision ni audio; todas dependen del modelo base.
- Soporte multilingue: no disponible.

## Casos de uso

- Evaluacion de razonamiento matematico: aplicar QFD sobre Gemma 4 E4B-it en bancos de problemas de matematicas para medir la ganancia de tasa de exito respecto al modelo base (0,692 de referencia) a distintos niveles α.
- Investigacion en decodificacion controlada: comparar el efecto de QFD frente a ajuste fino clasico o RLHF, ya que el adaptador no altera los pesos y permite alternar entre modelo base y filtrado en el mismo pipeline.
- Generacion de soluciones paso a paso en produccion educativa: forzar la politica hacia respuestas verificables matematicamente en un tutor automatico, aceptando el coste de retener solo una fraccion de los exitos base segun el nivel elegido.
- Analisis de calibracion y conformal prediction: usar los umbrales por nivel α como estudio de caso de garantias de cobertura en decodificacion, con el AUC de validacion de 0,724 como referencia.
- Reproducibilidad de experimentos: el formato safetensors con un unico tensor y `config.json` facilita integrar el adaptador en pipelines de evaluacion automatizados con semillas fijas.
- Filtrado selectivo en entornos de bajo riesgo: en tareas donde un fallo matematico es costoso pero no critico, elegir α alto (0,65-0,85) para maximizar la tasa de exito a costa de desviarse mas del modelo base.

## Benchmarks y rendimiento

Resultados del paper para esta tarea y modelo (tasa de exito del modelo base: 0,692). No se han publicado otros benchmarks en la informacion disponible.

| α | Umbral de fallo | c sobre Q̂ | Tasa de exito QFD | Ganancia sobre base | Fraccion de exitos base retenidos |
|---|---|---|---|---|---|
| 0,05 | 0,994137 | 0,005863 | 0,693 | +0,001 | 0,972 |
| 0,25 | 0,977745 | 0,022255 | 0,702 | +0,010 | 0,848 |
| 0,45 | 0,953163 | 0,046837 | 0,706 | +0,014 | 0,675 |
| 0,65 | 0,903292 | 0,096708 | 0,712 | +0,020 | 0,448 |
| 0,85 | 0,813288 | 0,186712 | 0,727 | +0,035 | 0,272 |

## Requisitos de hardware

- El adaptador en si ocupa 6,5 M de parametros (unos 26 MB en fp32), por lo que no condiciona la VRAM.
- La VRAM real la determina el modelo base Gemma 4 E4B-it: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; depende del modelo base.
- Viabilidad en GPU de consumo: no disponible para el modelo base; el adaptador no anade requisitos.
- Despliegue: la libreria value-steer (QHead, make_engine, generate); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; QFD anade una proyeccion matricial de 2560 × 2560 por paso de decodificacion.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QFD Q-head DeepMath × Gemma 4 E4B | Adaptador de decodificacion | 6,5 M (matriz) | hereda del base | 0,693-0,727 de exito en DeepMath | MIT | Hugging Face |
| google/gemma-4-E4B-it (sin QFD) | LLM base | no disponible | no disponible | 0,692 de exito en DeepMath | propia de Gemma | Hugging Face |
| Ajuste fino clasico del modelo base | LLM modificado | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores QFD comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere google/gemma-4-E4B-it (revision ee0ef6023621) y la libreria value-steer para funcionar.
- Los umbrales estan calibrados para una configuracion de muestreo concreta (temperatura 1, top-k 64, top-p 0,95, razonamiento activado); usarlos con otra configuracion invalida las garantias.
- La ganancia de exito es modesta (de +0,001 a +0,035) y siempre a costa de retener menos exitos del modelo base (hasta el 27,2 % a α = 0,85).
- La calibracion se basa en 286 generaciones de validacion exitosas; el AUC de validacion de 0,724 indica capacidad predictiva limitada.
- Especifico de la tarea DeepMath: no se documenta transferencia a otros dominios ni idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el criterio de exito solo cubre equivalencia matematica de la respuesta final.
- Sesgos conocidos: no disponible.
- Licencia MIT para la matriz, pero el uso comercial queda sujeto a la licencia y terminos de Gemma 4 E4B-it.
- Modelo con muy poca adopcion (70 descargas, 0 likes) y sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/HenDav/qfd-q-deepmath-gemma-4-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Paper (arXiv): https://arxiv.org/abs/2612.11172
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2612.11172
- Blog post: https://hendavidov.com/qfd/
- Libreria value-steer: https://github.com/HenDav/value-steer
- Repositorio de experimentos del paper: https://github.com/HenDav/qfd
