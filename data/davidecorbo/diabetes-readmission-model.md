# davidecorbo/diabetes-readmission-model

## Resumen

`davidecorbo/diabetes-readmission-model` es un pipeline de clasificación tabular basado en XGBoost y calibración isotónica que estima, en el momento del alta hospitalaria, la probabilidad de que un paciente diabético sea reingresado como paciente hospitalizado en menos de 30 días. Lo desarrolla davidecorbo en el marco del Enterprise Data Science Bootcamp 2026 de NOVA IMS.

El modelo no pretende diagnosticar ni decidir el alta, sino **ordenar** las altas hospitalarias para asignar los recursos limitados de seguimiento (llamadas, visitas tempranas) a los pacientes con mayor riesgo. Se entrena sobre el conjunto público UCI Diabetes 130-US hospitals (1999-2008), con 99.343 encuentros tras excluir fallecimientos y altas a cuidados paliativos, y una prevalencia de la clase positiva del 11,4%.

Su relevancia actual reside en que documenta de forma íntegra un flujo de trabajo sin fuga de datos (división por paciente, selección de variables dentro de cada ajuste, calibración con puntuaciones out-of-fold agrupadas) y publica métricas de calibración y equidad, aspectos poco habituales en modelos tabulares clínicos publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: selección de variables, preprocesado one-hot, XGBoost (393 árboles, profundidad 4) y calibrador isotónico |
| Parametros totales | No disponible (no es un modelo de red neuronal; no se informa del número de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación tabular; 19 variables de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada tabular, sin texto libre) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.joblib` (joblib), más `config.json`, `metrics.json` y `sample_discharges.csv` |

## Arquitectura y entrenamiento

El modelo es un pipeline serializado con `joblib` que encadena selección de variables, codificación one-hot y un clasificador XGBoost de 393 árboles con profundidad máxima 4, seguido de un calibrador isotónico entrenado con puntuaciones out-of-fold agrupadas por paciente. El artefacto se generó con scikit-learn 1.9.1 y XGBoost 3.4.1 en un único hilo, mediante el pipeline de GitHub del proyecto.

Los datos provienen del conjunto UCI Diabetes 130-US hospitals (Strack et al., 2014, CC BY 4.0): 101.766 encuentros de 71.518 pacientes. Se excluyen 2.423 encuentros terminados en fallecimiento o cuidados paliativos, quedando 99.343. La división es 70/15/15 por paciente (no por encuentro), estratificada por el resultado, de modo que ningún paciente aparece en dos particiones. El modelo final se ajusta sobre entrenamiento y validación (84.441 encuentros de 59.506 pacientes).

De las 37 variables preparadas se usan 19, elegidas por votación de cuatro métodos de selección (filtro, regresión logística L1, eliminación recursiva y bosque aleatorio, con al menos 3 de 4 votos), un procedimiento que se repite dentro de cada ajuste. Las variables retenidas son `age_band_order`, `time_in_hospital`, `num_lab_procedures`, `num_procedures`, `num_medications`, `number_diagnoses`, `number_emergency`, `number_inpatient`, `n_visits_last_year`, `payer_code`, `medical_specialty`, `discharge_disposition_desc`, `admission_source_desc`, `diag_1_group`, `diag_2_group`, `diag_3_group`, `diabetesMed`, `metformin` e `insulin`. Las otras 18 se siguen aceptando como entrada, pero reciben peso cero.

## Capacidades

- Clasificación binaria tabular: probabilidad calibrada de reingreso hospitalizado en menos de 30 días.
- Ordenación de altas por riesgo, con umbrales definidos por capacidad (niveles Alto, Medio y resto) en lugar de por un corte fijo.
- Calibración de probabilidades: riesgo medio estimado del 11,5% frente al 11,4% observado; pendiente 1,06; puntuación de Brier 0,095.
- Manejo de variables categóricas de alta cardinalidad mediante codificación one-hot y agrupación de diagnósticos (`diag_1_group`, `diag_2_group`, `diag_3_group`).
- No dispone de generación de texto, razonamiento, visión, audio, tool calling ni capacidades de agentes.
- No hay soporte multilingüe ni procesamiento de lenguaje natural: la entrada son columnas tabulares del formato UCI.

## Casos de uso

- Priorización de seguimiento telefónico post-alta: con capacidad para contactar solo al 10% de las altas, el nivel Alto concentra el 27% de los reingresos reales (442 de 1.698 en el conjunto de test), lo que permite asignar las llamadas a los pacientes con mayor probabilidad de volver.
- Programación de visitas tempranas en consulta externa: el nivel Alto más el Medio cubren el 30% de las altas y el 53% de los reingresos, útil para planificar agendas de enfermería con recursos limitados.
- Auditoría de calidad y gestión de altas: la calibración por deciles (todos dentro de 1,6 puntos porcentuales de la tasa observada) permite usar la probabilidad estimada como indicador agregado de riesgo por servicio o unidad.
- Docencia y demostración de flujos sin fuga de datos: el repositorio incluye el registro de decisiones (`docs/decision_log.md`) y el código de preparación de variables, lo que lo convierte en material de referencia para enseñar división por paciente, selección de variables dentro del ajuste y calibración out-of-fold.
- Comparación frente a escalas clínicas: sirve como referencia para evaluar el índice LACE en la misma cohorte (PR-AUC 0,253 frente a 0,145), por ejemplo en estudios de validación de puntuaciones de riesgo.
- Integración en cuadros de mando hospitalarios: el pipeline se serializa en `model.joblib` y se acompaña de `config.json` con los niveles de entrada, valores típicos y mapeos de identificadores, lo que facilita su carga desde Python con `joblib.load` y su exposición mediante una API interna.
- Análisis de equidad: las métricas por grupo (raza, edad, sexo) permiten monitorizar disparidades; por ejemplo, el nivel Alto captura el 41% de los reingresos en menores de 50 años frente al 18% en mayores de 80.

## Benchmarks y rendimiento

Resultados medidos una sola vez sobre 14.902 encuentros de 10.484 pacientes de test (1.698 reingresos, 11,4%):

| Metodo de ordenacion | PR-AUC | ROC-AUC | Reingresos capturados con capacidad para el 10% de altas |
|---|---:|---:|---:|
| Este modelo | 0,253 | 0,687 | 442 de 1.698 |
| Regresión logística | 0,227 | 0,676 | 411 |
| Índice LACE (escala clínica) | 0,145 | 0,580 | 281 |
| Orden aleatorio | 0,114 | 0,500 | 170 |

- Incertidumbre (1.000 remuestreos de pacientes completos): PR-AUC entre 0,229 y 0,281; ROC-AUC entre 0,672 y 0,701; ganancia sobre LACE de +0,107 de PR-AUC (intervalo +0,089 a +0,128).
- Calibración: riesgo medio estimado 11,5% frente a 11,4% observado (+0,07 puntos porcentuales); pendiente 1,06; todos los deciles de riesgo dentro de 1,6 puntos porcentuales de su tasa observada; Brier 0,095.
- Niveles por capacidad: Alto = 10% de altas con mayor riesgo (10,6% de los encuentros en test, tasa observada 29,0%, 27% de todos los reingresos); Medio = siguiente 20%; Alto + Medio = 30,0% de los encuentros y 53% de los reingresos. Precisión y exhaustividad en el top 10%: 0,296 y 0,260.
- Puerta de calidad fijada antes de abrir el conjunto de test: PR-AUC ≥ 0,20, al menos 0,01 por encima de LACE, exhaustividad del nivel Alto ≥ 0,20 y brecha de calibración ≤ 1 punto porcentual. Superadas las cuatro líneas (0,253; +0,107; 0,269; 0,07 puntos).
- Validación previa al test: PR-AUC 0,241 ± 0,001 en 5 semillas.
- Con las 37 variables (sin selección): PR-AUC 0,249 en los mismos pacientes.

## Requisitos de hardware

- No requiere GPU: es un pipeline de XGBoost de 393 árboles de profundidad 4 con 19 variables de entrada; la inferencia se ejecuta en CPU.
- El artefacto se generó en un único hilo, lo que indica que el coste computacional es bajo.
- Tamaño del repositorio: 0,0 GB según la información de Hugging Face, coherente con un `model.joblib` pequeño.
- Cabe en cualquier portátil o máquina virtual; no se dispone de cifras de latencia ni de rendimiento (throughput) publicadas.
- Despliegue: carga directa con `joblib.load` desde Python; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Dependencias declaradas: scikit-learn 1.9.1 y XGBoost 3.4.1.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | PR-AUC (test) | ROC-AUC (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este modelo | XGBoost calibrado + selección de variables | No disponible | No aplica | 0,253 | 0,687 | CC BY 4.0 | Hugging Face (`model.joblib`) |
| Regresión logística (línea base del proyecto) | Regresión logística | No disponible | No aplica | 0,227 | 0,676 | No disponible | Solo como referencia en `metrics.json` |
| Índice LACE | Escala clínica | No aplica | No aplica | 0,145 | 0,580 | No disponible | Puntuación clínica publicada |
| Orden aleatorio | Línea base | No aplica | No aplica | 0,114 | 0,500 | No aplica | No aplica |

No se han identificado en la información disponible otros modelos comparables de reingreso diabético a 30 días publicados con licencia y métricas equivalentes.

## Limitaciones y advertencias

- El modelo ordena altas; no es una herramienta diagnóstica ni debe usarse para decidir el alta. El autor indica que un clínico debe revisar cada lista.
- Datos de 1999-2008 (UCI): la distribución de prácticas clínicas, códigos y tratamientos ha cambiado, por lo que el rendimiento en un hospital actual no está garantizado.
- Rendimiento modesto en términos absolutos: ROC-AUC 0,687 y PR-AUC 0,253; la precisión en el nivel Alto es 0,296, es decir, cerca de siete de cada diez pacientes señalados no reingresan.
- Disparidad por edad documentada: el nivel Alto captura el 41% de los reingresos en menores de 50 años frente al 18% en mayores de 80; los intervalos no se solapan en los extremos (31-50% frente a 13-22%) y la brecha tiene el mismo signo en validación y en el modelo anterior. Es una disparidad a reportar y vigilar.
- Grupos con menos de 500 encuentros (asiáticos, hispanos, otras razas y raza desconocida) son demasiado pequeños para evaluar equidad con fiabilidad.
- 18 de las 37 variables preparadas reciben peso cero; introducirlas en producción no cambia la predicción, pero puede dar una falsa sensación de que el modelo las utiliza.
- La carga de `model.joblib` con `joblib.load` ejecuta código serializado: debe hacerse solo desde este repositorio de confianza.
- Licencia CC BY 4.0: permite uso comercial con atribución; no se documentan restricciones adicionales.
- No se dispone de información sobre sesgos por raza o sexo más allá de las tasas de captura publicadas, ni sobre el comportamiento del modelo con datos fuera de la distribución UCI.

## Enlaces

- Hugging Face: https://huggingface.co/davidecorbo/diabetes-readmission-model
- Conjunto de datos UCI Diabetes 130-US hospitals (Strack et al., 2014, CC BY 4.0): no se proporciona URL en la información disponible
- Repositorio de GitHub del proyecto (referenciado en la model card, con `docs/decision_log.md`, `src/features.py` y `src/scoring.py`): no se proporciona URL en la información disponible
