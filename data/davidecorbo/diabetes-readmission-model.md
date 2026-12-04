# davidecorbo/diabetes-readmission-model

## Resumen

El modelo `davidecorbo/diabetes-readmission-model` es un pipeline de clasificación tabular desarrollado por Davide Corbo en el marco del Enterprise Data Science Bootcamp 2026 de NOVA IMS. Estima, en el momento del alta hospitalaria, la probabilidad de que un paciente diabético sea reingresado como paciente hospitalizado en un plazo de 30 días. No es un modelo de lenguaje ni una red neuronal: es un clasificador XGBoost calibrado con selección de características y preprocesamiento one-hot, empaquetado como pipeline de scikit-learn.

Su propósito es operativo y acotado: ordenar las altas hospitalarias para que los recursos limitados de seguimiento post-alta (llamadas, visitas tempranas) se asignen primero a los pacientes con mayor probabilidad de reingreso. El modelo se entrena sobre el dataset público UCI Diabetes 130-US hospitals (1999-2008) y se distribuye con licencia CC BY 4.0.

La relevancia actual del modelo es metodológica: documenta de forma exhaustiva un flujo de trabajo con separación por paciente (no por encuentro), validación de fuga de datos, calibración isotónica y una puerta de calidad fijada antes de abrir el conjunto de test. Es un ejemplo reproducible de buenas prácticas en modelado clínico tabular, más que un sistema listo para producción hospitalaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: selección de características (19 de 37) + preprocesamiento one-hot + XGBoost (393 árboles, profundidad 4) + calibrador isotónico |
| Parametros totales | No disponible (no aplica en el sentido habitual; el modelo tiene 393 árboles de profundidad 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica (modelo tabular; se serializa con joblib) |
| Idiomas soportados | No disponible (no procesa texto libre; las variables categóricas están codificadas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.joblib` (joblib), más `config.json`, `metrics.json` y `sample_discharges.csv` |

## Arquitectura y entrenamiento

El modelo es un pipeline de clasificación tabular construido con scikit-learn 1.9.1 y XGBoost 3.4.1 (ejecutado en un solo hilo, entrenado en Windows por el pipeline de GitHub). La entrada son 37 características derivadas de las columnas crudas del dataset UCI, de las cuales el modelo usa 19, seleccionadas mediante un voto de cuatro métodos (filtro, regresión logística L1, eliminación recursiva y random forest, con umbral de al menos 3 de 4 votos) que se ejecuta de nuevo en cada ajuste. Las 18 restantes se aceptan como entrada pero reciben peso cero.

Los datos provienen del UCI Diabetes 130-US hospitals (Strack et al. 2014; CC BY 4.0): 101.766 encuentros de 71.518 pacientes diabéticos. Se excluyen 2.423 encuentros que terminaron en fallecimiento u hospicio, quedando 99.343. La clase positiva es el reingreso en menos de 30 días (11,4%). La partición se hace por paciente (no por encuentro) en 70/15/15, estratificada por el resultado, de modo que ningún paciente aparece en dos conjuntos. El modelo del repositorio se ajusta sobre train + validación (84.441 encuentros de 59.506 pacientes). El calibrador isotónico aprende de puntuaciones out-of-fold agrupadas por paciente.

## Capacidades

- Predicción de probabilidad calibrada de reingreso hospitalario a 30 días en pacientes diabéticos, en el momento del alta.
- Ranking de altas hospitalarias por riesgo, con asignación de niveles (High = 10% de mayor riesgo; Medium = siguiente 20%) definidos por capacidad asistencial, no por umbral fijo.
- Salida de probabilidad calibrada (calibración isotónica): la media estimada es 11,5% frente a 11,4% observada, pendiente 1,06 y Brier score 0,095.
- Integración como pipeline de scikit-learn: carga con `joblib.load` y uso de `prepare_features()` y `prepare_discharges()` para transformar columnas crudas.
- Acepta las 37 características preparadas como entrada, aunque solo 19 reciben peso.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador tabular.
- No dispone de capacidades multilingües en el sentido de procesamiento de lenguaje.

## Casos de uso

- Priorización de seguimiento post-alta: el equipo asistencial usa el ranking para decidir a qué pacientes llamar primero cuando solo puede cubrir parte de las altas; el modelo ordena por probabilidad calibrada y el clínico revisa cada lista.
- Gestión de capacidad de programas de transición asistencial: con el nivel High definido por capacidad (10% de las altas), el modelo permite planificar cuántas llamadas o visitas tempranas asignar y estimar cuántos reingresos se alcanzan (442 de 1.698 en test con capacidad del 10%).
- Docencia y demostración de flujo de trabajo con separación por paciente y validación de fuga de datos: el repositorio incluye `docs/decision_log.md` que documenta cada decisión y métrica.
- Investigación metodológica en calibración: sirve como referencia reproducible de calibración isotónica con puntuaciones out-of-fold agrupadas y puerta de calidad fijada antes de test.
- Evaluación comparativa frente a scores clínicos: permite contrastar el modelo con el índice LACE (PR-AUC 0,145) y con regresión logística (0,227) sobre los mismos pacientes.
- Análisis de equidad: el modelo documenta la tasa de reingresos alcanzada por el nivel High en subgrupos (Caucasian 27%, African American 29%; por edad de 18% a 41%), útil para auditar disparidades antes de cualquier despliegue.

## Benchmarks y rendimiento

Resultados medidos una sola vez sobre 14.902 encuentros de 10.484 pacientes de test (1.698 reingresos, 11,4%):

| Método de ranking | PR-AUC | ROC-AUC | Reingresos alcanzados con capacidad del 10% de altas |
|---|---:|---:|---:|
| Este modelo | 0,253 | 0,687 | 442 de 1.698 |
| Regresión logística | 0,227 | 0,676 | 411 |
| Índice LACE (score clínico) | 0,145 | 0,580 | 281 |
| Orden aleatorio | 0,114 | 0,500 | 170 |

- Incertidumbre (1.000 remuestreos de pacientes completos de test): PR-AUC 0,229 a 0,281; ROC-AUC 0,672 a 0,701; ganancia sobre LACE +0,107 PR-AUC (+0,089 a +0,128).
- Calibración: riesgo medio estimado 11,5% frente a 11,4% observado (+0,07 pp); pendiente 1,06; cada decil de riesgo dentro de 1,6 pp de su tasa observada; Brier score 0,095.
- Niveles: High = 10% de altas de mayor riesgo (en test 10,6% de los encuentros, tasa observada 29,0%, 27% de todos los reingresos); Medium = siguiente 20%; High + Medium concentran el 30,0% de los encuentros y el 53% de los reingresos. Precisión y recall en el top 10%: 0,296 y 0,260.
- Puerta de calidad (fijada antes de abrir test): PR-AUC al menos 0,20, al menos 0,01 por encima de LACE, recall del nivel High al menos 0,20, brecha de calibración como máximo 1 pp. Superada en las cuatro líneas (0,253; +0,107; 0,269; 0,07 pp).
- Validación (antes de test): PR-AUC 0,241 ± 0,001 sobre 5 semillas.
- Las 37 características sin selección: PR-AUC 0,249 sobre los mismos pacientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un modelo tabular serializado con joblib, sin requisitos de GPU.
- GPU recomendadas: ninguna; la inferencia se ejecuta en CPU.
- Cabe en cualquier equipo consumer: el repositorio ocupa 0,0 GB y el pipeline es un XGBoost de 393 árboles de profundidad 4.
- Opciones de despliegue: carga directa con `joblib.load` en Python (scikit-learn 1.9.1, XGBoost 3.4.1), integración como paso de un pipeline scikit-learn, o servicio HTTP ligero envolviendo el pipeline. No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo tabular de pequeño tamaño, la latencia por predicción es del orden de milisegundos, pero no se ha publicado una medición.

## Comparativa con modelos similares

| Modelo | Tipo | PR-AUC (test) | ROC-AUC (test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Este modelo | XGBoost calibrado + selección de características | 0,253 | 0,687 | CC BY 4.0 | Hugging Face |
| Regresión logística (baseline del proyecto) | Regresión logística | 0,227 | 0,676 | No disponible | No disponible como artefacto |
| Índice LACE | Score clínico | 0,145 | 0,580 | No disponible | Público (literatura clínica) |
| Orden aleatorio | Referencia | 0,114 | 0,500 | No aplica | No aplica |

No se dispone de comparación con otros modelos publicados de reingreso en Hugging Face en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la tasa de reingresos alcanzada por el nivel High varía por subgrupo (Caucasian 27%, African American 29%; por edad de 18% en mayores de 80 a 41% en menores de 50; female 25%, male 29%), aunque el riesgo estimado queda dentro de 0,7 pp de la tasa observada en cada grupo.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la sobreconfianza en la probabilidad calibrada fuera de la distribución de entrenamiento.
- Limitaciones de datos: entrenado con encuentros de EE. UU. de 1999-2008; no debe usarse con datos de pacientes reales ni en poblaciones o sistemas sanitarios distintos sin revalidación.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribución, pero el autor prohíbe explícitamente su uso para diagnóstico, tratamiento o cualquier decisión sobre un paciente sin revisión humana, para denegar o retrasar atención, o para clasificar pacientes con fines distintos de ayuda adicional.
- No admite afirmaciones causales: ordena un resultado observado; no demuestra que el seguimiento prevenga reingresos.
- Caveat para producción: el modelo se entrenó en Windows por el pipeline de GitHub y debe cargarse solo desde este repositorio de confianza; requiere las versiones exactas de scikit-learn y XGBoost indicadas.
- Los niveles High y Medium se definen por capacidad asistencial, no por umbral clínico fijo, por lo que su interpretación depende del contexto operativo.

## Enlaces

- Hugging Face: https://huggingface.co/davidecorbo/diabetes-readmission-model
- Dataset UCI Diabetes 130-US hospitals (Strack et al. 2014): https://archive.ics.uci.edu/dataset/296/diabetes+130-us+hospitals+for+years+1999-2008
- Repositorio GitHub del proyecto (referenciado en la model card, con `docs/decision_log.md`, `src/features.py` y `src/scoring.py`): no disponible la URL exacta en la información proporcionada.
