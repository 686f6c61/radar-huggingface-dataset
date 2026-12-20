# 2716omar/housing-price-model

## Resumen

`2716omar/housing-price-model` es un modelo de regresión tabular publicado por el usuario 2716omar (Omar Abdelfattah Qasem) que predice el precio de una vivienda a partir de doce características: superficie, número de habitaciones, baños, plantas, acceso a carretera principal, habitación de invitados, sótano, calefacción de agua caliente, aire acondicionado, plazas de aparcamiento, zona preferente y estado del mobiliario. No es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn serializado con joblib, formado por un `StandardScaler` para las variables numéricas, un `OneHotEncoder` para las categóricas y una regresión Ridge entrenada sobre el logaritmo del precio.

El modelo se entrenó con el dataset `2716omar/housing-prices`, compuesto por 545 viviendas divididas en 80 % entrenamiento y 20 % test. El autor comparó cuatro algoritmos con validación cruzada de 5 particiones (Ridge, regresión lineal, gradient boosting y random forest) y seleccionó Ridge sobre log-precio por obtener el mejor R² en validación (0,656 frente a 0,599 y 0,596 de los modelos de árboles).

Su relevancia es limitada y de carácter didáctico: el repositorio ocupa 0,0 GB, no tiene descargas ni likes, y el propio autor advierte que el modelo solo es válido para el mercado inmobiliario del que proceden los datos. Resulta útil como ejemplo reproducible de un flujo completo de regresión tabular con transformación logarítmica del objetivo y comparación sistemática de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn: StandardScaler + OneHotEncoder + Ridge regression |
| Parametros totales | No disponible (modelo lineal; el número de coeficientes depende de las categorías one-hot resultantes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (pesos en punto flotante dentro de joblib) |
| Idiomas soportados | ar, en (etiquetas de la model card; las variables de entrada son cadenas en inglés como "yes"/"no" y estados de mobiliario) |
| Licencia | MIT |
| Formato de pesos | joblib (`housing_price_model.joblib`) |
| Libreria | scikit-learn (requiere `scikit-learn==1.10.0` segun la model card) |
| Tamano del repositorio | 0.0 GB |
| Tarea (pipeline) | tabular-regression |

## Arquitectura y entrenamiento

La arquitectura es un pipeline clásico de aprendizaje supervisado para datos tabulares. Las columnas numéricas (superficie, habitaciones, baños, plantas y plazas de aparcamiento) se estandarizan con `StandardScaler`; las columnas categóricas binarias (mainroad, guestroom, basement, hotwaterheating, airconditioning, prefarea) y el estado del mobiliario se codifican con One-Hot. Sobre esa representación se ajusta una regresión Ridge.

La decisión técnica más relevante es entrenar sobre el logaritmo del precio en lugar del precio bruto, para corregir la asimetría de la distribución (cola hacia precios altos), y revertir la predicción a la escala original al inferir. El autor comparó cuatro familias de modelos mediante validación cruzada de 5 particiones sobre el conjunto de entrenamiento: Ridge sobre log-precio (R² 0,656; MAE 724.362), regresión lineal (R² 0,649; MAE 747.209), gradient boosting sobre log-precio (R² 0,599; MAE 759.320) y random forest sobre log-precio (R² 0,596; MAE 760.196). Los modelos lineales superaron a los de árboles, lo que el autor atribuye al reducido tamaño de la muestra (545 viviendas) y a la relación casi lineal entre superficie y precio. No se menciona uso de RLHF, DPO ni técnicas de regularización adicionales más allá de la propia penalización L2 de Ridge.

## Capacidades

- Predicción de precio de vivienda a partir de 12 variables tabulares (numéricas y categóricas).
- Regresión puntual: devuelve un único valor de precio estimado por instancia.
- Inferencia por lotes mediante `model.predict()` sobre un DataFrame de pandas.
- Carga directa desde Hugging Face con `hf_hub_download` y `joblib.load`.
- No soporta generación de texto, razonamiento, código, matemáticas simbólicas ni visión.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no aplica; las entradas categóricas están fijadas en inglés ("yes"/"no", "furnished"/"semi-furnished"/"unfurnished").
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Tasación automática de vivienda en un mercado concreto: el modelo estima el precio a partir de las características del inmueble en menos de un milisegundo, adecuado para prototipos de portales inmobiliarios siempre que el mercado coincida con el del dataset de entrenamiento.
- Filtro de anuncios anómalos: comparar el precio publicado con la predicción del modelo y marcar como sospechosos aquellos con desviaciones superiores al 20 % (el error relativo medio declarado), para revisión manual.
- Valoración de cartera en herramientas internas: estimar el valor agregado de un conjunto de inmuebles en un script de análisis con pandas, aprovechando la inferencia por lotes.
- Material docente de regresión tabular: ejemplo reproducible de pipeline con estandarización, one-hot, transformación logarítmica del objetivo y comparación de modelos con validación cruzada.
- Línea base en proyectos de machine learning: punto de partida para comparar modelos más complejos sobre el mismo dataset de 545 viviendas.
- Simulación de sensibilidad al precio: variar una característica (por ejemplo, añadir aire acondicionado o una plaza de aparcamiento) y observar el cambio en la predicción para análisis exploratorio.
- Integración en APIs internas de scoring: el archivo joblib puede servirse desde un microservicio Flask o FastAPI con dependencias mínimas (scikit-learn, pandas, joblib).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| R² | 0.6554 | Test (20 % de 545 viviendas) |
| MAE | 964138 | Test |
| Error relativo medio | ~20 % | Test |

Comparación interna de modelos en validación cruzada de 5 particiones (datos del autor):

| Modelo | R² (CV) | MAE (CV) |
|---|---|---|
| Ridge (log-precio) | 0.656 | 724,362 |
| Linear Regression | 0.649 | 747,209 |
| Gradient Boosting (log-precio) | 0.599 | 759,320 |
| Random Forest (log-precio) | 0.596 | 760,196 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores. La unidad monetaria del MAE no se especifica en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es una regresión Ridge serializada en joblib y se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo: el repositorio ocupa 0,0 GB y las dependencias son scikit-learn, pandas y joblib.
- Opciones de despliegue: script Python con `joblib.load`, microservicio Flask/FastAPI, o integración en notebooks Jupyter. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (regresión lineal sobre unas pocas decenas de características) la inferencia es del orden de microsegundos a milisegundos por instancia en CPU.
- Dependencia crítica de versión: la model card indica `scikit-learn==1.10.0`; cargar el joblib con otra versión puede provocar errores o avisos de incompatibilidad.

## Comparativa con modelos similares

No hay modelos comparables publicados en la información disponible. Se trata de un modelo tabular específico de un dataset de 545 viviendas, sin equivalentes identificados en el material proporcionado. Como referencia interna, el propio autor compara su Ridge con regresión lineal, gradient boosting y random forest sobre el mismo dataset (ver sección de benchmarks).

## Limitaciones y advertencias

- Muestra muy pequeña (545 viviendas, 80/20): el modelo no generaliza a mercados inmobiliarios distintos del dataset de origen, tal como advierte el autor.
- Error elevado en viviendas de gama alta: al haber pocas instancias de precios muy altos, la predicción empeora en esa cola de la distribución.
- MAE en test de 964.138 frente a 724.362 en validación cruzada: indica cierta degradación al pasar a datos no vistos, coherente con el tamaño reducido del conjunto.
- R² de 0,655 implica que aproximadamente un tercio de la varianza del precio no queda explicada por las variables de entrada.
- Dependencia estricta de la versión de scikit-learn (1.10.0 según la model card): riesgo de incompatibilidad al desplegar en entornos con otras versiones.
- Las variables categóricas están codificadas en inglés; entradas en otro idioma o con valores distintos de los esperados ("yes"/"no", "furnished"/"semi-furnished"/"unfurnished") producirán errores o codificaciones incorrectas.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución y sin garantía; no obstante, la validez predictiva del modelo sigue limitada al dominio de los datos.
- No apto para decisiones de crédito hipotecario, tasaciones oficiales ni producción sin validación adicional sobre datos del mercado objetivo.
- Sesgos conocidos: no se documentan análisis de sesgo por zona geográfica, tipo de vivienda ni características socioeconómicas; el dataset no incluye ubicación explícita, lo que limita la representatividad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/housing-price-model
- Dataset de entrenamiento: https://huggingface.co/datasets/2716omar/housing-prices
- Archivos del repositorio citados en la model card: `housing_price_model.joblib`, `train.py`, `metrics.json`, `housing-analysis.ipynb` (accesibles desde la página del modelo en Hugging Face)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
