# bhavin273/dynamic-parking-demand-model

## Resumen

El modelo `dynamic-parking-demand-model` es un regresor XGBoost publicado por el usuario bhavin273 en Hugging Face. Su proposito es predecir un factor de demanda de aparcamiento en un rango de 1,0 a 2,0 a partir de la localizacion (celdas H3) y de caracteristicas temporales, de modo que un sistema de precios dinamicos pueda ajustar las tarifas de estacionamiento segun la demanda prevista. No es un modelo de lenguaje ni una red neuronal: es un modelo de machine learning tabular clasico entrenado con XGBoost 2.0.0 sobre datos historicos de ocupacion de aparcamiento con granularidad horaria.

El modelo se distribuye como un archivo pickle que contiene el estimador, un codificador de etiquetas para las celdas H3 y la lista de caracteristicas esperadas. El repositorio ocupa aproximadamente 0,1 GB y se publica bajo licencia MIT. La model card describe un caso de uso orientado a ciudades inteligentes, optimizacion de ingresos para operadores de aparcamiento y prevision de disponibilidad.

La relevancia de este modelo es limitada fuera de su nicho: se trata de un artefacto de un proyecto concreto, sin descargas ni valoraciones en el momento de la consulta, sin metricas de rendimiento publicadas y con dependencias de infraestructura (MongoDB) para su uso en produccion. Resulta util como ejemplo de pipeline de precios dinamicos basado en XGBoost, pero no como componente generico listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost Regressor (arboles de decision potenciados por gradiente) |
| Parametros totales | no disponible (no es una red neuronal; 600 arboles, profundidad maxima 8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; ventana temporal horaria) |
| Tipos de cuantizacion | no disponible (no aplica a XGBoost en formato pickle) |
| Idiomas soportados | no disponible (modelo numerico, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | pickle (`.pkl`) con el estimador, el encoder y la lista de features |

## Arquitectura y entrenamiento

El modelo es un `XGBRegressor` con `n_estimators=600`, `learning_rate=0.05`, `max_depth=8`, `subsample=0.9`, `colsample_bytree=0.8` y objetivo `reg:squarederror`. Las caracteristicas de entrada se dividen en tres grupos: temporales (`hour_sin`, `hour_cos`, `Weekday`, `Month`, `Quarter`, `is_weekend`, `isHoliday`), espaciales (`h3_cell_enc`, `neighbor_availability`) y de tendencia (`day_number`, `trend_sq`). La codificacion ciclica de la hora y la inclusion de una tendencia cuadratica permiten capturar estacionalidad diaria y patrones no lineales a lo largo del tiempo.

El entrenamiento se realizo con datos horarios de ocupacion de aparcamiento correspondientes a un ano, con cobertura de varias celdas H3 a resolucion de 5 km. El preprocesado incluye codificacion por etiquetas para las variables categoricas y codificacion ciclica para el tiempo. La estrategia de validacion es un split temporal por celda H3, reservando las ultimas 24 horas como conjunto de validacion. El framework utilizado es scikit-learn 1.3.0 y XGBoost 2.0.0 sobre Python 3.11. No se documenta el numero exacto de filas de entrenamiento, la composicion del dataset ni si se aplico algun tipo de regularizacion adicional o ajuste de hiperparametros.

## Capacidades

- Prediccion de un factor de demanda de aparcamiento en el rango 1,0 a 2,0 para una celda H3 y una marca temporal dadas.
- Manejo de estacionalidad horaria mediante codificacion ciclica (`hour_sin`, `hour_cos`).
- Diferenciacion entre dias laborables, fines de semana y festivos (`is_weekend`, `isHoliday`).
- Captura de tendencia temporal a medio plazo mediante `day_number` y `trend_sq`.
- Uso de informacion de disponibilidad en celdas vecinas (`neighbor_availability`).
- Inferencia por lotes o en tiempo real a traves de una API HTTP desplegada en Render (segun la model card).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Tarificacion dinamica de aparcamiento: el modelo predice el factor de demanda (1,0x a 2,0x) para una celda H3 y una hora concretas, y el sistema de gestion multiplica la tarifa base por ese factor. Es adecuado porque la salida esta disenada explicitamente como multiplicador de precio.
- Gestion de aparcamiento en ciudades inteligentes: integrado en un panel de control que consulta la API `/predict` con la celda H3 y el timestamp actual para mostrar la presion de demanda por zona.
- Optimizacion de ingresos para operadores: el operador puede simular escenarios de precio y estimar ingresos por celda y franja horaria usando las predicciones del modelo como entrada de un motor de optimizacion.
- Prevision de disponibilidad: combinando el factor de demanda con la capacidad de plazas de cada celda se puede estimar la ocupacion esperada y anticipar saturacion.
- Planificacion de refuerzos operativos: los picos de demanda previstos permiten asignar mas personal de vigilancia o mantenimiento en las zonas y horas con mayor factor.
- Analisis de series temporales urbanas: el modelo sirve como baseline para estudios de movilidad al comparar la demanda predicha con la observada en nuevas zonas o periodos.
- Prototipado de sistemas de precios: al ser un modelo ligero en pickle y con licencia MIT, es facil de integrar en prototipos academicos o pruebas de concepto de politicas de tarificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye marcadores de posicion sin rellenar para la metrica R² de validacion y para las metricas del conjunto de test, por lo que no existen datos numericos de rendimiento verificables.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; XGBoost con 600 arboles y profundidad 8 se ejecuta en CPU con consumo de memoria del orden de cientos de MB.
- GPU recomendadas: no es necesaria GPU; el modelo funciona en CPU. Cualquier GPU con soporte de XGBoost (por ejemplo, A100, H100, RTX 4090) podria acelerar la inferencia por lotes, pero no se documenta ningun requisito.
- Cabe en cualquier GPU consumer y en equipos sin GPU; el repositorio ocupa aproximadamente 0,1 GB.
- Opciones de despliegue: carga directa con `pickle` y `huggingface_hub`; API HTTP propia (la model card menciona un despliegue en Render con endpoint `/predict`); integracion en servicios Python con scikit-learn y XGBoost 2.0.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card indica que en produccion se requiere una conexion a MongoDB para recuperar caracteristicas, lo que anade latencia de red no cuantificada.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de prediccion de demanda de aparcamiento con XGBoost publicados en Hugging Face. Como referencia generica de la categoria, cualquier regresor de gradient boosting (LightGBM, CatBoost) o un modelo de series temporales (Prophet, LSTM) podria cubrir la misma tarea, pero no hay datos de rendimiento de este modelo que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Requiere una conexion a MongoDB para recuperar caracteristicas en produccion, lo que introduce una dependencia de infraestructura no incluida en el repositorio.
- Limitado a las celdas H3 presentes en los datos de entrenamiento; no generaliza a celdas no vistas.
- Asume granularidad horaria; no esta disenado para resoluciones temporales mas finas.
- Puede no generalizar a regiones con patrones de aparcamiento significativamente distintos a los del conjunto de entrenamiento.
- Requiere datos historicos para generar predicciones precisas; no funciona en regimen de arranque en frio.
- Sin metricas de rendimiento publicadas (R² de validacion y test sin rellenar), por lo que no es posible evaluar su calidad predictiva antes de desplegarlo.
- Riesgo de sesgo en los precios: la propia model card advierte de que el modelo debe monitorizarse para evitar disparidades de precio que afecten de forma injusta a determinados colectivos.
- La model card recomienda comunicar de forma transparente la tarificacion dinamica a los usuarios finales y considerar topes de precio para mantener la accesibilidad.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, pero el autor no ofrece garantias ni soporte.
- El repositorio no tiene descargas ni valoraciones y la model card contiene marcadores de posicion sin completar (nombre de usuario, metricas, autor de la citacion), lo que sugiere un proyecto en estado inicial o de demostracion.

## Enlaces

- Hugging Face: https://huggingface.co/bhavin273/dynamic-parking-demand-model
