# caueeb/titanic-survival-logistic-regression

## Resumen

`titanic-survival-logistic-regression` es un pipeline de clasificacion binaria construido con scikit-learn que predice la supervivencia de pasajeros del Titanic a partir de atributos tabulares. Lo desarrolla Cauê Buzolin como proyecto educativo y baseline para la competicion de Kaggle "Titanic — Machine Learning from Disaster". No es un modelo de lenguaje ni una red neuronal: es una regresion logistica serializada con `joblib` que se carga mediante la libreria `sklearn`.

El modelo resuelve un problema de clasificacion tabular de baja dimensionalidad: recibe 11 caracteristicas derivadas (clase, edad, tarifa, tamano de familia, titulo extraido del nombre, etc.) y devuelve una probabilidad de supervivencia entre 0 y 1. Su relevancia es exclusivamente didactica: sirve como referencia reproducible de ingenieria de caracteristicas, imputacion, estandarizacion y validacion cruzada en un conjunto de datos de 891 filas etiquetadas.

El artefacto ocupa practicamente 0 GB, se ejecuta en CPU y no requiere GPU ni infraestructura de inferencia especializada. Fue creado con scikit-learn 1.9.1, version que debe respetarse para cargar el `joblib` sin incompatibilidades de serializacion. La model card advierte explicitamente que no debe usarse para decisiones sobre personas en ambititos de seguridad, viajes o seguros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica dentro de un `Pipeline` de scikit-learn (imputacion + estandarizacion/one-hot + clasificador) |
| Parametros totales | no disponible (no se declara el numero de coeficientes; depende de las 11 features tras el one-hot encoding) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 11 features, no secuencial) |
| Tipos de cuantizacion | no disponible (no aplica; el artefacto es un `joblib`/pickle) |
| Idiomas soportados | en (etiquetas y valores categoricos en ingles: `Sex`, `Embarked`, titulos como `Mr`, `Mrs`) |
| Licencia | MIT |
| Formato de pesos | `logistic_regression_titanic.joblib` (serializacion joblib/pickle de scikit-learn 1.9.1) |

## Arquitectura y entrenamiento

El modelo es una regresion logistica con `max_iter=1000` integrada en un `Pipeline` que encadena el preprocesamiento y el clasificador. Para variables numericas (`Pclass`, `Age`, `SibSp`, `Parch`, `Fare`, `FamilySize`, `IsAlone`, `HasCabin`) aplica imputacion por mediana y estandarizacion; para categoricas (`Sex`, `Embarked`, `Title`) aplica imputacion por valor mas frecuente y one-hot encoding. La ingenieria de caracteristicas deriva `FamilySize = SibSp + Parch + 1`, `IsAlone = (FamilySize == 1)`, `HasCabin` a partir de la presencia de cabina y `Title` extraido del campo `Name` con normalizacion de `Mlle`/`Ms` a `Miss`, `Mme` a `Mrs` y titulos raros a `Rare`.

El entrenamiento usa las 891 filas etiquetadas de `train.csv` de Kaggle y el pipeline final se reajusta sobre todas ellas antes de predecir las 418 filas de test. No hay RLHF, DPO ni datos sinteticos: es aprendizaje supervisado clasico. El autor comparo cuatro clasificadores (regresion logistica, random forest, extra trees y SVM) que empataron en unos 0,3 puntos de exactitud en validacion cruzada; se quedo con la regresion logistica por su mayor F1 y su simplicidad. En una validacion cruzada repetida 5x5 sobre las 891 filas, caracteristicas adicionales (tamano de grupo por ticket, tarifa por persona, cubierta) y gradient boosting cambiaron la exactitud en torno a un punto o menos, dentro del ruido entre folds, por lo que el baseline no se modifico.

## Capacidades

- Clasificacion binaria tabular: predice supervivencia (`0`/`1`) y devuelve probabilidad asociada por pasajero.
- Ingenieria de caracteristicas integrada: deriva `FamilySize`, `IsAlone`, `HasCabin` y `Title` a partir de los campos crudos en `inference.py`.
- Tolerancia a valores faltantes: acepta `None`/`NaN` en `Age`, `Fare`, `Embarked` y `Cabin`, imputando como en entrenamiento.
- Inferencia por lotes: procesa una lista de pasajeros y devuelve una entrada JSON por pasajero con `PassengerId`, `predicted_survived` y `survival_probability`.
- Uso programatico: expone la funcion `predict_passengers(model_path, passengers)` para integracion desde Python.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto: es un clasificador tabular, no un modelo generativo.

## Casos de uso

- Docencia de machine learning: sirve como ejemplo completo y reproducible de pipeline de scikit-learn con imputacion, escalado, one-hot encoding y validacion cruzada, adecuado para practicas de clasificacion tabular.
- Baseline de competicion en Kaggle: proporciona una referencia de exactitud (0,77033 en el leaderboard publico) contra la que comparar modelos mas complejos en la competicion Titanic.
- Prueba de pipelines de inferencia: util para validar el flujo de carga de artefactos `joblib`, versionado de scikit-learn y ejecucion por lotes en entornos de CI antes de desplegar modelos mayores.
- Demostracion de ingenieria de caracteristicas: el codigo de `inference.py` ilustra como derivar features (titulo desde el nombre, tamano de familia, presencia de cabina) de forma consistente entre entrenamiento e inferencia.
- Ejemplo de serializacion y compatibilidad de versiones: sirve para experimentar con los problemas de cargar un `joblib` creado con scikit-learn 1.9.1 en otras versiones.
- Material de auditoria de sesgos historicos: permite estudiar como un modelo simple aprende asociaciones por sexo y clase social de 1912, util en discusiones sobre sesgo en datos historicos.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---:|
| Kaggle public leaderboard score | 0,77033 |
| Exactitud en holdout estratificado 80/20 (179 pasajeros) | 83,24 % (precision 80,0 %, recall 75,4 %, F1 77,6 %) |
| Exactitud en validacion cruzada 5-fold (712 pasajeros de entrenamiento) | 82,59 % ± 2,98 |
| F1 / ROC-AUC en validacion cruzada 5-fold | 77,28 % / 0,872 |

Las metricas de holdout (accuracy 0,8324 y F1 0,7761) estan declaradas por el autor en el model-index con `verified: false`. El autor advierte que el score de Kaggle y el holdout local se miden sobre datos distintos y son estimaciones diferentes, y que el conjunto es muy pequeno, por lo que deben leerse con esa incertidumbre.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ocupa practicamente 0 GB y la inferencia es en CPU.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en consumer GPU: si, aunque no es necesario; el modelo se ejecuta en CPU sin problemas.
- Opciones de despliegue: Python con `scikit-learn` 1.9.1 y `joblib`; ejecucion mediante `python inference.py --input sample_input.json --model logistic_regression_titanic.joblib` o importando `predict_passengers` desde Python. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada; por la naturaleza del modelo (regresion logistica sobre 11 features) la latencia esperada es de microsegundos a milisegundos por pasajero en CPU, pero no se declara una cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Exactitud | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| titanic-survival-logistic-regression | Regresion logistica (scikit-learn) | no disponible | no aplica | 83,24 % holdout / 0,77033 Kaggle | MIT | Hugging Face |
| Random Forest (comparado por el autor) | Ensamble de arboles | no disponible | no aplica | empatado a ~0,3 puntos en CV | no disponible | no disponible |
| Extra Trees (comparado por el autor) | Ensamble de arboles | no disponible | no aplica | empatado a ~0,3 puntos en CV | no disponible | no disponible |
| SVM (comparado por el autor) | Maquina de vectores soporte | no disponible | no aplica | empatado a ~0,3 puntos en CV | no disponible | no disponible |

El autor indica que los cuatro clasificadores empataron dentro de unos 0,3 puntos de exactitud en validacion cruzada y que se conservo la regresion logistica por su mayor F1 y simplicidad. No se aportan cifras desglosadas de los alternativos.

## Limitaciones y advertencias

- Conjunto de datos muy pequeno (891 filas etiquetadas) y referido a un unico evento historico; las metricas tienen alta incertidumbre.
- Las relaciones aprendidas (diferencias por sexo y clase) son asociaciones, no causas, y reflejan las condiciones sociales de 1912.
- Las predicciones individuales son probabilidades de un modelo simple, no hechos.
- El titulo "the Countess" no se agrupa en `Rare` por la regla original; se mantiene asi por reproducibilidad.
- El artefacto es un pipeline serializado de scikit-learn (`joblib`/pickle): solo deben cargarse ficheros de fuentes de confianza y con una version de scikit-learn compatible (creado con 1.9.1).
- Uso comercial: la licencia MIT lo permite, pero la model card prohibe explicitamente su uso para decisiones de seguridad, viajes, seguros o cualquier decision consecuente sobre personas.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso, y no debe evaluarse como tal.

## Enlaces

- Hugging Face: https://huggingface.co/caueeb/titanic-survival-logistic-regression
- Repositorio companion en GitHub: https://github.com/caueeeb/kaggle-titanic
- Competicion Kaggle Titanic: https://www.kaggle.com/competitions/titanic
- GitHub del autor: https://github.com/caueeeb
- LinkedIn del autor: https://www.linkedin.com/in/caue-buzolin/
