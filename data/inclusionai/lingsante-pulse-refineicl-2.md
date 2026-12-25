# inclusionAI/LingSante-Pulse-RefineICL-2

## Resumen

LingSante-Pulse-RefineICL-2 es un modelo fundacional para datos tabulares desarrollado por inclusionAI, orientado tanto a clasificacion como a regresion sobre tablas. A diferencia de los LLM, no genera texto: recibe un conjunto de filas etiquetadas como contexto y predice etiquetas o valores continuos para filas nuevas mediante in-context learning, sin reentrenar los pesos.

El modelo introduce un "Thinking System" que adapta caracteristicas y combina predicciones usando los datos de entrenamiento, junto con un "Modelo nativo" que reutiliza el mismo checkpoint congelado con `thinking=False`. Segun la model card, la variante Thinking alcanza el puesto 2 de 128 en TabArena full (clasificacion, 594 splits, Elo 1999,5) y el puesto 3 de 125 en regresion (222 splits, Elo 2449,4).

Es relevante por su enfoque de dos espacios ("Thinking in Two Spaces") aplicado a AutoML tabular: compite con frameworks como AutoGluon o TabPFN en leaderboards estandarizados (TabArena y BeyondArena) manteniendo un unico checkpoint congelado de 1,3 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional tabular con sistema de "thinking" en dos espacios (backbone congelado + adaptacion de caracteristicas y combinacion de predicciones); detalles internos no disponibles |
| Parametros totales | No disponible (tamano del repo: 1,3 GB en safetensors) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el contexto son filas etiquetadas de la tabla) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (los datos tabulares requieren codificacion previa de texto y timestamps) |
| Licencia | MITNC-1.0 (identificador `other`, con archivo LICENSE en el repo) |
| Formato de pesos | Safetensors (PyTorch) |

## Arquitectura y entrenamiento

RefineICL-2 se presenta como un modelo fundacional tabular de proposito general para clasificacion y regresion. Su diseno separa dos modos sobre el mismo checkpoint congelado: el Thinking System, activado por defecto, que adapta las caracteristicas de entrada y combina las predicciones de multiples estimadores internos (ocho segun los ejemplos de la model card) utilizando los datos de entrenamiento como contexto; y el modelo nativo (`thinking=False`), que realiza la prediccion directamente con el backbone congelado. El paquete de inferencia se distribuye como libreria `refineicl`.

No se detallan en la informacion disponible el numero de tokens o filas de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos tabulares). La model card menciona que con `thinking=False` los estimadores conservan el contexto ajustado tras la serializacion, y que las categorias no vistas se tratan como valores faltantes. La innovacion destacable es el esquema de "pensar en dos espacios", que mejora el Elo de forma consistente frente al modo nativo en todos los benchmarks reportados.

## Capacidades

- Clasificacion tabular: prediccion de probabilidades por clase con `predict_proba` y etiquetas con `predict`.
- Regresion tabular: prediccion de valores continuos con `predict`.
- In-context learning: aprende de las filas etiquetadas proporcionadas en `fit`, sin reentrenar pesos.
- Modo dual: Thinking System (por defecto) y modelo nativo con `thinking=False`.
- Entrada mediante `pandas.DataFrame` o arrays numericos bidimensionales; requiere codificar texto y timestamps previamente.
- Evaluacion reproducible en TabArena y BeyondArena con scripts incluidos (clasificacion/regresion, modos Thinking/Native, splits Lite y full/core2k).
- Serializacion del contexto ajustado en modo nativo.
- No disponible: soporte de tool calling, agentes, vision, audio o generacion de texto (no es un LLM).

## Casos de uso

- Scoring de riesgo crediticio: el modelo puede ajustarse con un historial de solicitudes etiquetadas (impagos/sin impago) y predecir probabilidades para solicitudes nuevas, beneficiandose del modo Thinking para adaptar caracteristicas y mejorar el ranking frente a baselines tabulares clasicos.
- Prediccion de churn en SaaS: con un DataFrame de clientes con features de uso y etiqueta de baja, se obtienen probabilidades de abandono; el contexto de filas etiquetadas permite reajustes rapidos sin reentrenar el checkpoint.
- Mantenimiento predictivo industrial: regresion sobre sensores (temperatura, vibracion, horas de uso) para estimar vida util restante; el modo Thinking reporta Elo 2449,4 en TabArena full regression (puesto 3/125).
- Estimacion de precios inmobiliarios: regresion sobre features estructuradas (superficie, ubicacion codificada, antiguedad) usando `RefineICLRegressor`, util en entornos donde no se quiere entrenar modelos desde cero.
- Evaluacion automatizada de modelos tabulares en investigacion: los scripts de TabArena y BeyondArena permiten reproducir los resultados reportados (por ejemplo, `bash benchmarks/tabarena/evaluate.sh tcs lite "$ta"`) y comparar contra los 127-128 metodos de referencia.
- Clasificacion de tickets o incidencias: tras codificar texto como categorias numericas, el modelo puede asignar categorias a incidencias nuevas; las categorias no vistas se manejan como valores faltantes, lo que exige una codificacion cuidadosa.
- Priorizacion de leads comerciales: clasificacion binaria con probabilidades ordenables para priorizar contactos, aprovechando la ventana de contexto de filas etiquetadas para incorporar ejemplos recientes de la campana.

## Benchmarks y rendimiento

Resultados reportados en la model card (Elo y ranking sobre el pool de referencias de TabArena b43f499 y BeyondArena):

| Benchmark | Tarea | Splits | Native Elo | Native rank | Thinking Elo | Thinking rank |
|---|---|---:|---:|---:|---:|---:|
| TabArena full | Clasificacion | 594 | 1942,1 | 6/128 | 1999,5 | 2/128 |
| TabArena full | Regresion | 222 | 2329,6 | 7/125 | 2449,4 | 3/125 |
| BeyondArena core2k | Clasificacion | 1446 | 1420,3 | 5/55 | 1471,6 | 4/55 |
| BeyondArena core2k | Regresion | 554 | 1440,5 | 6/54 | 1556,7 | 4/54 |
| TabArena Lite | Clasificacion | 38 | 2021,6 | 3/128 | 2058,6 | 2/128 |
| TabArena Lite | Regresion | 13 | 2446,1 | 9/125 | 2584,5 | 7/125 |
| BeyondArena Lite | Clasificacion | 98 | 1439,6 | 5/55 | 1530,0 | 4/55 |
| BeyondArena Lite | Regresion | 44 | 1468,7 | 6/54 | 1543,4 | 5/54 |

La model card indica ademas que la release candidate Thinking obtiene 2012,69 Elo frente a las 122 referencias del informe y 1999,5 frente a las 127 referencias de la revision b43f499, ocupando el segundo puesto en ambos casos en los 594 splits de clasificacion de TabArena full. BeyondArena Lite usa el primer split de cada dataset de las ejecuciones core2k.

## Requisitos de hardware

- Tamano de pesos: 1,3 GB en safetensors en el repositorio, lo que sugiere una huella de memoria moderada apta para GPU de consumo, aunque no se publican cifras exactas de VRAM.
- Entorno de referencia de los scripts de evaluacion: Linux, Python 3.12, `uv`, driver compatible con CUDA 12.8 y acceso a los datos oficiales de los benchmarks; permite fijar `CUDA_VISIBLE_DEVICES` y `CPUSET` para asignar GPU y CPU.
- GPU recomendadas: no disponibles en la informacion proporcionada; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no confirmado explicitamente; el tamano de 1,3 GB hace plausible su ejecucion en GPUs con 8-16 GB, pero la documentacion no lo garantiza.
- Opciones de despliegue: paquete Python `refineicl` (instalacion editable con `requirements.txt`), scripts de evaluacion de TabArena y BeyondArena, y evaluacion paralela distribuida en varias GPUs segun la guia de BeyondArena. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no procede para un modelo tabular).
- Latencia y throughput: no disponibles; la model card advierte sobre necesidades de almacenamiento temporal en la regresion de BeyondArena, lo que sugiere ejecuciones intensivas en los splits completos.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas directas frente a modelos tabulares concretos como TabPFN, AutoGluon o XGBoost. Los rankings de TabArena (posicion 2/128 en Thinking clasificacion) y BeyondArena (4/55) indican que el modelo se evalua frente a esos pools de referencia, pero los nombres y puntuaciones individuales no se detallan en la model card. Datos no disponibles para comparar parametros, contexto o licencia con alternativas especificas.

## Limitaciones y advertencias

- Requiere codificar texto y timestamps antes de la inferencia; las categorias no vistas se tratan como valores faltantes, lo que puede degradar predicciones si la codificacion no es estable.
- Es obligatorio mantener las mismas columnas en el mismo orden entre `fit` y `predict`.
- Modelo especializado en tablas: no es un LLM y no ofrece generacion de texto, razonamiento libre ni tool calling.
- Idioma: solo ingles como entrada declarada; texto en otros idiomas debe codificarse previamente.
- Licencia MITNC-1.0 (etiquetada como `other`): conviene revisar el archivo LICENSE antes de uso comercial, ya que las condiciones exactas no se detallan en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la calidad de las predicciones depende de la representatividad y el tamano de los ejemplos etiquetados; con contextos pequenos o desbalanceados el rendimiento puede caer.
- Los resultados de benchmarks son autoinformados por inclusionAI; conviene reproducirlos con los scripts incluidos antes de tomar decisiones de produccion.
- El modo Thinking es mas costoso computacionalmente que el nativo (combina ocho estimadores internos), por lo que en entornos de baja latencia puede ser preferible `thinking=False`.
- El repositorio figura con 0 descargas en el momento de la ficha: comunidad ecosistema aun muy incipiente, con menos soporte externo que alternativas establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/inclusionAI/LingSante-Pulse-RefineICL-2
- Informe tecnico (referenciado en la model card): `refineicl-2-technical-report.pdf` dentro del repositorio
- Resultados de benchmarks (CSV): `benchmarks/results.csv` en el repositorio
- Guia de evaluacion TabArena: `benchmarks/tabarena/README.md`
- Guia de evaluacion BeyondArena: `benchmarks/beyondarena/README.md`
- Integracion upstream para TabArena: `integrations/tabarena/README.md`
- TabArena (revision b43f499): https://github.com/autogluon/tabarena/tree/b43f4990856110825842ad238f8f0274f456ef21
- Ejemplos de codigo: `examples/native_classification.py`, `examples/native_regression.py`, `examples/classification.py`, `examples/regression.py`
- Notas de evaluacion y protocolos: `benchmarks/README.md`
