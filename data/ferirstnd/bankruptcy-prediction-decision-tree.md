# ferirstnd/bankruptcy-prediction-decision-tree

## Resumen

El modelo `bankruptcy-prediction-decision-tree` es un clasificador tabular binario basado en un arbol de decision de scikit-learn, entrenado para estimar el riesgo de quiebra de una empresa a partir de 95 ratios financieros. Lo desarrolla Feri Rustandi como proyecto final de la asignatura *Business Data Science (MN1135)*, y se publica en Hugging Face como artefacto docente reproducible, no como servicio de produccion. Resuelve un problema de cribado temprano: dada la bateria de ratios contables de una compania, devuelve una etiqueta (1 = riesgo de quiebra, 0 = sana) y una probabilidad asociada.

Tecnicamente es un `DecisionTreeClassifier` con criterio de entropia, profundidad maxima 5 y minimo de 10 muestras por hoja, seleccionado mediante `GridSearchCV` con validacion cruzada estratificada de 5 pliegues y metrica F1 sobre la clase minoritaria. Se entreno sobre el dataset publico *Company Bankruptcy Prediction* de Kaggle (Taiwan Economic Journal, 1999-2009), con 6.819 empresas y solo 220 casos de quiebra (3,23 %). El modelo no es una red neuronal ni un transformer: es un arbol interpretable de 95 variables de entrada, serializado en formato `joblib`.

Su relevancia es acotada y didactica: ilustra el flujo completo de un problema de clasificacion desbalanceada en finanzas (seleccion de modelo entre regresion logistica, arbol, random forest, KNN y SVM, ajuste de hiperparametros y evaluacion con metricas adecuadas al desbalance). No debe confundirse con un modelo fundacional ni con un sistema de scoring crediticio listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Arbol de decision (`DecisionTreeClassifier` de scikit-learn), criterio `entropy` |
| Parametros totales | no disponible (arbol con `max_depth=5` y `min_samples_leaf=10`; el numero de nodos no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica (arbol en `joblib`; no hay versiones GGUF, ONNX ni cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; las etiquetas de las 95 features estan en ingles) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (`model.joblib`), mas `scaler.joblib`, `columns.joblib` y `metadata.joblib` |

## Arquitectura y entrenamiento

El modelo es un arbol de decision CART con criterio de impureza por entropia, profundidad maxima 5 y minimo de 10 muestras por hoja. Se entreno sobre datos sin escalar (los arboles son invariantes al escalado), aunque el repositorio incluye un `StandardScaler` heredado de la fase de preprocesado que este modelo concreto no aplica, segun el campo `needs_scaling` de los metadatos. La seleccion de algoritmo se hizo comparando regresion logistica, arbol de decision, random forest, KNN y SVM con la metrica F1 de la clase de quiebra, y el ajuste fino con `GridSearchCV` de 5 pliegues estratificados y `scoring="F1"`. Los hiperparametros finales son `class_weight=None`, `criterion="entropy"`, `max_depth=5` y `min_samples_leaf=10`.

Los datos provienen del dataset *Company Bankruptcy Prediction* (Kaggle, fedesoriano), derivado del Taiwan Economic Journal para empresas cotizadas entre 1999 y 2009: 6.819 companias, 220 quiebras (3,23 %) y 95 variables numericas sin valores faltantes. El split fue 80:20 estratificado con `random_state=42`, dejando 1.364 empresas en test (44 de ellas quebradas). No consta uso de tecnicas de aumento de datos, SMOTE ni recalibrado de umbrales; el desbalance se aborda solo mediante la metrica de seleccion. La version de scikit-learn fijada es 1.6.1.

## Capacidades

- Clasificacion binaria tabular: devuelve etiqueta (1 = quiebra, 0 = sana) y probabilidad de quiebra via `predict_proba`.
- Interpretabilidad directa: al ser un arbol de profundidad 5, las reglas de decision son auditables y exportables.
- Invariancia al escalado de las features: no requiere normalizacion previa.
- Entrada estricta de 95 ratios financieros en un orden fijo; el ejemplo de la model card rellena valores ausentes con las medianas del entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: opera solo sobre valores numericos.
- No dispone de modo de razonamiento explicito ni de etiquetas think.

## Casos de uso

- Cribado docente de riesgo de quiebra: usar el modelo en un cuaderno de clase para mostrar como un arbol de profundidad 5 separa empresas sanas de quebradas con los 95 ratios del Taiwan Economic Journal, y discutir el desbalance 3,23 %.
- Prototipo de alerta temprana en un pipeline interno: integrar `model.joblib` como paso de scoring batch sobre un DataFrame de ratios contables trimestrales, con el objetivo de priorizar empresas para revision manual por un analista.
- Analisis de sensibilidad de ratios: al ser un arbol, se pueden extraer las reglas y los umbrales de corte para identificar que ratios (por ejemplo, `Debt ratio %`, `Net worth/Assets`, `Current Ratio`) empujan la prediccion hacia la clase de riesgo.
- Benchmark de referencia para modelos tabulares mas complejos: comparar un random forest o un gradient boosting contra este arbol para justificar la complejidad adicional en un trabajo academico.
- Reproducibilidad de experimentos: el repositorio fija scikit-learn 1.6.1, semillas y medianas de entrenamiento en `metadata.joblib`, lo que permite replicar exactamente las metricas del split 80:20.
- Demostracion de evaluacion con clases desbalanceadas: usar la matriz de confusion publicada (TN=1301, FP=19, FN=26, TP=18) para explicar por que la exactitud del 96,70 % es enganosa con solo 44 positivos en test.
- Filtro previo en un proceso de analisis financiero interno: descartar rapidamente empresas con probabilidad muy baja y concentrar el esfuerzo humano en el resto, siempre con revision humana obligatoria.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido (1.364 empresas, 44 quebradas):

| Metrica | Valor |
|---|---|
| Accuracy | 0,9670 |
| Precision (quiebra) | 0,4865 |
| Recall (quiebra) | 0,4091 |
| F1 (quiebra) | 0,4444 |
| ROC-AUC | 0,8936 |
| Matriz de confusion | TN=1301, FP=19, FN=26, TP=18 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un arbol serializado en `joblib` que se ejecuta en CPU.
- GPU recomendadas: ninguna; no se necesita GPU para inferencia.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el arbol de profundidad 5 es de tamano minimo.
- Opciones de despliegue: Python con scikit-learn 1.6.1 y `joblib`; tambien es posible exportarlo a otros formatos (por ejemplo, reglas o `sklearn.tree.export_text`) para integrarlo en servicios ligeros. No hay soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo, la inferencia por fila es del orden de microsegundos a milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bankruptcy-prediction-decision-tree (este) | arbol, profundidad 5 | no aplica | F1 0,4444; ROC-AUC 0,8936 | no disponible | Hugging Face (`ferirstnd/...`) |
| Modelos alternativos del mismo autor (regresion logistica, random forest, KNN, SVM) | no disponible | no aplica | no disponible (solo se indica que se compararon por F1) | no disponible | no disponible |
| Otros modelos tabulares de prediccion de quiebra en Hugging Face | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo 220 empresas quebradas en todo el dataset y 44 en test: todas las metricas tienen una incertidumbre amplia y el recall del 40,91 % implica que el modelo deja pasar aproximadamente 6 de cada 10 quiebras reales.
- La precision del 48,65 % sobre la clase positiva implica que mas de la mitad de las alertas son falsos positivos.
- El modelo esta entrenado con empresas cotizadas de Taiwan entre 1999 y 2009; la transferencia a otras geografias, sectores o periodos no esta validada.
- Requiere las 95 columnas en el orden exacto; el ejemplo de la model card rellena ausentes con medianas del entrenamiento, lo que puede enmascarar datos faltantes reales.
- Dependencia estricta de scikit-learn 1.6.1: otras versiones pueden alterar la serializacion o el comportamiento del arbol.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un sistema de decision crediticia automatica; la propia model card lo describe como herramienta de cribado para analisis y docencia.
- Riesgo de alucinacion no aplica en el sentido de modelos generativos, pero si existe riesgo de extrapolacion erronea cuando los ratios de entrada quedan fuera del rango observado en entrenamiento.
- No hay informacion sobre sesgos por sector, tamano de empresa o pais; el desbalance de clases no se corrigio con remuestreo ni ajuste de umbral.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ferirstnd/bankruptcy-prediction-decision-tree
- Dataset de origen (Kaggle, fedesoriano): https://www.kaggle.com/datasets/fedesoriano/company-bankruptcy-prediction
- Documentacion de scikit-learn `DecisionTreeClassifier`: https://scikit-learn.org/stable/modules/generated/sklearn.tree.DecisionTreeClassifier.html
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
