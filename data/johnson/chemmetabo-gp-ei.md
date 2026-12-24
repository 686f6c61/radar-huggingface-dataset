# johnson/chemmetabo-gp-ei

## Resumen

ChemMetaBO GP-EI es una implementación de referencia de código abierto para la optimización adaptativa de condiciones de reacción química en lotes (batch). Lo desarrolla el autor identificado como johnson y se publica bajo el identificador `johnson/chemmetabo-gp-ei` en Hugging Face, con réplica en ModelScope. El método puntúa condiciones candidatas mediante un proceso gaussiano (GP) y selecciona el siguiente lote con el criterio de mejora esperada (EI). La configuración principal de referencia es un optimizador Batch5: cinco experimentos iniciales compartidos y después tres rondas de cinco condiciones seleccionadas secuencialmente.

Es importante señalar que no se trata de un checkpoint neuronal con pesos fijos preentrenados: el proceso gaussiano se ajusta a partir de los experimentos observados para la reacción objetivo, y el artefacto publicado es el algoritmo auditable, la configuración y la implementación de la API. La versión 0.1.0 es una publicación de investigación (candidata de desarrollo offline) y, según la propia model card, mejora el `best@20` frente a la línea base con estilo online en 39 tareas de desarrollo y 100 semillas, pero todavía no alcanza el objetivo predeclarado de +1,0 puntos porcentuales ni el requisito de prueba ciega independiente.

El repositorio tiene un tamaño de 0,0 GB (no incluye pesos) y registra 0 descargas y 0 «likes» en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Optimizador adaptativo GP-EI: proceso gaussiano (`sklearn.gaussian_process.GaussianProcessRegressor`, kernel constante × Matérn ν=2.5 + ruido blanco) con adquisición de mejora esperada (EI) analítica y selección greedy secuencial en lotes |
| Parametros totales | No disponible (no es un modelo de pesos neuronales; el número de parámetros no aplica) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no aplica) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible: no hay fichero de pesos preentrenados (el artefacto es código, configuración y API; configuración por defecto en `configs/gp_ei_default.json`) |

## Arquitectura y entrenamiento

El método codifica las condiciones categóricas (`catalyst`, `ligand`, `base`, `solvent`) como códigos enteros sobre el dominio del pool de candidatos, y seis condiciones numéricas (`temperature_c`, `time_h`, `reactant_2_eq`, `catalyst_eq`, `base_eq`, `solvent_fraction`) con escalado min-max. Los códigos categóricos se expanden a características one-hot y se ajusta un `GaussianProcessRegressor` con kernel constante × Matérn ν=2.5 más ruido blanco, `normalize_y=True` y `alpha=1e-3`. Cada candidato no observado se puntúa con EI analítica frente al mejor rendimiento observado, y se seleccionan cinco condiciones mediante selección greedy secuencial.

El proceso de selección incorpora restricciones opcionales de diversidad: un tope de dos candidatos por categoría en cada lote y una reducción a la mitad de la puntuación de adquisición cuando la distancia codificada es inferior a 0,1. Si no queda ningún candidato factible, el tope se relaja en una unidad, reproduciendo el comportamiento online heredado. La varianza de rendimiento (`yield_std`) se conserva en los datos, pero esta versión 0.1 no emplea `train_Yvar` ni ponderación por varianza de réplicas. No hay preentrenamiento neuronal, ni RLHF/DPO, ni datos de entrenamiento fijos: el ajuste se realiza episodio a episodio sobre las observaciones de la reacción objetivo.

## Capacidades

- Recomendación de lotes de condiciones de reacción: `recommend_batch` devuelve, para cada candidato seleccionado, media predicha, desviación estándar, intervalo de confianza al 95 %, probabilidad de mejora y puntuación EI analítica.
- Contrato de optimizador online de bajo nivel en `GP_EI_Batch5Optimizer`: `fit`, `predict`, `score_candidates` y `sequential_greedy_batch`.
- Encodificación determinista de condiciones categóricas y numéricas sobre el dominio de candidatos.
- Aplicación de políticas de diversidad por lote (tope por categoría y penalización por distancia codificada), con relajación automática del tope.
- Evaluación determinista Batch5 con métricas asociadas (`src/chemmetabo/benchmark.py`, `metrics.py`).
- Despliegue como servicio HTTP con soporte de contenedores (`deployment/`).
- No dispone de capacidades de generación de texto, visión, audio, razonamiento conversacional, tool calling ni agentes; no es un modelo de lenguaje.

## Casos de uso

- Optimización de condiciones de reacción en laboratorio: dado un episodio con un pool de candidatos, el optimizador propone cinco condiciones por ronda durante tres rondas tras cinco experimentos iniciales, lo que permite reducir el número de experimentos húmedos necesarios para encontrar combinaciones de catalizador, ligando, base, disolvente y temperatura con mayor rendimiento.
- Planificación adaptativa de experimentos en química de síntesis: el método recalibra el GP con cada resultado observado, por lo que se adapta a los rendimientos reales del sistema objeto en lugar de depender de un modelo entrenado en otro dominio.
- Análisis de protocolos de optimización bayesiana: el evaluador determinista permite reproducir métricas como `best@20` sobre 39 tareas y 100 semillas, útil para comparar variantes de kernel, adquisición o políticas de diversidad.
- Integración como microservicio en infraestructura de laboratorio automatizado: la API HTTP y el despliegue en contenedores permiten exponer la recomendación de lotes a plataformas de ejecución de experimentos.
- Detección de problemas de selección en pools pequeños: con pools de 48 candidatos, el comportamiento de los topes de diversidad y la relajación ayuda a diagnosticar episodios donde la búsqueda greedy se queda sin candidatos factibles.
- Validación metodológica y auditoría: al publicar el algoritmo, la configuración y el protocolo de benchmarks, sirve como referencia para verificar resultados de métodos de optimización de reacciones antes de invertir recursos experimentales.
- Investigación docente sobre optimización bayesiana: el código y las pruebas (10 tests que cubren encodificación, optimizador, métricas, API y puntuación de referencia) permiten reproducir un flujo completo de GP + EI en menos de un segundo para 39 tareas y una semilla.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados de referencia con arranque en frío unificado (los mismos cinco candidatos iniciales para ambos métodos), protocolo Batch5, 20 experimentos totales, 39 tareas y 100 semillas. Delta es la diferencia emparejada por tarea (nuevo método menos línea base con estilo online) en puntos porcentuales de rendimiento, con intervalo de confianza al 95 % por bootstrap de episodios de 20.000 réplicas.

| Pool de candidatos | Línea base con estilo online | ChemMetaBO GP-EI | Delta | IC 95 % | Victorias/empates/derrotas |
|---|---|---|---|---|---|
| No disponible (tabla truncada en la información suministrada) | No disponible | No disponible | No disponible | No disponible | No disponible |

Datos puntuales sí disponibles en la model card: con la política por defecto `cap2` más diversidad por distancia, el resultado esperado para la semilla 0 con pool de 48 candidatos es `best@20 = 50.866782...`. El autor indica que, en 39 tareas y 100 semillas, el método mejoró `best@20` frente a la línea base emparejada, pero no alcanzó el objetivo predeclarado de +1,0 puntos porcentuales ni un requisito de prueba ciega independiente. No se publican resultados de benchmarks tipo MMLU, HumanEval o GSM8K porque no son aplicables.

## Requisitos de hardware

- VRAM estimada: no aplica, no hay pesos neuronales; el requisito no es de memoria de GPU sino de CPU y memoria del sistema para el ajuste del proceso gaussiano.
- GPU recomendadas: no disponibles; el método funciona en CPU.
- GPU de consumo: no son necesarias. La ejecución de referencia determinista completa 39 tareas con una semilla en aproximadamente un segundo (según la model card).
- Opciones de despliegue: instalación en Python mediante `pip install -e ".[dev,serve]"`, ejecución como módulo (`python -m chemmetabo recommend`), scripts de ajuste e inferencia (`scripts/train_episode.py`, `scripts/infer_from_state.py`, `scripts/evaluate_benchmark.py`) y servicio HTTP con despliegue en contenedores (`deployment/`).
- Latencia y throughput: no se publican cifras de servicio en producción; el único dato de rendimiento disponible es el tiempo de referencia de aproximadamente un segundo para el benchmark de 39 tareas × 1 semilla.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChemMetaBO GP-EI (v0.1.0) | Optimizador GP-EI adaptativo | No aplica (sin pesos) | No aplica | No disponible | Hugging Face (`johnson/chemmetabo-gp-ei`) y ModelScope (`InfoxmedModel/chemmetabo-gp-ei`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (optimizadores bayesianos de referencia para condiciones de reacción publicados con benchmark Batch5 reproducible).

## Limitaciones y advertencias

- Es una publicación de investigación y candidata de desarrollo offline; no debe tratarse como un sistema validado para producción sin evaluación independiente.
- No alcanzó en sus propios experimentos el objetivo predeclarado de +1,0 puntos porcentuales ni el requisito de prueba ciega independiente.
- Al ser un optimizador adaptativo sin pesos fijos, no hay modelo preentrenado que transferir: el GP se ajusta a las observaciones del episodio y su rendimiento depende de la calidad y cantidad de datos observados en la reacción objetivo.
- La varianza de rendimiento (`yield_std`) está presente en los datos pero la versión 0.1 no la utiliza: no hay ponderación por réplicas ni modelado de ruido heteroscedástico (`train_Yvar` no se usa).
- Las métricas dependen de la política por defecto (`cap2` más diversidad por distancia) y de la relajación del tope cuando se agotan los candidatos; cambiar estos parámetros cambia los resultados de referencia.
- La licencia no está declarada en la información disponible; esto impide confirmar las restricciones de uso comercial y de redistribución.
- No se declaran idiomas soportados ni sesgos conocidos en la información disponible; el método opera sobre magnitudes y categorías químicas, no sobre texto.
- No es aplicable a tareas de generación de lenguaje, visión o razonamiento abierto; cualquier uso fuera de la recomendación de condiciones de reacción no está respaldado por la documentación.
- La tabla de resultados de referencia aparece truncada en la información suministrada, por lo que las cifras exactas de comparación frente a la línea base no están disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnson/chemmetabo-gp-ei
- Dataset en Hugging Face: https://huggingface.co/datasets/johnson/chemmetabo-opt
- Modelo en ModelScope: https://www.modelscope.cn/models/InfoxmedModel/chemmetabo-gp-ei
- Dataset en ModelScope: https://www.modelscope.cn/datasets/InfoxmedModel/chemmetabo-opt
- Documentación interna (relativa al repositorio): `docs/RESEARCH.md`, `docs/MODEL_CARD.md`, `docs/DATASET_CARD.md`, `docs/BENCHMARK_PROTOCOL.md`, `docs/LIMITATIONS.md`, `docs/PUBLISHING.md`
- Configuración por defecto: `configs/gp_ei_default.json`
- Ejemplos de solicitud y respuesta: `examples/demo_request.json`, `examples/demo_response.json`
