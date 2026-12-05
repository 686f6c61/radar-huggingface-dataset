# jniyla/NASDAQ-Financials-2024-2026-Final

## Resumen

NASDAQ-Financials-2024-2026-Final es un clasificador binario tabular publicado en Hugging Face por el usuario jniyla. No es un modelo de lenguaje ni una red neuronal: se trata de un `RandomForestClassifier` de scikit-learn serializado con joblib, entrenado para predecir si una empresa cotizada en el NASDAQ cerrará el ejercicio con beneficio neto positivo (`Is_Profitable = 1`) o con pérdidas (`Is_Profitable = 0`). El modelo se distribuye junto con un escalador, la lista de nombres de features y un fichero de metadatos, y está pensado para inversores minoristas, gestores de fondos, analistas de crédito y reguladores que quieran filtrar carteras o detectar deterioro financiero de forma automatizada.

El artefacto se entrenó sobre un conjunto de 22.784 filas y 24 features tras aplicar one-hot encoding, a partir de datos financieros trimestrales y anuales (formularios 10-Q y 10-K) del periodo 2024-2026. La model card reporta métricas muy altas en el split de test del 20%: 98,64% de accuracy, 98,42% de precisión, 98,61% de recall y 98,52% de F1 para la clase positiva, con una mejora moderada respecto al baseline sin tuning (97,48% de accuracy).

Su relevancia es limitada en el ecosistema actual: no incorpora arquitectura transformer, no genera texto, no soporta tool calling ni razonamiento multi-paso, y su utilidad queda circunscrita a la inferencia tabular batch sobre datos financieros con el esquema exacto de features del entrenamiento. El repo ocupa 0,0 GB, no tiene descargas ni likes, y la model card está redactada en indonesio aunque el tag de idioma declarado sea `id`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn), `max_depth=12` tras tuning |
| Parametros totales | no disponible (número de árboles y nodos no especificado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica (serialización joblib; no hay pesos en safetensors ni GGUF) |
| Idiomas soportados | `id` (indonesio) según el tag; la model card está en indonesio |
| Licencia | MIT |
| Formato de pesos | joblib (`.joblib`): `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib` |

## Arquitectura y entrenamiento

El modelo es un `RandomForestClassifier` de scikit-learn con `max_depth=12`, seleccionado tras un proceso de tuning de hiperparámetros. La entrada son 24 features: 20 numéricas (revenues, cost_of_revenue, gross_profit, rd_expense, sga_expense, operating_income, cash_and_equivalents, current_assets, total_assets, current_liabilities, long_term_debt, total_liabilities, stockholders_equity, operating_cash_flow, capital_expenditures, free_cash_flow, eps_basic, eps_diluted, shares_outstanding, fiscal_year) y 4 categóricas codificadas mediante one-hot encoding (`form_type_10-Q`, `fiscal_period_Q1`, `fiscal_period_Q2`, `fiscal_period_Q3`). Los formularios 10-K y el periodo anual FY se representan como baseline con todos los dummies a 0.

El dataset de entrenamiento consta de 22.784 filas tras el preprocesamiento, extraídas de un CSV local (`nasdaq_financials_2024_2026_final.csv`) según la model card. No se documenta el número de árboles del bosque, la estrategia de validación cruzada, el balance de clases ni si hubo calibración probabilística. Tampoco se especifica la fuente original de los datos financieros (¿SEC EDGAR, proveedor comercial?) ni el criterio temporal del split train/test. El pipeline incluye estandarización de las features numéricas con un `StandardScaler` serializado aparte, lo que obliga a replicar exactamente el orden de columnas de `feature_names.joblib` en producción.

## Capacidades

- Clasificación binaria tabular: predice `Is_Profitable` (1 = beneficio neto positivo, 0 = pérdidas) a partir de 24 features financieras.
- Inferencia batch sobre DataFrames de pandas con el esquema exacto del entrenamiento.
- Salida de probabilidad calibrada por el propio bosque (proporción de votos de los árboles), aunque la model card no documenta calibración explícita.
- Preprocesamiento empaquetado: incluye scaler y lista de features para reproducir el pipeline de entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, visión, audio ni modo thinking.
- No es multilingüe en sentido NLP: el tag `id` refleja el idioma de la documentación, no capacidades lingüísticas.

## Casos de uso

- Filtrado de carteras para inversores minoristas: dado un lote de estados financieros trimestrales, el modelo marca qué emisiones tienen alta probabilidad de cerrar con pérdidas y permite excluirlas de una watchlist antes de un análisis fundamental más profundo.
- Screener automático para gestores de fondos: integrado en un pipeline que descarga los 10-Q y 10-K del trimestre, normaliza las partidas al esquema de 24 features y genera un ranking de probabilidad de rentabilidad para priorizar due diligence.
- Alertas tempranas de deterioro financiero para analistas de crédito: aplicar el modelo a los últimos reportes de un emisor y usar la probabilidad de clase 0 como señal de revisión de rating o de covenants.
- Monitorización regulatoria de emisores del NASDAQ: procesar lotes de formularios 10-Q/10-K para detectar patrones de pérdidas recurrentes y priorizar inspecciones.
- Feature de entrada en un modelo de scoring de riesgo más amplio: la probabilidad de rentabilidad puede usarse como variable derivada en un sistema de scoring crediticio o de asignación de capital.
- Backtesting de estrategias cuantitativas: aplicar el clasificador a datos históricos 2024-2026 para evaluar si una regla de selección basada en la predicción de rentabilidad habría batido a un benchmark, siempre que se respete el esquema de features y el orden temporal.
- Docencia y prototipado de pipelines tabulares: sirve como ejemplo reproducible de extremo a extremo (descarga desde HF Hub, carga con joblib, one-hot encoding, escalado y predicción) para cursos de ML aplicado a finanzas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el split de test (20%):

| Metrica | Baseline (sin tuning) | Tuned (max_depth=12) | Delta |
|---|---|---|---|
| Accuracy | 97,48% | 98,64% | +1,16% |
| Precision (clase 1) | 96,38% | 98,42% | +2,04% |
| Recall (clase 1) | 98,18% | 98,61% | +0,43% |
| F1-score (clase 1) | 97,27% | 98,52% | +1,25% |

No se han publicado resultados de benchmarks en la informacion disponible más allá de esta tabla. No hay comparación con modelos de referencia, ni matriz de confusión, ni métricas por subgrupo (sector, año fiscal, tamaño de empresa).

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU. El tamaño del repo es de 0,0 GB y el artefacto joblib es de pocos megabytes.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia.
- Cabe en cualquier consumer GPU y también en CPU convencional; el cuello de botella es la RAM para cargar el DataFrame de entrada.
- Opciones de despliegue: script Python con `joblib` + `scikit-learn==1.6.1` + `pandas` + `numpy`; opcionalmente empaquetado en un servicio FastAPI, un job de Airflow o una función serverless. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de árboles, del número de filas y del hardware, pero para lotes de miles de filas en CPU se espera un coste de milisegundos a pocos segundos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NASDAQ-Financials-2024-2026-Final (jniyla) | Random Forest tabular | no disponible | no aplica | MIT | Hugging Face, 0 descargas |
| XGBoost / LightGBM (referencias genéricas) | Gradient boosting tabular | configurable | no aplica | Apache 2.0 / MIT | Bibliotecas estándar |
| Regresión logística con features financieras | Modelo lineal tabular | no aplica | no aplica | según implementación | Cualquier stack de ML |

No se dispone de comparaciones publicadas con modelos de la misma categoría en la información proporcionada. Cualquier comparación numérica con alternativas requeriría reentrenar y evaluar sobre el mismo split, algo que la model card no documenta.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural; cualquier uso como "asistente financiero" es un error de categoría.
- Riesgo de sobreajuste y fuga de información: las métricas de 98%+ en un problema financiero con 22.784 filas y 24 features son sospechosamente altas; la model card no documenta el criterio de split temporal ni si `fiscal_year` actúa como proxy del target, lo que puede inflar los resultados.
- Dependencia estricta del esquema: el orden y nombre de las 24 features debe coincidir con `feature_names.joblib`; cualquier cambio en la fuente de datos rompe la inferencia.
- Acoplamiento de versiones: requiere `scikit-learn==1.6.1`; otras versiones pueden fallar al hacer unpickling.
- Cobertura temporal limitada al periodo 2024-2026; no hay garantía de generalización a otros ejercicios, sectores o mercados distintos del NASDAQ.
- Sesgos potenciales: el dataset no documenta composición sectorial, tamaño de empresa ni distribución geográfica, por lo que pueden existir sesgos hacia los segmentos sobrerrepresentados.
- Sin información sobre calibración de probabilidades: usar la salida como probabilidad fiable en decisiones de inversión requiere validación adicional.
- Licencia MIT: permite uso comercial y modificación, pero no exime de validar el modelo antes de usarlo en producción ni de cumplir la normativa financiera aplicable (MiFID II, SEC, etc.).
- Repo sin descargas ni likes y con model card en indonesio: la documentación es escasa y no hay evidencia de uso en producción.
- Los resultados de búsqueda web no aportan información relevante sobre el modelo; el único enlace externo encontrado es ajeno al artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/jniyla/NASDAQ-Financials-2024-2026-Final
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web.
