# lisachng0110/ibm-hr-attraction-model

## Resumen

El modelo `lisachng0110/ibm-hr-attraction-model` es un clasificador tabular binario basado en regresion logistica, entrenado con scikit-learn 1.6.1, que predice la probabilidad de que un empleado abandone la empresa ( attrition). Lo desarrolla el usuario lisachng0110 como proyecto de la asignatura Business Data Science (curso 2026/2027) y se publica en Hugging Face bajo licencia MIT. No es un modelo de lenguaje: es un artefacto de machine learning clasico serializado en formato joblib.

El modelo resuelve un problema acotado de analitica de recursos humanos: dado un vector de 46 caracteristicas derivadas del dataset publico IBM HR Analytics Employee Attrition & Performance (1.470 filas, 35 columnas originales), devuelve una etiqueta binaria (Yes/No) y una probabilidad de attrition. Su relevancia es limitada y fundamentalmente didactica: sirve como ejemplo reproducible de pipeline tabular (StandardScaler + One-Hot Encoding + regresion logistica) y como punto de partida para equipos de RR. HH. que quieran explorar modelos de riesgo de rotacion.

No dispone de arquitectura neuronal, parametros entrenables en el sentido habitual ni ventana de contexto. El "modelo" es un conjunto de coeficientes lineales mas los artefactos de preprocesado (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`). El repositorio ocupa 0.0 GB y registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica (scikit-learn 1.6.1), clasificacion tabular binaria |
| Parametros totales | 46 coeficientes + intercepto (no disponible el detalle exacto de la serializacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No disponible (formato joblib, sin cuantizacion) |
| Idiomas soportados | No disponible (no procesa texto; las etiquetas del dataset estan en ingles) |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`); incluye `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib` |

## Arquitectura y entrenamiento

Se trata de una regresion logistica clasica de scikit-learn, sin capas ocultas ni mecanismos de atencion. El pipeline de preprocesado aplica StandardScaler a 14 columnas numericas, mantiene 9 columnas ordinales como valores numericos y aplica One-Hot Encoding al resto de variables categoricas, resultando en 46 features de entrada. La salida es una probabilidad sigmoidea que se umbraliza para producir la clase 0 (No, el empleado permanece) o 1 (Yes, el empleado causa attrition), siendo la clase positiva la 1.

El entrenamiento se realizo sobre el dataset publico IBM HR Analytics Employee Attrition & Performance, disponible en Kaggle, con 1.470 filas y 35 columnas originales. La evaluacion se hizo sobre un 20 % de datos de test (294 filas). La model card no documenta el numero de epochs (no aplica), la estrategia de validacion cruzada, el manejo del desbalanceo de clases (mas alla de mencionarlo como motivacion para priorizar F1) ni si se aplicaron tecnicas de regularizacion L1/L2 o ajuste de hiperparametros. No se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Clasificacion binaria tabular: predice attrition (Yes/No) a partir de 46 features numericas y categoricas codificadas.
- Estimacion de probabilidad: expone `predict_proba`, devolviendo la probabilidad de la clase positiva (attrition).
- Preprocesado reproducible: incluye scaler y lista de nombres de features para garantizar la coherencia entre entrenamiento e inferencia.
- Integracion con pandas y scikit-learn: el ejemplo de la model card carga los artefactos con `joblib` y `huggingface_hub`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.
- Capacidades multilingues: no aplica; no procesa lenguaje natural.
- No dispone de modo thinking ni de ninguna capacidad cognitiva avanzada.

## Casos de uso

- Triaje inicial de riesgo de rotacion en RR. HH.: el modelo puntua a cada empleado con una probabilidad de attrition, permitiendo priorizar entrevistas de retencion. Es adecuado por su bajo coste computacional y su salida probabilistica interpretable.
- Segmentacion de plantilla para programas de bienestar: combinando la probabilidad con variables como `OverTime_Yes` o `WorkLifeBalance`, el equipo de RR. HH. puede identificar colectivos con mayor riesgo y disenar intervenciones.
- Prototipado rapido de pipelines tabulares: sirve como plantilla educativa para ensenar One-Hot Encoding, escalado y evaluacion con metricas adecuadas a clases desbalanceadas.
- Analisis exploratorio de factores asociados al abandono: los coeficientes de la regresion logistica permiten inspeccionar la direccion e intensidad de cada feature (con las cautelas propias de la colinealidad).
- Pruebas de integracion en un servicio de scoring batch: el artefacto joblib se puede cargar en un script de Python y ejecutar sobre un CSV de empleados para generar un informe periodico.
- Benchmark de referencia para modelos mas complejos: al ser un modelo lineal simple, sirve como baseline contra el que comparar random forests, gradient boosting o redes tabulares en el mismo dataset.
- Docencia y reproducibilidad: el repositorio incluye todos los artefactos necesarios para reproducir el flujo completo de inferencia descrito en la model card.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el 20 % de test (294 filas):

| Metrica | Valor |
|---|---:|
| Accuracy | 0.8571 |
| Precision | 0.5926 |
| Recall | 0.3404 |
| F1-score | 0.4324 |

No se han publicado comparaciones con otros modelos en la informacion disponible. El autor senala que el F1-score es la metrica de referencia por el desbalanceo de clases, y que el recall de 0.3404 indica una capacidad limitada para detectar empleados que realmente abandonan.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es un artefacto joblib de regresion logistica que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en cualquier consumer GPU y en cualquier CPU moderna; el cuello de botella es el tamano del dataframe de entrada, no el modelo.
- Opciones de despliegue: scripts de Python con `joblib` y `scikit-learn`; integracion en APIs (FastAPI, Flask), notebooks o pipelines batch. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma oficial; por la naturaleza del modelo (46 features, regresion logistica) la inferencia es del orden de microsegundos a milisegundos por muestra en CPU, aunque no se aportan mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros / features | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ibm-hr-attraction-model (este) | Regresion logistica tabular | 46 features | No aplica | MIT | Hugging Face |
| Alternativas tabulares (Random Forest, XGBoost, LightGBM sobre el mismo dataset) | Ensembles de arboles | No disponible | No aplica | Segun implementacion | Bibliotecas estandar |
| Modelos de lenguaje para RR. HH. (p. ej. LLM con RAG sobre politicas internas) | Transformer generativo | Miles de millones | Miles de tokens | Variable | Hugging Face / APIs |

No se dispone de comparaciones numericas publicadas entre este modelo y alternativas en la informacion proporcionada. Cualquier comparacion cuantitativa con ensembles o LLM requeriria reentrenar y evaluar sobre el mismo split, lo que no se ha documentado.

## Limitaciones y advertencias

- El propio autor advierte que el modelo puede no ser adecuado para otras empresas, ya que las caracteristicas y condiciones laborales difieren de las del dataset IBM.
- Recall de 0.3404: el modelo deja sin detectar aproximadamente dos tercios de los empleados que realmente causan attrition, lo que lo hace poco fiable como unico filtro.
- Precision de 0.5926: cerca del 41 % de las alertas positivas son falsos positivos, con el coste organizativo que ello implica.
- El modelo solo estima riesgo correlacional; no establece relaciones causa-efecto entre las variables y el abandono.
- No se documenta el tratamiento del desbalanceo de clases durante el entrenamiento, lo que puede sesgar las probabilidades hacia la clase mayoritaria.
- Riesgo de sesgo: el dataset IBM es sintetico/anonimizado y no representa la diversidad del mercado laboral real; variables como `Gender_Male` o `MaritalStatus` pueden introducir sesgos demograficos si se usan sin supervision.
- La model card esta redactada en indonesio; no hay documentacion en castellano ni en ingles.
- Uso comercial permitido por la licencia MIT, pero sin garantias de idoneidad; el autor recomienda explicitamente no usar el modelo como unica base para decisiones de RR. HH.
- No se especifican versiones de dependencias mas alla de scikit-learn 1.6.1, lo que puede provocar incompatibilidades al cargar los artefactos en entornos con otras versiones.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validacion externa ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lisachng0110/ibm-hr-attraction-model
- Dataset en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
- Documentacion de scikit-learn (regresion logistica): https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression
- Documentacion de joblib: https://joblib.readthedocs.io/
- Documentacion de huggingface_hub: https://huggingface.co/docs/huggingface_hub
