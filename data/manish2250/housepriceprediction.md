# mAnIsH2250/HousePricePrediction

## Resumen

HousePricePrediction es un modelo de regresion tabular publicado por el usuario mAnIsH2250 en Hugging Face, entrenado con la libreria scikit-learn para estimar el precio de viviendas a partir de variables como superficie, numero de habitaciones, banos, antiguedad y ubicacion. Se trata de un proyecto educativo construido sobre un conjunto de datos sintetico de 2.000 registros, no de un modelo de lenguaje ni de una red neuronal profunda.

El pipeline declarado es `tabular-regression` y el algoritmo subyacente es un Random Forest Regressor serializado con Joblib. El autor reporta un R2 de 0.8857, un MAE de 1.073.737 y un RMSE de 1.374.889 sobre una particion 80/20 de entrenamiento y prueba. El propio autor advierte en la model card que los datos son sinteticos y que las predicciones no deben usarse para valoracion inmobiliaria real.

Su relevancia es limitada fuera del ambito didactico: sirve como ejemplo minimo de extremo a extremo de un flujo de regresion tabular (carga de datos, entrenamiento, evaluacion, serializacion y publicacion en Hugging Face), pero no constituye una herramienta apta para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Regressor (scikit-learn) |
| Parametros totales | no disponible (numero de arboles y profundidad no especificados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible (formato Joblib, sin cuantizacion) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Joblib (serializacion de scikit-learn) |
| Variables de entrada | Area (pies cuadrados), Bedrooms, Bathrooms, Property age, Location |
| Variable objetivo | Precio de la vivienda |
| Tamano del repositorio | 0.0 GB (reportado por Hugging Face) |
| Libreria | sklearn |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de arboles de decision para regresion, implementado en scikit-learn. Un Random Forest combina multiples arboles entrenados sobre submuestras bootstrap del conjunto de datos y agregaciones de caracteristicas aleatorias por division; la prediccion final es el promedio de las salidas de los arboles. No hay capas neuronales, atencion ni mecanismo de contexto.

El entrenamiento se realizo sobre 2.000 registros sinteticos con cinco caracteristicas (superficie, habitaciones, banos, antiguedad y ubicacion) y una particion 80/20 entre entrenamiento y prueba. La model card no detalla el numero de arboles, la profundidad maxima, el criterio de division, el preprocesado de la variable categorica `Location` ni si se aplico validacion cruzada o ajuste de hiperparametros. Tampoco se documenta ningun proceso de regularizacion, seleccion de caracteristicas o analisis de importancia de variables.

## Capacidades

- Regresion tabular: predice un valor numerico continuo (precio) a partir de cinco variables de entrada.
- Manejo de relaciones no lineales entre caracteristicas y objetivo, gracias a la naturaleza de ensemble de arboles.
- Tolerancia a valores atipicos moderada en comparacion con modelos lineales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni procesamiento de lenguaje natural.
- No dispone de modo de razonamiento, vision, audio ni generacion de texto.
- Inferencia local rapida mediante `joblib.load` y `predict` de scikit-learn.

## Casos de uso

- Docencia y practicas de machine learning: el modelo sirve como ejemplo completo de un flujo de regresion tabular con scikit-learn, desde la carga de datos hasta la publicacion en Hugging Face, adecuado para cursos introductorios.
- Prototipado de pipelines de datos: permite validar el formato de entrada (columnas `Area`, `Bedrooms`, `Bathrooms`, `Property age`, `Location`) y el contrato de salida antes de sustituir el estimador por un modelo entrenado con datos reales.
- Pruebas unitarias de servicios de inferencia: al ser un artefacto pequeno y de carga instantanea, puede usarse como mock en tests de APIs de prediccion sin dependencias pesadas.
- Comparacion de algoritmos en entornos academicos: su R2 de 0.8857 sobre datos sinteticos permite contrastar el comportamiento de un Random Forest frente a regresion lineal o gradient boosting en el mismo conjunto.
- Demostracion de serializacion con Joblib: util para ilustrar el ciclo de vida de un modelo (entrenar, serializar, versionar en un repositorio y recargar) en talleres de MLOps basicos.
- Analisis exploratorio de sensibilidad: al variar `Area` o `Property age` manteniendo el resto constante, se pueden ilustrar efectos marginales en un entorno controlado y sin datos personales.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas reportadas por el autor en la model card, sin conjunto de comparacion ni desglose por subconjuntos.

| Metrica | Valor reportado |
|---|---|
| MAE | 1.073.737 |
| RMSE | 1.374.889 |
| R2 | 0.8857 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible. Las unidades monetarias de MAE y RMSE no se especifican en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo es un artefacto de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no se requiere GPU para inferencia ni para el reentrenamiento descrito.
- Cabe en cualquier GPU consumer y tambien en CPU de gama baja; el repositorio reporta un tamano de 0.0 GB.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integracion en un servicio FastAPI o Flask, o empaquetado dentro de un contenedor Docker con scikit-learn como dependencia. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles de forma explicita; por la naturaleza del estimador y el tamano del conjunto (2.000 registros), la inferencia por lote en CPU es del orden de milisegundos, aunque no se ha medido ni publicado.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de regresion tabular publicados en Hugging Face ni referencias a alternativas como XGBoost, LightGBM o regresion lineal entrenadas sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Los datos de entrenamiento son sinteticos, segun advierte el propio autor; las predicciones no reflejan el mercado inmobiliario real.
- El autor indica explicitamente que el modelo no debe usarse para valoracion de propiedades reales.
- No se documenta el preprocesado de la variable categorica `Location` ni el rango de valores validos de las variables de entrada, lo que dificulta su uso fuera del entorno original.
- No se especifican hiperparametros del Random Forest (numero de arboles, profundidad, `max_features`), por lo que el modelo no es facilmente reproducible a partir de la model card.
- No hay informacion sobre sesgos en los datos sinteticos ni sobre la distribucion de precios generada.
- La licencia MIT permite uso comercial, pero la naturaleza sintetica y educativa del modelo desaconseja cualquier aplicacion en produccion.
- El modelo no procesa texto ni imagenes; cualquier uso fuera de datos tabulares con las cinco columnas indicadas no es viable.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mAnIsH2250/HousePricePrediction
