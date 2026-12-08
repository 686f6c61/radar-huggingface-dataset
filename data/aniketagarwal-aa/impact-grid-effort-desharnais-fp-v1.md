# AniketAgarwal-aa/impact-grid-effort-desharnais-fp-v1

## Resumen

El modelo `effort_desharnais_fp_v1` es un regresor de scikit-learn basado en un bosque aleatorio (random forest) publicado por el usuario AniketAgarwal-aa dentro del proyecto Impact Grid v6.0.0. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de machine learning tabular empaquetado con joblib (51,6 KB) cuyo cometido es estimar el esfuerzo de proyecto en puntos de función siguiendo la metodología Desharnais, un dominio clásico de la ingeniería del software de los años ochenta.

Su relevancia es acotada y muy específica: sirve como pieza de referencia dentro de un pipeline de estimación de esfuerzo, no como componente generativo. El propio autor lo marca como `experimental` debido al tamaño reducido de la muestra (n=77) y a la antigüedad del dominio de puntos de función, lo que limita seriamente su generalización a proyectos contemporáneos.

La ficha se elabora a partir exclusivamente de la model card y los metadatos de Hugging Face; cualquier dato no presente en esa información se indica como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Random forest (scikit-learn) |
| Parámetros totales | no disponible (no es un modelo neuronal; artefacto de 51,6 KB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantización | no disponible (no aplica a scikit-learn) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | joblib (bundle serializado con `feature_names` y estimador) |

## Arquitectura y entrenamiento

El artefacto es un `RandomForestRegressor` de scikit-learn serializado con joblib. El bundle expone al menos la clave `feature_names`, lo que permite inspeccionar el orden y nombre de las variables de entrada esperadas. La tarea asociada es `project_level_effort_desharnais_fp`, es decir, regresión sobre el conjunto de datos Desharnais para predecir esfuerzo en puntos de función a nivel de proyecto.

La model card indica que la evaluación se realizó con validación cruzada agrupada (GroupKFold) y un conjunto held-out, y que el modelo se mantiene en estado experimental por el tamaño muestral (n=77) y por tratarse de un dominio heredado de los años ochenta. No se especifican el número de árboles, la profundidad máxima, los hiperparámetros del bosque, ni detalles sobre preprocesado o ingeniería de características. Tampoco se documenta si hubo búsqueda de hiperparámetros o selección de variables.

## Capacidades

- Regresión tabular: estima esfuerzo de proyecto (variable continua) a partir de un vector de características numéricas definido en `feature_names`.
- Inferencia determinista y ligera: carga con `joblib.load` y predicción inmediata, sin dependencia de GPU.
- Integración en pipelines de scikit-learn: compatible con `Pipeline`, `cross_val_score` y utilidades estándar del ecosistema.
- Reproducibilidad verificable: la model card incluye un checksum SHA-256 del artefacto (`f424a83e...049785ef`) para validar integridad.
- Sin soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- Sin modo de pensamiento ni generación de texto de ningún tipo.

## Casos de uso

- Estimación preliminar de esfuerzo en proyectos de software heredados: dado un vector de variables del dominio Desharnais, el modelo devuelve una estimación en puntos de función útil como línea base en auditorías de carteras antiguas.
- Docencia e investigación en ingeniería del software empírica: sirve como ejemplo reproducible de regresión sobre el dataset Desharnais, con métricas publicadas y checksum verificable.
- Componente de comparación en estudios de benchmarking: al ser un random forest pequeño con métricas documentadas (MAE 2012,65; R² 0,411), resulta útil como baseline débil frente a modelos más modernos.
- Pruebas de integración de MLOps: su tamaño (51,6 KB) y formato joblib lo hacen idóneo para validar pipelines de carga, versionado y verificación de checksums en entornos CI.
- Prototipado de sistemas de presupuestación interna: puede incrustarse en una herramienta de planificación que consuma predicciones de esfuerzo como señal auxiliar, siempre con revisión humana.
- Reproducción de experimentos académicos: permite replicar los resultados de la model card con GroupKFold y comparar contra implementaciones propias del mismo dominio.
- Validación de infraestructura de serving de modelos scikit-learn (por ejemplo, con MLflow o BentoML) en entornos sin GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación held-out / GroupKFold):

| Métrica | Valor |
|---|---|
| MAE | 2012,65 |
| RMSE | 3193,281 |
| MdAE | 1094,374 |
| MMRE | 0,5639 |
| PRED(25) | 0,3636 |
| PRED(30) | 0,4286 |
| R² | 0,411 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el artefacto ocupa 51,6 KB y se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos sin aceleración.
- Despliegue: carga directa con `joblib` en Python; puede servirse mediante FastAPI, Flask, BentoML, MLflow o integrado en un pipeline de scikit-learn.
- Latencia y throughput: no disponibles de forma explícita; por la naturaleza del modelo (bosque aleatorio pequeño) se espera latencia de microsegundos a pocos milisegundos por predicción en CPU, aunque no se aportan cifras medidas.
- Dependencias: Python con `scikit-learn` y `joblib` en versiones compatibles con el artefacto serializado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, dentro del mismo dominio Desharnais existen implementaciones clásicas de regresión lineal, árboles de decisión y redes neuronales descritas en la literatura de estimación de esfuerzo, pero no se aportan métricas ni artefactos comparables en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| effort_desharnais_fp_v1 | no aplica (RF, 51,6 KB) | no aplica | MAE 2012,65; R² 0,411 | MIT | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tamaño muestral muy reducido (n=77), lo que compromete la estabilidad de las estimaciones y la validez de la validación cruzada.
- Dominio heredado: los datos Desharnais proceden de proyectos de los años ochenta y no reflejan prácticas, tecnologías ni métricas actuales.
- Rendimiento moderado: R² de 0,411 y MMRE de 0,5639 indican error relativo alto; PRED(25) de 0,3636 implica que solo el 36 % de las predicciones caen dentro del 25 % del valor real.
- Estado `experimental` declarado por el propio autor; no recomendado para uso en producción sin validación adicional sobre datos propios.
- Sin documentación sobre sesgos, composición del dataset ni preprocesado, lo que dificulta auditar su comportamiento en subpoblaciones.
- Riesgo de extrapolación: al ser un modelo tabular entrenado con una muestra pequeña, puede producir predicciones poco fiables fuera del rango de características visto en entrenamiento.
- Licencia MIT permite uso comercial, pero la calidad y adecuación del modelo para decisiones presupuestarias reales no están garantizadas; se recomienda supervisión humana.
- No apto para tareas de lenguaje, visión ni generación; cualquier expectativa en ese sentido es un error de categoría.
- Sin información sobre versiones de scikit-learn compatibles; posibles problemas de deserialización si el artefacto se carga con versiones muy distintas a la de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AniketAgarwal-aa/impact-grid-effort-desharnais-fp-v1
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
