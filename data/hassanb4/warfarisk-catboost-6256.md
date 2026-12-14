# HassanB4/warfarisk-catboost-6256

## Resumen

WarfaRisk CatBoost (IWPC-6256) es un regresor basado en CatBoost desarrollado por un equipo de la Universidad Alfaisal (Riad) en colaboración con otras instituciones sanitarias y académicas saudíes. El modelo predice la dosis semanal estable de warfarina, un anticoagulante con un margen terapéutico estrecho, a partir de variables clínicas y farmacogenómicas del paciente. Se entrena sobre la cohorte IWPC-6256, con 4.830 muestras de entrenamiento y 1.207 de test (semilla de partición `20260725`).

No se trata de un modelo de lenguaje ni de una red neuronal profunda: es un modelo de gradient boosting sobre datos tabulares, empaquetado en formato nativo de CatBoost (`.cbm`) y publicado como artefacto de investigación. Su relevancia radica en que forma parte de un pipeline reproducible y con análisis de equidad por ancestría, descrito en dos artículos publicados en *Journal of Personalized Medicine* y en *AI* (MDPI), y sirve como backend del prototipo de aplicación WarfaRisk.

El modelo reporta un MAE de 8,875 mg/semana, un R² de 0,446 y un PW20 (porcentaje de predicciones dentro del ±20 % de la dosis real) de 0,455 sobre el conjunto de test retenido. El autor advierte explícitamente de que es un artefacto de investigación sin validación prospectiva ni estatus regulatorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles de decisión (CatBoost, regresión tabular) |
| Parámetros totales | no disponible (no aplica; modelo de árboles) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular, no secuencial) |
| Tipos de cuantización | no disponible (no aplica; formato `.cbm` nativo) |
| Idiomas soportados | no disponible (no procesa texto libre) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.cbm` (CatBoost binario) + JSON con columnas, valores por defecto y métricas |

## Arquitectura y entrenamiento

El modelo es un regresor CatBoost, una implementación de gradient boosting sobre árboles de decisión con soporte nativo para variables categóricas (tratadas mediante *ordered target statistics*). La entrada es un vector de características clínicas y genéticas (farmacogenómicas) del paciente; la salida es una dosis semanal estable de warfarina expresada en mg/semana. No hay componentes de atención, embeddings ni procesamiento de lenguaje natural.

El entrenamiento se realizó sobre la cohorte IWPC-6256, con 4.830 muestras de entrenamiento y 1.207 de test, usando la semilla de partición `20260725`. La model card no detalla el número de iteraciones, profundidad, tasa de aprendizaje ni la composición exacta del conjunto de características; estos datos deben consultarse en el repositorio de código (`docs/REPRODUCIBILITY.md`). El JSON exportado incluye las columnas de entrada, los valores por defecto y la semianchura del intervalo del 90 % (percentil 90 de los errores absolutos en test). El modelo forma parte de una comparativa más amplia con AutoGluon, donde CatBoost aparece con un MAE de 8,762 en la ejecución de ablación original, ligeramente distinto del 8,875 reportado en esta exportación.

## Capacidades

- Predicción de dosis semanal estable de warfarina (mg/semana) a partir de variables clínicas y genéticas.
- Regresión tabular con manejo nativo de variables categóricas (p. ej. etiquetas de ancestría, genotipos).
- Estimación de incertidumbre aproximada mediante la semianchura del intervalo del 90 % incluida en el JSON.
- Integración con el prototipo WarfaRisk (servidor y capa de explicación) descrito en el artículo complementario.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.
- No tiene capacidades multilingües: no procesa lenguaje natural, solo vectores de características.

## Casos de uso

- Apoyo a la decisión en clínica de anticoagulación: dado un paciente con datos clínicos y genotipos de CYP2C9/VKORC1 (según las columnas del JSON), el modelo devuelve una dosis semanal orientativa que el clínico puede contrastar con su juicio. Adecuado por su bajo coste computacional y su naturaleza interpretable frente a alternativas de caja negra.
- Investigación en farmacogenómica: permite reproducir y comparar el rendimiento de un baseline CatBoost frente a otros modelos (AutoGluon) sobre la cohorte IWPC-6256, con métricas MAE, R² y PW20.
- Análisis de equidad por ancestría: el pipeline asociado estratifica el error por grupos de ancestría, lo que permite auditar si el modelo calibra peor en poblaciones concretas antes de cualquier uso clínico.
- Docencia y prototipado de pipelines de ML clínico: el repositorio incluye un servidor de referencia (`prototype_app/server`) que muestra la construcción completa de características, útil como ejemplo reproducible de extremo a extremo.
- Evaluación de calibración más allá del MAE: el JSON con la semianchura del intervalo del 90 % permite construir intervalos de predicción simples para analizar la cobertura empírica.
- Benchmarking de modelos tabulares en datos biomédicos: sirve como punto de comparación para nuevos modelos de regresión de dosis en cohortes farmacogenómicas similares.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido (1.207 muestras):

| Métrica | Valor |
|---|---|
| MAE (mg/semana) | 8,875 |
| R² | 0,446 |
| PW20 (fracción dentro del ±20 %) | 0,455 |

El autor indica que la ejecución de ablación original registró un MAE de 8,762 para CatBoost en la comparativa de AutoGluon, por lo que existe una pequeña discrepancia entre ambas ejecuciones. No se han publicado en la información disponible resultados de benchmarks frente a otros modelos en esta ficha; la comparativa completa figura en la model card de AutoGluon enlazada por el autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con huella de memoria muy reducida (el repositorio ocupa 0,0 GB según Hugging Face, lo que sugiere un artefacto de pocos megabytes).
- GPU recomendadas: no necesarias. CatBoost puede ejecutarse en CPU; el entrenamiento puede acelerarse con GPU NVIDIA (p. ej. RTX 3090/4090, A100) mediante la opción `task_type="GPU"`, pero la inferencia no lo requiere.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (contenedores, portátiles, servidores modestos).
- Opciones de despliegue: librería `catboost` de Python (carga directa del `.cbm`), integración en un servidor HTTP propio (el prototipo WarfaRisk incluye un servidor de referencia) o exportación a otros formatos soportados por CatBoost si se necesita.
- Latencia y throughput: no disponibles en la información proporcionada; para un modelo de árboles de este tamaño se espera latencia de milisegundos por petición en CPU, pero no se aportan medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|
| WarfaRisk CatBoost (IWPC-6256) | Gradient boosting (CatBoost) | MAE 8,875 mg/sem; R² 0,446; PW20 0,455 | Apache-2.0 | Hugging Face + GitHub |
| WarfaRisk AutoGluon (IWPC-6256) | Ensemble AutoML (AutoGluon) | MAE 8,762 en ablación original (CatBoost); comparativa completa en su model card | no disponible en esta información | Hugging Face |
| Algoritmos clásicos de dosing (p. ej. regresión lineal con CYP2C9/VKORC1) | Regresión lineal | no disponible en esta información | variable | literatura |
| Modelos de dosis basados en GAM o random forest sobre IWPC | Árboles / GAM | no disponible en esta información | variable | literatura |

La información proporcionada solo permite comparar de forma fiable con el modelo AutoGluon del mismo autor; para el resto de alternativas no hay datos verificables en esta ficha.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: no ha sido validado prospectivamente y carece de estatus regulatorio; no debe usarse para decisiones clínicas reales.
- Entrenado sobre IWPC-6256, cohorte que divide a pacientes negros y afroamericanos en tres etiquetas solapadas, lo que puede introducir sesgos en la calibración por ancestría.
- Riesgo de mala calibración en poblaciones no representadas en IWPC; el propio artículo asociado analiza la calibración estratificada por ancestría precisamente por este motivo.
- El conjunto de datos IWPC no se redistribuye con el modelo; la reproducibilidad depende de obtener los datos por los cauces indicados en `data/DATA.md`.
- No procesa texto libre ni datos no tabulares: cualquier entrada debe construirse con las columnas y valores por defecto del JSON exportado.
- La incertidumbre se aproxima con una semianchura fija del intervalo del 90 % (percentil 90 de errores absolutos en test), no con intervalos condicionales por paciente.
- Discrepancia menor entre el MAE reportado en esta exportación (8,875) y el de la ablación original (8,762); conviene citar la fuente concreta al comparar.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero ello no exime de las obligaciones regulatorias y de validación clínica aplicables a cualquier software médico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HassanB4/warfarisk-catboost-6256
- Colección WarfaRisk en Hugging Face: https://huggingface.co/collections/HassanB4/beyond-mae-ancestry-stratified-warfarin-dose-prediction-6a79b7f715e8533e72db4b4e
- Modelo AutoGluon comparativo: https://huggingface.co/HassanB4/warfarisk-autogluon-6256
- Repositorio de código: https://github.com/HasanBGit/WarfaRisk
- Servidor del prototipo: https://github.com/HasanBGit/WarfaRisk/tree/main/prototype_app/server
- Instrucciones de datos: https://github.com/HasanBGit/WarfaRisk/blob/main/data/DATA.md
- Guía de reproducibilidad: https://github.com/HasanBGit/WarfaRisk/blob/main/docs/REPRODUCIBILITY.md
- Artículo en Journal of Personalized Medicine: https://doi.org/10.3390/jpm16100531
- Artículo en AI (MDPI): https://doi.org/10.3390/ai7100431
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
