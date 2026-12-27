# Hazuk1/Neu

## Resumen
Neu es un modelo fundacional para datos tabulares desarrollado por Chi-SquareLab (autor del repositorio en Hugging Face: Hazuk1). Se publica en dos checkpoints: `NeuClassifier` (3,78M parámetros) para clasificación tabular y `NeuRegressor` (4,40M parámetros) para regresión por cuantiles. El modelo resuelve tareas de predicción sobre tablas sin reentrenar los pesos: emplea aprendizaje en contexto (in-context learning), de modo que la llamada a `fit` organiza las filas etiquetadas como contexto y mantiene fijos los pesos preentrenados.

La arquitectura es un transformer "looped": una única pila de tres bloques Transformer compartidos que se recorre varias veces, con un mecanismo propio denominado EvokeAttention que combina la representación inicial de cada fila con seis salidas de las capas de atención y feed-forward entre pasadas. Ambos checkpoints se entrenaron durante 500.000 pasos. El regresor devuelve 999 cuantiles (de 0,001 a 0,999 en pasos de 0,001) y aproxima la media condicional promediándolos.

Es relevante ahora porque los modelos fundacionales tabulares con aprendizaje en contexto están desplazando a los pipelines clásicos de gradient boosting en escenarios con pocos datos etiquetados, y Neu lo hace con un tamaño muy reducido (pesos de 15,23 MB y 17,71 MB), ejecutable en CPU con Python 3.12, y con licencia BSD-3-Clause, permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer en bucle (looped transformer) con 3 bloques compartidos y mecanismo EvokeAttention |
| Parametros totales | 3,78M (clasificador); 4,40M (regresor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto son filas etiquetadas de la tabla; no se especifica el máximo de filas) |
| Tipos de cuantizacion | No disponible (se distribuye como `state_dict` de PyTorch en precisión nativa; no se documentan variantes GGUF, int8 ni int4) |
| Idiomas soportados | No disponible (modelo tabular; no procesa texto libre) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch `state_dict` (`.pt`): `neu-classification-preview.pt` (15,23 MB) y `neu-regression-preview.pt` (17,71 MB) |

## Arquitectura y entrenamiento
Neu codifica la tabla una sola vez. En cada pasada por los mismos tres bloques Transformer, las filas de consulta atienden a las filas etiquetadas, que actúan como contexto. Entre pasadas, EvokeAttention combina la representación inicial de cada fila con seis salidas procedentes de las capas de atención y de las capas feed-forward. La pasada final produce los logits de clase o los 999 cuantiles. El número de pasadas es configurable: `thinking="instant"` ejecuta una pasada y `thinking="max"` (valor por defecto) ejecuta ocho. El clasificador utiliza por defecto un ensamblado de ocho vistas de la tabla (`n_estimators=8`), reducible a una sola vista con `n_estimators=1`.

Ambos checkpoints se entrenaron durante 500.000 pasos. La model card no detalla el número de tokens ni la composición del corpus de preentrenamiento, ni si hubo etapas de RLHF o DPO, y solo enlaza un informe técnico preliminar en PDF. En inferencia, `predict` del regresor aproxima la media condicional promediando los 999 cuantiles, y `predict_quantiles` devuelve directamente los cuantiles solicitados en las unidades originales del objetivo.

## Capacidades
- Clasificación tabular con 2 a 10 clases distintas, devolviendo probabilidades por clase mediante `predict_proba`.
- Regresión tabular por cuantiles: 999 cuantiles de 0,001 a 0,999 y aproximación de la media condicional.
- Intervalos de predicción nominales: por ejemplo, los percentiles 10 y 90 forman un intervalo del 80 %.
- Aprendizaje en contexto: los pesos permanecen fijos y el ajuste consiste en preparar las filas etiquetadas como contexto.
- Soporte de valores ausentes en las características.
- Soporte de variables categóricas declaradas explícitamente (`categorical_features` con nombres de columna o índices).
- Dos modos de cómputo: `thinking="instant"` (una pasada) y `thinking="max"` (ocho pasadas).
- Ejecución en CPU y en CUDA (`device="auto"` selecciona CUDA si está disponible).
- No soporta generación de texto, visión, audio, tool calling ni razonamiento multi-paso fuera del esquema tabular.

## Casos de uso
- Predicción de retrasos en entregas: el clasificador estima la probabilidad de que un pedido llegue tarde usando una tabla histórica como contexto, sin reajustar pesos.
- Planificación de ventanas de entrega: el regresor estima la mediana y el percentil 90 del tiempo de tránsito para construir una ventana de entrega con cobertura nominal del 80 %.
- Triage de riesgo en crédito o seguros: con pocas filas etiquetadas (en el ejemplo, 256), el clasificador produce probabilidades por clase, útil cuando no hay volumen para entrenar un gradient boosting.
- Estimación de demanda con incertidumbre: `predict_quantiles` permite obtener percentiles de consumo para dimensionar inventario o stock de seguridad.
- Puntuación de siniestralidad o severidad: el regresor devuelve cuantiles en unidades originales, adecuados para provisiones con márgenes conservadores.
- Evaluación rápida de conjuntos de datos sintéticos o tablas pequeñas en investigación: al ejecutarse en CPU y pesar menos de 18 MB, sirve como línea base reproducible en experimentos con datos tabulares.
- Preprocesado y predicción en pipelines de datos: integrable en código Python con NumPy o pandas, con columnas en el mismo orden entre ajuste e inferencia.

## Benchmarks y rendimiento
La model card indica que las clasificaciones publicadas son "estimaciones no oficiales" y reproduce resultados, pero el contenido proporcionado no incluye cifras de benchmarks. Además, no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. Por tamaño de pesos (15,23 MB y 17,71 MB en `state_dict`) y 3,78M/4,40M de parámetros, el modelo cabe holgadamente en cualquier GPU de consumo y en CPU; el coste dominante es el de la tabla de contexto.
- GPU recomendadas: no se especifican; el modelo está validado en CPU con Python 3.12 y usa CUDA automáticamente con `device="auto"`.
- Cabe en GPU de consumo: sí, por tamaño de pesos cualquier GPU consumer es suficiente; no se publican requisitos mínimos.
- Opciones de despliegue: PyTorch 2.5 o superior, NumPy, pandas y scikit-learn 1.6 o superior; el código se obtiene clonando el repositorio de GitHub y los pesos con `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se dan resultados puntuales de ejecuciones en CPU (por ejemplo, probabilidad del 99,4 % para la clase 1 en una fila de consulta, o media de 13,72 en una fila de regresión), sin tiempos medidos.

## Comparativa con modelos similares
No se han proporcionado datos de rendimiento ni de modelos comparables en la información disponible. La única referencia comparativa de la model card son unas clasificaciones descritas como estimaciones no oficiales, sin cifras reproducidas en el material aportado.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu (clasificador) | 3,78M | No disponible | No disponible | BSD-3-Clause | Pesos en Hugging Face (15,23 MB) |
| Neu (regresor) | 4,40M | No disponible | No disponible | BSD-3-Clause | Pesos en Hugging Face (17,71 MB) |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado con datos tabulares, puede heredar los sesgos de la distribución de entrenamiento.
- Riesgo de alucinación en el sentido habitual de texto no aplica; sí existe riesgo de predicciones sobreconfiadas, como muestra el ejemplo con 99,4 % de probabilidad en una única fila.
- El clasificador está limitado a entre 2 y 10 clases distintas.
- El regresor exige objetivos numéricos finitos.
- Las columnas deben mantenerse en el mismo orden entre el ajuste y la predicción.
- No se documenta la longitud máxima de contexto en filas etiquetadas.
- Idiomas soportados no disponibles: el modelo no procesa texto libre, solo características tabulares.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligación de conservar el aviso de copyright y la cláusula de no aval.
- Los checkpoints se etiquetan como "preview" y las clasificaciones son estimaciones no oficiales; conviene validar en el conjunto de datos propio antes de llevarlo a producción.
- La evaluación se ha realizado en CPU con versiones concretas (PyTorch 2.5 o superior, scikit-learn 1.6 o superior, Python 3.12) y revisiones fijadas de los pesos; fijar la revisión del repositorio para reproducibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/Hazuk1/Neu
- Pesos del clasificador: https://huggingface.co/Hazuk1/Neu/resolve/main/neu-classification-preview.pt
- Pesos del regresor: https://huggingface.co/Hazuk1/Neu/resolve/main/neu-regression-preview.pt
- Informe técnico preliminar (PDF): https://huggingface.co/Hazuk1/Neu/resolve/main/report/Neu-Technical-Report.pdf
- Código fuente: https://github.com/MiyagiHazuki/Neu
- Repositorio de Chi-SquareLab: https://chi-squarelab.github.io/
- Implementación de EvokeAttention: https://github.com/MiyagiHazuki/Neu/blob/ba2d89292aaaf10df032684737110ab996a532a6/src/model/attention.py#L259
