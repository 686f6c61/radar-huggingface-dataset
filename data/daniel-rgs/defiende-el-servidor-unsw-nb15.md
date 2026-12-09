# Daniel-RGS/defiende-el-servidor-unsw-nb15

## Resumen

Defiende el servidor — v2 es un clasificador binario de detección de intrusiones de red entrenado sobre el conjunto de datos UNSW-NB15. Lo publica el usuario Daniel-RGS en Hugging Face y no es un modelo de lenguaje: es un pipeline de scikit-learn que combina un Random Forest con un preprocesamiento integrado (imputación, codificación one-hot de variables categóricas y escalado de numéricas), distribuido como artefacto `joblib`.

El modelo resuelve una tarea acotada: dado un flujo de red descrito por las características de UNSW-NB15, emitir `0` (normal) o `1` (ataque) con un umbral de decisión congelado de 0,51. El criterio de selección del umbral fue maximizar el recall de ataque sujeto a una tasa de falsos positivos máxima de 0,05 en validación, y la evaluación final se realizó una única vez sobre un test congelado de 82.332 filas.

Su relevancia es fundamentalmente metodológica y académica: el autor documenta trazabilidad completa (commit de Git, fichero DVC, run de MLflow, SHA-256 del artefacto) y, de forma poco habitual, publica explícitamente el fallo de generalización observado (FPR de 0,1626 en test frente a 0,0490 en validación). No hay información sobre arquitectura de lenguaje, tamaño en parámetros ni ventana de contexto porque no aplica a este tipo de artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest (scikit-learn) dentro de un pipeline con preprocesamiento |
| Parametros totales | no disponible (100 árboles, `max_depth=18`; no se reporta recuento de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no aplica; artefacto `joblib` sin cuantización |
| Idiomas soportados | no aplica (entrada tabular, no texto) |
| Licencia | no disponible |
| Formato de pesos | `joblib` (pipeline serializado de scikit-learn) |
| Tarea | Clasificación binaria de flujos de red (normal / ataque) |
| Dataset | UNSW-NB15 (splits fijos en `data/prepared.dvc`) |
| Semilla | 20261027 |
| Umbral de decisión | 0,51 (congelado) |
| Tamaño del repo | 0,0 GB |
| Descargas / likes | 29 / 0 |

## Arquitectura y entrenamiento

El artefacto es un pipeline único de scikit-learn. La etapa de preprocesamiento imputa valores ausentes, aplica codificación one-hot a las columnas categóricas `proto`, `service` y `state` y escala las variables numéricas. Las columnas `id`, `attack_cat` y `label` se excluyen de la entrada al modelo; en particular, `attack_cat` no debe usarse como característica porque filtraría la etiqueta. El clasificador es un Random Forest balanceado de 100 árboles con profundidad máxima 18.

El entrenamiento usa los splits fijos definidos en `data/prepared.dvc` con semilla 20261027. El barrido de umbrales se realizó exclusivamente sobre el conjunto de validación, con el criterio de maximizar el recall de ataque bajo un FPR máximo de 0,05; el umbral resultante (0,51) se congeló y la evaluación final se ejecutó una sola vez sobre el test congelado, sin reajuste. El autor advierte que la validación pondera cada fila, incluidas repeticiones, lo que puede inflar la representatividad de ciertos patrones. La trazabilidad incluye commit de Git `7c35ad5b8734ab5fb8f5b100d7284ba01838a01c`, run de MLflow `dcdbd1d174e442039826cfb6d38ccb99` y SHA-256 del artefacto `5c18730460aadd105d0cd762165edb66ad2fcfec5afa89fbc1098eda83f74342`.

## Capacidades

- Clasificación binaria de flujos de red UNSW-NB15 en normal (`0`) o ataque (`1`).
- Preprocesamiento integrado: imputación, one-hot de `proto`/`service`/`state` y escalado numérico en el mismo pipeline.
- Umbral de decisión fijo y documentado (0,51), reproducible sin reajuste.
- Artefacto verificable por hash SHA-256 y trazable a commit, DVC y MLflow.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de visión, audio ni modo de razonamiento.
- No es un modelo generativo: no produce texto, solo una etiqueta y su probabilidad asociada.

## Casos de uso

- Prototipado académico de detección de intrusiones: sirve como línea base reproducible sobre UNSW-NB15 para comparar futuros clasificadores con el mismo split y umbral.
- Docencia en seguridad de redes: permite ilustrar el desajuste entre validación y test (FPR 0,0490 frente a 0,1626) y el riesgo de sobreajustar el umbral a validación.
- Auditoría de pipelines de ML: el SHA-256, el commit y el run de MLflow permiten verificar que el artefacto evaluado es el publicado.
- Filtrado de tráfico en un laboratorio aislado: con umbral 0,51 y recall de ataque 0,9649 en test, puede usarse para etiquetar flujos en un entorno controlado, aceptando un FPR alto.
- Generación de alertas preliminares en un SOC simulado: útil para estudiar la carga operativa que impone un FPR del 16 % antes de desplegar reglas reales.
- Referencia para comparativas de modelos tabulares: Random Forest con profundidad 18 frente a alternativas como gradient boosting o redes neuronales tabulares sobre las mismas características.
- No es adecuado para producción en una red real: el propio autor lo declara un ejercicio académico no validado.

## Benchmarks y rendimiento

Resultados reportados por el autor. Validación con umbral 0,51 y test congelado sobre 82.332 filas:

| Metrica | Validacion (umbral 0,51) | Test congelado (umbral 0,51) |
|---|---|---|
| Recall ataque | 0,9463 | 0,9649 |
| Precision ataque | 0,9762 | 0,8791 |
| FPR | 0,0490 | 0,1626 |
| Macro-F1 | 0,9410 | 0,9053 |
| Accuracy | no disponible | 0,9076 |
| Matriz de confusion | `[[10801, 557], [1296, 22837]]` | `[[30983, 6017], [1591, 43741]]` |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU.
- GPU recomendadas: no aplica; no se requiere GPU.
- Cabe en cualquier equipo consumer: el repo ocupa 0,0 GB y el artefacto es un `joblib` de un Random Forest de 100 árboles.
- Despliegue: carga directa con `joblib.load` desde la revisión verificada y servicio vía cualquier framework Python (FastAPI, Flask) o mediante `sklearn` en un job por lotes.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del número de árboles y del hardware, pero al ser 100 árboles de profundidad 18 la inferencia por fila es del orden de microsegundos a milisegundos en CPU.
- Advertencia de seguridad: cargar `joblib` únicamente desde la revisión verificada y comprobar el SHA-256; `joblib` puede ejecutar código al deserializar.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa de la misma categoría (clasificadores tabulares sobre UNSW-NB15), cabría situar variantes de gradient boosting y redes neuronales tabulares, pero no hay datos de rendimiento de terceros en la información disponible para construir una tabla rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defiende el servidor v2 | no disponible (RF, 100 arboles, `max_depth=18`) | no aplica | Recall test 0,9649; FPR test 0,1626 | no disponible | Hugging Face, 29 descargas |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El FPR en test (0,1626) triplica el observado en validación (0,0490); el margen frente al umbral de 0,05 era pequeño y no se sostuvo por cambio de distribución y solapamiento entre clases.
- La validación pondera cada fila, incluidas repeticiones, lo que puede sesgar las métricas de validación.
- El dataset UNSW-NB15 es histórico; no demuestra eficacia sobre redes actuales ni sobre tráfico real.
- Es un ejercicio académico y el autor lo declara no validado para una red real.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea sistemática ante tráfico fuera de distribución.
- No usar `attack_cat` como entrada: filtraría la etiqueta y produciría resultados inválidos.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue.
- Cargar el artefacto `joblib` solo desde la revisión verificada y validar el SHA-256; la deserialización de `joblib` de origen desconocido es un vector de ejecución de código.
- No hay información sobre sesgos demográficos ni de otro tipo, ni sobre soporte de idiomas (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/Daniel-RGS/defiende-el-servidor-unsw-nb15
- Dataset UNSW-NB15 (fuente oficial, UNSW Canberra): https://research.unsw.edu.au/projects/unsw-nb15-dataset
- Referencia: Moustafa, N. y Slay, J., *UNSW-NB15: a comprehensive data set for network intrusion detection systems* (no se proporciona URL directa en la información disponible)
- Commit de Git: `7c35ad5b8734ab5fb8f5b100d7284ba01838a01c` (sin URL de repositorio en la información disponible)
- Run de MLflow: `dcdbd1d174e442039826cfb6d38ccb99` (sin URL en la información disponible)
- SHA-256 del artefacto: `5c18730460aadd105d0cd762165edb66ad2fcfec5afa89fbc1098eda83f74342`
