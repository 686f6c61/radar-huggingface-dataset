# Hazuk1/Neu-Regression

## Resumen

Neu-Regression (NeuRegressor) es un modelo de regresion tabular de 4,40 M de parametros desarrollado por Chi-SquareLab y publicado en Hugging Face bajo el identificador Hazuk1/Neu-Regression. Resuelve un problema clasico de machine learning tabular: estimar la media condicional y cuantiles arbitrarios de una variable objetivo numerica a partir de una tabla de caracteristicas, sin reentrenar los pesos. Para ello emplea aprendizaje en contexto (in-context learning): la funcion `fit` prepara las filas etiquetadas como contexto y la inferencia atiende a esas filas para predecir sobre filas nuevas.

El modelo se basa en un transformer en bucle (looped transformer) que reutiliza tres bloques Transformer compartidos a lo largo de varias pasadas, con un mecanismo propietario denominado EvokeAttention que combina representaciones intermedias entre pasadas. Se entreno durante 500.000 pasos y predice 999 cuantiles (de 0,001 a 0,999 en pasos de 0,001) a partir de los cuales se aproxima la media condicional.

Su relevancia radica en que ofrece una alternativa de inferencia sin ajuste de parametros frente a los modelos de gradient boosting dominantes en tabular (XGBoost, RandomForest), con cuantificacion de incertidumbre integrada mediante intervalos de prediccion, y con un tamano de checkpoint de apenas 17,71 MB que permite ejecucion en CPU. Es una version preview, por lo que su ecosistema y validacion externa son todavia limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con 3 bloques Transformer compartidos y EvokeAttention |
| Parametros totales | 4,40 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en tokens; contexto de entrenamiento limitado a 200.000 filas por miembro del ensemble |
| Tipos de cuantizacion | No disponible (checkpoint PyTorch en precision nativa) |
| Idiomas soportados | No aplica (modelo tabular, no linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `state_dict` (archivo `neu-regression-preview.pt`, 17,71 MB) |

## Arquitectura y entrenamiento

NeuRegressor utiliza una arquitectura de transformer en bucle: la tabla se codifica una sola vez y, en cada pasada por los mismos tres bloques Transformer compartidos, las filas de consulta atienden a las filas etiquetadas del contexto. Entre pasadas, el mecanismo EvokeAttention combina la representacion inicial de cada fila con seis salidas procedentes de las capas de atencion y feed-forward. La pasada final produce 999 cuantiles de 0,001 a 0,999 en pasos de 0,001; `predict` aproxima la media condicional promediando esos 999 cuantiles y `predict_quantiles` devuelve una columna por probabilidad solicitada en las unidades originales del objetivo.

El modelo fue entrenado por Chi-SquareLab durante 500.000 pasos con pesos congelados en tiempo de inferencia: llamar a `fit` no ajusta parametros, sino que prepara las filas etiquetadas como contexto, en coherencia con el paradigma de in-context learning. El numero de tokens o filas de entrenamiento, la composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. El checkpoint incluye verificacion de integridad por SHA-256. En la configuracion por defecto se emplea un ensemble de ocho vistas de la tabla (`n_estimators=8`) y ocho pasadas (`thinking="max"`); puede reducirse a una vista y una pasada (`thinking="instant"`).

## Capacidades

- Regresion tabular: estimacion de la media condicional de un objetivo numerico.
- Regresion cuantilica: prediccion de cuantiles arbitrarios entre 0,001 y 0,999, lo que permite construir intervalos de prediccion con cobertura nominal configurable.
- Aprendizaje en contexto: no requiere reentrenamiento; `fit` construye el contexto etiquetado y los pesos permanecen fijos.
- Manejo de valores faltantes en las caracteristicas de entrada (segun la model card).
- Soporte de caracteristicas categoricas mediante declaracion explicita (`categorical_features`, por nombre de columna en DataFrame o por indice en arrays).
- Soporte de NumPy y pandas como formatos de entrada, con la restriccion de mantener el mismo orden de columnas entre `fit` y prediccion.
- Ejecucion en CPU y GPU (`device="auto"` selecciona CUDA si esta disponible y CPU en caso contrario).
- No dispone de capacidades linguisticas, de vision, de audio, de tool calling ni de razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Planificacion de ventanas de entrega: estimar el tiempo mediano de transito y el percentil 90 a partir de un historico de envios, de forma que se pueda fijar una ventana de entrega con nivel de servicio controlado.
- Prediccion de demanda con intervalos de confianza: generar cuantiles de demanda por tienda y producto para dimensionar stock de seguridad sin asumir normalidad en la distribucion del error.
- Valoracion de inmuebles con incertidumbre: estimar el precio medio y bandas del 10-90 por ciento segun caracteristicas del inmueble, utiles para fijar rangos de negociacion.
- Riesgo de credito o seguros: predecir la severidad esperada de siniestros o perdidas con cuantiles que alimenten modelos de provisiones y pricing ajustado al riesgo.
- Estimacion de costes de obra o fabricacion: usar las columnas categoricas para region y proveedor y obtener percentiles de coste para presupuestos con margen de contingencia.
- Analisis exploratorio rapido en ciencia de datos: comparar en minutos una linea base de regresion sin ajuste de hiperparametros frente a un gradient boosting, con `n_estimators=1` y `thinking="instant"` para iteracion rapida.
- Control de calidad en procesos industriales: predecir una variable continua (por ejemplo, una medida de rendimiento) a partir de sensores, con intervalos que activen alertas cuando el rango previsto se estrecha o se desplaza.

## Benchmarks y rendimiento

Los rankings publicados son estimaciones no oficiales de un snapshot congelado del leaderboard de TabArena, con Elo calculado por separado para cada benchmark y comparacion mediante RMSE con pesos iguales por dataset. Se usaron ocho miembros de ensemble, ocho pasadas y semilla 0, manteniendo todas las filas de test y limitando el contexto de entrenamiento a 200.000 filas por miembro (limite que afecto a nueve splits de BeyondArena). La referencia de 1000 puntos es XGBoost en BeyondArena y RandomForest en TabArena.

| Benchmark | Datasets | Splits oficiales | Posicion | Elo |
|---|---:|---:|---:|---:|
| BeyondArena core2k | 44 | 554 | 13 / 50 | 1274,7 |
| TabArena v0.1 | 13 | 222 | 19 / 112 | 1930,6 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a un modelo tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El checkpoint en precision nativa ocupa 17,71 MB y el modelo tiene 4,40 M de parametros; el consumo dominante sera el contexto de filas etiquetadas, que crece con el numero de filas y el cap de 200.000 filas por miembro.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4090, A100, H100). El modelo no necesita GPU de gama alta.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer, y tambien en CPU, que es el entorno en el que el autor verifico el ejemplo con Python 3.12.
- Opciones de despliegue: PyTorch puro con la implementacion de referencia del repositorio `MiyagiHazuki/Neu` (checkout del commit `c9d409710d36eb718f89907c83410a9de496f413`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, porque el formato no es GGUF ni un modelo de lenguaje.
- Latencia y throughput: no disponibles de forma sistematica. Como referencia, en el ejemplo de CPU con 256 filas de contexto sobre `make_friedman1`, el autor reporta para la ultima fila una media de 13,72, mediana de 13,78 e intervalo del 80 por ciento de [12,14, 15,21].

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrenamiento | Rendimiento en tabular | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu-Regression | 4,40 M | Contexto de hasta 200.000 filas por miembro; pesos fijos | Elo 1274,7 en BeyondArena y 1930,6 en TabArena (puestos 13/50 y 19/112) | BSD-3-Clause | Hugging Face y GitHub |
| XGBoost | No aplica (arboles) | Sin limite de contexto por filas, requiere entrenamiento | 1000 puntos de referencia en BeyondArena; referencia de TabArena es RandomForest | Apache 2.0 | Amplia, libreria madura |
| RandomForest (scikit-learn) | No aplica (arboles) | Sin limite de contexto por filas, requiere entrenamiento | 1000 puntos de referencia en TabArena | BSD-3-Clause | Amplia, incluida en scikit-learn |
| TabPFN | No disponible en la informacion proporcionada | Aprendizaje en contexto | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- Es una version preview ("Tabular Regression Preview") con muy poca adopcion: 0 descargas y 15 likes en el momento de la consulta, sin validacion independiente conocida.
- Los rankings publicados son estimaciones no oficiales calculadas por el autor sobre un snapshot congelado del leaderboard; no deben compararse puntuaciones entre leaderboards distintos.
- El pipeline de evaluacion uso un preprocesamiento y un ensamblado diferentes de los estimadores nativos de Neu, lo que limita la extrapolacion de los resultados a un uso directo con `NeuRegressor`.
- El limite de 200.000 filas de contexto por miembro afecto a nueve splits de BeyondArena; con tablas mas grandes puede haber degradacion o recorte de informacion.
- Requiere mantener el mismo orden de columnas entre `fit` y la prediccion, y objetivos numericos finitos; los valores faltantes solo se admiten en caracteristicas, no en el objetivo.
- La probabilidad predicha es una aproximacion por promedio de 999 cuantiles; la calibracion empirica de los intervalos en datos propios no esta garantizada por la model card.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero si existe riesgo de extrapolacion incorrecta fuera de la distribucion de las filas de contexto.
- La licencia BSD-3-Clause permite uso comercial y modificacion con atribucion, sin garantia de idoneidad; conviene revisar el aviso de copyright del autor.
- No se publican sesgos conocidos ni evaluacion por subgrupos; en datos sensibles (credito, seguros) sera necesario auditar equidad por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hazuk1/Neu-Regression
- Checkpoint de pesos: https://huggingface.co/Hazuk1/Neu-Regression/resolve/main/neu-regression-preview.pt
- Informe tecnico (PDF): https://huggingface.co/Hazuk1/Neu-Regression/resolve/main/report/Neu-Technical-Report.pdf
- Repositorio de codigo fuente: https://github.com/MiyagiHazuki/Neu
- Implementacion de EvokeAttention: https://github.com/MiyagiHazuki/Neu/blob/ba2d89292aaaf10df032684737110ab996a532a6/src/model/attention.py#L259
- Modelo hermano de clasificacion: https://huggingface.co/Hazuk1/Neu-Classification
- Chi-SquareLab: https://chi-squarelab.github.io/
- Snapshot del leaderboard de TabArena: https://huggingface.co/spaces/TabArena/leaderboard/tree/7b402dbd9e32a23e3f1cf463e7aef5a350469bf1
