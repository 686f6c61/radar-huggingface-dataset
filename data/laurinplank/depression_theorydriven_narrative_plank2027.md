# laurinplank/depression_theorydriven_narrative_plank2027

## Resumen

`depression_theorydriven_narrative_plank2027` es un modelo de evaluación basada en lenguaje (Language-Based Assessment Model, L-BAM) desarrollado por laurinplank que mide sintomas de depresion a partir de narrativas escritas. No se trata de un modelo generativo ni de un transformer entrenado de forma convencional: es un artefacto de representacion de constructo contextualizada (Contextualized Construct Representation, CCR) que se aplica sobre los embeddings de frase del modelo `deepset-mxbai-embed-de-large-v1` de mixedbread-ai.

El modelo materializa los items del inventario BDI-II (Beck Depression Inventory-II) como vectores en el espacio de embeddings del sentence transformer subyacente, de modo que la similitud coseno entre la representacion de un texto y cada vector CCR permite puntuar la presencia de sintomas depresivos. Esta validado para textos en ingles y aleman.

Su relevancia es metodologica: propone una via de evaluacion psicologica interpretable y ligera (el repositorio ocupa 0,0 GB y solo contiene ficheros `.npy` con las representaciones) frente a aproximaciones opacas basadas en LLM generativos. Es un recurso de investigacion, no un producto clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Representacion de constructo contextualizada (CCR) sobre embeddings de frase; depende de `deepset-mxbai-embed-de-large-v1` |
| Parametros totales | no disponible (el repositorio contiene solo matrices `.npy`, no pesos de un transformer propio) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del sentence transformer subyacente, no declarada) |
| Tipos de cuantizacion | no disponible (no aplica a matrices `.npy` de similitud) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.npy` (NumPy); requiere `CCR_en.npy` o `CCR_de.npy` |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El modelo no entrena un transformer desde cero ni ajusta el sentence encoder. Su nucleo es un conjunto de vectores CCR (uno por item del BDI-II) calculados en el espacio de embeddings de `deepset-mxbai-embed-de-large-v1`. La puntuacion se obtiene mediante similitud coseno entre el embedding de un texto de entrada y la matriz CCR correspondiente al idioma. El enfoque se denomina "theory-driven" porque las representaciones se derivan de la teoria psicometrica del BDI-II en lugar de aprender un clasificador supervisado opaco.

La informacion disponible no detalla el numero de tokens, la composicion del corpus de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de artefacto). Tampoco se especifica el procedimiento exacto de construccion de los vectores CCR mas alla de su anclaje en los items del BDI-II y en el sentence encoder mencionado.

## Capacidades

- Puntuacion de sintomas depresivos a partir de narrativas escritas mediante similitud coseno con representaciones CCR.
- Evaluacion bilingue: ingles y aleman, con matrices CCR separadas (`CCR_en.npy`, `CCR_de.npy`).
- Mapeo interpretable a los items del BDI-II (inventario de 21 items), lo que facilita la trazabilidad psicometrica.
- Integracion sencilla en pipelines de Python via `sentence-transformers`, `huggingface_hub` y `scikit-learn`.
- No soporta tool calling, function calling, razonamiento multi-paso ni generacion de texto: no es un modelo generativo.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Investigacion en psicologia clinica computacional: puntuar corpus de narrativas recogidas en estudios para correlacionar sintomas depresivos con variables cognitivas, usando las similitudes CCR como medida cuantitativa.
- Triaje preliminar en plataformas de bienestar: aplicar la puntuacion CCR sobre textos voluntarios para detectar senales de riesgo y derivar a revision humana, sin sustituir la evaluacion clinica.
- Analisis longitudinal de diarios personales: procesar entradas de diario en ingles o aleman a lo largo del tiempo y observar la evolucion de la similitud con items BDI-II.
- Validacion cruzada de instrumentos psicometricos: comparar las puntuaciones CCR con administraciones del BDI-II para estudiar validez convergente.
- Monitorizacion en foros y comunidades de salud mental: agregar senales a nivel de cohorte (nunca individual sin consentimiento) para estudios epidemiologicos.
- Reproducibilidad metodologica: servir como baseline ligero y transparente frente a clasificadores LLM en articulos que comparen enfoques de evaluacion psicologica.
- Docencia en NLP clinico: ejemplo didactico de representacion de constructo sobre embeddings de frase con muy bajo coste computacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: la matriz CCR es minima; el coste real proviene del sentence encoder `deepset-mxbai-embed-de-large-v1`, que puede ejecutarse en CPU sin problema para volumenes moderados.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060 o superior) es suficiente; tambien es viable en CPU para lotes pequenos.
- Cabe en GPU consumer: si, con amplio margen, dado que el modelo efectivo es un sentence encoder de tamano estandar.
- Opciones de despliegue: `sentence-transformers` en Python, con posibilidad de exportar el encoder a ONNX o usar `text-embeddings-inference` para servir embeddings; las matrices `.npy` se cargan con NumPy directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| depression_theorydriven_narrative_plank2027 | CCR sobre embeddings de frase | en, de | CC-BY-4.0 | Hugging Face |
| Clasificadores supervisados de depresion basados en BERT | Fine-tuning discriminativo | normalmente en | variable | Hugging Face |
| Evaluacion con LLM generativo (zero-shot) | Prompting sobre LLM | multilingue | variable | APIs o pesos abiertos |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un instrumento diagnostico: las puntuaciones de similitud coseno no equivalen a una evaluacion clinica del BDI-II ni deben usarse para decisiones medicas sin supervision profesional.
- Solo cubre ingles y aleman; el rendimiento fuera de estos idiomas no esta documentado.
- Depende criticamente del sentence encoder subyacente (`deepset-mxbai-embed-de-large-v1`); cambios en ese modelo alterarian las puntuaciones.
- Riesgo de sesgo: los textos de entrenamiento implicito del encoder pueden introducir sesgos demograficos, culturales o de genero en las representaciones.
- Riesgo de falsos positivos y negativos en textos ironicos, muy breves o fuera de dominio.
- El repositorio no contiene pesos de un transformer propio; quien lo despliegue debe descargar tambien el sentence encoder, lo que anade dependencia externa.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no exime de las obligaciones eticas y legales del tratamiento de datos de salud.
- No se han publicado benchmarks ni validaciones independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laurinplank/depression_theorydriven_narrative_plank2027
- Sentence encoder base: https://huggingface.co/mixedbread-ai/deepset-mxbai-embed-de-large-v1
- Documentacion de sentence-transformers: https://www.sbert.net/
- Referencia del BDI-II (editorial Pearson): https://www.pearsonassessments.com/
