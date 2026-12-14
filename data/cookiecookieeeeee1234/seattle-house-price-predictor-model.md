# cookiecookieeeeee1234/seattle-house-price-predictor-model

## Resumen

Seattle House Price Predictor Model es un modelo de regresión supervisada desarrollado por el usuario cookiecookieeeeee1234 para estimar el valor de mercado de viviendas residenciales en el condado de King (Washington, Estados Unidos), que incluye el área metropolitana de Seattle. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un pipeline de scikit-learn basado en un Random Forest ajustado (tuned), serializado con joblib, que predice un precio continuo en dólares estadounidenses a partir de 35 características físicas y geográficas de la vivienda.

El modelo se entrenó sobre el dataset público King County House Sales de Kaggle, tras un proceso de limpieza que eliminó 49 registros con precio objetivo igual a cero y 7 filas con inconsistencias extremas, quedando 4.544 filas correspondientes a transacciones registradas entre el 2 de mayo y el 10 de julio de 2014. La tarea es de regresión pura con una única salida escalar y no incorpora generación de texto, razonamiento simbólico ni capacidades multimodales.

Su relevancia es acotada y de nicho: sirve como ejemplo didáctico de pipeline de machine learning tabular con transformaciones (escalado y one-hot encoding), y como utilidad de valuación instantánea para entornos financieros o inmobiliarios locales. El repositorio es de 0,1 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y se publica bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (ensemble de árboles de decisión) sobre pipeline de scikit-learn con escalado y one-hot encoding |
| Parametros totales | no disponible (no se documenta el número de árboles ni la profundidad; el artefacto pesa 0,1 GB) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica; el artefacto se distribuye en formato joblib de scikit-learn v1.6.1 |
| Idiomas soportados | indonesio (metadatos `language: id`); el modelo en sí no procesa lenguaje natural, solo datos tabulares |
| Licencia | MIT |
| Formato de pesos | joblib (`model_final.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Random Forest ajustado mediante búsqueda de hiperparámetros, encapsulado en un pipeline que aplica estandarización a las columnas numéricas y one-hot encoding a la variable categórica de ciudad. Las 35 características de entrada se agrupan en: variables numéricas principales (`sqft_living`, `sqft_basement`, `house_age`, `bedrooms`, `bathrooms`, `floors`), variables ordinales (`view` en escala 0-4 y `condition` en escala 1-5), variables binarias (`waterfront`, `is_renovated`) y 24 columnas de ciudad codificadas con one-hot encoding, con umbral de frecuencia mínima de 30 transacciones y agrupación de categorías raras en la clase `Other`.

El entrenamiento se realizó sobre 4.544 filas del dataset King County House Sales, con una partición holdout del 20 % para test. No se documenta el número de árboles, la profundidad máxima, el criterio de impureza ni el número de tokens (no aplica). No hay RLHF, DPO ni fases de ajuste por preferencias, al no ser un modelo generativo. La innovación técnica destacable es la inclusión de `house_age` calculado como 2014 menos el año de construcción, y la codificación dinámica de la ciudad en tiempo de inferencia mediante el artefacto `feature_names.joblib`.

## Capacidades

- Predicción de precio de vivienda residencial en dólares estadounidenses para el condado de King (Seattle y alrededores).
- Procesamiento de 35 características tabulares de entrada, incluyendo superficies, número de habitaciones, plantas, calidad de vistas, condición física, frente al agua y estado de renovación.
- Codificación one-hot dinámica de 24 submercados de ciudad con umbral de frecuencia mínima de 30 transacciones.
- Estandarización de columnas numéricas mediante un scaler serializado y reutilizable.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües: no procesa texto libre, solo datos estructurados.
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Valuación instantánea en entidades financieras: un banco hipotecario puede usar el modelo para obtener una estimación preliminar del valor de una vivienda en King County a partir de sus especificaciones físicas, como paso previo a la tasación formal de un appraiser.
- Filtrado previo de solicitudes de crédito hipotecario: el modelo permite descartar rápidamente solicitudes cuyo valor de garantía declarado se desvía de forma significativa de la estimación del modelo, reduciendo el volumen de tasaciones presenciales.
- Herramienta de soporte para agentes inmobiliarios locales: un agente puede introducir las características de una vivienda y obtener una referencia de precio de mercado para orientar la conversación con el cliente, siempre con la advertencia de que los datos son de 2014.
- Análisis exploratorio de mercado en cuadernos de ciencia de datos: el pipeline sirve como ejemplo reproducible de preprocesado tabular (escalado más one-hot encoding) y de evaluación con RMSE, MAE y R².
- Docencia y formación en machine learning: el repositorio incluye artefactos separados (`scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) que ilustran buenas prácticas de serialización y reutilización de transformaciones.
- Prototipado de APIs de valuación: el modelo se puede envolver en un servicio REST que reciba un JSON con las especificaciones de la vivienda y devuelva el precio estimado, dado que la inferencia con Random Forest es de baja latencia y no requiere GPU.
- Auditoría de sesgo geográfico: al incluir 24 submercados codificados, permite analizar cómo varía la predicción entre ciudades y detectar infrarrepresentación de zonas con pocas transacciones.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el holdout test (20 %):

| Metrica | Valor | Nota |
|---|---|---|
| RMSE | 222.926,41 USD | Sensible a desviaciones extremas |
| MAE | 125.342,13 USD | Desviación absoluta media en USD |
| R² | 60,32 % | Varianza del precio explicada por el modelo |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo es un Random Forest tabular que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier GPU consumer y en cualquier CPU convencional; el artefacto completo ocupa 0,1 GB en disco.
- Opciones de despliegue: carga directa con `joblib.load` en Python 3 con scikit-learn v1.6.1, envoltorio en FastAPI o Flask para servicio REST, o ejecución en cuadernos Jupyter.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del algoritmo (Random Forest sobre 35 features) se espera latencia de milisegundos en CPU, aunque no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | R² | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Seattle House Price Predictor Model | Random Forest (scikit-learn) | no disponible | no aplica | 60,32 % | MIT | Hugging Face (0 descargas) |
| Alternativas de regresión para King County | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (regresión tabular sobre King County House Sales) en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgo de infravaloración en propiedades de lujo: el autor documenta una under-prediction considerable para viviendas por encima de 1,50 millones de USD, por escasez de muestras de lujo y ausencia de variables de interiorismo o acabados.
- Validez temporal restringida: los datos cubren únicamente el ciclo de ventas del verano de 2014 en King County; el modelo no debe usarse para proyectar precios actuales sin ajuste por índice de inflación o reentrenamiento con datos recientes.
- Asunción de no causalidad: las relaciones aprendidas son correlaciones estadísticas del mercado, no relaciones causa-efecto.
- Cobertura geográfica limitada: solo 24 ciudades con al menos 30 transacciones; las categorías raras se agrupan en `Other`, lo que reduce la precisión en submercados poco representados.
- Dependencia estricta de versión: requiere scikit-learn v1.6.1; otras versiones pueden romper la compatibilidad de los artefactos joblib.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede producir predicciones absurdas ante entradas fuera de distribución sin señalizar incertidumbre.
- Restricciones de licencia: MIT permite uso comercial y modificación con atribución; no obstante, el uso en producción para decisiones crediticias exige validación regulatoria adicional.
- Idiomas: los metadatos declaran indonesio, pero el modelo no procesa lenguaje natural; la documentación está redactada en indonesio, lo que puede dificultar su adopción por equipos no familiarizados con ese idioma.
- Madurez del repositorio: 0 descargas y 0 likes, creado y actualizado el mismo día (2026-12-14), sin pipeline declarado en Hugging Face; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cookiecookieeeeee1234/seattle-house-price-predictor-model
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/shree1992/housedata
