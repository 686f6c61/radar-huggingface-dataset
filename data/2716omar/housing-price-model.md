# 2716omar/housing-price-model

## Resumen

`2716omar/housing-price-model` es un modelo de regresión tabular publicado en Hugging Face por el usuario 2716omar (Omar Abdulfattah Qasim) que predice el precio de una vivienda a partir de sus características: superficie, número de habitaciones, baños, plantas, parking, servicios (aire acondicionado, calefacción de agua, sótano, habitación de invitados, acceso a vía principal, zona preferente) y estado de amueblado. No es una red neuronal ni un modelo de lenguaje: es un pipeline de scikit-learn serializado con joblib, basado en una regresión Ridge entrenada sobre el logaritmo del precio.

El modelo se entrenó sobre el dataset `2716omar/housing-prices`, compuesto por 545 viviendas divididas en 80 % entrenamiento y 20 % prueba. El autor comparó cuatro algoritmos mediante validación cruzada de 5 particiones y eligió Ridge por obtener el mejor R² (0,656) y el menor MAE (724.362 en CV). En el conjunto de prueba reporta R² = 0,655 y MAE = 964.138, con un error relativo medio aproximado del 20 %.

Su relevancia es limitada y muy acotada: se trata de un proyecto educativo o de demostración de flujo de trabajo completo (limpieza, análisis exploratorio, comparación de modelos, publicación en Hugging Face), no de un modelo listo para producción ni para un mercado inmobiliario real distinto del de los datos de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión Ridge (modelo lineal regularizado) dentro de un pipeline de scikit-learn con StandardScaler y One-Hot Encoding |
| Parametros totales | No disponible (modelo lineal; el número de coeficientes depende de las variables codificadas y no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de una fila con 12 columnas) |
| Tipos de cuantizacion | No disponible (no aplica; artefacto joblib con pesos en coma flotante) |
| Idiomas soportados | Árabe y inglés (etiquetas de la model card y nombres de columnas en inglés) |
| Licencia | Apache 2.0 (el código y el modelo; los datos conservan la licencia de su autor original) |
| Formato de pesos | joblib (`housing_price_model.joblib`) |

## Arquitectura y entrenamiento

El pipeline transforma las columnas numéricas (área, habitaciones, baños, plantas, plazas de parking) con `StandardScaler` y las columnas categóricas de tipo sí/no y estado de amueblado con One-Hot Encoding. Sobre esa representación se ajusta una regresión Ridge. La decisión técnica más destacable es entrenar sobre el logaritmo del precio en lugar del precio bruto, dado que la distribución de precios está sesgada hacia valores altos; la predicción se revierte después a la escala real.

El autor comparó cuatro modelos con validación cruzada de 5 particiones sobre los datos de entrenamiento: Ridge sobre log-precio (R² 0,656; MAE 724.362), regresión lineal (R² 0,649; MAE 747.209), Gradient Boosting sobre log-precio (R² 0,599; MAE 759.320) y Random Forest sobre log-precio (R² 0,596; MAE 760.196). Los modelos lineales superaron a los basados en árboles, lo que el autor atribuye al reducido tamaño de la muestra (545 viviendas) y a la relación casi lineal entre superficie y precio. No se documenta uso de RLHF, DPO ni ninguna técnica de ajuste posterior; el entrenamiento es puramente supervisado y clásico.

## Capacidades

- Predicción de precio de vivienda a partir de 12 variables tabulares de entrada.
- Regresión tabular con salida numérica continua (precio estimado).
- Soporte multilingüe únicamente a nivel de documentación (la model card está en árabe; el código y las columnas están en inglés); el modelo en sí no procesa texto libre.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene modo de razonamiento, visión, audio ni generación de texto.
- No incluye calibración de intervalos de confianza ni estimación de incertidumbre publicada.

## Casos de uso

- Prototipado educativo de un flujo completo de machine learning: sirve como ejemplo reproducible de limpieza, análisis exploratorio, comparación de modelos con validación cruzada y publicación de artefactos en Hugging Face.
- Valoración preliminar de viviendas en el mismo mercado y rango de precios que el dataset de origen: el modelo devuelve una estimación a partir de superficie, habitaciones y servicios, adecuada solo como referencia aproximada (error relativo medio del 20 %).
- Detección de sobrevaloración en un catálogo interno acotado: comparar el precio pedido con la predicción del modelo para marcar anuncios anómalos, siempre con revisión humana y solo si el catálogo pertenece al mismo mercado que los datos de entrenamiento.
- Priorización de leads inmobiliarios: ordenar una lista de inmuebles por precio estimado para asignar esfuerzo comercial, aprovechando la baja latencia de inferencia de un modelo lineal.
- Docencia e introducción a scikit-learn: el repositorio incluye `train.py`, `metrics.json` y un notebook de análisis exploratorio que permiten explicar el impacto de la transformación logarítmica y del escalado.
- Referencia base (baseline) en experimentos de regresión tabular: Ridge con R² 0,655 y MAE 964.138 sobre 545 filas sirve como punto de partida contra el que medir modelos más complejos.
- Integración en un script por lotes de valoración de carteras: carga del artefacto con joblib y predicción vectorizada sobre un DataFrame, sin necesidad de GPU ni infraestructura de servidor de modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados externamente), en la tarea `tabular-regression` sobre el dataset Housing Prices (`2716omar/housing-prices`):

| Metrica | Valor | Verificado |
|---|---|---|
| R² (conjunto de prueba) | 0,6554 | No |
| MAE (conjunto de prueba) | 964.138 | No |
| Error relativo medio (prueba) | ~20 % | No |

Comparativa interna de modelos publicada por el autor (validación cruzada de 5 particiones sobre los datos de entrenamiento):

| Modelo | R² (CV) | MAE (CV) |
|---|---|---|
| Ridge sobre log-precio (seleccionado) | 0,656 | 724.362 |
| Linear Regression | 0,649 | 747.209 |
| Gradient Boosting sobre log-precio | 0,599 | 759.320 |
| Random Forest sobre log-precio | 0,596 | 760.196 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparativas contra modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto joblib ocupa 0,0 GB según el tamaño del repositorio y se ejecuta en CPU.
- GPU recomendadas: ninguna; el modelo es un pipeline lineal de scikit-learn y no aprovecha aceleración por GPU.
- Cabe en cualquier equipo, incluidos portátiles modestos y contenedores sin GPU; el coste dominante es la carga de pandas y scikit-learn.
- Opciones de despliegue: carga directa con `joblib` + `huggingface_hub`, o integración en un servicio Python propio (por ejemplo, FastAPI). No aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje ni trabaja con pesos GGUF.
- Latencia y throughput estimados: no publicados; por la naturaleza lineal del modelo y el tamaño de entrada (una fila de 12 columnas), la inferencia es del orden de microsegundos a milisegundos por muestra, y el cuello de botella real es la sobrecarga de Python y pandas.
- Dependencia de versión: la model card fija `scikit-learn==1.10.0`, además de `pandas` y `joblib`; conviene reproducir esa versión para evitar incompatibilidades al deserializar el artefacto.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en el repositorio ni en la búsqueda web. Como referencia interna, la propia model card ofrece la comparación con los tres modelos alternativos evaluados por el autor (véase la sección de benchmarks):

| Modelo | R² (CV) | MAE (CV) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ridge sobre log-precio | 0,656 | 724.362 | Apache 2.0 | Publicado en este repositorio |
| Linear Regression | 0,649 | 747.209 | No disponible | Solo evaluado en `train.py` |
| Gradient Boosting sobre log-precio | 0,599 | 759.320 | No disponible | Solo evaluado en `train.py` |
| Random Forest sobre log-precio | 0,596 | 760.196 | No disponible | Solo evaluado en `train.py` |

## Limitaciones y advertencias

- Sesgo de muestra: los datos son solo 545 viviendas de un mercado concreto; el modelo no es válido para otro mercado, país, moneda o periodo temporal.
- Error elevado: MAE de 964.138 en prueba y error relativo medio del 20 %; los errores son mayores en las viviendas muy caras, que están infrarrepresentadas en los datos.
- Riesgo de alucinación no aplica como tal, pero sí de extrapolación silenciosa: una entrada fuera del rango de entrenamiento (superficies o precios atípicos) producirá una predicción sin aviso de incertidumbre.
- No se publica información sobre sesgos por variables sociodemográficas ni sobre la procedencia y fecha de recogida de los datos; no hay análisis de equidad.
- Restricción de licencia: el modelo y el código se distribuyen bajo Apache 2.0, pero los datos del dataset `2716omar/housing-prices` conservan la licencia de su autor original, que no queda especificada en la information disponible; verificar antes de cualquier uso comercial de los datos.
- Dependencia estricta de una versión concreta de scikit-learn (`1.10.0`); versiones distintas pueden impedir la carga del joblib.
- El repositorio muestra 0 descargas y 2 likes, sin verificación externa de métricas: los resultados son declarados por el autor y no han sido auditados.
- No es un modelo de lenguaje: no debe esperarse generación de texto, comprensión de lenguaje natural ni razonamiento; cualquier uso conversacional requiere envolverlo en una capa adicional de software.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/housing-price-model
- Dataset de entrenamiento: https://huggingface.co/datasets/2716omar/housing-prices
- Notebook de limpieza de datos: https://huggingface.co/datasets/2716omar/housing-prices/blob/main/cleaning.ipynb
- Notebook de análisis exploratorio: https://huggingface.co/2716omar/housing-price-model/blob/main/housing-analysis.ipynb
- Código de entrenamiento: https://huggingface.co/2716omar/housing-price-model/blob/main/train.py
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
