# ADITTT12/pakwheels-used-car-price-predictor

## Resumen

El modelo `pakwheels-used-car-price-predictor`, publicado por el usuario ADITTT12 en Hugging Face, es un regresor de bosque aleatorio (Random Forest Regressor) entrenado con scikit-learn para estimar el precio de mercado de coches usados en Pakistán a partir de anuncios del portal PakWheels. No se trata de un modelo de lenguaje ni de una red neuronal: es un pipeline de aprendizaje automático tabular clásico que recibe ocho variables de entrada (marca, modelo, año, kilometraje, combustible, transmisión, cilindrada y ciudad) y devuelve un precio en rupias pakistaníes (PKR).

El modelo se entrenó sobre 10.589 anuncios recogidos el 28 de septiembre de 2026, con una división 80/20 (8.471 filas de entrenamiento y 2.118 de prueba) y una búsqueda de hiperparámetros mediante validación cruzada de 5 particiones con Grid Search. Las ocho variables originales se codifican en 66 columnas de características (variables dummy para categóricas y escalado para las numéricas), y la variable objetivo se modela en escala logarítmica para corregir la asimetría de la distribución de precios.

Su relevancia es acotada y muy específica: sirve como utilidad de valoración para concesionarios, particulares y plataformas de compraventa de coches en Pakistán. No es un modelo fundacional, no procesa texto libre ni imágenes, y su licencia no está declarada, lo que limita su uso comercial sin aclaración previa del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn), pipeline tabular con codificación dummy y escalado |
| Parametros totales | no disponible (el número de árboles y su profundidad no se detalla en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 8 variables, expandida a 66 columnas) |
| Tipos de cuantizacion | no aplica (modelo serializado con joblib; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | indonesio (id) e inglés (en) en la documentación; los datos subyacentes son de Pakistán |
| Licencia | no disponible |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es un Random Forest Regressor de scikit-learn, es decir, un conjunto de árboles de decisión entrenados sobre submuestras bootstrap con selección aleatoria de características en cada división. La model card indica que los hiperparámetros se optimizaron mediante Grid Search con validación cruzada de 5 particiones, aunque no se publican los valores finales seleccionados (número de árboles, profundidad máxima, mínimo de muestras por hoja, etc.). El preprocesado incluye la conversión del año de fabricación en una variable de antigüedad (`age = 2026 - year`), la agrupación de marcas, modelos y ciudades poco frecuentes en la categoría `Other`, la codificación one-hot de las variables categóricas y el escalado de las numéricas con un `StandardScaler` serializado.

El entrenamiento se realizó sobre `pakwheels_used_cars_2026_clean.csv`, un conjunto de 10.589 anuncios con ocho variables de entrada. La variable objetivo (`price_pkr`) se transformó con logaritmo antes del ajuste y las predicciones se revierten con la función exponencial, una práctica habitual para estabilizar la varianza en distribuciones de precios muy sesgadas. No se documenta ningún proceso de validación humana, ajuste fino supervisado adicional ni mecanismo de calibración más allá del propio Grid Search. La versión de referencia del entorno es `scikit-learn==1.6.1`, dato relevante porque la compatibilidad de los artefactos joblib depende de la versión de la librería.

## Capacidades

- Regresión tabular: estima un precio continuo en PKR a partir de ocho variables de un vehículo usado.
- Codificación robusta de categorías: agrupa marcas, modelos y ciudades poco frecuentes en `Other` para evitar sobreajuste a categorías raras.
- Manejo de distribuciones asimétricas: modela el precio en escala logarítmica y lo revierte a PKR en la predicción.
- Cobertura de tipos de combustible: petróleo, híbrido, diésel, PHEV, eléctrico, CNG y LPG.
- Cobertura de transmisión binaria: manual (0) y automática (1).
- Soporte para vehículos eléctricos: acepta `engine_cc = 0` para coches eléctricos.
- Serialización portable: artefactos joblib cargables con `huggingface_hub` y `joblib`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un regresor puro.

## Casos de uso

- Valoración de stock para concesionarios: un concesionario de coches usados en Lahore o Karachi puede introducir las especificaciones de cada unidad y obtener una estimación de precio de referencia para fijar el precio de venta o negociar la compra.
- Tasación rápida para particulares: un vendedor particular puede estimar el precio razonable de su coche antes de publicar el anuncio, con un error medio absoluto de aproximadamente 501.103 PKR según la model card.
- Motor de precios para marketplaces: una plataforma de anuncios clasificados puede integrar el modelo como servicio de sugerencia de precio al publicar un vehículo, usando las ocho variables del formulario.
- Detección de anuncios anómalos: comparar el precio publicado con la predicción del modelo permite marcar anuncios sospechosamente baratos o caros para revisión manual.
- Análisis de mercado por ciudad: agregando predicciones por ciudad y marca se pueden construir informes de tendencias de precios relativos entre Lahore, Karachi, Islamabad y Rawalpindi.
- Herramienta interna de peritaje: como primera estimación en flujos de tasación, siempre acompañada de inspección física, dado que el modelo no incorpora condición del vehículo.
- Prototipado rápido de APIs de valoración: al ser un artefacto joblib pequeño (repo de 0,2 GB), se puede desplegar en un endpoint ligero con FastAPI o Flask sin infraestructura GPU.

## Benchmarks y rendimiento

La model card reporta las siguientes métricas sobre el conjunto de prueba de 2.118 filas:

| Metrica | Valor | Nota |
|---|---|---|
| RMSE | 1.386.662 PKR | Error cuadrático medio en escala original |
| MAE | 501.103 PKR | Error absoluto medio |
| Error absoluto mediano | 244.442 PKR | Mediana del error absoluto |
| R² | 0,9378 | Explica el 93,78 % de la varianza del precio |
| MAPE | 12,73 % | Error porcentual absoluto medio |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo es un Random Forest serializado en joblib; no requiere GPU y puede ejecutarse en cualquier CPU moderna.
- VRAM estimada: 0 GB (no usa GPU).
- RAM estimada: no disponible con precisión, pero el repositorio completo ocupa 0,2 GB, por lo que la carga en memoria es del orden de cientos de MB.
- GPU recomendadas: no aplica; no se obtiene ventaja del uso de GPU con scikit-learn para este tipo de modelo.
- Cabe en cualquier equipo de consumo: portátil, contenedor pequeño o función serverless.
- Opciones de despliegue: FastAPI, Flask, BentoML, MLflow o cualquier servicio que cargue artefactos joblib; requiere `scikit-learn==1.6.1` para compatibilidad de serialización.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo, se espera latencia de milisegundos por predicción en CPU, pero no se publica ninguna medición.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia categórica, alternativas habituales para regresión tabular de precios serían Gradient Boosting (XGBoost, LightGBM, CatBoost) o regresiones lineales regularizadas, pero no se han publicado comparaciones directas con este modelo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pakwheels-used-car-price-predictor | no disponible | no aplica | R² 0,9378; MAPE 12,73 % | no disponible | Hugging Face |
| Alternativas de boosting (XGBoost, LightGBM, CatBoost) | no disponible | no aplica | no disponible | según librería | amplia |
| Regresión lineal regularizada | no disponible | no aplica | no disponible | según implementación | amplia |

## Limitaciones y advertencias

- Sensibilidad en el segmento de lujo: la precisión baja en coches de más de 30 millones de PKR, donde el modelo tiende a infravalorar por escasez de muestras premium.
- No incorpora condición física: no tiene en cuenta estado de la carrocería, historial de accidentes, estado del motor o interior, ni documentación del vehículo, factores que pueden alterar sustancialmente el precio real.
- Validez temporal limitada: el modelo refleja el mercado pakistaní en torno a septiembre de 2026; los precios pueden desviarse con el tiempo por inflación, tipos de cambio o cambios regulatorios.
- Categorías raras: marcas, modelos y ciudades poco frecuentes se agrupan en `Other`, lo que reduce la precisión para esos casos.
- Relación asociativa, no causal: las predicciones reflejan correlaciones aprendidas, no relaciones causa-efecto.
- Licencia no declarada: no se especifican términos de uso comercial; es necesario contactar con el autor antes de integrarlo en producción.
- Dependencia de versión: los artefactos joblib requieren `scikit-learn==1.6.1`; otras versiones pueden fallar al deserializar.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de predicciones poco fiables fuera del dominio de entrenamiento (vehículos atípicos, precios extremos).
- Idiomas: la documentación está en indonesio e inglés; los datos subyacentes son de Pakistán, por lo que no es trasladable directamente a otros mercados sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ADITTT12/pakwheels-used-car-price-predictor
- Portal de datos de origen: https://www.pakwheels.com/used-cars/
- Librería scikit-learn: https://scikit-learn.org/
- Documentación de joblib: https://joblib.readthedocs.io/
- huggingface_hub: https://huggingface.co/docs/huggingface_hub
