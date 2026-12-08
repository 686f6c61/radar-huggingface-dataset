# Arxenarendra/jobbert-task3-match

## Resumen

JobBERT task3-match es un cross-encoder BERT afinado para evaluar el encaje entre una oferta de empleo y un curriculum vitae (CV). Lo desarrolla el usuario Arxenarendra en el contexto de un proyecto academico de la asignatura IF5153 NLP, grupo 6, y se apoya en el modelo base `jjzha/jobbert-base-cased`, un BERT especializado en dominio de empleo. El modelo resuelve una clasificacion de tres clases sobre el par (oferta, CV): sin encaje, encaje potencial y buen encaje.

La relevancia practica es limitada pero concreta: se trata de un componente de un sistema mayor de matching de empleo con tres tareas encadenadas (reconocimiento de entidades, clasificacion de perfil y puntuacion de encaje). Este repositorio corresponde a la tercera tarea y espera una entrada concreta y preprocesada, no texto libre. No es un modelo de proposito general ni un generador: es un clasificador de pares con 108 millones de parametros y un formato de entrada muy especifico que conviene respetar.

El modelo tiene 47 descargas, ningun like y fue creado en noviembre de 2026. Los resultados publicados son modestos y el propio autor advierte que las diferencias frente a variantes alternativas estan dentro del ruido estadistico, por lo que debe evaluarse con cautela antes de cualquier uso real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder) configurado como cross-encoder de pares; base `jjzha/jobbert-base-cased` |
| Parametros totales | 108.312.579 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 wordpieces (segmento A de oferta hasta 190, segmento B de CV hasta 319) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de texto en 3 clases (0 = sin encaje, 1 = encaje potencial, 2 = buen encaje) |
| Tamano del repositorio | 0,9 GB |
| Modelo base | `jjzha/jobbert-base-cased` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT con atencion completa entre los dos segmentos de entrada. La oferta de empleo se coloca en el segmento A, con un maximo de 190 wordpieces, y el CV en el segmento B, con un maximo de 319. La entrada no es texto crudo: el segmento A combina entidades extraidas por un modelo NER de la tarea 1 con el texto de la oferta, y el segmento B antepone campos de perfil (field, sub-field, level) generados por un clasificador JobBERT de la tarea 2, seguidos de las entidades del CV y su texto. Sobre la representacion del token de clasificacion se aplica una cabeza de tres clases.

El entrenamiento se realizo sobre el dataset `0xnbk/resume-ats-score-v1-en`, con 6.374 pares, 778 CV unicos y 320 ofertas unicas, divididos por oferta con semilla 42 en proporcion aproximada 80/10/10. Se uso una tasa de aprendizaje de 2e-5 seleccionada en validacion, tamano de lote 16, hasta 4 epocas con parada temprana y precision fp16. No se documenta RLHF, DPO ni ninguna innovacion arquitectonica adicional. Existe una version anterior de los pesos, entrenada con perfiles de un modelo de tarea 2 distinto, disponible en la etiqueta `v3-baseline-profiles`.

## Capacidades

- Clasificacion de encaje entre oferta y CV en tres niveles discretos (sin encaje, encaje potencial, buen encaje).
- Puntuacion de pares individuales mediante la funcion `score_match` del modulo `task3_match/api.py`.
- Ordenacion de candidatos para una oferta mediante la funcion `rank` del mismo modulo.
- Consumo de entidades y campos de perfil precalculados por los modelos de las tareas 1 y 2 del sistema.
- Procesamiento de texto en ingles exclusivamente.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- No es un modelo generativo: no produce texto libre.

## Casos de uso

- Filtrado inicial de candidaturas en un portal de empleo: dado un par (oferta, CV) preprocesado, el modelo asigna una de las tres clases y permite descartar rapidamente los pares sin encaje antes de una revision humana.
- Ordenacion de candidatos para una oferta concreta: usando la funcion `rank`, se puntuan todos los CV disponibles y se ordenan por probabilidad de buen encaje, lo que facilita priorizar la revision manual.
- Enriquecimiento de un pipeline ATS existente: el modelo se integra como una etapa mas del sistema de tres tareas, consumiendo las entidades y perfiles ya calculados por los modelos anteriores.
- Evaluacion comparativa de variantes de preprocesado: al ser un cross-encoder sensible al formato de entrada, sirve para medir como afectan distintos esquemas de entidades y campos de perfil al rendimiento de la clasificacion.
- Investigacion academica sobre matching de empleo: el repositorio incluye resultados por semilla e intervalos de confianza bootstrap, lo que permite reproducir y contrastar experimentos sobre el dataset de referencia.
- Prototipado de sistemas de recomendacion de empleo: como componente de un sistema mayor, aporta una senal de encaje supervisada que puede combinarse con otras heuristicas o modelos de ranking.
- Analisis de sesgo en seleccion: al clasificar pares con atributos de CV controlados, permite estudiar si el modelo penaliza sistematicamente determinados perfiles, siempre con las cautelas de un modelo pequeno y de dominio limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (semilla 42, 26 ofertas, ejecucion unica):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,379 |
| ROC-AUC | 0,635 |
| MAE | 20,2 |
| NDCG@5 | 0,636 |
| MRR | 0,792 |

Variacion entre semillas de particion (42, 43, 44) en Macro-F1: 0,379 / 0,370 / 0,414, con media 0,388 y desviacion tipica 0,023. La variante de texto crudo obtiene 0,353 y la linea base SBERT 0,321 en la semilla 42. La version anterior de los pesos (etiqueta `v3-baseline-profiles`) alcanza 0,481 en la semilla 42, pero 0,450 y 0,386 en las semillas 43 y 44. No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,25 GB para los pesos (108 millones de parametros) mas memoria para activaciones y el lote; en la practica, menos de 2 GB para lotes pequenos.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para volumentes bajos.
- GPU recomendadas para produccion: T4, L4, A10G o A100 para lotes grandes; el modelo no requiere GPU de gama alta.
- Opciones de despliegue: Hugging Face Transformers con `AutoModelForSequenceClassification`, Text Generation Inference no aplica por ser un clasificador, y vLLM no es la via natural para este tipo de tarea. Se puede servir con FastAPI o con un pipeline de clasificacion estandar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al tratarse de un BERT base, la latencia por par en GPU moderna es del orden de milisegundos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arxenarendra/jobbert-task3-match | 108 M | 512 wordpieces | Clasificacion de encaje oferta-CV (3 clases) | no disponible | Hugging Face |
| jjzha/jobbert-base-cased | no disponible | 512 wordpieces | Modelo base de dominio de empleo (MLM) | no disponible | Hugging Face |
| SBERT (linea base del proyecto) | no disponible | no disponible | Similitud semantica de pares | no disponible | no disponible |

La comparacion con la linea base SBERT se limita al dato de Macro-F1 en la semilla 42 (0,321 frente a 0,379), que el propio autor califica como diferencia dentro del ruido. No se dispone de datos suficientes para comparar con otros cross-encoders de matching de empleo.

## Limitaciones y advertencias

- Las etiquetas del dataset son derivadas de bandas de puntuacion ATS y su origen no esta documentado; la puntuacion ATS no es un juicio independiente de un reclutador.
- Entre el 95 % y el 97 % de los pares de test reutilizan un CV que tambien aparece en entrenamiento; una linea base que adivina el nivel solo a partir del CV alcanza Macro-F1 de 0,37 a 0,41, por lo que conviene priorizar metricas de ranking por oferta.
- El conjunto de test es pequeno (26 ofertas) y los resultados varian varios puntos entre semillas; no deben interpretarse como una jerarquia fiable entre variantes.
- Las entidades extraidas por la tarea 1 pueden contener palabras concatenadas procedentes del texto ATS, lo que degrada la entrada del modelo.
- El modelo solo procesa ingles y espera un formato de entrada muy especifico; usarlo con texto crudo o con otro esquema de preprocesado invalida los resultados publicados.
- No se han verificado las licencias del modelo base ni del dataset; es imprescindible comprobarlas antes de cualquier reutilizacion, especialmente comercial.
- Riesgo de alucinacion no aplica en sentido estricto por ser un clasificador, pero si existe riesgo de calibracion deficiente y de falsos positivos en la clase de buen encaje.
- No es un modelo generativo ni agentico; no debe emplearse para tareas fuera de la clasificacion de pares oferta-CV.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arxenarendra/jobbert-task3-match
- Modelo base: https://huggingface.co/jjzha/jobbert-base-cased
- Repositorio del proyecto: https://github.com/Ferdin-Arsenic/Job_Matching_System-NLP-
- Dataset de entrenamiento: https://huggingface.co/datasets/0xnbk/resume-ats-score-v1-en
