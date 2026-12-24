# 2716omar/car-price-model

## Resumen

`2716omar/car-price-model` es un modelo de regresion tabular para predecir el precio de coches de segunda mano a partir de variables como fabricante, modelo, ano de fabricacion, tipo de motor, kilometraje, combustible, caja de cambios, numero de airbags, color o traccion. Lo desarrolla el usuario de Hugging Face 2716omar (Omar Abdulfattah Qasem) y se publica bajo licencia Apache 2.0 con la libreria `scikit-learn` y un unico artefacto `joblib`.

El modelo emplea un `HistGradientBoosting` de scikit-learn, entrenado sobre la regresion del logaritmo del precio, y se acompana de un script `preprocess.py` que limpia el dataset de entrada antes de la inferencia. El dataset de origen, `2716omar/car-prices`, contiene 19 237 filas; tras limpieza se trabajan con 14 653 coches, divididos en 80 % de entrenamiento y 20 % de prueba.

Es relevante porque ejemplifica un flujo completo y reproducible de regresion tabular en Hugging Face: dataset, script de limpieza, entrenamiento, evaluacion con validacion cruzada de 5 particiones y model card documentada. No es un modelo de lenguaje: no tiene contexto, no genera texto ni soporta tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre arboles de decision (`HistGradientBoosting` de scikit-learn) |
| Parametros totales | No disponible (modelo de arboles, no se reporta recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (regresion tabular, sin ventana de contexto) |
| Tipos de cuantizacion | No aplica (serializado en `joblib`) |
| Idiomas soportados | Arabe y ingles (etiquetas y documentacion; las variables son categoricas en ingles) |
| Licencia | Apache 2.0 (el dataset conserva la licencia de su propietario original) |
| Formato de pesos | `car_price_model.joblib` (serializacion `joblib` de scikit-learn) |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoosting` de scikit-learn entrenado sobre un objetivo de regresion del logaritmo del precio, lo que atenua la fuerte dispersion de la variable objetivo. No se trata de una red neuronal ni de un transformer: no hay capas de atencion, ni decodificacion especulativa, ni datos de texto.

La preparacion de datos se documenta en `preprocess.py` y `train.py`. Sobre las 19 237 filas iniciales se eliminan 3 512 duplicados; en la columna `Levy` el valor `-` se trata como ausente; `Engine volume` se separa en una columna binaria para la palabra `Turbo` y el resto pasa a numerico; `Mileage` se despoja de la cadena `km` y se descartan distancias superiores a un millon de kilometros; `Doors` corrige los artefactos de Excel `04-May` y `02-Mar` a 4 y 2 puertas; `Prod. year` se transforma en edad del vehiculo; y se descartan precios fuera de rango (inferiores a 500 o por encima del percentil 99.5). El resultado son 14 653 filas utiles, con particion 80/20.

La seleccion de algoritmo se hizo comparando tres candidatos con validacion cruzada de 5 particiones: `HistGradientBoosting` (R² 0.710, error mediano 2 445), `Random Forest` (R² 0.693, error mediano 2 374) y `Ridge` (R² 0.391, error mediano 4 884). Los modelos de arboles superan claramente a la regresion lineal por las interacciones no lineales entre marca, antiguedad y equipamiento.

## Capacidades

- Regresion tabular sobre una fila de especificaciones de vehiculo para emitir un precio estimado.
- Ingenieria de caracteristicas mediante el script `preprocess.py`: tratamiento de duplicados, valores centinela (`-`), unidades (`km`) y artefactos de fecha de Excel.
- Modelado de relaciones no lineales e interacciones entre variables categoricas y numericas.
- Variable objetivo transformada a logaritmo, apropiada para precios con cola larga.
- Inferencia mediante `predict` de scikit-learn sobre un `DataFrame` de pandas.
- Documentacion bilingue (arabe e ingles) en la model card.
- No soporta generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Tasacion de segunda mano en una web de anuncios: el modelo recibe las especificaciones del vehiculo y devuelve un precio de referencia, util como sugerencia automatica en el formulario de publicacion.
- Deteccion de anuncios fuera de mercado: comparando el precio publicado con la prediccion, se pueden marcar discrepancias extremas como posibles errores o intentos de fraude.
- Valoracion de flota para concesionarios: procesar en lote un inventario de vehiculos usados con `predict` sobre un `DataFrame` y obtener una estimacion rapida del valor esperado por unidad.
- Analisis de depreciacion por marca y antiguedad: entrenado sobre edad del vehiculo (`Prod. year` transformado), permite explorar el impacto marginal de la antiguedad controlando el resto de variables.
- Segmentacion de precios en estudios de mercado: generar series de precios sinteticos variando una variable (por ejemplo, kilometraje) manteniendo constantes las demas, para estimar elasticidades aproximadas.
- Prototipado academico de pipelines de ML tabular: el repositorio incluye `preprocess.py`, `train.py` y `metrics.json`, lo que lo convierte en una plantilla reproducible para practicar limpieza, comparacion de modelos y evaluacion con validacion cruzada.
- Integracion en un servicio de API interno: al serializarse en `joblib`, se puede cargar en un microservicio Python y exponer `predict` tras un endpoint HTTP.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Conjunto | Valor | Verificado |
|---|---|---|---|
| R² | Car Prices (`2716omar/car-prices`) | 0.7295 | No |
| MAE | Car Prices (`2716omar/car-prices`) | 4705 | No |

Adicionalmente, la model card reporta un error mediano de 2 500 en el conjunto de prueba: la mitad de las predicciones tienen un error inferior a esa cifra.

Comparacion de modelos en validacion cruzada de 5 particiones sobre el conjunto de entrenamiento, declarada por el autor:

| Modelo | R² (CV) | Error mediano (CV) |
|---|---|---|
| HistGradientBoosting | 0.710 | 2 445 |
| Random Forest | 0.693 | 2 374 |
| Ridge | 0.391 | 4 884 |

## Requisitos de hardware

- Inferencia unicamente en CPU: un modelo de gradient boosting sobre cientos de arboles con 14 653 filas de entrenamiento se carga y ejecuta en milisegundos por prediccion en cualquier portatil moderno.
- VRAM estimada: practicamente nula; el artefacto `joblib` ocupa una fraccion despreciable del repositorio (0.0 GB reportado por Hugging Face). No requiere GPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque no aporta ventaja usar una GPU.
- Opciones de despliegue: `joblib.load` en Python con `scikit-learn==1.10.0` y `pandas`, o un microservicio con FastAPI/Flask. No procede vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles. Por la naturaleza del modelo, el cuello de botella sera la carga inicial del artefacto y el preprocesado con pandas, no la propia inferencia.

## Comparativa con modelos similares

No se han encontrado modelos comparables publicados en la informacion disponible. La model card si compara internamente el estimador final con dos alternativas del mismo dominio y mismo dataset, cuyos resultados se muestran en la seccion de benchmarks: `HistGradientBoosting` frente a `Random Forest` y `Ridge`.

| Criterio | `2716omar/car-price-model` | Alternativas comparables |
|---|---|---|
| Algoritmo | HistGradientBoosting (scikit-learn) | No disponible |
| Parametros | No disponible | No disponible |
| Contexto | No aplica | No disponible |
| Licencia | Apache 2.0 | No disponible |
| Disponibilidad | Hugging Face, serializacion `joblib` | No disponible |

## Limitaciones y advertencias

- El dataset proviene de un unico mercado de coches de segunda mano; los precios reflejan ese mercado y su moneda, por lo que no son extrapolables a otros paises sin reentrenar.
- Los coches raros o de lujo tienen muy pocas muestras en el dataset, por lo que sus errores de prediccion son mayores.
- R² de 0.73 y MAE de 4 705 implican un error absoluto medio elevado frente al rango tipico de precios del mercado; conviene presentar las predicciones como referencia, no como tasacion definitiva.
- Riesgo de sesgo por variables categoricas: fabricantes, modelos y colores poco representados en los datos conduciran a estimaciones poco fiables.
- El preprocesado es obligatorio: el modelo espera exactamente el esquema de entrada descrito (cadenas como `120000 km`, `04-May`, `-` en `Levy`). Pasar datos ya limpios o con otra codificacion produce errores o predicciones incorruptas.
- Limitacion de idioma: las categorias del modelo estan en ingles (`Toyota`, `Sedan`, `Automatic`); no se documenta soporte de valores categoricos en arabe u otros idiomas mas alla de la documentacion.
- Restricciones de licencia: el modelo y el codigo son Apache 2.0 y permiten uso comercial con atribucion; el dataset conserva la licencia de su propietario original, por lo que conviene revisar su terminos antes de redistribuir derivados.
- El modelo no tiene salida de incertidumbre ni intervalos de confianza; la model card solo reporta metricas agregadas.
- Los resultados de benchmarks proceden del `model-index` y estan marcados como no verificados por el autor.
- El repositorio no incluye informacion detallada sobre hiperparametros del `HistGradientBoosting` (profundidad, numero de iteraciones, tasa de aprendizaje), lo que dificulta su reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2716omar/car-price-model
- Dataset de coches usados: https://huggingface.co/datasets/2716omar/car-prices
- Cuaderno de limpieza: https://huggingface.co/datasets/2716omar/car-prices/blob/main/cleaning.ipynb
- Codigo de entrenamiento: https://huggingface.co/2716omar/car-price-model/blob/main/train.py
- Otros enlaces (paper, blog, demo): no disponibles
