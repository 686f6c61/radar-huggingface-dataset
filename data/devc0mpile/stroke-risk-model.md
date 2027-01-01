# devc0mpile/stroke-risk-model

## Resumen

El modelo `devc0mpile/stroke-risk-model` es un clasificador tabular de regresion logistica entrenado con scikit-learn para predecir el riesgo de ictus (stroke) a partir de datos de pacientes. Lo desarrolla el usuario `devc0mpile` como proyecto del curso AI Engineering (DVAE26) de la Karlstad University, con fines exclusivamente docentes y sin validacion clinica. El modelo clasifica en dos clases (ictus / no ictus) y se distribuye como un paquete `joblib` serializado que contiene el pipeline completo de preprocesado y el estimador final.

El problema que aborda es la deteccion temprana de riesgo de ictus usando variables tabulares basicas (edad, BMI, glucosa, factores de riesgo), ilustrando un flujo de trabajo de machine learning guiado por la calidad de los datos. No es un modelo generativo ni de lenguaje: es un clasificador clasico que requiere ingenieria de caracteristicas previa por parte del usuario. Su relevancia es puramente pedagogica, como ejemplo reproducible de un pipeline sklearn extremo a extremo publicado en Hugging Face con su umbral de decision documentado.

El modelo no tiene parametros neuronales ni longitud de contexto: su "tamano" es el de un objeto sklearn serializado. La informacion disponible no reporta numero de parametros del estimador ni metadatos sobre idiomas, ya que no procesa texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn) sobre pipeline de preprocesado tabular |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica; modelo tabular) |
| Tipos de cuantizacion | no disponible (no aplica; no es un modelo neuronal) |
| Idiomas soportados | no disponible (no aplica; entrada tabular) |
| Licencia | MIT |
| Formato de pesos | joblib (paquete con claves `pipeline`, `threshold`, `bmi_median`) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica con `class_weight="balanced"` integrada en un pipeline de scikit-learn. El preprocesado aplica limpieza basada en reglas, una particion estratificada 80/20, imputacion de BMI con la mediana calculada solo sobre el conjunto de entrenamiento (con flag de valor faltante), ingenieria de caracteristicas (banda de edad, categoria de BMI y glucosa, recuento de factores de riesgo, logaritmo de glucosa), estandarizacion de variables numericas y codificacion one-hot de las categoricas. El umbral de decision se fijo en 0,734 mediante validacion cruzada sobre el conjunto de entrenamiento, un valor claramente orientado a priorizar recall frente a precision en un problema con fuerte desbalance de clases.

Los datos provienen del dataset publico de Kaggle "Stroke Prediction Dataset" (fedesoriano), con 5110 pacientes y una prevalencia de ictus del 4,9%. La informacion disponible no detalla el numero de epochs ni procesos de regularizacion adicionales mas alla del estimador sklearn; tampoco indica uso de tecnicas de reequilibrio mas alla de `class_weight`. No hay RLHF, DPO ni decodificacion especulativa: no aplica a un clasificador tabular.

## Capacidades

- Clasificacion binaria tabular (ictus / no ictus) a partir de variables de paciente.
- Preprocesado integrado en el pipeline: imputacion de BMI, estandarizacion y one-hot.
- Requiere que el usuario construya las caracteristicas derivadas (banda de edad, categoria de BMI, categoria de glucosa, recuento de factores de riesgo, log glucosa) antes de invocar el modelo.
- Devuelve una puntuacion que debe compararse contra el umbral 0,734 para obtener la clase final.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.
- No es un modelo de generacion de texto ni de lenguaje natural.

## Casos de uso

- Docencia de ML aplicado: ejemplo reproducible de pipeline extremo a extremo con scikit-learn, particion estratificada y eleccion de umbral documentada, util en asignaturas de AI Engineering.
- Ejercicio de evaluacion con metricas apropiadas para clases desbalanceadas: practicar PR-AUC, recall, precision y curvas ROC en un caso con 4,9% de positivos.
- Ilustracion de fuga de datos: el modelo demuestra por que la mediana de BMI debe calcularse solo sobre el entrenamiento; sirve como caso de estudio de data leakage.
- Demostracion de trade-off precision/recall: el umbral fijado en 0,734 permite explicar como subir el umbral reduce falsos positivos a costa de recall.
- Prototipado de API de inferencia tabular: el paquete `joblib` puede servirse desde un endpoint minimo (FastAPI, Flask) para ensenar despliegue de modelos sklearn en Hugging Face Spaces.
- Base para trabajos de comparacion de modelos tabulares: aplicar regresion logistica frente a gradient boosting sobre el mismo dataset para discutir cuando un modelo simple es suficiente.
- Reproduccion de investigacion: estudio del dataset de Kaggle y de la literatura asociada sobre prediccion de ictus a partir de variables demograficas y clinicas basicas.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test (1022 pacientes, 50 ictus):

| Metrica | Valor |
|---|---|
| Recall | 0,54 |
| Precision | 0,20 |
| PR-AUC | 0,23 |
| ROC-AUC | 0,83 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Las metricas indicadas son las unicas reportadas y proceden de la propia model card.

## Requisitos de hardware

- VRAM estimada: 0 GB. Es un objeto `joblib` de un modelo sklearn; el repositorio ocupa 0,0 GB segun la informacion de Hugging Face.
- GPU recomendadas: ninguna. La inferencia corre en CPU sin necesidad de aceleracion.
- Cabe en cualquier maquina: portatil, contenedor, incluso entornos con recursos muy limitados.
- Opciones de despliegue: carga directa con `joblib.load` (o `hf_hub_download` + `joblib.load`), exposicion via FastAPI/Flask, ejecucion en Hugging Face Spaces. vLLM, llama.cpp, Ollama y TGI no aplican a un estimador sklearn.
- Latencia y throughput: no se reportan mediciones en la informacion disponible. Por la naturaleza del estimador (regresion logistica sobre un numero reducido de caracteristicas), la inferencia por muestra es del orden de microsegundos a milisegundos en CPU, pero no se ha medido de forma publicada.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos publicados directamente comparables (clasificadores de riesgo de ictus en Hugging Face con scikit-learn). Se incluye una comparativa generica frente a alternativas tipicas del mismo problema y dataset:

| Modelo | Tipo | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|
| stroke-risk-model (este) | Regresion logistica sklearn | Kaggle Stroke Prediction (5110 pacientes) | MIT | Hugging Face |
| Gradient boosting (XGBoost/LightGBM) | Arboles ensamblados | Mismo dataset de Kaggle | depende de implementacion (MIT/Apache) | Repositorios publicos |
| Random Forest (sklearn) | Arboles ensamblados | Mismo dataset de Kaggle | BSD-3-Clause | scikit-learn |
| Modelos clinicos propietarios de riesgo cardiovascular | Modelos de riesgo validados | Cohortes clinicas | propietaria | No disponibles libremente |

La informacion disponible no permite comparar metricas numericas de estos modelos frente al modelo analizado.

## Limitaciones y advertencias

- No apto para uso clinico: la propia model card declara explicitamente "Not for clinical use" y que cualquier decision medica real esta fuera de alcance.
- Precision muy baja (0,20): aproximadamente 4 de cada 5 alertas positivas son falsos positivos. No debe usarse como cribado automatizado.
- Recall moderado (0,54): detecta alrededor de la mitad de los ictus en el conjunto de test.
- Metricas ruidosas: el conjunto de test contiene solo 50 ictus sobre 1022 pacientes, por lo que las estimaciones tienen una alta varianza.
- Puntuaciones no calibradas: segun la model card, los scores no equivalen a probabilidades calibradas, lo que impide interpretarlos directamente como riesgo probabilistico.
- Dataset pequeno (5110 pacientes), con pocas variables y origen desconocido; puede no generalizar a otras poblaciones.
- Sesgos potenciales: variables como edad, BMI y glucosa pueden correlacionar con grupos demograficos concretos; no se reporta analisis de equidad ni de sesgo por subgrupos.
- Requiere ingenieria de caracteristicas previa: el paquete espera las columnas derivadas (banda de edad, categoria de BMI, categoria de glucosa, recuento de factores de riesgo, log glucosa) generadas segun `features.py` del Space.
- Restricciones de licencia: la licencia MIT cubre el modelo, pero el dataset de Kaggle tiene su propia licencia que debe consultarse en la pagina de Kaggle.
- Sin mantenimiento: proyecto de curso con 0 descargas y 0 likes en el momento de la publicacion; no hay garantias de soporte ni actualizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/devc0mpile/stroke-risk-model
- Kaggle Stroke Prediction Dataset (fedesoriano): la model card remite a la pagina de Kaggle; el enlace exacto no se ha incluido en la informacion disponible.
- Space con `features.py`: la model card lo menciona pero no se proporciona URL en la informacion disponible.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
