# hoangnam12332/heart-disease-logreg

## Resumen

`hoangnam12332/heart-disease-logreg` es un pipeline de scikit-learn para clasificación tabular binaria que estima el riesgo de enfermedad cardíaca a partir de variables clínicas. Lo publica el usuario de Hugging Face hoangnam12332 y se apoya en el subconjunto Cleveland (303 filas) del dataset UCI Heart Disease, con licencia MIT y etiqueta `educational`.

No es una red neuronal ni un modelo de lenguaje: es una regresión logística envuelta en un `Pipeline` que imputa valores ausentes, aplica one-hot encoding a variables categóricas (`cp`, `restecg`, `slope`, `thal`) y estandariza las continuas (`age`, `trestbps`, `chol`, `thalach`, `oldpeak`). Su relevancia es puramente didáctica: sirve como ejemplo reproducible de buenas prácticas (eliminación de duplicados antes del split, validación cruzada estratificada, selección de umbral fuera de muestra) en un caso de clasificación tabular pequeño.

El autor declara explícitamente que el modelo es solo para demostración educativa y que no debe usarse para diagnóstico, selección de tratamiento o cribado clínico. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn `Pipeline` con imputacion, one-hot encoding y estandarizacion) |
| Parametros totales | no disponible (coeficientes del modelo lineal, numero no publicado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, entrada de 13 variables clinicas del dataset Cleveland) |
| Tipos de cuantizacion | no disponible (no aplica; el artefacto es un pipeline de scikit-learn, no pesos de red neuronal) |
| Idiomas soportados | no disponibles (entrada tabular numerica/categorica, sin texto libre) |
| Licencia | MIT |
| Formato de pesos | artefacto de scikit-learn (serializacion tipo pickle/joblib del `Pipeline`); el repositorio ocupa 0.0 GB |

## Arquitectura y entrenamiento

Se trata de un modelo lineal de clasificacion binaria, una regresion logistica, encapsulada en un `Pipeline` de scikit-learn. El preprocesado incluido aplica imputacion de valores ausentes, one-hot encoding con gestion de categorias desconocidas para `cp`, `restecg`, `slope` y `thal`, y estandarizacion de `age`, `trestbps`, `chol`, `thalach` y `oldpeak`. Los hiperparametros se seleccionaron mediante validacion cruzada estratificada de cinco particiones sobre el conjunto de entrenamiento.

El entrenamiento usa el subconjunto Cleveland del UCI Heart Disease (303 filas). Los duplicados exactos se eliminaron antes de dividir en entrenamiento y test. La evaluacion se hizo sobre una particion estratificada 80/20 con 61 pacientes de test y `random_state=42`. El umbral por defecto (0.24, priorizando recall) se eligio a partir de predicciones out-of-fold generadas solo con datos de entrenamiento. No hay datos publicados sobre numero de tokens, composicion del dataset mas alla del origen UCI, ni sobre RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Clasificacion binaria tabular: predice presencia o ausencia de enfermedad cardíaca a partir de variables clinicas.
- Preprocesado integrado: imputacion de ausentes, one-hot encoding con manejo de categorias desconocidas y estandarizacion de variables continuas.
- Umbral configurable: el pipeline documenta dos umbrales de decision, 0.50 (equilibrado) y 0.24 (priorizando recall, con recall 1.000 en test).
- Explicabilidad: el autor publica coeficientes y odds ratios en los artefactos del proyecto de GitHub.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no aplica a un modelo tabular.
- Sin capacidades de vision, audio ni generacion de texto.

## Casos de uso

- Docencia y formacion en machine learning: el pipeline sirve como ejemplo completo de flujo de trabajo con scikit-learn (limpieza de duplicados, split estratificado, validacion cruzada y seleccion de umbral) sobre un dataset pequeno y bien conocido.
- Prototipado de pipelines tabulares: sirve de plantilla base para sustituir el estimador por otro clasificador manteniendo el mismo preprocesado documentado.
- Demostracion de seleccion de umbral sensible al recall: ilustra como bajar el umbral de 0.50 a 0.24 lleva el recall en test a 1.000 a costa de precision (0.737 frente a 0.833).
- Analisis de interpretabilidad de coeficientes: los odds ratios publicados permiten discutir el peso relativo de variables clinicas en un contexto educativo.
- Aplicacion web de demostracion: el autor enlaza una aplicacion web en el repositorio de GitHub para introducir valores clinicos y ver la probabilidad estimada.
- Benchmarking interno de comparacion de modelos: al ser un pipeline pequeno y reproducible, puede usarse como linea base frente a clasificadores mas complejos sobre el mismo dataset Cleveland.
- Evaluacion de robustez ante categorias desconocidas: el manejo de categorias no vistas en el one-hot encoding permite probar el comportamiento del pipeline con entradas fuera de distribucion en un entorno controlado.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la particion de test (61 pacientes, 80/20 estratificado, `random_state=42`):

| Umbral de test | ROC-AUC | PR-AUC | F1 | Recall | Precision | Accuracy |
|---|---|---|---|---|---|---|
| 0.50 | 0.959 | 0.955 | 0.862 | 0.893 | 0.833 | 0.869 |
| 0.24 (prioriza recall) | 0.959 | 0.955 | 0.848 | 1.000 | 0.737 | 0.836 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor advierte que estas metricas son especificas de este dataset historico pequeno y no constituyen estimaciones de rendimiento clinico.

## Requisitos de hardware

- Inferencia en CPU: un pipeline de regresion logistica con 303 filas de entrenamiento se ejecuta en cualquier CPU moderna, con latencia del orden de milisegundos por prediccion.
- VRAM: no requiere GPU; consumo de memoria despreciable (el repositorio ocupa 0.0 GB).
- GPU recomendadas: no aplica; no se necesita A100, H100 ni RTX 4090.
- Cabe en cualquier equipo de consumo, incluidos portatiles basicos y entornos sin acelerador.
- Opciones de despliegue: carga directa con scikit-learn (`joblib`/`pickle`), servicio HTTP propio, o integracion en aplicaciones Python; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza del modelo se espera un coste por prediccion muy bajo, dominado por el preprocesado del pipeline.

## Comparativa con modelos similares

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada. Como referencia genérica de categoria, cualquier clasificador tabular de scikit-learn (regresion logistica, random forest, gradient boosting) sobre el mismo dataset Cleveland seria directamente comparable en parametros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hoangnam12332/heart-disease-logreg` | no disponible (modelo lineal) | no aplica (tabular) | ROC-AUC 0.959 en test (61 pacientes) | MIT | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso educativo y de demostracion: el autor indica explicitamente que no es un dispositivo medico y que no debe emplearse para diagnostico, seleccion de tratamiento ni cribado clinico.
- Dataset muy pequeno e historico: 303 filas de origen UCI Cleveland y una particion de test de solo 61 pacientes; las metricas no son estimaciones de rendimiento clinico.
- Sesgos conocidos: no disponibles de forma explicita; el dataset procede de una poblacion clinica concreta y antigua, por lo que la generalizacion a otras poblaciones no esta documentada.
- Riesgo de alucinacion: no aplica en sentido estricto (modelo tabular), pero cualquier prediccion fuera de la distribucion de entrenamiento debe considerarse no fiable.
- Limitaciones de idioma y contexto: no aplica; la entrada es tabular y no admite texto libre.
- Restricciones de licencia: MIT permitiria uso comercial, pero la advertencia del autor contra uso clinico debe respetarse; el dataset UCI se distribuye bajo CC BY 4.0 y requiere atribucion.
- Caveat de produccion: el umbral 0.24 maximiza recall en un test pequeno y puede no generalizar; no hay informacion sobre calibracion probabilistica ni sobre monitorizacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangnam12332/heart-disease-logreg
- Dataset limpio en Hugging Face: https://huggingface.co/datasets/hoangnam12332/heart-disease-cleveland
- Codigo fuente y aplicacion web: https://github.com/NamNguyenHoangVn/heart-disease-logistic-regression
- Dataset original UCI Heart Disease (Cleveland): https://archive.ics.uci.edu/dataset/45/heart+disease
