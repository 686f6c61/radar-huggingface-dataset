# Indigma/SeLMRoute-JEV

## Resumen

SeLMRoute-JEV es un enrutador de modelos (model router) entrenado con CatBoost que predice el rendimiento de 20 LLM candidatos a partir de 40 características semánticas probabilísticas extraídas con JEV. No es un modelo generativo: no produce respuestas ni invoca al LLM seleccionado, sino que puntúa candidatos para que un sistema externo decida cuál usar. Lo desarrolla Indigma (Indigma-Innovations) y se publica bajo licencia Apache 2.0.

El problema que aborda es el enrutamiento consciente del rendimiento en sistemas multi-modelo: en lugar de fijar un único LLM por coste o latencia, el router estima qué modelo resolverá mejor cada consulta concreta. Su entrada es un vector numérico de 40 dimensiones derivado de la consulta mediante sondas semánticas (probabilidades binarias y distribuciones ordinales de cuatro niveles), y su salida son 20 puntuaciones de regresión, una por modelo candidato.

Es relevante por su enfoque interpretable y ligero (CatBoost con objetivo MultiRMSE, artefacto `model.cbm`), frente a routers basados en LLM juez. El checkpoint depende críticamente de `metadata.json` para el orden exacto de las 40 características y de los 20 modelos; pasar las 112 columnas del CSV original es incorrecto. No se dispone de datos de arquitectura transformer ni de tamaño en parámetros, al no ser un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CatBoost (gradient boosting sobre árboles) con objetivo MultiRMSE; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible (artefacto `model.cbm`; el repo ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: vector fijo de 40 características numéricas) |
| Tipos de cuantizacion | no disponible (CatBoost no usa cuantización tipo GGUF; el artefacto es `model.cbm`) |
| Idiomas soportados | no disponible (el router opera sobre características semánticas, no sobre texto directo) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.cbm` (CatBoost) + `metadata.json` con `feature_names` y `model_names` ordenados |

## Arquitectura y entrenamiento

El pipeline documentado es: consulta → evidencia semántica JEV → vector `ProbabilityMass` de 40 dimensiones → 20 puntuaciones predichas → ranking de candidatos. La representación semántica combina ocho probabilidades binarias (columnas con sufijo `__noul`) y ocho distribuciones de cuatro niveles (columnas `__p__0` a `__p__3`), lo que da 8 + 8 × 4 = 40 entradas. Las sondas cubren `math_reasoning`, `code_reasoning`, `formal_logic`, `factual_recall`, `social_affective`, `tool_interaction`, `external_knowledge`, `current_information` y distribuciones como `domain_specialization` y `reasoning_depth`. La sonda diagnóstica `task_family` y columnas auxiliares quedan excluidas del checkpoint.

El modelo se entrena como regresor CatBoost con objetivo `MultiRMSE` sobre las características congeladas del dataset `Indigma-Innovations/SeLMRoute-Semantic-Features`, con datos de evaluación vinculados a `NPULH/LLMRouterBench`. Las salidas son puntuaciones de regresión, no probabilidades calibradas, y no se garantiza que caigan en [0, 1]. El ejemplo de inferencia incluido opera sobre una muestra del pool de entrenamiento, no sobre evaluación held-out. La extracción en vivo de características JEV requiere una clave `TYPESAFE_API_KEY` y el paquete fuente apunta a Python 3.13.

## Capacidades

- Predicción de rendimiento relativo de 20 LLM candidatos para una consulta dada, mediante ranking por puntuación descendente.
- Clasificación semántica implícita de la consulta en 16 sondas (8 binarias y 8 ordinales de cuatro niveles).
- Enrutamiento orientado a rendimiento (performance-oriented routing), seleccionando el candidato con mayor puntuación predicha.
- Integración en pipelines de decisión: el router puntúa, pero no genera respuesta ni llama al LLM elegido.
- Modelado probabilístico interpretable: cada entrada tiene un significado semántico documentado.
- Inferencia determinista sobre vectores numéricos, apta para despliegue ligero sin GPU dedicada.
- No soporta tool calling, agentes, visión, audio ni generación de texto: esas capacidades pertenecen a los LLM que enruta, no al router.

## Casos de uso

- Enrutamiento multi-modelo en producción: dado un vector JEV de 40 características, el router devuelve 20 puntuaciones y el orquestador envía la consulta al LLM con mayor puntuación predicha, optimizando la calidad esperada por consulta.
- Control de coste y calidad: combinando las puntuaciones con el precio por token de cada candidato, se puede elegir el modelo más barato que supere un umbral de rendimiento predicho.
- Enrutamiento por familia de tarea: las sondas `math_reasoning`, `code_reasoning` y `formal_logic` permiten dirigir consultas matemáticas o de código a modelos especializados sin un LLM juez adicional.
- Detección de consultas que requieren información actual: la sonda `current_information` permite derivar consultas sensibles al tiempo hacia modelos con acceso a herramientas o búsqueda.
- Enrutamiento de consultas con interacción de herramientas: `tool_interaction` identifica consultas que exigen un modelo con soporte de function calling, filtrando candidatos antes de la llamada.
- Evaluación offline de políticas de enrutamiento: el router permite simular rankings sobre el dataset congelado y comparar políticas antes de desplegarlas.
- Selección de modelo para cargas afectivas o sociales: `social_affective` orienta consultas de atención al cliente hacia modelos con mejor desempeño conversacional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de accuracy, NDCG ni comparativas numéricas frente a otros routers; solo referencia el paper (arXiv:2609.34736) y el benchmark `NPULH/LLMRouterBench` como fuente de datos.

## Requisitos de hardware

- VRAM estimada: no aplica; CatBoost con `model.cbm` de tamaño mínimo (repo de 0.0 GB) se ejecuta en CPU.
- GPU recomendadas: no necesarias; el router es un artefacto de gradient boosting, no un modelo neuronal.
- Cabe en cualquier equipo consumer: la inferencia es sobre un vector de 40 floats y produce 20 salidas.
- Opciones de despliegue: librería `catboost` en Python (ejemplo `inference.py` con `CatBoostRegressor.load_model`), servicio HTTP propio o integración en un orquestador; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo, la latencia esperada es de milisegundos en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SeLMRoute-JEV | CatBoost MultiRMSE | 40 características JEV | 20 puntuaciones de regresión | Apache 2.0 | Hugging Face (`Indigma/SeLMRoute-JEV`) |
| Routers basados en LLM juez | LLM generativo | Texto de la consulta | Decisión o puntuación textual | Variable | Depende del LLM base |
| Routers de clasificación supervisada | Clasificador (p. ej. logistic regression, XGBoost) | Embeddings o características | Etiqueta de modelo | Variable | Habitual en producción |
| Enrutamiento estático por reglas | Heurístico | Metadatos de la consulta | Modelo fijo por regla | No aplica | Universal |

No se dispone de datos de rendimiento comparado con estas alternativas en la información proporcionada; la comparativa se limita a tipo, contrato de entrada/salida y licencia.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera respuestas, no hace tool calling y no ejecuta al LLM seleccionado; solo puntúa candidatos.
- Dependencia estricta de `metadata.json`: el orden de las 40 características y de los 20 modelos debe respetarse; usar las 112 columnas del CSV original produce resultados incorrectos.
- Las salidas son puntuaciones de regresión, no probabilidades calibradas, y pueden caer fuera de [0, 1].
- El ejemplo de inferencia usa una muestra del pool de entrenamiento, no evaluación held-out; no debe interpretarse como validación de generalización.
- La extracción de características para consultas nuevas requiere JEV y una clave `TYPESAFE_API_KEY`; sin ese paso el router no puede operar sobre texto en vivo.
- El ejemplo no invoca JEV ni Laya y asume que los repositorios de modelo y dataset están subidos.
- Idiomas soportados no documentados; el comportamiento multilingüe depende de las sondas JEV, no del router.
- Riesgo de sesgo y alucinación: no documentado en la información disponible; al ser un regresor, el riesgo principal es un ranking erróneo, no la fabricación de texto.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `NOTICE` y `CITATION.cff` para atribuciones.
- El paquete fuente apunta a Python 3.13; verificar compatibilidad con el entorno de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Indigma/SeLMRoute-JEV
- Paper: https://arxiv.org/abs/2609.34736
- Código fuente: https://github.com/Indigma-Innovations/SeLMRoute
- Instrucciones de enrutamiento en vivo: https://github.com/Indigma-Innovations/SeLMRoute#6-notebook-3-optional-live-routing-of-a-new-query
- Dataset de características congeladas: https://huggingface.co/datasets/Indigma-Innovations/SeLMRoute-Semantic-Features
- Dataset de benchmark: https://huggingface.co/datasets/NPULH/LLMRouterBench
