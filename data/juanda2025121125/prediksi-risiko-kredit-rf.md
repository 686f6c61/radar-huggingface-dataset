# Juanda2025121125/prediksi-risiko-kredit-rf

## Resumen

El modelo `Juanda2025121125/prediksi-risiko-kredit-rf` es un clasificador binario de riesgo de credito construido con un `RandomForestClassifier` de scikit-learn, optimizado mediante `RandomizedSearchCV` con validacion cruzada de 5 pliegues. Lo desarrolla el usuario independiente Juanda2025121125 y su proposito es estimar la probabilidad de que un solicitante de prestamo incurra en impago (`loan_status = 1`) a partir de once variables demograficas y crediticias. No es un modelo de lenguaje: es un artefacto tabular serializado con `joblib` que se integra en pipelines de scoring financiero.

El modelo se entrena sobre el dataset publico `credit_risk_dataset.csv` (32.581 filas originales, 32.444 tras eliminar duplicados), con 7 variables numericas y 4 categoricas, incluyendo el grado de prestamo (`loan_grade`, A-G) y el historial de impago previo (`cb_person_default_on_file`). Alcanza un ROC-AUC de 0,9321 y una precision de 0,9752 en el conjunto de prueba reservado del 20%, aunque con un recall de 0,7221, lo que implica que deja escapar aproximadamente un 28% de los impagos reales.

Su relevancia es practica y acotada: sirve como referencia reproducible para prototipos de scoring crediticio en Indonesia (idioma `id`) y como ejemplo de empaquetado de modelos tabulares en el Hub. No dispone de model card extendida, licencia declarada ni benchmarks comparativos con otros modelos de riesgo de credito, por lo que su uso en produccion requiere validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (ensemble de arboles de decision, scikit-learn) |
| Parametros totales | no disponible (numero de arboles y profundidad no declarados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (artefacto `joblib`, no se distribuyen pesos cuantizados) |
| Idiomas soportados | `id` (indonesio); las variables categoricas estan en ingles tecnico |
| Licencia | no disponible |
| Formato de pesos | `joblib` (modelo, scaler, lista de features y metadatos serializados por separado) |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn, un ensemble de arboles de decision entrenados con bagging y seleccion aleatoria de features en cada division. El autor indica que aplico `RandomizedSearchCV` con validacion cruzada de 5 pliegues para el ajuste de hiperparametros, aunque no se detalla el espacio de busqueda, el numero final de estimadores, la profundidad maxima ni los criterios de impureza. El pipeline incluye un `StandardScaler` ajustado sobre las variables numericas (`kolom_numerik`) y una codificacion one-hot para las categoricas nominales (`person_home_ownership`, `loan_intent`, `cb_person_default_on_file`), ademas de un mapeo ordinal para `loan_grade` hacia la columna `loan_grade_encoded`.

El entrenamiento se realizo sobre 32.444 filas limpias con 11 features y una variable objetivo binaria (`loan_status`). No se documenta el numero de tokens (no aplica), la composicion exacta del split mas alla del 80/20, ni si se aplicaron tecnicas de balanceo de clases (SMOTE, class weights) pese al conocido desbalanceo del problema de impago. Tampoco se especifica la version de Python ni el hardware de entrenamiento. La unica dependencia fijada explicitamente es `scikit-learn==1.6.1`, lo que sugiere que el artefacto puede fallar al cargarse con versiones distintas por incompatibilidades de serializacion.

## Capacidades

- Clasificacion binaria tabular: predice probabilidad de impago (`predict_proba`) y etiqueta (`predict`) para una fila de 11 features.
- Manejo nativo de variables numericas y categoricas mediante el pipeline escalado + one-hot + ordinal encoding incluido en el repositorio.
- Interpretabilidad basica: al ser un Random Forest, permite extraer `feature_importances_` y analizar contribuciones por arbol (aunque el autor no las documenta).
- Robustez frente a outliers moderados en variables numericas, propia de los ensembles de arboles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multimodales (vision, audio) ni modo thinking.
- Multilingue solo en la medida en que las categorias de entrada esten en el formato esperado (indonesio/ingles tecnico); no procesa texto libre.

## Casos de uso

- Scoring de solicitudes de prestamo personal: el modelo recibe el perfil del solicitante (edad, ingresos, grado, ratio prestamo/ingreso) y devuelve una probabilidad de impago que se compara con un umbral de decision ajustable segun el apetito de riesgo del prestamista.
- Preaprobacion en onboarding digital: integrado como microservicio detras de un formulario web o app, permite descartar solicitudes de alto riesgo en milisegundos antes de pasar a revision manual, reduciendo coste operativo.
- Priorizacion de la cola de analisis manual: ordenar las solicitudes por `predict_proba` descendente para que los analistas revisen primero los casos limite (probabilidad entre 0,3 y 0,7), donde el modelo es menos concluyente.
- Monitorizacion de cartera existente: recalcular la probabilidad de impago de clientes activos ante cambios en ingresos o en el historial crediticio, para disparar alertas tempranas de cobranza.
- Segmentacion de campanas de refinanciacion: identificar clientes con probabilidad baja de impago a los que ofrecer productos adicionales, usando el score como filtro de elegibilidad.
- Prototipado y docencia: al ser un artefacto pequeno (0,1 GB) y reproducible con scikit-learn, sirve como baseline en cursos o pruebas de concepto de riesgo de credito antes de invertir en modelos mas complejos (XGBoost, LightGBM, redes neuronales tabulares).
- Validacion de pipelines de datos: comprobar que el feature engineering de un sistema en produccion (one-hot, escalado, mapeo ordinal de `loan_grade`) coincide con el esperado por el modelo antes de desplegar un sustituto.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 20% de datos de prueba reservado:

| Metrica | Valor |
|---|---|
| Accuracy | 0,9352 |
| Precision | 0,9752 |
| Recall | 0,7221 |
| F1-Score | 0,8298 |
| ROC-AUC | 0,9321 |

El autor no publica comparacion con otros modelos (regresion logistica, XGBoost, LightGBM) sobre el mismo split, ni matrices de confusion, curvas PR ni intervalos de confianza. La diferencia entre precision (0,9752) y recall (0,7221) indica un sesgo claro hacia la clase mayoritaria (no impago): el modelo es conservador al predecir impago y pierde aproximadamente un 28% de los casos positivos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo corre en CPU y ocupa 0,1 GB en disco (modelo + scaler + metadatos).
- GPU recomendadas: no aplica; scikit-learn no aprovecha GPU para Random Forest en inferencia.
- Cabe en cualquier portatil consumer: requiere menos de 1 GB de RAM adicional durante la carga y la prediccion.
- Opciones de despliegue: script Python con `joblib.load` + `scikit-learn==1.6.1`, empaquetado en un microservicio FastAPI/Flask, o exportacion a ONNX si se necesita servir en otros runtimes (no documentado por el autor).
- Latencia estimada: del orden de milisegundos por fila en CPU, aunque el autor no publica mediciones de throughput ni de latencia p99.
- Sin soporte para vLLM, llama.cpp, Ollama ni TGI: no son aplicables a un modelo tabular.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables publicados por el mismo autor ni sobre benchmarks cruzados en la informacion proporcionada. Como referencia cualitativa de la categoria (clasificacion tabular de riesgo de credito), las alternativas habituales serian:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Juanda2025121125/prediksi-risiko-kredit-rf` | no disponible | no aplica | ROC-AUC 0,9321 (split propio) | no disponible | Hugging Face |
| XGBoost / LightGBM sobre el mismo dataset | no disponible | no aplica | no disponible en esta ficha | Apache 2.0 / MIT | Amplia |
| Regresion logistica con feature engineering | no disponible | no aplica | no disponible en esta ficha | BSD-3 | Amplia |

No se han publicado resultados de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; hay que contactar con el autor antes de desplegarlo en produccion.
- Recall bajo (0,7221): el modelo deja pasar aproximadamente un 28% de los impagos reales, lo que en un contexto financiero puede traducirse en perdidas directas si se usa como unico filtro.
- Dependencia estricta de `scikit-learn==1.6.1`: cargar el `joblib` con otra version puede producir `InconsistentVersionWarning` o errores de deserializacion.
- Dataset de origen pequeno (32.444 filas) y probablemente desbalanceado; no se documenta si se aplico balanceo, lo que sesga el umbral de decision por defecto hacia 0,5.
- Riesgo de alucinacion no aplica (no genera texto), pero si de extrapolacion: el modelo no generaliza a distribuciones de clientes distintas a las del dataset de entrenamiento (por ejemplo, otro pais, otro producto crediticio o un periodo macroeconomico diferente).
- Sin model card extendida: no se documentan sesgos demograficos (edad, genero, origen), ni auditorias de fairness, ni procedencia exacta de los datos mas alla del enlace a GitHub.
- Variables categoricas en indonesio/ingles tecnico: cualquier entrada en otro idioma o con categorias no vistas rompera el one-hot encoding y producira predicciones degeneradas.
- Sin garantias de calibracion: `predict_proba` de un Random Forest no esta calibrado por defecto; si se usa como probabilidad real (por ejemplo, para pricing), hay que aplicar `CalibratedClassifierCV`.
- Fecha de creacion futura (2026-12-05) en los metadatos del Hub: conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Juanda2025121125/prediksi-risiko-kredit-rf
- Dataset de origen (GitHub): https://github.com/angelpatriciads/credit-card-risk-classification/blob/main/credit_risk_dataset.csv
- Documentacion de scikit-learn `RandomForestClassifier`: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.RandomForestClassifier.html
- Documentacion de `RandomizedSearchCV`: https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.RandomizedSearchCV.html
- Documentacion de `joblib` para serializacion: https://joblib.readthedocs.io/en/stable/
