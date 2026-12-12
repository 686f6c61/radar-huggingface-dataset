# iaac-maai/team5-melbourne-price-prediction

## Resumen

`team5-melbourne-price-prediction` es un pipeline de scikit-learn para regresión tabular que estima el precio de venta de viviendas en Melbourne (Australia). Lo desarrolla el equipo 5 del programa IAAC MAAI dentro de un ejercicio académico de métodos de IA, y se publica en Hugging Face con licencia MIT. No es un modelo de lenguaje ni una red neuronal: es un `HistGradientBoostingRegressor` de scikit-learn con hiperparámetros ajustados mediante `GridSearchCV` y un preprocesado completo encapsulado en un `Pipeline`.

El modelo resuelve un problema acotado: predecir `log10` del precio en dólares australianos a partir de 19 variables derivadas de un anuncio inmobiliario (número de habitaciones, baños, superficie del terreno, año de construcción, coordenadas, código postal, etc.). Se entrenó sobre una versión limpia de 12.078 filas del conocido dataset Melbourne Housing Market de Kaggle, que cubre ventas entre febrero de 2016 y marzo de 2018.

Su relevancia es fundamentalmente didáctica y de referencia: muestra un flujo reproducible de limpieza, ingeniería de variables, ajuste de hiperparámetros y evaluación honesta con métricas en escala original (MAE, RMSE, MAPE). El autor declara explícitamente que no debe usarse para decisiones financieras de alto riesgo, préstamos, inversión o tasación oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de scikit-learn con `HistGradientBoostingRegressor` (gradient boosting sobre histogramas) |
| Parametros totales | no disponible (modelo arbóreo; el número depende de los árboles y hojas ajustados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular fija de 19 columnas) |
| Tipos de cuantizacion | no disponible (no aplica a modelos arbóreos de sklearn) |
| Idiomas soportados | no disponible (no procesa texto libre; solo variables tabulares) |
| Licencia | MIT (código y pesos del modelo); el dataset subyacente es CC BY-NC-SA 4.0 |
| Formato de pesos | `joblib` (`melbourne_best_model.joblib`) |

## Arquitectura y entrenamiento

El estimador es un `HistGradientBoostingRegressor` de scikit-learn, una implementación de gradient boosting que discretiza las variables continuas en histogramas para acelerar el entrenamiento y reducir memoria. El pipeline incluye imputación por mediana y escalado para variables numéricas, e imputación por categoría más frecuente y one-hot encoding para variables nominales. El ajuste de hiperparámetros se realizó con `GridSearchCV` y validación cruzada de 5 folds, explorando learning rate, número máximo de nodos hoja y 300 iteraciones. La semilla aleatoria es 42.

La variable objetivo es `log10(Price)` en AUD, lo que estabiliza la distribución fuertemente sesgada de los precios; las predicciones se revierten con `10 ** log_price`. La localización se modela mediante one-hot encoding de `Postcode` más `Distance`, `Latitude`, `Longitude` y una variable derivada `DistanceZone`. El autor documenta un experimento de ablación: al barajar conjuntamente los campos de localización en el conjunto de test, el R² cae de 0,891 a -0,077, lo que evidencia una dependencia muy fuerte de la geografía (sin implicación causal). El conjunto de entrenamiento limpio contiene 12.078 de las 34.857 filas originales, con ventas entre febrero de 2016 y marzo de 2018.

## Capacidades

- Regresión tabular sobre 19 variables de entrada con salida en escala logarítmica del precio.
- Ingeniería de variables incluida en el pipeline: `HouseAge`, `LandPerRoom`, `BathPerRoom`, `HasCarSpace`, `IsHouse`, `DistanceZone`, `SaleYear`, `SaleMonth`.
- Manejo de valores ausentes mediante imputación (mediana para numéricas, categoría más frecuente para nominales).
- Codificación one-hot de `Postcode` para capturar efectos de localización.
- Reproducibilidad completa: notebooks de limpieza y modelado, `requirements.txt` con dependencias fijadas y semilla 42.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es exclusivamente un regresor numérico.

## Casos de uso

- Análisis exploratorio para estudiantes de arquitectura y diseño urbano: el modelo permite comparar patrones de precio por código postal, distancia al centro y tipo de vivienda dentro del periodo 2016-2018, como material didáctico en asignaturas de métodos de IA.
- Comparación de propiedades similares en fase de investigación inicial: dado un conjunto de atributos de un inmueble, se obtiene una estimación orientativa que sirve como punto de partida para discutir rangos de precio, nunca como tasación.
- Docencia de pipelines de scikit-learn: el repositorio sirve como ejemplo completo de `Pipeline` + `ColumnTransformer` + `GridSearchCV` con evaluación en escala original (MAE, RMSE, MAPE), útil en cursos de machine learning aplicado.
- Estudio de sensibilidad a la localización: la ablación documentada (caída de R² de 0,891 a -0,077 al barajar variables geográficas) permite ilustrar en clase la importancia del feature engineering geoespacial.
- Benchmark interno de modelos tabulares: sirve como baseline reproducible (Random Forest R² ≈ 0,86; Gradient Boosting R² ≈ 0,87; HGB ajustado R² = 0,891) para comparar aproximaciones en problemas de regresión inmobiliaria.
- Análisis de error por rangos de precio: el desglose por quintiles (MAE ≈ 331.932 AUD y MAPE 15,01% en el quintil superior) permite estudiar en qué segmentos falla más el modelo y por qué.
- Prototipado de APIs de estimación con fines educativos: el modelo se carga con `joblib` y `hf_hub_download`, por lo que puede exponerse en un endpoint de demostración claramente etiquetado como no apto para producción financiera.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test retenido:

| Metrica | Resultado |
|---|---:|
| R² (log10 price) | 0,891 |
| MAE (AUD) | 151.671 |
| RMSE (AUD) | 252.604 |
| MAPE (precio) | 13,49% |
| Predicciones dentro de ±20% del precio real | 79,3% |

Comparativa interna reportada por el autor:

| Modelo | R² (log10 price) | Notas |
|---|---:|---|
| HistGradientBoostingRegressor ajustado | 0,891 | Modelo publicado; ajuste ~2,2× más rápido que GB |
| Gradient Boosting | 0,87 ± 0,01 | Variación de puntuación solapada con RF |
| Random Forest | 0,86 ± 0,01 | Variación de puntuación solapada con GB |
| Regresión lineal ordinaria | inestable | R² muy negativo y errores no finitos tras inverse-transform por predictores correlacionados y one-hot de postcode |

Desglose por quintiles de precio real: el quintil superior (1,465-8,0 M AUD) presenta el mayor MAE en dólares (≈331.932 AUD) y el MAPE más alto (15,01%); el quintil inferior también muestra MAPE elevado (14,81%).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo cabe en memoria RAM convencional (repositorio de 0,1 GB, artefacto `joblib` de tamaño reducido).
- GPU recomendadas: no aplica; scikit-learn ejecuta en CPU.
- Cabe en cualquier portátil consumer: el entrenamiento y la inferencia son viables en CPU de escritorio o portátil sin acelerador.
- Opciones de despliegue: carga directa con `joblib` en Python, servicio REST con FastAPI o Flask, integración en notebooks Jupyter; no es compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible en la información proporcionada; por la naturaleza del estimador, la inferencia por fila es del orden de milisegundos en CPU, aunque no se publica una medición formal.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| team5-melbourne-price-prediction | HGB (sklearn) | no disponible | no aplica | R² = 0,891 en test | MIT (modelo); CC BY-NC-SA 4.0 (dataset) | Hugging Face + GitHub |
| Random Forest (mismo estudio) | Ensemble de árboles | no disponible | no aplica | R² = 0,86 ± 0,01 | MIT (código del estudio) | Reproducible desde el repositorio |
| Gradient Boosting (mismo estudio) | Boosting clásico | no disponible | no aplica | R² = 0,87 ± 0,01 | MIT (código del estudio) | Reproducible desde el repositorio |
| Regresión lineal ordinaria (mismo estudio) | Modelo lineal | no disponible | no aplica | Inestable (R² muy negativo) | MIT (código del estudio) | Reproducible desde el repositorio |

No se identifican en la información disponible otros modelos públicos comparables específicos para predicción de precios de Melbourne con los que establecer una comparación externa.

## Limitaciones y advertencias

- Uso restringido: el autor prohíbe explícitamente su uso para préstamos, inversión, fiscalidad, decisiones legales, publicación o compraventa de inmuebles y cualquier uso financiero de alto riesgo.
- Datos históricos y geográficamente limitados: cubre solo Melbourne entre febrero de 2016 y marzo de 2018; no refleja condiciones económicas actuales.
- Sin intervalos de incertidumbre: el modelo devuelve una estimación puntual sin cuantificar la confianza.
- Dependencia extrema de la localización: la ablación muestra que al barajar las variables geográficas el R² cae a -0,077; el modelo puede fallar ante códigos postales poco representados.
- Error elevado en los extremos: el quintil superior de precio presenta MAE ≈ 331.932 AUD y MAPE 15,01%; el quintil inferior, MAPE 14,81%.
- Rendimiento inferior en propiedades atípicas, categorías raras y rangos de precio poco representados en el entrenamiento.
- Sesgos potenciales derivados del dataset original (Domain.com.au), que puede no representar todo el mercado inmobiliario de Melbourne.
- Licencia del dataset: CC BY-NC-SA 4.0 restringe el uso comercial y exige compartir adaptaciones bajo la misma licencia; el modelo MIT no exime de cumplir la licencia del dato subyacente si se redistribuye.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede producir predicciones plausibles y muy alejadas del valor real en entradas fuera de distribución.
- No soporta texto libre, imágenes ni audio: solo acepta las 19 columnas tabulares especificadas; cualquier otra entrada debe transformarse previamente con el mismo pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iaac-maai/team5-melbourne-price-prediction
- Repositorio GitHub con notebooks y `requirements.txt`: https://github.com/iaac-maai/5-day2-assignment
- Dataset Melbourne Housing Market en Kaggle: https://www.kaggle.com/datasets/anthonypino/melbourne-housing-market
