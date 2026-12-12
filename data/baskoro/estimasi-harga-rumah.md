# baskoro/estimasi-harga-rumah

## Resumen

`baskoro/estimasi-harga-rumah` es un modelo de regresion tabular publicado en Hugging Face por el usuario baskoro, orientado a la estimacion de precios de anuncios de vivienda unifamiliar (1-2 plantas) en la region de Jabodetabek (Jakarta y su area metropolitana). No es un modelo de lenguaje ni una red neuronal profunda: se trata de un conjunto de tres `HistGradientBoostingRegressor` de scikit-learn entrenados sobre el logaritmo del precio, que devuelven una estimacion puntual junto con un intervalo calibrado P10-P90.

El modelo resuelve un problema acotado de valoracion inmobiliaria a partir de variables estructuradas: provincia, ciudad, area, superficie de terreno, superficie construida, numero de plantas, estado de conservacion y mobiliario. Es relevante como ejemplo de pipeline completo de machine learning tabular empaquetado con FastAPI y Streamlit, mas que por su rendimiento o su tamano.

El repositorio tiene un tamano de 0.0 GB (pesos en `artifacts/`), sin descargas ni likes en el momento de la consulta, y fue creado el 12 de diciembre de 2026. La informacion publica es muy limitada: no hay ficha tecnica de hiperparametros, dataset ni metricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre arboles de decision (`HistGradientBoostingRegressor`, scikit-learn); tres modelos sobre log(precio) |
| Parametros totales | no disponible (no aplica: modelo basado en arboles) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (entrada tabular de 8 variables) |
| Tipos de cuantizacion | no aplica; serializacion via joblib |
| Idiomas soportados | id (indonesio); las variables categoricas estan en indonesio |
| Licencia | no disponible |
| Formato de pesos | joblib (artefactos de scikit-learn en `artifacts/`) |

## Arquitectura y entrenamiento

El modelo emplea `HistGradientBoostingRegressor`, la implementacion de gradient boosting de scikit-learn basada en histogramas de features, con soporte nativo de valores faltantes y de variables categoricas. Se entrenan tres instancias sobre la transformacion logaritmica del precio: presumiblemente una para la prediccion central y dos para los cuantiles P10 y P90 del intervalo del 80%, aunque la model card no detalla la configuracion exacta de cada estimador.

Las variables de entrada son provincia, ciudad, area, luas tanah (superficie de terreno), luas bangunan (superficie construida), jumlah lantai (numero de plantas), kondisi (estado) y perabot (mobiliario). No se especifican el numero de arboles, la profundidad maxima, la tasa de aprendizaje, el tamano del dataset ni el esquema de validacion. Tampoco se documenta ningun proceso de calibracion mas alla de la mencion a un intervalo P10-P90 "ya calibrado". El pipeline incluye scripts de entrenamiento (`ml/train.py`), un backend FastAPI (`backend/main.py`) y un frontend Streamlit (`frontend/app.py`), ademas de `Dockerfile` y `start.sh` para despliegue como Hugging Face Space.

## Capacidades

- Regresion tabular: estima el precio de anuncio de una vivienda a partir de ocho variables estructuradas.
- Prediccion con intervalo: devuelve un rango razonable del 80% (P10-P90 calibrado) junto con la estimacion puntual.
- Manejo de variables categoricas de alta cardinalidad (provincia, ciudad, area) mediante el soporte nativo de `HistGradientBoostingRegressor`.
- Inferencia via API HTTP (FastAPI) y interfaz web (Streamlit).
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Ambito geografico limitado a Jabodetabek y a vivienda unifamiliar de 1-2 plantas.

## Casos de uso

- Valoracion rapida de anuncios inmobiliarios: dado un listado con provincia, ciudad, area, superficies, plantas, estado y mobiliario, el modelo devuelve un precio de referencia y un rango P10-P90 para detectar anuncios fuera de mercado.
- Herramienta de soporte a compradores: un portal puede mostrar al usuario si el precio publicado esta dentro del intervalo calibrado, usando la API FastAPI como servicio interno.
- Analisis de mercado por zona: ejecutando el modelo sobre lotes de anuncios se obtienen distribuciones de precio por area y ciudad que permiten comparar barrios.
- Integracion en flujos de tasacion preliminar: como primera estimacion antes de una tasacion profesional, aprovechando la salida con intervalo para comunicar incertidumbre.
- Demo o prototipo educativo: el stack FastAPI + Streamlit + Docker sirve como plantilla reproducible para desplegar un modelo tabular en un Hugging Face Space.
- Filtrado de anomalias en plataformas de anuncios: los residuos entre precio publicado y prediccion pueden marcar listados sospechosos o mal categorizados.
- Enriquecimiento de datasets: generar una variable de precio esperado para modelos posteriores de ranking o recomendacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia corre en CPU.
- GPU: no necesaria. Cualquier CPU moderna es suficiente para un `HistGradientBoostingRegressor` con pocas features.
- Cabe en cualquier equipo consumer, incluidos portatiles de gama baja y contenedores con poca memoria.
- Opciones de despliegue: FastAPI + Uvicorn (segun la model card), Streamlit para el frontend, Docker mediante el `Dockerfile` y `start.sh` incluidos. Tambien es posible cargar los artefactos joblib directamente en un script de Python con scikit-learn.
- Latencia y throughput: no disponibles en la informacion proporcionada; por la naturaleza del modelo se espera latencia de milisegundos por peticion en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de valoracion inmobiliaria en la region ni metricas que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El propio autor advierte que las salidas reflejan precios de anuncio, no precios de transaccion; pueden estar sesgadas al alza respecto al valor real de mercado.
- Ambito geografico restringido a Jabodetabek y a vivienda unifamiliar de 1-2 plantas; fuera de ese dominio las predicciones no son fiables.
- Sin licencia declarada: no se puede asumir permiso para uso comercial sin consultar al autor.
- Sin metricas publicadas (MAE, RMSE, R2, cobertura del intervalo): no es posible evaluar la calidad del modelo antes de usarlo.
- Sin documentacion de hiperparametros, tamano de dataset ni fecha de los datos de entrenamiento; el riesgo de deriva temporal en precios inmobiliarios no esta cuantificado.
- Variables categoricas unicamente en indonesio; no hay soporte multilingue.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion por terceros.
- El despliegue como Space Docker requiere Hugging Face Pro segun la model card, lo que limita la reproduccion directa del entorno del autor.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si de extrapolacion silenciosa: entradas fuera del rango de entrenamiento produciran predicciones sin aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baskoro/estimasi-harga-rumah
