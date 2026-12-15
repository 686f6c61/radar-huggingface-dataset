# AlejoMora15UTP/reingreso-diabetes-30d

## Resumen

`reingreso-diabetes-30d` es un modelo de clasificación tabular binaria desarrollado por AlejoMora15UTP como proyecto académico de la asignatura de IA en salud y medicina. Predice la probabilidad de que un paciente diabético sea reingresado en el hospital en menos de 30 días tras el alta, a partir de 12 variables clínicas y administrativas disponibles en el momento del alta. Se distribuye como un `Pipeline` de scikit-learn 1.6.1 que empaqueta un clasificador `xgboost` con calibración de Platt, serializado en `model.joblib`.

El modelo se entrenó sobre el dataset público *Diabetes 130-US Hospitals for Years 1999-2008* del UCI Machine Learning Repository (69.970 encuentros, prevalencia del 9,0 %), con una partición estratificada 70/10/20. Su rendimiento es modesto pero coherente con la literatura clínica: AUROC de 0,648 y AUPRC de 0,180 en el conjunto de prueba, ligeramente por encima de una regresión logística de línea base.

Su relevancia radica en que sirve como ejemplo reproducible y transparente de un flujo de trabajo de IA clínica con calibración, umbrales operativos definidos y documentación explícita de limitaciones. No es un modelo listo para producción clínica: el propio autor lo restringe a uso interno de priorización del seguimiento posalta, con decisión humana final y sin validación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (árboles con boosting por gradiente) con calibración de Platt, empaquetado como `Pipeline` de scikit-learn 1.6.1 |
| Parametros totales | no disponible (modelo basado en árboles; el número de árboles y profundidad no se documenta) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada fija de 12 variables) |
| Tipos de cuantizacion | no aplica (árboles; no se distribuyen cuantizaciones) |
| Idiomas soportados | es (etiquetas y documentación en español; las variables de entrada son categóricas codificadas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `model.joblib` (pickle de joblib); metadatos en `metadata.json` y métricas en `metrics.json` |

## Arquitectura y entrenamiento

El modelo es un clasificador de boosting por gradiente (`xgboost` 3.4.1) envuelto en un `Pipeline` de scikit-learn 1.6.1 con calibración de Platt para producir probabilidades calibradas. La salida es doble: probabilidad de reingreso en menos de 30 días y categoría de riesgo (bajo, medio o alto) según dos umbrales fijados sobre el conjunto de validación: alto ≥ 0,126 y medio ≥ 0,089.

Las 12 variables de entrada son `discharge_disposition`, `diag_1_grupo`, `medical_specialty`, `diag_2_grupo`, `admission_source`, `number_inpatient`, `time_in_hospital`, `num_medications`, `num_lab_procedures`, `number_diagnoses`, `num_farmacos_diabetes` y `edad`. El entrenamiento usó el dataset *Diabetes 130-US Hospitals for Years 1999-2008* (DOI 10.24432/C5230J, licencia CC BY 4.0), filtrando a un encuentro por paciente (el primero) y excluyendo altas por fallecimiento u hospicio: 69.970 registros con prevalencia del 9,0 %. La partición fue estratificada 70/10/20 (48.979 de entrenamiento, 6.997 de validación y 13.994 de prueba) con semilla 42. La variable raza no se emplea como predictor, pero se conserva para auditoría de equidad. No se documenta búsqueda de hiperparámetros ni técnicas de reequilibrio de clases más allá de la estratificación.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de reingreso hospitalario a 30 días a partir de 12 variables clínicas y administrativas.
- Calibración de probabilidades mediante escalado de Platt, lo que permite usar los valores de salida como probabilidades interpretables.
- Estratificación en tres niveles de riesgo (bajo, medio, alto) mediante umbrales operativos predefinidos (alto ≥ 0,126, medio ≥ 0,089).
- Manejo de variables mixtas: categóricas (disposición de alta, grupos de diagnóstico, especialidad, origen de admisión) y numéricas (número de ingresos previos, días de estancia, número de medicamentos, procedimientos de laboratorio, diagnósticos, fármacos de diabetes, edad).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multimodales: es un modelo estrictamente tabular.
- Documentación en español y etiquetas de salida en español.

## Casos de uso

- Priorización del seguimiento posalta en enfermería de enlace: el modelo puntúa cada alta con una probabilidad calibrada de reingreso a 30 días y permite ordenar la carga de trabajo de llamadas y visitas domiciliarias, concentrando los recursos en los pacientes de categoría alta.
- Coordinación de altas y gestión de calidad: los equipos de gestión pueden usar la distribución de riesgos por servicio o especialidad para detectar unidades con patrones anómalos de reingreso y orientar auditorías internas.
- Investigación académica y docencia: sirve como ejemplo reproducible de un flujo completo de IA clínica (partición estratificada, calibración, umbrales operativos, métricas con intervalos de confianza y auditoría de equidad pendiente) para cursos de IA en salud.
- Evaluación comparativa de modelos tabulares: su AUROC de 0,648 y AUPRC de 0,180 frente a la regresión logística de línea base (0,643 y 0,164) lo convierten en una referencia útil para medir si modelos más complejos aportan ganancia real en este problema.
- Prototipado de sistemas de alerta temprana: integrado en un pipeline de datos hospitalarios, puede generar una señal diaria de pacientes de alto riesgo para revisión por personal clínico, siempre con decisión humana final.
- Auditoría de sesgo y equidad: al conservar la variable raza para auditoría (aunque no como predictor), el modelo permite ejercicios docentes de evaluación de disparidades con herramientas como Fairlearn.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de prueba (13.994 registros):

| Modelo | AUROC (IC95 %) | AUPRC (IC95 %) | Brier | Sens@10 % | VPP@10 % |
|---|---|---|---|---|---|
| Línea base (regresión logística) | 0,643 [0,628, 0,660] | 0,164 [0,151, 0,180] | 0,0794 | 0,227 | 0,204 |
| Este modelo (XGBoost calibrado) | 0,648 [0,632, 0,664] | 0,180 [0,164, 0,200] | 0,0789 | 0,233 | 0,209 |

Referencia: el AUPRC de un modelo aleatorio equivale a la prevalencia (0,090). Umbrales operativos: alto ≥ 0,126, medio ≥ 0,089. El detalle completo está en `metrics.json` del repositorio. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) porque no aplican a un modelo tabular.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; por el tamaño del repositorio (0,0 GB) y la naturaleza del modelo (árboles XGBoost), la inferencia cabe holgadamente en CPU y en memoria RAM convencional.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente si se desea acelerar la inferencia con `xgboost` en modo GPU.
- Cabe en consumer GPU: sí, aunque no es necesario; también cabe en un portátil sin GPU.
- Opciones de despliegue: carga directa con `joblib.load` y `scikit-learn==1.6.1` más `xgboost==3.4.1`; también puede servirse mediante FastAPI, Flask o cualquier framework que exponga un endpoint sobre el pipeline. No aplican vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de árboles con 12 variables de entrada, la latencia por petición en CPU es del orden de milisegundos, pero no se documenta una medición.

## Comparativa con modelos similares

| Modelo | Tipo | Variables de entrada | AUROC | AUPRC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (XGBoost calibrado) | Boosting por gradiente + calibración de Platt | 12 variables clínicas y administrativas | 0,648 | 0,180 | CC BY 4.0 | Hugging Face (repo público) |
| Línea base (regresión logística) | Regresión logística | Las mismas 12 variables | 0,643 | 0,164 | no disponible | Referencia interna del mismo proyecto |
| Modelos de la literatura (Kansagara et al., JAMA 2011) | Revisión sistemática de modelos de reingreso | Variables heterogéneas | Capacidad predictiva modesta, coherente con este modelo | no disponible | no aplica | Publicación académica |

No se dispone de otros modelos comparables publicados en la información proporcionada. La comparación más directa es con la línea base de regresión logística del propio proyecto, sobre la que este modelo mejora ligeramente en AUROC (+0,005) y de forma más apreciable en AUPRC (+0,016) y Brier (−0,0005).

## Limitaciones y advertencias

- Datos de EE. UU. de 1999 a 2008: sin validación externa ni temporal, y sin validación en población colombiana ni en otros sistemas sanitarios. El propio autor desaconseja su uso en poblaciones distintas sin recalibrar y validar.
- La etiqueta predicha es "reingreso", no "reingreso evitable": el modelo no distingue entre reingresos prevenibles y no prevenibles.
- Sin variables sociales ni funcionales, que en otros estudios han mejorado la discriminación.
- Capacidad predictiva modesta (AUROC 0,648), coherente con la literatura sobre reingreso hospitalario; no debe interpretarse como una herramienta diagnóstica.
- La importancia de variables describe el comportamiento del modelo, no relaciones causales clínicas.
- Auditoría de equidad por raza, género y edad pendiente o documentada aparte con Fairlearn; la raza se conserva solo para auditoría y no se usa como predictor.
- `model.joblib` es un archivo pickle: debe cargarse únicamente si se confía en el repositorio de origen, por el riesgo de ejecución de código arbitrario.
- Uso previsto restringido a herramienta interna de priorización del seguimiento posalta, con decisión humana final; fuera de alcance el diagnóstico, la decisión de alta y cualquier decisión clínica automática.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el uso clínico real con pacientes requiere validación local adicional que el autor no ha realizado.
- La demo asociada no almacena los datos ingresados; debe usarse solo con datos de ejemplo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlejoMora15UTP/reingreso-diabetes-30d
- Dataset original (UCI Machine Learning Repository): https://doi.org/10.24432/C5230J
- Cita del dataset: Clore J., Cios K., DeShazo J., Strack B. (2014). *Diabetes 130-US Hospitals for Years 1999-2008* [Dataset]. UCI Machine Learning Repository.
- Referencia sobre capacidad predictiva de modelos de reingreso: Kansagara et al., JAMA 2011 (citada en la model card; sin enlace directo proporcionado).
