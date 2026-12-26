# Eng-Ali/housing-price-model

## Resumen

`housing-price-model` es un modelo de regresion tabular publicado por el usuario Eng-Ali en Hugging Face. No es una red neuronal ni un modelo de lenguaje: se trata de un modelo de regresion lineal entrenado con scikit-learn sobre un conjunto de datos de 545 viviendas y 12 caracteristicas (superficie, habitaciones, banos, plantas, aire acondicionado, aparcamiento, zona preferente, estado de amueblado, entre otras). Su unica finalidad es estimar el precio de una vivienda a partir de esas variables numericas y binarias.

El interes practico del modelo es su simplicidad: ocupa practicamente cero espacio (el repositorio mide 0,0 GB y se distribuye como un unico fichero `housing.pkl` de joblib), se carga con tres lineas de Python y no requiere GPU. Resulta util como ejemplo didactico de un flujo completo de regresion tabular (codificacion de variables categoricas, entrenamiento, validacion cruzada y publicacion en el Hub con `model-index`) y como linea base trivial frente a la que comparar modelos mas complejos.

Sus metricas declaradas por el autor son moderadas: R² de 0,656 y MAE de aproximadamente 806.131 en validacion cruzada de 5 particiones, y R² de 0,676 sobre los datos completos (que incluyen filas de entrenamiento). La mediana de precio del conjunto es 4.340.000, de modo que el error absoluto medio ronda el 18 % de ese valor de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion lineal multiple (scikit-learn) |
| Parametros totales | No aplicable: 12 coeficientes mas intercepto (modelo lineal) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada tabular de 12 columnas, no secuencial) |
| Tipos de cuantizacion | No disponible; no procede en un modelo lineal |
| Idiomas soportados | Ingles (etiqueta `en`); los datos de origen estan en ingles |
| Licencia | MIT |
| Formato de pesos | Pickle de joblib (`housing.pkl`) |

## Arquitectura y entrenamiento

El modelo es una regresion lineal ordinaria ajustada con scikit-learn. El autor describe un preprocesado de tres pasos: conversion de columnas binarias si/no a 1/0, codificacion ordinal de `furnishingstatus` (`furnished = 0`, `semi-furnished = 1`, `unfurnished = 2`) y ajuste posterior del estimador lineal sobre el conjunto `Eng-Ali/housing-prices` (545 filas, 12 caracteristicas). No hay red neuronal, atencion, capas ocultas ni funciones de activacion; el resultado es un vector de pesos y un termino independiente.

El entrenamiento no emplea tecnicas de alineacion como RLHF o DPO, ni decodificacion especulativa, ni ningun mecanismo de atencion. La unica validacion descrita es una validacion cruzada de 5 particiones con el mismo metodo de codificacion. El autor destacan que los coeficientes de mayor magnitud corresponden al numero de banos, seguido de aire acondicionado, calefaccion y zona preferente, lo que da una idea cualitativa de la importancia relativa de las variables.

## Capacidades

- Prediccion de precio de vivienda a partir de un registro tabular de 12 campos (superficie, habitaciones, banos, plantas, calle principal, habitacion de invitados, sotano, calefaccion de agua caliente, aire acondicionado, aparcamiento, zona preferente y estado de amueblado).
- Regresion sobre variables numericas y binarias con un unico objetivo continuo (precio).
- Inferencia determinista y de coste despreciable: una llamada a `predict` sobre un `DataFrame` de pandas.
- Entrada por lotes: acepta un `DataFrame` con varias filas y devuelve un vector de predicciones.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni audio.
- No soporta tool calling, uso como agente ni razonamiento multietapa: no es un modelo conversacional.
- Multilingue: no aplica; las entrañas son numericas y los nombres de columna estan en ingles.

## Casos de uso

- Linea base en proyectos de prediccion de precios de vivienda: permite obtener un R² de referencia en minutos, sin GPU y con 545 filas de ejemplo, antes de invertir en modelos de gradient boosting o redes tabulares.
- Docencia y tutoriales de machine learning tabular: el repositorio muestra de forma completa la codificacion ordinal de categoricas, el ajuste de un estimador de scikit-learn, la validacion cruzada y la publicacion de metricas con `model-index` en el Hub.
- Prototipado de una API de tasacion: el peso del modelo (KBs) permite cargarlo en una funcion serverless o en un contenedor minimo y servir estimaciones con latencia inferior al milisegundo por peticion.
- Validacion de pipelines de datos: sirve como modelo centinela para comprobar que la ingesta entrega las 12 columnas con el orden y la codificacion esperados (1/0 para booleanas, 0/1/2 para amueblado) antes de pasar a modelos en produccion.
- Analisis de sensibilidad de precios: al ser lineal, los coeficientes se interpretan directamente y permiten estimar cuanto varia el precio esperado al pasar de no tener aire acondicionado a tenerlo, o al anadir un bano.
- Filtrado y priorizacion de anuncios inmobiliarios: descartar ofertas cuyo precio se desvia de forma extrema respecto a la prediccion, como senal de alerta para revision manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros):

| Metrica | Valor | Conjunto | Notas |
|---|---|---|---|
| R² | 0,656 | Housing Prices, 5-fold cross-validation (split train) | Sobre datos no vistos |
| MAE | 806.131 | Housing Prices, 5-fold cross-validation (split train) | — |
| R² | 0,676 | Datos completos (incluyen filas de entrenamiento) | Segun la model card |
| MAE | aprox. 770.000 | Datos completos | Segun la model card |

Referencia del propio autor: la mediana de precio del conjunto es 4.340.000. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 0 GB; el modelo corre en CPU.
- GPU recomendadas: ninguna. Cualquier CPU x86 o ARM es suficiente.
- Cabe en GPU consumer: si, en cualquiera, pero no aporta ninguna ventaja.
- Memoria RAM: unos pocos megabytes para el fichero `housing.pkl` y el interprete de Python con pandas y scikit-learn.
- Opciones de despliegue: script de Python con `joblib` y `huggingface_hub` (metodo indicado por el autor); tambien es viable serializarlo a otro formato o envolverlo en FastAPI, Flask o una funcion serverless. No aplica soporte de vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles de forma explicita; por la naturaleza de una regresion lineal de 12 entradas, el coste por prediccion es despreciable frente al de lectura de datos.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables dentro de la informacion proporcionada. Como referencia generica de categoria, cualquier regresor tabular entrenado sobre el mismo conjunto (gradient boosting, random forest o una red tabular pequena) seria el punto de comparacion natural, pero no hay datos publicados de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | R² (5-fold) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Eng-Ali/housing-price-model` | 12 coeficientes + intercepto | No aplica | 0,656 | MIT | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (545 viviendas) y modelo lineal: el error crece de forma marcada en viviendas de precio alto, tal como advierte el propio autor.
- El modelo exige que las columnas lleguen en el mismo orden y con la misma codificacion del ejemplo de uso (1/0 para booleanas y 0/1/2 para `furnishingstatus`); cualquier desviacion produce predicciones invalidas sin aviso de error.
- Las unidades del precio no estan documentadas de forma explicita en la informacion disponible; la escala de la MAE (806.131) sugiere una moneda de paises con inflacion alta, pero no debe asumirse.
- Los precios proceden de un dataset publico generico y no representan un mercado inmobiliario local concreto.
- Riesgo de extrapolacion: al ser un modelo lineal, introducir valores fuera del rango del conjunto de entrenamiento produce estimaciones sin garantia estadistica.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si existe riesgo de predicciones confiadas y erroneas por la sencillez del modelo.
- Licencia MIT: permite uso comercial y modificacion sin restricciones relevantes, conservando el aviso de copyright.
- No hay resultados de benchmarks verificados por terceros; las metricas publicadas son declaraciones del autor y estan marcadas como `verified: false`.
- No debe utilizarse como unica fuente para decisiones de tasacion, credito hipotecario o inversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Eng-Ali/housing-price-model
- Conjunto de datos: https://huggingface.co/datasets/Eng-Ali/housing-prices
- Perfil del autor: https://huggingface.co/Eng-Ali
