# HENNY6767/employee-promotion-model

## Resumen

El modelo `HENNY6767/employee-promotion-model` es un clasificador binario tabular desarrollado por el usuario HENNY6767 para predecir la elegibilidad de promoción interna de empleados en el contexto de recursos humanos. Se trata de un modelo de aprendizaje automatico clasico basado en Random Forest, entrenado con scikit-learn y distribuido en formato joblib, que resuelve el problema de cribado objetivo de candidatos a promocion frente a la subjetividad de la evaluacion manual.

El modelo se entrena sobre un conjunto de datos de 54.808 empleados con 13 caracteristicas originales que, tras codificacion, se expanden a 51 columnas. La variable objetivo (`is_promoted`) presenta un fuerte desequilibrio, con solo un 8,52% de casos positivos. El modelo final aplica ponderacion de clases balanceada para priorizar el recall de la clase positiva, aceptando una caida de precision a cambio de reducir los falsos negativos.

Es relevante como ejemplo de aplicacion de machine learning clasico a un dominio sensible como la gestion de talento, con documentacion transparente de metricas y limitaciones. No es un modelo de lenguaje ni un transformer: es un artefacto de scikit-learn empaquetado para inferencia tabular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) |
| Parametros totales | no disponible (no aplica; modelo de arboles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada tabular de 51 columnas) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | indonesio (id) |
| Licencia | MIT |
| Formato de pesos | joblib (modelo, scaler y feature_names empaquetados) |

## Arquitectura y entrenamiento

El modelo es un clasificador Random Forest de scikit-learn (version 1.6.1) entrenado sobre el Employee Promotion Dataset, con 54.808 filas y 13 caracteristicas originales que pasan a 51 columnas tras codificacion. El preprocesamiento incluye estandarizacion con `StandardScaler` de las variables numericas (`no_of_trainings`, `age`, `previous_year_rating`, `length_of_service`, `avg_training_score`), imputacion por mediana y media en las variables con valores faltantes, mapeo ordinal de `education` (1 a 3) y one-hot encoding de las variables nominales (`department`, `region`, `gender`, `recruitment_channel`).

El entrenamiento incluye una fase de hyperparameter tuning orientada a la clase positiva mediante `class_weight='balanced'`. El dataset presenta un desequilibrio severo (8,52% positivos frente a 91,48% negativos), lo que condiciona toda la estrategia de evaluacion. La evaluacion se realizo sobre un test set reservado y tocado una sola vez al final del proyecto. No se documenta el uso de tecnicas de validacion cruzada, ni el numero de arboles, profundidad u otros hiperparametros concretos del Random Forest final.

## Capacidades

- Clasificacion binaria tabular: predice si un empleado es elegible (`is_promoted = 1`) o no (`is_promoted = 0`) para promocion.
- Salida de probabilidad calibrada mediante `predict_proba`, util para priorizar candidatos por umbral.
- Procesamiento de caracteristicas numericas y categoricas mixtas tras un pipeline de preprocesamiento fijo (scaler, imputacion, one-hot encoding).
- Inferencia sobre registros individuales o lotes mediante pandas DataFrame.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de generacion de texto: es un modelo puramente predictivo tabular.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Cribado inicial de candidatos a promocion: el modelo actua como filtro previo para priorizar que empleados revisar primero, reduciendo el volumen de evaluaciones manuales en departamentos con muchos empleados.
- Priorizacion de talento con recall alto: gracias a la ponderacion balanceada, el modelo identifica un mayor porcentaje de empleados promocionables (recall del 46,90%), lo que ayuda a evitar que talento valioso pase desapercibido en la primera fase.
- Analisis de brechas en procesos de RR. HH.: comparando las predicciones con las promociones reales se pueden detectar sesgos o criterios inconsistentes en el proceso historico de la organizacion.
- Simulacion de escenarios de promocion: modificando variables como `avg_training_score` o `previous_year_rating` se puede estimar como cambia la probabilidad de promocion de un empleado, util para planes de desarrollo individual.
- Integracion en dashboards de people analytics: el modelo se puede servir como endpoint batch sobre la plantilla completa para generar un ranking de elegibilidad actualizado periodicamente.
- Auditoria de equidad: al incluir `gender` y `region` como variables, se puede analizar si las predicciones muestran disparidades entre grupos, como paso previo a un analisis de fairness mas profundo.
- Formacion de managers: usar las probabilidades del modelo como material de discusion sobre que factores historicos correlacionan con la promocion, sin que ello sustituya el juicio humano.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el test set:

| Metrica | Baseline (RF sin tuning) | Modelo final (con tuning) |
|---|---|---|
| Accuracy global | 93,13% | 87,30% |
| F1-score (clase 1) | 39,23% | 38,62% |
| Recall (clase 1) | 26,02% | 46,90% |
| Precision (clase 1) | 79,67% | 32,83% |
| Recall (clase 0) | 99,38% | 91,06% |

El ajuste de hiperparametros prioriza el recall de la clase positiva (sube del 26,02% al 46,90%) a costa de la precision (cae del 79,67% al 32,83%) y del accuracy global. El F1 de la clase positiva se mantiene practicamente igual (39,23% frente a 38,62%). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no necesaria. Cualquier CPU moderna puede realizar inferencia en milisegundos por registro.
- Memoria RAM: no disponible el dato exacto; un Random Forest sobre 51 caracteristicas y 54.808 filas ocupa tipicamente decenas o pocos cientos de MB en memoria.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y entornos serverless.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio REST con FastAPI o Flask, o integracion en pipelines de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo, se espera inferencia por debajo de milisegundos por muestra en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de clasificacion tabular para promocion de empleados, ni referencias a alternativas como XGBoost, LightGBM o regresion logistica sobre el mismo dataset.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena con datos historicos de una organizacion concreta; puede reproducir sesgos de genero, region o departamento presentes en promociones pasadas. La variable `gender` se incluye como feature, lo que exige auditoria de fairness antes de cualquier uso real.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero el modelo puede producir predicciones con alta confianza sobre empleados fuera de la distribucion de entrenamiento.
- Limitacion de contexto: no aplica; la entrada es un vector fijo de 51 caracteristicas. Cualquier feature nueva requiere reentrenamiento.
- Limitacion de idioma: el modelo esta documentado en indonesio y entrenado sobre datos de una organizacion de ese contexto; no se ha validado en otros paises ni culturas laborales.
- Recall imperfecto: el modelo final sigue dejando escapar aproximadamente el 53,10% de los empleados que deberian promocionarse (falsos negativos), por lo que no debe usarse como decisor unico.
- Precision baja en la clase positiva (32,83%): cerca de dos de cada tres predicciones positivas son falsos positivos, lo que limita su uso como filtro automatico sin revision humana.
- Ausencia de relacion causal: las correlaciones aprendidas (por ejemplo, el peso del `avg_training_score`) no implican causalidad sobre el desempeno futuro.
- Dependencia de variables cuantitativas: no mide liderazgo, inteligencia emocional, comunicacion interpersonal ni integridad, factores clave en una promocion.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion externa ni de uso en produccion por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HENNY6767/employee-promotion-model
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
