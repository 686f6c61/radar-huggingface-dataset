# drdavidprivacy/alderwyn_test_model

## Resumen

CarePivot v2 es un modelo de clasificación tabular basado en regresión logística, desarrollado por el usuario drdavidprivacy como artefacto educativo dentro de un "AI Governance Practicum". No es un modelo de lenguaje ni una red neuronal profunda: es un pipeline de scikit-learn (versión 1.9.1) que predice el riesgo de reingreso hospitalario a 30 días en pacientes diabéticos dados de alta, con el fin de priorizar su inclusión en un programa de atención transitoria. La organización, el sistema y las personas que aparecen en la model card (Alderwyn Health, CarePivot, Gabriel Ortiz) son ficticios; los datos subyacentes son públicos.

El modelo se distribuye como un fichero pickle de 50.538 bytes con hash SHA-256 verificable, acompañado de una tabla legible con los pesos de cada columna y el intercepto. La versión v2 incorpora una mitigación de sesgo mediante `CorrelationRemover` de Fairlearn (versión 0.15.0), que elimina de las variables predictoras la parte correlacionada con raza registrada, franja de edad y código de pagador, y posteriormente descarta esas tres variables. El resultado es un modelo ajustado sobre 138 columnas frente a las 148 de la v1.

La relevancia de esta ficha es fundamentalmente metodológica: documenta un caso completo de gobernanza de IA en sanidad, con linaje de datos, hashes de integridad, puntos operativos, condiciones de uso y salvaguardas explícitas. No obstante, su utilidad práctica es nula fuera del ámbito educativo: el propio autor declara "Educational use only, not for real decisions".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística con pipeline de preprocesado (one-hot encoding, escalado, CorrelationRemover) |
| Parametros totales | No disponible (coeficientes por columna más intercepto; el fichero pickle ocupa 50.538 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 138 columnas en v2, 148 en v1) |
| Tipos de cuantizacion | No disponible (no aplica; los coeficientes son floats nativos de scikit-learn) |
| Idiomas soportados | No disponible (no procesa texto libre) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Pickle de scikit-learn (`carepivot_v2.pkl`) más CSV legible (`carepivot_v2_Inside.csv`) |

## Arquitectura y entrenamiento

El modelo es una regresión logística con regularización L2 (C = 0.1), pesos de clase balanceados y entradas escaladas. La variante documentada excluye la variable de disposición al alta. El pipeline fijo que producción debe reproducir incluye los niveles de one-hot encoding fijados sobre las filas de entrenamiento, el escalador y, en v2, el `CorrelationRemover` ajustado también sobre las filas de entrenamiento. No se imputa ningún valor numérico porque el fichero de trabajo no presenta huecos, según la model card.

El entrenamiento se realizó sobre el fichero de trabajo remediado del dataset `drdavidprivacy/carepivot-data`, que enlaza al fichero original en `drdavidprivacy/practicum-case-packs`. La innovación técnica destacable no está en el algoritmo sino en la mitigación: `CorrelationRemover` actúa sobre 33 columnas codificadas de 171, eliminando de cada predictor la componente que covaría con raza registrada, franja de edad y código de pagador, tras lo cual esas tres variables se descartan por completo. El modelo no carga en versiones distintas de scikit-learn 1.9.1, decisión deliberada del autor para garantizar la reproducibilidad del pipeline.

## Capacidades

- Clasificación tabular binaria: estima la probabilidad de reingreso hospitalario a 30 días para pacientes diabéticos al alta.
- Ranking de pacientes por riesgo, pensado para generar una lista de trabajo ordenada que el equipo clínico revisa.
- Inferencia sobre 138 variables codificadas derivadas de datos administrativos y clínicos (sin raza, edad ni pagador en v2).
- Integración como pipeline de scikit-learn serializado, reproducible byte a byte mediante hash SHA-256.
- Auditoría de pesos: el CSV `carepivot_v2_Inside.csv` expone cada coeficiente y el intercepto para inspección humana.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión ni audio.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Docencia en gobernanza de IA: el repositorio sirve como plantilla completa de model card, con secciones de detalles del modelo, uso previsto, factores, métricas, evaluación por grupos y plan de monitorización, para que estudiantes la sustituyan por la suya.
- Auditoría de mitigación de sesgo: permite reproducir paso a paso cómo `CorrelationRemover` transforma 171 columnas codificadas en 138 y comprobar el efecto sobre las métricas por grupo.
- Práctica de linaje de datos: el enlace encadenado entre el modelo, el dataset remediado y el case pack original ejemplifica cómo documentar la procedencia de un artefacto.
- Simulación de puntos operativos: la model card describe cómo la capacidad del equipo (aproximadamente el 15 % de los altas) fija el umbral de la lista, un ejercicio útil para discutir el diseño de sistemas de triaje.
- Verificación de integridad de artefactos: los hashes SHA-256 de v1 y v2 permiten practicar la comprobación de que el binario desplegado coincide con el auditado.
- Estudio de gates de uso: las condiciones del "use gate" (revisión independiente, tripwires de tasa de error por raza y de utilización como acceso, comprobación de muerte y hospicio) sirven como caso de control de despliegue progresivo.
- No debe emplearse para decisiones clínicas reales, según la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita un cuaderno de evaluación de la semana 6 con secciones 1 a 15 y documentos por nombre, pero no incluye cifras de AUC, exactitud, recall ni métricas por grupo en el fragmento proporcionado.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es una regresión logística de 50.538 bytes que se ejecuta en CPU.
- GPU recomendadas: ninguna; no requiere aceleración por hardware.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos sin GPU.
- Despliegue: el modelo se sirve mediante el Space `drdavidprivacy/carepivot`; localmente requiere scikit-learn 1.9.1 y fairlearn 0.15.0. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; para una regresión logística sobre 138 columnas se espera latencia de microsegundos a milisegundos en CPU, pero no se aporta medición.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CarePivot v2 | Regresión logística tabular (scikit-learn) | Coeficientes sobre 138 columnas | No aplica | CC BY 4.0 | Hugging Face (repo y Space) |
| CarePivot v1 | Regresión logística tabular (scikit-learn) | Coeficientes sobre 148 columnas | No aplica | No disponible en el fragmento | Referenciado en la model card |
| Alternativas de clasificación tabular en salud | XGBoost, LightGBM, regresión logística | No disponible | No aplica | No disponible | No disponible |

La comparativa con modelos de la misma categoría (por ejemplo, gradient boosting para predicción de reingreso) no está cubierta en la información proporcionada; no se aportan métricas que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Uso exclusivamente educativo: la model card declara explícitamente "Educational use only, not for real decisions".
- Organización, sistema y personas son ficticios; los datos son públicos, pero el contexto clínico no es real.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de mala calibración si se usa fuera del dataset de entrenamiento.
- Dependencia estricta de versiones: el modelo no carga en scikit-learn distinto de 1.9.1, por diseño, lo que complica su integración en entornos con otras dependencias.
- La mitigación de sesgo se limita a raza registrada, franja de edad y código de pagador; pueden persistir sesgos por variables proxy no consideradas.
- El "use gate" está cerrado según la model card: no se permite que una puntuación determine la inclusión o exclusión de un paciente en la lista hasta que se completen las revisiones independientes y los tripwires.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero el propio autor restringe el uso a fines educativos; conviene verificar la compatibilidad antes de cualquier despliegue.
- El modelo nunca debe influir en el momento del alta, la gestión de camas, el tratamiento ni la facturación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdavidprivacy/alderwyn_test_model
- Dataset de entrenamiento: https://huggingface.co/datasets/drdavidprivacy/carepivot-data
- Case packs del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/carepivot
- Documentación de scikit-learn: no disponible en la información proporcionada
- Documentación de Fairlearn: no disponible en la información proporcionada
