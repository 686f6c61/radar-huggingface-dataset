# Hazuk1/Neu-Classification

## Resumen

Neu-Classification es un modelo de clasificación tabular desarrollado por Chi-SquareLab (publicado en Hugging Face por el usuario Hazuk1). Implementa un transformer con bucles (*looped transformer*) de 3,77 millones de parámetros entrenado durante 500.000 pasos, diseñado para predecir probabilidades de clase sobre tablas con dos o más clases mediante aprendizaje en contexto (*in-context learning*).

El modelo resuelve el problema de clasificación tabular sin reentrenar pesos: la llamada `fit` prepara las filas etiquetadas como contexto y el modelo infiere las etiquetas de filas nuevas manteniendo los pesos preentrenados fijos. Incluye un mecanismo propio denominado EvokeAttention que combina la representación inicial de cada fila con las salidas de atención y feed-forward entre pasadas sucesivas por los mismos tres bloques Transformer.

Es relevante ahora porque propone una alternativa basada en transformers a los métodos clásicos de *gradient boosting* (XGBoost, RandomForest) en clasificación tabular, con un modelo muy pequeño (3,77 M de parámetros, archivo de 15,19 MB), licencia permisiva BSD 3-Clause y capacidad de ejecutarse en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (3 bloques Transformer reutilizados en múltiples pasadas) con EvokeAttention |
| Parametros totales | 3,77 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el contexto son las filas etiquetadas de la tabla; el ejemplo usa 256 filas) |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch, archivo de 15,19 MB) |
| Idiomas soportados | No disponible (modelo tabular, no de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | PyTorch (.pt), archivo `neu-classification.pt` |

## Arquitectura y entrenamiento

Neu-Classification se basa en un transformer con bucles: codifica la tabla una vez y, en cada pasada por los mismos tres bloques Transformer, las filas de consulta atienden a las filas etiquetadas. Entre pasadas, EvokeAttention combina la representación inicial de cada fila con seis salidas procedentes de las capas de atención y feed-forward. La pasada final produce los logits de clase.

El modelo fue entrenado por Chi-SquareLab durante 500.000 pasos con 3,77 M de parámetros. El número de tokens de entrenamiento, la composición del dataset y si se emplearon técnicas de RLHF o DPO no están disponibles. En inferencia, el ajuste (`fit`) no modifica los pesos: utiliza las filas etiquetadas como contexto. Por defecto el modelo usa un ensemble de ocho vistas de la tabla y ocho pasadas (*thinking="max"*); puede configurarse con `n_estimators=1` y `thinking="instant"` para una sola pasada. Para más de diez clases emplea códigos de salida con corrección de errores (*error-correcting output codes*). Admite valores faltantes en las características y columnas categóricas especificadas explícitamente mediante `categorical_features`.

## Capacidades

- Clasificación tabular binaria y multiclase (dos o más clases), con salida de probabilidades por clase mediante `predict_proba` y etiquetas mediante `predict`.
- Aprendizaje en contexto: no requiere reentrenamiento de pesos; las filas etiquetadas actúan como contexto.
- Soporte de más de diez clases mediante error-correcting output codes.
- Manejo de valores faltantes en las características.
- Soporte de columnas categóricas declaradas explícitamente (por nombre en DataFrame o índice en arrays).
- Ensemble configurable de vistas de la tabla (por defecto ocho) y número de pasadas configurable (`thinking="instant"` o `"max"`).
- Ejecución en CPU o GPU (`device="auto"`, `"cpu"`, CUDA cuando está disponible).
- Verificación de integridad de pesos mediante SHA-256 en el ejemplo oficial.

## Casos de uso

- Predicción de retrasos en entregas: dado un histórico de pedidos etiquetados como puntuales o tardíos, el modelo estima la probabilidad de que un nuevo pedido llegue tarde usando las filas históricas como contexto.
- Puntuación de riesgo crediticio: clasificación binaria de solicitudes en aprobadas o rechazadas a partir de tablas de clientes etiquetados, con valores faltantes admitidos.
- Segmentación de clientes: clasificación multiclase de usuarios en segmentos predefinidos (por ejemplo, tres o más categorías) usando columnas categóricas como región o transportista declaradas explícitamente.
- Detección de fraude en transacciones: clasificación binaria sobre tablas de transacciones históricas; el modelo puede ejecutarse en CPU para entornos sin GPU.
- Clasificación de tickets de soporte: asignación de categorías (más de diez posibles) mediante error-correcting output codes a partir de características tabulares del ticket.
- Priorización de leads comerciales: clasificación multiclase de prospectos en niveles de conversión usando un ensemble de ocho vistas para reducir varianza.
- Evaluación rápida de modelos tabulares en investigación: al ser un modelo de 3,77 M de parámetros y 15,19 MB, permite experimentar con in-context learning tabular sin infraestructura de entrenamiento.

## Benchmarks y rendimiento

Rankings de clasificación (estimaciones no oficiales reproducidas por el autor sobre instantáneas congeladas de los leaderboards; métrica 1 − ROC AUC para binaria y log loss para multiclase, con ponderación equitativa de datasets; ocho miembros de ensemble, ocho pasadas y semilla 0):

| Benchmark | Datasets | Splits oficiales | Posición | Elo |
|---|---:|---:|---:|---:|
| BeyondArena core2k | 98 | 1.446 | 13 / 45 | 1218,3 |
| TabArena v0.1 | 38 | 594 | 26 / 115 | 1627,3 |

La referencia de 1000 puntos es XGBoost en BeyondArena y RandomForest en TabArena. Las puntuaciones solo son comparables dentro de un mismo leaderboard. El informe técnico preliminar describe una versión anterior del modelo.

## Requisitos de hardware

- VRAM estimada: muy baja; el archivo de pesos ocupa 15,19 MB y el modelo tiene 3,77 M de parámetros, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; `device="auto"` selecciona CUDA si está disponible y CPU en caso contrario. Cualquier GPU con CUDA es suficiente dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual; también funciona en CPU (el ejemplo oficial se ejecutó en CPU).
- Opciones de despliegue: código Python oficial del repositorio GitHub (commit 3f158955e80c94269cee918bc91b851aaf1a51e0) con PyTorch >= 2.5, NumPy, pandas, scikit-learn >= 1.6 y huggingface_hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Elo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neu-Classification | 3,77 M | No disponible (contexto = filas etiquetadas) | BeyondArena: 1218,3 (13/45); TabArena: 1627,3 (26/115) | BSD 3-Clause | Hugging Face y GitHub |
| XGBoost (referencia BeyondArena) | No aplica (modelo de árboles) | No aplica | 1000 puntos de referencia en BeyondArena | No disponible | No disponible |
| RandomForest (referencia TabArena) | No aplica (modelo de árboles) | No aplica | 1000 puntos de referencia en TabArena | No disponible | No disponible |

No se dispone de datos de otros modelos transformer tabulares comparables en la información proporcionada.

## Limitaciones y advertencias

- Los rankings de benchmarks son estimaciones no oficiales del autor, no resultados verificados por terceros; las puntuaciones solo son comparables dentro de un mismo leaderboard.
- El informe técnico disponible describe una versión anterior del modelo, por lo que puede no reflejar exactamente el checkpoint de 500K.
- El contexto está formado por las filas etiquetadas de la tabla; el número máximo de filas de contexto admitido no está especificado, aunque el ejemplo usa 256.
- Es obligatorio mantener las mismas columnas en el mismo orden al predecir; las columnas categóricas deben declararse explícitamente si usan códigos enteros.
- No hay información sobre sesgos, idiomas ni riesgos de alucinación (el modelo es tabular, no de lenguaje).
- Número de descargas 0 y 1 like en Hugging Face: adopción prácticamente nula, lo que implica poca validación externa.
- El modelo requiere código externo del repositorio GitHub en un commit concreto; no hay integración documentada con frameworks de despliegue estándar.
- Licencia BSD 3-Clause: permite uso comercial, pero el código de terceros adaptado conserva sus términos originales.

## Enlaces

- Hugging Face: https://huggingface.co/Hazuk1/Neu-Classification
- Pesos: https://huggingface.co/Hazuk1/Neu-Classification/resolve/main/neu-classification.pt?download=true
- Modelo de regresión relacionado: https://huggingface.co/Hazuk1/Neu-Regression
- Repositorio GitHub: https://github.com/MiyagiHazuki/Neu/tree/3f158955e80c94269cee918bc91b851aaf1a51e0
- Laboratorio: https://chi-squarelab.github.io/
- Informe técnico preliminar: https://github.com/MiyagiHazuki/Neu/blob/3f158955e80c94269cee918bc91b851aaf1a51e0/report/Neu-Technical-Report.pdf
- Instantánea del leaderboard de TabArena: https://huggingface.co/spaces/TabArena/leaderboard/tree/97c2070a61f36fdd1ab0dfbabefd9784554904fa
- Resultados de benchmarks combinados: https://github.com/MiyagiHazuki/Neu/tree/3f158955e80c94269cee918bc91b851aaf1a51e0#benchmark-results
- Código de EvokeAttention: https://github.com/MiyagiHazuki/Neu/blob/3f158955e80c94269cee918bc91b851aaf1a51e0/src/model/attention.py#L260
