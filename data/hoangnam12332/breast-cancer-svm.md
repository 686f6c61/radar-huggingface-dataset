# hoangnam12332/breast-cancer-svm

## Resumen

Breast Cancer SVM es un clasificador tabular publicado en Hugging Face por el usuario hoangnam12332. No es un modelo de lenguaje ni una red neuronal: se trata de un pipeline serializado de scikit-learn que combina `StandardScaler` y una Support Vector Machine (`SVC`) con kernel RBF, entrenado sobre el conjunto Breast Cancer Wisconsin (Diagnostic) que se obtiene mediante `sklearn.datasets.load_breast_cancer(as_frame=True)`. El problema que resuelve es la clasificación binaria de tumores mamarios como malignos (etiqueta 0, 212 muestras) o benignos (etiqueta 1, 357 muestras) a partir de 30 variables numéricas.

Su relevancia es acotada pero clara: sirve como artefacto de referencia reproducible para tareas de clasificación tabular con clases desequilibradas y con un requisito duro de sensibilidad (recall) en la clase maligna. El autor fija un umbral de decisión ajustado (`P(class 0) >= 0.086034`) para alcanzar recall 1.0000 en el conjunto de test, a costa de elevar los falsos positivos de 2 a 14. El modelo ocupa 0.0 GB en el repositorio, tiene licencia CC-BY-4.0 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Support Vector Machine con kernel RBF dentro de un pipeline de scikit-learn (`StandardScaler` + `SVC`) |
| Parametros totales | No disponible en terminos de pesos neuronales; el artefacto contiene 108 vectores soporte de 455 muestras de entrenamiento (23.74%) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; entrada tabular de 30 caracteristicas numericas |
| Tipos de cuantizacion | No aplica (artefacto joblib en coma flotante) |
| Idiomas soportados | No disponible (modelo tabular, sin procesamiento de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | joblib (`svm_pipeline.joblib`) |

## Arquitectura y entrenamiento

El artefacto es un pipeline de scikit-learn con dos etapas: un `StandardScaler` ajustado y un `SVC` con kernel RBF. Los hiperparametros seleccionados mediante `GridSearchCV` con validacion cruzada `StratifiedKFold` de 5 pliegues y metrica `make_scorer(recall_score, pos_label=0)` son `C=1`, `gamma="scale"`, `kernel="rbf"`, `class_weight="balanced"` y `probability=true`. No hay fases de RLHF, DPO ni ajuste por preferencias, ya que no es un modelo generativo.

Los datos de entrenamiento son las 569 muestras del conjunto Breast Cancer Wisconsin (Diagnostic), divididas en un split estratificado 80/20 con `random_state=42` (455 de entrenamiento y 114 de test). El conjunto de datos original es pequeno y de origen estadounidense (Wisconsin), con 30 caracteristicas numericas por muestra. El pipeline requiere que las columnas de entrada se mapeen a los nombres originales de scikit-learn (por ejemplo, `radius_mean` corresponde a `mean radius`) y se presenten en el mismo orden que el frame del dataset.

## Capacidades

- Clasificacion binaria tabular de tumores mamarios (maligno/benigno) a partir de 30 caracteristicas numericas.
- Salida de probabilidades calibradas mediante `predict_proba`, con umbral de decision configurable (`decision_threshold_ = 0.0860343418468155`).
- Gestion explicita del desequilibrio de clases mediante `class_weight="balanced"`.
- Evaluacion orientada a recall de la clase maligna (`pos_label=0`), con objetivo de recall >= 0.98.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Docencia y practicas de machine learning: el artefacto permite reproducir un flujo completo de seleccion de modelo con `GridSearchCV`, scoring personalizado y ajuste de umbral sobre un dataset clasico de 569 muestras.
- Prototipado de sistemas de triaje asistido: como referencia para construir un clasificador binario con alta sensibilidad en la clase de riesgo, aplicable a otros dominios tabulares con clases desequilibradas.
- Evaluacion de tecnicas de ajuste de umbral: el modelo ilustra el compromiso entre recall y precision (recall 1.0000 con 14 falsos positivos frente a recall 0.9762 con 2 falsos positivos en el umbral 0.5).
- Baseline en pipelines de comparacion: sirve como linea base de SVM RBF frente a modelos mas complejos (gradient boosting, redes neuronales tabulares) sobre el mismo split estratificado.
- Integracion en cuadernos de analisis reproducibles: el formato joblib y la dependencia de scikit-learn permiten cargar el pipeline en notebooks y auditar sus hiperparametros y vectores soporte.
- Demostracion de despliegue de modelos tabulares: el ejemplo de carga con `joblib.load` y el calculo manual del umbral sobre `predict_proba` sirven como plantilla para servir clasificadores tabulares en produccion.

## Benchmarks y rendimiento

| Metrica en test (umbral seleccionado) | Resultado |
|---|---:|
| Recall maligno (`pos_label=0`) | 1.0000 |
| Precision maligna | 0.7500 |
| ROC-AUC | 0.9940 |
| Falsos negativos malignos | 0 |
| Falsos positivos (benignos clasificados como malignos) | 14 |
| Umbral de decision para `P(class 0)` | 0.0860343418468155 |
| Vectores soporte | 108 / 455 muestras de entrenamiento (23.74%) |

| Metrica en test (umbral por defecto 0.5) | Resultado |
|---|---:|
| Recall maligno (`pos_label=0`) | 0.9762 |
| Precision maligna | 0.9535 |
| ROC-AUC | 0.9940 |
| Falsos negativos malignos | 1 |
| Falsos positivos | 2 |

El autor advierte que el rendimiento con el umbral ajustado es post-hoc y optimista, ya que el umbral se selecciono sobre las puntuaciones del propio conjunto de test.

## Requisitos de hardware

- No requiere GPU: es un pipeline de scikit-learn con 108 vectores soporte y 30 caracteristicas, por lo que la inferencia es viable en CPU.
- VRAM estimada: 0 GB; el artefacto ocupa 0.0 GB en el repositorio.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos de CI.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no hay soporte nativo de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El coste computacional del entrenamiento y la inferencia con kernel SVM crece aproximadamente de forma cuadratica (`O(n²)`) con el numero de muestras; el autor recomienda `LinearSVC` por encima de unas 100.000 filas si se acepta una frontera lineal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / tamano | Contexto o entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breast Cancer SVM (hoangnam12332) | SVM RBF en pipeline scikit-learn | 108 vectores soporte; repo 0.0 GB | 30 caracteristicas numericas | cc-by-4.0 | Hugging Face |
| `sklearn.svm.SVC` sobre Breast Cancer Wisconsin | SVM RBF sin artefacto preentrenado | Depende del ajuste | 30 caracteristicas numericas | BSD-3-Clause (scikit-learn) | Libreria scikit-learn |
| Clasificadores de gradient boosting (XGBoost, LightGBM) sobre el mismo dataset | Ensambles de arboles | No disponible | 30 caracteristicas numericas | Apache 2.0 / MIT segun libreria | Librerias de proposito general |

No se dispone de resultados de benchmarks de terceros para comparar directamente este artefacto con alternativas sobre el mismo split.

## Limitaciones y advertencias

- El propio autor indica que el modelo es solo para uso educativo y de referencia: no es un dispositivo medico y no debe sustituir a un patologo o facultativo ni usarse para diagnosticos o decisiones de tratamiento.
- El conjunto de datos es pequeno (569 muestras) y procede de Wisconsin (EE. UU.); cualquier uso real exigiria validacion clinica independiente en la poblacion objetivo y revision regulatoria y etica.
- El umbral de decision se ajusto sobre el conjunto de test, por lo que las metricas con ese umbral (recall 1.0000, 14 falsos positivos) son post-hoc y optimistas, no una estimacion insesgada en poblaciones futuras.
- La elevada tasa de falsos positivos con el umbral ajustado (14 benignos clasificados como malignos frente a 2 en el umbral 0.5) puede implicar pruebas adicionales innecesarias en un escenario real.
- Las predicciones individuales de un kernel SVM son dificiles de explicar.
- El coste computacional escala aproximadamente como `O(n²)` en los casos habituales.
- Requiere mapear las columnas de entrada a los nombres originales de scikit-learn y respetar su orden; un desajuste de nombres o de orden invalida la inferencia.
- La licencia CC-BY-4.0 permite uso comercial con atribucion, pero no exime de las advertencias clinicas anteriores.
- No hay informacion sobre sesgos poblacionales especificos, idiomas soportados ni cuantizacion, porque el modelo no procesa texto ni dispone de pesos neuronales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangnam12332/breast-cancer-svm
- Dataset en Hugging Face: https://huggingface.co/datasets/hoangnam12332/breast-cancer-wisconsin
- Repositorio GitHub del proyecto: https://github.com/NamNguyenHoangVn/breast-cancer-svm-classification
- README del proyecto en GitHub: https://github.com/NamNguyenHoangVn/breast-cancer-svm-classification#readme
