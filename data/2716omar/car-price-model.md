# 2716omar/car-price-model

## Resumen

`2716omar/car-price-model` es un modelo de regresión tabular publicado en Hugging Face por el autor 2716omar (Omar Abdulfattah Qasim) que estima el precio de un coche de segunda mano a partir de atributos como fabricante, modelo, año de producción, tipo de motor, kilometraje, tipo de combustible, caja de cambios, tracción, color, número de airbags, etc. No es un modelo de lenguaje: es un estimador de gradient boosting implementado con scikit-learn y serializado en formato joblib, por lo que su uso requiere cargar el objeto con `joblib` y aplicar antes la función de limpieza incluida en el repositorio.

El modelo se entrenó sobre el dataset `2716omar/car-prices` (19.237 coches originales, reducidos a 14.653 tras un proceso de limpieza documentado) y se seleccionó tras comparar HistGradientBoosting, Random Forest y Ridge sobre el logaritmo del precio. En el conjunto de prueba obtiene R² = 0,7295 y MAE = 4.705, con un error mediano de 2.500, lo que lo hace útil como referencia reproducible para tareas de valoración de vehículos de segunda mano en un mercado concreto.

Su relevancia es limitada pero clara: sirve como ejemplo didáctico de pipeline completo (limpieza de datos sucios, transformación del target, validación cruzada y comparación de modelos) y como punto de partida para sistemas de tasación automática en un mercado específico, siempre que se tenga en cuenta que los precios reflejan un único mercado y su moneda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (HistGradientBoosting de scikit-learn), no es una red neuronal |
| Parametros totales | No disponible (no aplica; modelo de árboles, no se reporta número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; entrada tabular de una fila por coche) |
| Tipos de cuantizacion | No aplica (serialización joblib; no hay cuantización de pesos) |
| Idiomas soportados | Árabe (ar) y inglés (en), según los metadatos; las columnas del dataset están en inglés |
| Licencia | MIT |
| Formato de pesos | joblib (`car_price_model.joblib`), acompañado de `preprocess.py` para la limpieza de entrada |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingRegressor` de scikit-learn, es decir, un ensemble de árboles de decisión con boosting por gradiente y binning histórico de features. Se entrenó sobre el logaritmo del precio (transformación logarítmica del target) para estabilizar la varianza, dado que los precios de coches usados tienen una distribución muy sesgada. La entrada es una tabla con columnas categóricas y numéricas (Levy, Manufacturer, Model, Prod. year, Category, Leather interior, Fuel type, Engine volume, Mileage, Cylinders, Gear box type, Drive wheels, Doors, Wheel, Color, Airbags) que se transforman en la función `clean` de `preprocess.py`.

El pipeline de datos parte de 19.237 registros y aplica: eliminación de 3.512 filas duplicadas; tratamiento de `-` como valor faltante en `Levy`; separación de la palabra "Turbo" de `Engine volume` en una columna propia; conversión de `Mileage` a número eliminando "km" y descartando valores superiores a un millón; corrección de los valores corruptos `04-May` y `02-Mar` en `Doors` (que en realidad son 4 y 2); conversión de `Prod. year` en antigüedad del vehículo; y eliminación de precios anómalos (menores que 500 o superiores al percentil 99,5). El resultado son 14.653 coches, divididos en 80 % entrenamiento y 20 % prueba. La comparación con validación cruzada de 5 particiones mostró que HistGradientBoosting (R² CV = 0,710, error mediano CV = 2.445) supera a Random Forest (R² CV = 0,693) y a Ridge (R² CV = 0,391), lo que confirma que la relación entre precio y especificaciones es marcadamente no lineal. El modelo final se reentrenó sobre todos los datos limpios.

## Capacidades

- Predicción de precio de coches de segunda mano a partir de 16 atributos tabulares (fabricante, modelo, año, motor, kilometraje, combustible, cambio, tracción, puertas, color, airbags, etc.).
- Regresión tabular con salida numérica continua (precio estimado).
- Manejo de variables categóricas y numéricas mixtas mediante el preprocesado incluido en `preprocess.py`.
- Capacidad de capturar interacciones no lineales entre variables (por ejemplo, marca combinada con antigüedad), gracias al ensemble de árboles.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.
- No tiene capacidades multilingües en el sentido de NLP; los idiomas declarados (ar, en) se refieren a la documentación y a los nombres de columnas del dataset.
- No dispone de modo "thinking", visión, audio ni otras capacidades multimodales.

## Casos de uso

- Tasación automática en portales de compraventa: el modelo recibe los datos de un anuncio (marca, modelo, año, kilometraje, combustible, etc.) y devuelve un precio de referencia; es adecuado porque el pipeline de limpieza ya contempla los formatos sucios habituales de los anuncios (kilometraje con "km", valores corruptos en puertas, etc.).
- Detección de anuncios sospechosamente baratos o caros: comparando el precio publicado con la predicción del modelo se pueden marcar outliers para revisión manual, aprovechando el MAE de 4.705 y el error mediano de 2.500 como umbral orientativo.
- Sistemas de recomendación de inventario para concesionarios: estimar el precio esperado de un vehículo entrante para decidir si conviene comprarlo o no, usando el modelo como componente de un pipeline de decisión.
- Valoración de flotas y seguros: estimar el valor residual de vehículos usados en un mercado concreto a partir de sus especificaciones, como entrada para cálculos de prima o de depreciación.
- Educación y benchmarking de pipelines tabulares: el repositorio incluye `train.py`, `preprocess.py` y `metrics.json`, por lo que sirve como ejemplo reproducible de limpieza de datos sucios, transformación logarítmica del target y comparación de modelos con validación cruzada.
- Prototipado rápido de APIs de predicción: al ser un objeto joblib de scikit-learn, se puede envolver en un endpoint con FastAPI o similar en pocas líneas, sin necesidad de GPU ni de infraestructura de inferencia de LLM.
- Análisis exploratorio de sensibilidad de precios: variando una columna (por ejemplo, el kilometraje o el año) y manteniendo el resto fijo se pueden generar curvas de depreciación aproximadas para un modelo de coche concreto.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| R² | 0,7295 | Test (20 %) |
| MAE | 4.705 | Test (20 %) |
| Error mediano | 2.500 | Test (20 %) |

Comparación de modelos durante la validación cruzada de 5 particiones sobre el conjunto de entrenamiento:

| Modelo | R² (CV) | Error mediano (CV) |
|---|---|---|
| HistGradientBoosting | 0,710 | 2.445 |
| Random Forest | 0,693 | 2.374 |
| Ridge | 0,391 | 4.884 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM y no aplica ese tipo de evaluaciones.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un ensemble de árboles de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere GPU ni aceleración por hardware.
- Cabe en cualquier equipo: el tamaño del repositorio es de 0,0 GB según los metadatos, y el objeto joblib es ligero (árboles de gradient boosting sobre ~15.000 filas).
- Opciones de despliegue: carga directa con `joblib.load` en Python, o mediante `huggingface_hub.hf_hub_download`; se puede servir con FastAPI, Flask, BentoML o cualquier framework de serving de modelos de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, la inferencia de un HistGradientBoosting sobre una fila es del orden de milisegundos en CPU, pero no hay cifras publicadas por el autor.
- Dependencias: `scikit-learn==1.10.0`, `pandas`, `joblib` y `huggingface_hub`, según el ejemplo de uso de la model card.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de regresión tabular para precios de coches con los que establecer una comparativa directa. Como referencia interna, el propio autor compara su modelo con Random Forest y Ridge sobre el mismo dataset (ver sección de benchmarks), pero no con modelos externos publicados.

## Limitaciones y advertencias

- Los datos provienen de un único mercado de coches de segunda mano, por lo que los precios reflejan ese mercado y su moneda; el modelo no es transferible sin reentrenamiento a otros países o divisas.
- Los coches raros o muy de lujo están poco representados en el dataset, por lo que sus errores de predicción son mayores, tal y como advierte el autor.
- Riesgo de alucinación en sentido figurado: el modelo puede producir predicciones poco fiables para combinaciones de atributos fuera de la distribución de entrenamiento (marcas o modelos no vistos, años futuros, kilometrajes extremos).
- El modelo requiere obligatoriamente pasar los datos por `preprocess.py` antes de predecir; si se le alimenta con columnas sin limpiar (por ejemplo, `Mileage` con "km" o `Doors` con "04-May"), las predicciones serán incorrectas.
- La licencia MIT permite uso comercial sin restricciones, pero no hay garantía de exactitud ni soporte del autor.
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) en el model-index; conviene reproducirlos antes de usarlos en producción.
- El modelo es de 2026 según los metadatos de creación, pero no se especifica la fecha de captura de los datos originales, por lo que la vigencia de los precios estimados no está garantizada.
- No es un modelo de lenguaje: no puede explicar sus predicciones en lenguaje natural ni mantener conversaciones; cualquier explicación debe construirse por fuera (por ejemplo, con importancia de variables de scikit-learn).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/car-price-model
- Dataset de entrenamiento: https://huggingface.co/datasets/2716omar/car-prices
- Enlace de Yahoo Finance sobre PlutusDAO (resultado de búsqueda web, no relacionado con el modelo): https://uk.finance.yahoo.com/quote/PLS19964-USD/history/
