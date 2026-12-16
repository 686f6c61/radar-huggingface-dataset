# HZZ10Z/gta5-revenue-prediction-model

## Resumen

El modelo `gta5-revenue-prediction-model` es un regresor basado en Random Forest desarrollado por el usuario HZZ10Z como parte de una evaluacion academica de la asignatura Business Data Science (codigo MN1135). Su proposito es predecir el ingreso bruto total (`gross_revenue_usd`) derivado de las ventas de Grand Theft Auto V en consolas de novena generacion, es decir, PlayStation 5 y Xbox Series X|S.

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un estimador clasico de machine learning serializado con `joblib` y entrenado con `scikit-learn` 1.6.1. El pipeline transforma 47 columnas originales en 304 caracteristicas tras aplicar One-Hot Encoding a variables categoricas como pais, region, plataforma, edicion del juego, canal de venta y eventos promocionales.

Su relevancia es acotada: sirve como ejemplo docente de un flujo completo de regresion supervisada (preprocesado, escalado, ajuste y evaluacion) aplicado a un dominio concreto de analitica de negocio en la industria del videojuego, no como una herramienta general de prediccion financiera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn 1.6.1) |
| Parametros totales | no disponible (numero de arboles y profundidad no especificados) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | id (indonesio, segun metadatos de la model card) |
| Licencia | MIT |
| Formato de pesos | joblib (artefactos: `model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Random Forest Regressor, un ensamblado de arboles de decision entrenado mediante bagging. La model card indica que se trata de una version "optimizada" del bosque, pero no detalla hiperparametros como numero de estimadores, profundidad maxima, `max_features` ni criterio de division. Tampoco se especifica si se aplico busqueda de hiperparametros (Grid Search, Random Search u Optuna) ni la estrategia de validacion cruzada empleada.

El conjunto de entrenamiento procede del dataset de Kaggle "Video Game Sales Analytics GTA V PlayStation 5 dan Xbox", con 1.980 filas de observaciones transaccionales del periodo 2022-2026. Las 47 columnas originales se expandieron a 304 tras One-Hot Encoding. El pipeline incluye estandarizacion de columnas numericas mediante un `scaler` serializado aparte, y las predicciones requieren reindexar las columnas alineandolas con `feature_names`. No se menciona uso de tecnicas de regularizacion, ponderacion de clases ni metodos de explicabilidad como SHAP.

## Capacidades

- Prediccion de regresion sobre una unica variable objetivo continua: ingreso bruto en dolares estadounidenses (`gross_revenue_usd`).
- Procesamiento de 304 caracteristicas tabulares, combinando variables numericas (unidades vendidas, precio medio, descuento, jugadores online, ingresos por DLC y tarjetas Shark) y categoricas codificadas con One-Hot Encoding.
- Integracion con el ecosistema Python mediante `joblib` y `scikit-learn`.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Estimacion financiera interna en un estudio o distribuidora: el modelo puede proyectar ingresos brutos por plataforma (PS5 frente a Xbox Series X|S) a partir de variables operativas como unidades vendidas y precio medio, apoyando la planificacion presupuestaria trimestral.
- Planificacion de capacidad de servidores multijugador: al incorporar `online_players` y `peak_concurrent_players` como entradas, permite anticipar picos de carga y dimensionar infraestructura en funcion del ingreso esperado.
- Analisis de impacto de promociones: la inclusion de `discount_percentage`, `major_sale_event` y `special_event` permite simular escenarios de descuento y estimar su efecto sobre el ingreso bruto antes de lanzar una campana.
- Evaluacion de estrategias de monetizacion in-game: las variables `dlc_revenue_usd` y `shark_card_revenue_usd` permiten analizar la contribucion relativa de las compras microtransaccionales al total, aunque con la cautela de que la relacion es asociativa y no causal.
- Segmentacion por region y pais: al codificar `country` y `region`, el modelo puede comparar el ingreso esperado entre mercados y priorizar esfuerzos comerciales.
- Docencia y formacion en ciencia de datos: el repositorio sirve como caso practico reproducible de un pipeline de regresion completo (One-Hot Encoding, escalado, entrenamiento, evaluacion con MAE, RMSE y R²) para asignaturas de analitica de negocio.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el 20% de datos de prueba:

| Metrica | Valor |
|---|---|
| MAE | 608,7146 USD |
| RMSE | 2.115.933,3 USD |
| R² | 0,9509 (95,09%) |
| Precision con tolerancia de error <= 10% | 81,82% de los casos |
| Precision con tolerancia de error <= 20% | 94,95% de los casos |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo tabular basado en arboles serializado con joblib, la inferencia se ejecuta en CPU y el consumo de memoria depende del numero de arboles y de la profundidad, datos no publicados.
- GPU recomendadas: no aplica. scikit-learn no aprovecha aceleracion GPU para Random Forest en inferencia estandar.
- Cabe en cualquier equipo consumer: el tamano del repositorio es de 0,0 GB (redondeado), por lo que el modelo y sus artefactos auxiliares ocupan muy poco espacio en disco.
- Opciones de despliegue: carga directa con `joblib.load` en Python; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. La inferencia sobre 304 caracteristicas con un Random Forest es del orden de milisegundos por muestra en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HZZ10Z/gta5-revenue-prediction-model | Random Forest Regressor (tabular) | no disponible | no aplica | R² = 0,9509 en test propio | MIT | Hugging Face |
| Regresion lineal multiple (referencia generica) | Modelo lineal tabular | no aplica | no aplica | no disponible | no aplica | Implementable con scikit-learn |
| Gradient Boosting Regressor (referencia generica) | Ensemble de arboles secuencial | no disponible | no aplica | no disponible | no aplica | Implementable con scikit-learn o XGBoost |

No se dispone de comparativas publicadas frente a otros modelos especificos de prediccion de ingresos de videojuegos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo por valores extremos: el modelo tiende a subestimar transacciones de ingresos muy altos (por encima de 30.000 USD), segun reconoce el autor, porque los patrones de esos casos extremos no estan bien representados en el conjunto de entrenamiento.
- Dependencia de metricas operativas: la precision depende criticamente de la disponibilidad y fiabilidad de `online_players`. Una caida o interrupcion de servidores puede distorsionar las predicciones respecto a la realidad operativa.
- Relaciones no causales: las correlaciones aprendidas (por ejemplo, entre ingresos por DLC y ingreso total) son asociativas, no causales; no deben interpretarse como evidencia de efecto directo.
- Alcance restringido: el modelo solo es valido para el ecosistema PS5 y Xbox Series X|S en el periodo 2022-2026. No se recomienda su uso para PC, Nintendo, consolas de generaciones anteriores ni para otras franquicias.
- Dependencia de versiones: requiere scikit-learn 1.6.1 para cargar los artefactos; versiones distintas pueden provocar incompatibilidades de deserializacion.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos generativos, pero el modelo puede producir predicciones erroneas cuando las entradas se salen de la distribucion de entrenamiento.
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion, sin restricciones adicionales relevantes.
- Advertencia de produccion: al tratarse de un trabajo academico con 1.980 observaciones y sin validacion externa, no deberia desplegarse en decisiones financieras reales sin una revalidacion independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HZZ10Z/gta5-revenue-prediction-model
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/samekto/dataset-penjualan-gta-v-vr-ps5-and-xbox-x-s-22-26
