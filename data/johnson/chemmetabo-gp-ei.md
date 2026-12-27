# johnson/chemmetabo-gp-ei

## Resumen

ChemMetaBO GP-EI es una implementación de referencia de código abierto para la optimización adaptativa de condiciones de reacción por lotes en química. Lo publica el usuario `johnson` bajo el identificador `johnson/chemmetabo-gp-ei`, con réplica en ModelScope (`InfoxmedModel/chemmetabo-gp-ei`). En lugar de ser un checkpoint neuronal con pesos fijos, es un optimizador bayesiano: ajusta un proceso gaussiano (GP) a las observaciones experimentales de la reacción objetivo y selecciona el siguiente lote mediante *expected improvement* (EI).

La configuración de referencia es Batch5: cinco experimentos iniciales compartidos y después tres rondas de cinco condiciones seleccionadas de forma secuencial y voraz (*sequential greedy*). El artefacto publicado incluye el algoritmo auditable, la configuración, el evaluador determinista y la API de servicio. La versión 0.1.0 se publica como *research release* y candidato de desarrollo offline.

Su relevancia radica en que ofrece un protocolo de evaluación reproducible y abierto para la optimización de condiciones de reacción, con una mejora medida frente a una línea base de tipo online. En 39 tareas de desarrollo, 100 semillas y un presupuesto de 20 experimentos, el optimizador mejora `best@20` de 50.121 a 50.918 en el conjunto `pool48` y de 49.80 (cifra truncada en la información disponible) en el conjunto completo de 6.842 candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proceso gaussiano sobre codificación one-hot de categorías y escalado min-max de seis variables numéricas |
| Parametros totales | No aplica: no hay pesos neuronales entrenados; el GP se ajusta por episodio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (no procede: no hay pesos) |
| Idiomas soportados | No disponible (la documentación está en inglés y chino simplificado) |
| Licencia | No disponible en la información proporcionada |
| Formato de pesos | No disponible: el artefacto es código de optimizador, configuración (`configs/gp_ei_default.json`) y scripts en Python |

## Arquitectura y entrenamiento

El método consta de cuatro pasos. Primero, las condiciones categóricas (`catalyst`, `ligand`, `base`, `solvent`) se codifican como enteros sobre el dominio del pool de candidatos y se expanden a one-hot; las seis variables numéricas (`temperature_c`, `time_h`, `reactant_2_eq`, `catalyst_eq`, `base_eq`, `solvent_fraction`) se escalan min-max. Segundo, se ajusta un `sklearn.gaussian_process.GaussianProcessRegressor` con kernel constante × Matérn ν=2.5 más ruido blanco, `normalize_y=True` y `alpha=1e-3`. Tercero, se puntúa cada candidato no observado con EI analítico respecto a la mejor observación registrada. Cuarto, se seleccionan cinco condiciones mediante selección voraz secuencial, con restricciones opcionales de diversidad: como máximo dos candidatos por categoría y lote y reducción a la mitad de la puntuación de adquisición dentro de una distancia codificada de 0,1; si no queda ningún candidato factible, el límite se relaja en uno para reproducir el comportamiento online original.

No hay entrenamiento de redes, RLHF ni DPO: el "entrenamiento" es el ajuste por episodio del proceso gaussiano a las observaciones de la reacción. `yield_std` se conserva en los datos, pero esta versión 0.1 no utiliza `train_Yvar` ni ponderación por varianza de réplicas. El evaluador determinista tarda aproximadamente un segundo en una ejecución de referencia de 39 tareas × una semilla.

## Capacidades

- Recomendación de lotes de condiciones de reacción mediante proceso gaussiano y adquisición EI analítica.
- Selección secuencial voraz con restricciones de diversidad configurables (`cap2` por categoría y penalización por distancia).
- Devuelve para cada candidato seleccionado la media predicha, la desviación estándar, el intervalo de confianza al 95 %, la probabilidad de mejora y la puntuación EI analítica.
- API Python de alto nivel `recommend_batch` y optimizador de bajo nivel `GP_EI_Batch5Optimizer` con contrato online (`fit`, `predict`, `score_candidates`, `sequential_greedy_batch`).
- Evaluador determinista de benchmark (Batch5, métricas `best@20`) y scripts de ajuste e inferencia desde estado.
- Servicio HTTP y despliegue en contenedor en el directorio `deployment/`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multietapa: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Optimización de condiciones de reacción en laboratorio húmedo: el optimizador propone lotes de cinco experimentos y se reajusta con los rendimientos observados tras cada ronda, reduciendo el número de experimentos necesarios para encontrar condiciones de alto rendimiento.
- Planificación de campañas de cribado con presupuesto acotado: con el protocolo Batch5 y un presupuesto de 20 experimentos, permite fijar de antemano cuántos ensayos iniciales exploratorios y cuántas rondas adaptativas se asignan, y comparar configuraciones de diversidad antes de tocar el laboratorio.
- Evaluación reproducible de métodos de optimización: el evaluador determinista con 39 tareas y 100 semillas reproduce exactamente `best@20 = 50.866782...` (semilla 0, pool48) y sirve como referencia para contrastar métodos propios bajo el mismo protocolo.
- Integración en infraestructura de química automatizada: la API Python `recommend_batch` y el servicio HTTP de `deployment/` permiten a una plataforma de síntesis automatizada consultar la siguiente velocidad/condición de reacción a partir de los resultados ya registrados.
- Selección entre un pool restringido de candidatos curados y un pool exhaustivo: la misma implementación funciona sobre `pool48` y sobre el conjunto completo de 6.842 candidatos, lo que permite ajustar el coste de adquisición frente a la amplitud de la búsqueda.
- Prototipado de sustitución de políticas de adquisición: los módulos `optimizer`, `benchmark` y `metrics` permiten cambiar el kernel, el número de candidatos por lote o la política de diversidad y medir el efecto con el mismo evaluador.
- Investigación sobre cold start unificado: el diseño de cinco candidatos iniciales compartidos entre métodos facilita experimentos controlados que comparan optimización bayesiana frente a políticas cara a cara.

## Benchmarks y rendimiento

Protocolo: arranque en frío unificado (los mismos cinco candidatos iniciales para ambos métodos), Batch5, 20 experimentos totales, 39 tareas, 100 semillas. `Δ` es la diferencia emparejada a nivel de tarea (nuevo − línea base de estilo online) en puntos porcentuales de rendimiento; el IC es un bootstrap a nivel de episodio con 20.000 réplicas.

| Pool de candidatos | Línea base online | ChemMetaBO GP-EI | Δ | IC 95 % | Gana/Empata/Pierde |
|---|---:|---:|---:|---:|---:|
| pool48 | 50.121 | 50.918 | +0.797 | [0.234, 1.454] | 30 / 3 / 6 |
| completo (6.842 candidatos) | 49.80 (valor truncado) | no disponible | no disponible | no disponible | no disponible |

Resultado de referencia determinista reproducido por el script del repositorio: `best@20 = 50.866782...` para la semilla 0 sobre pool48 con la política por defecto (cap2 + diversidad por distancia).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no hay pesos neuronales y el ajuste es de un `GaussianProcessRegressor` sobre un número pequeño de observaciones.
- GPU recomendadas: no son necesarias; el cálculo cabe en CPU. Cualquier CPU de portátil es suficiente para el ajuste del GP y la puntuación de un pool de decenas o miles de candidatos.
- Cabe en GPU de consumo: irrelevante por el punto anterior, no hay cargas de pesos.
- Coste de referencia: una ejecución determinista de 39 tareas × una semilla (con `evaluate_benchmark.py`) tarda aproximadamente un segundo.
- Opciones de despliegue: paquete Python (`python -m pip install -e ".[dev,serve]"`), ejecución como módulo (`python -m chemmetabo recommend`), scripts de ajuste e inferencia (`scripts/train_episode.py`, `scripts/infer_from_state.py`), y servicio HTTP con contenedor en `deployment/`.
- Latencia y throughput estimados: no disponible más allá de la referencia de aproximadamente un segundo por evaluación completa de 39 tareas × una semilla.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros optimizadores de condiciones de reacción. La única comparación interna es con la línea base de estilo online descrita en la tabla de benchmarks.

## Limitaciones y advertencias

- Estado de la versión: 0.1.0 se publica como *research release* y candidato de desarrollo offline; no es un checkpoint con pesos fijos y no debe tratarse como un modelo de lenguaje.
- No utiliza `train_Yvar` ni ponderación por varianza de réplicas, ni la columna `yield_std` presente en los datos; la incertidumbre de las réplicas no se modela en esta versión.
- En el conjunto de pool completo (6.842 candidatos), el resultado de la comparación solo está disponible parcialmente en la documentación facilitada; no se debe asumir la misma ganancia que en pool48 sin consultar el protocolo de benchmark.
- La licencia no está indicada en la información de Hugging Face proporcionada, por lo que no se puede confirmar el uso comercial sin revisar el repositorio y el `docs/DATASET_CARD.md`.
- El modelo depende de que las categorías (`catalyst`, `ligand`, `base`, `solvent`) se codifiquen sobre el dominio del pool de candidatos; añadir categorías no vistas invalida la codificación.
- En empates o agotamiento de candidatos factibles, la política de diversidad se relaja automáticamente, lo que puede introducir sesgo hacia regiones ya exploradas del espacio.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el GP puede proponer condiciones con alto EI en zonas del espacio poco cubiertas por datos; la validación experimental sigue siendo obligatoria.
- Idiomas soportados y contexto: no aplican; la documentación está en inglés y chino simplificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnson/chemmetabo-gp-ei
- Dataset en Hugging Face: https://huggingface.co/datasets/johnson/chemmetabo-opt
- Modelo en ModelScope: https://www.modelscope.cn/models/InfoxmedModel/chemmetabo-gp-ei
- Dataset en ModelScope: https://www.modelscope.cn/datasets/InfoxmedModel/chemmetabo-opt
- Tarjeta del modelo: `docs/MODEL_CARD.md`
- Tarjeta del dataset: `docs/DATASET_CARD.md`
- Protocolo de benchmark: `docs/BENCHMARK_PROTOCOL.md`
- Limitaciones: `docs/LIMITATIONS.md`
- Resumen de investigación: `docs/RESEARCH.md`
- Registro de publicación: `docs/PUBLISHING.md`
- Configuración por defecto: `configs/gp_ei_default.json`
