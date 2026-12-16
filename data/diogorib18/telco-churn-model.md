# diogorib18/telco-churn-model

## Resumen

`diogorib18/telco-churn-model` es un clasificador tabular publicado en Hugging Face por el usuario diogorib18, orientado a la predicción de abandono de clientes (churn) en el sector de telecomunicaciones. Se trata de la versión `v1.1.0` de un pipeline de Histogram Gradient Boosting implementado con scikit-learn, empaquetado en formato joblib y etiquetado con el pipeline `tabular-classification`.

El modelo no es un modelo de lenguaje ni una red neuronal profunda de gran escala: es un estimador de machine learning clásico entrenado sobre datos tabulares de clientes de una única instantánea del tercer trimestre en California, según indica la model card. Su interés radica en servir como ejemplo reproducible de un flujo de clasificación tabular con control de calidad (quality gate) y esquema de características documentado en el repositorio.

El repositorio tiene un tamaño de 0.0 GB, sin descargas ni likes registrados, y la información pública disponible es mínima: no se detallan hiperparámetros, métricas numéricas ni condiciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Histogram Gradient Boosting (scikit-learn) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (formato joblib, sin cuantización) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | joblib (serialización de scikit-learn) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un pipeline de `HistGradientBoostingClassifier` de scikit-learn, un algoritmo de boosting de árboles de decisión basado en histogramas, diseñado para datos tabulares con variables numéricas y categóricas. La model card menciona explícitamente que se trata de la versión `v1.1.0` del pipeline, lo que sugiere iteraciones previas sobre el mismo proyecto.

El entrenamiento se realizó sobre una instantánea única de clientes de California correspondiente al tercer trimestre (Q3), según la descripción del autor. No se especifican el número de filas, el conjunto de características, la proporción de particiones train/validación/test, ni si hubo técnicas de calibración, búsqueda de hiperparámetros o ajuste de umbral. La model card remite a métricas de validación, quality gate y esquema de características en el propio repositorio, pero esos datos no están incluidos en la información proporcionada.

## Capacidades

- Clasificación binaria de abandono de clientes (churn) a partir de registros tabulares.
- Predicción sobre una única instantánea de datos (California Q3), sin soporte documentado para series temporales.
- Integración directa con el ecosistema scikit-learn mediante `joblib.load`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües documentadas.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Priorización de campañas de retención: el modelo puntúa a cada cliente con una probabilidad de churn, permitiendo ordenar las acciones comerciales por riesgo antes de que se produzca la baja.
- Segmentación de cartera para atención al cliente: los equipos pueden filtrar clientes de alto riesgo y asignar recursos de soporte proactivo solo a los casos con mayor probabilidad estimada.
- Integración en un pipeline batch diario: al estar en formato joblib y usar scikit-learn, puede ejecutarse en un job programado que lea la tabla de clientes y escriba las predicciones en un almacén de datos.
- Validación de modelos de referencia (baseline): sirve como punto de partida para comparar futuros modelos de churn más complejos, dado que su pipeline y esquema de características están documentados.
- Análisis exploratorio de factores de riesgo: aunque el modelo no se documenta como interpretable, los árboles de boosting permiten extraer importancias de características para entender qué variables impulsan la predicción.
- Prototipado en entornos con recursos limitados: al ser un modelo tabular ligero en joblib, puede desplegarse en contenedores pequeños o funciones serverless sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas de validación y un quality gate en el repositorio, pero no se incluyen valores numéricos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es tabular y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con CPU moderna, incluidos portátiles y contenedores de bajo coste.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integración en pipelines de scikit-learn, o exposición mediante un servicio REST (FastAPI, Flask) que envuelva la inferencia.
- Latencia y throughput estimados: no disponibles; dependerán del número de filas a puntuar y del hardware, pero al ser un modelo de árboles de boosting se espera una inferencia de milisegundos por lote pequeño en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| diogorib18/telco-churn-model | HistGradientBoosting (scikit-learn) | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas |
| XGBoost (referencia genérica) | Gradient boosting | no disponible | no aplica | no disponible | Apache 2.0 | Librería open source |
| LightGBM (referencia genérica) | Gradient boosting | no disponible | no aplica | no disponible | MIT | Librería open source |
| CatBoost (referencia genérica) | Gradient boosting | no disponible | no aplica | no disponible | Apache 2.0 | Librería open source |

La comparación es estructural: el modelo publicado es un artefacto entrenado y empaquetado, mientras que XGBoost, LightGBM y CatBoost son librerías de propósito general. No hay datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrenó con una instantánea de California Q3, por lo que puede reflejar sesgos geográficos y temporales de esa muestra.
- Riesgo de alucinación: no aplica en sentido estricto, pero el modelo puede producir predicciones sobreclientes fuera de la distribución de entrenamiento sin señalizar incertidumbre.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni secuencias; su esquema de características no está detallado en la información disponible.
- Restricciones de licencia: la licencia no está disponible, por lo que no se recomienda su uso comercial sin consultar al autor.
- Caveats para producción: el repositorio no presenta descargas ni validación externa, la documentación de métricas y quality gate reside fuera de la información disponible, y la instantánea única de entrenamiento limita su validez temporal y geográfica.
- No se documenta calibración de probabilidades, umbral de decisión ni estrategia de monitorización de deriva.

## Enlaces

- Hugging Face: https://huggingface.co/diogorib18/telco-churn-model
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
