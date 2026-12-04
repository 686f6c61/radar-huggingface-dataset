# Dharini24/MEDA

## Resumen

MEDA (Metric-Conditioned Decision Adaptation) es un conjunto de cabezas de clasificación entrenadas sobre embeddings de tomografía computarizada (CT) extraídos por encoders congelados. Lo desarrollan Dharini Raghavan, Amritpal Singh y Anant Madabhushi, y se publica como artefacto de investigación asociado a un paper presentado en OpenReview y a la competición CVPR 2026 Foundation Models for General CT Image Diagnosis, donde obtuvo el Meritorious Winner Award en la tarea de Embedding Aggregation Optimization del track Vision-Language.

El modelo no es una red neuronal profunda completa, sino un banco de clasificadores clásicos (regresión logística balanceada, regresión logística dispersa, PCA + regresión logística, ExtraTrees, random forest, histogram boosting y XGBoost) con selección conjunta de clasificador y umbral de decisión por cada hallazgo clínico. El repositorio contiene 34 cabezas: 17 hallazgos para el encoder Merlin (embeddings de 2.048 dimensiones) y 17 para CT-NEXUS (1.120 dimensiones). Cada cabeza es un fichero `.joblib` con el clasificador ajustado, su umbral y metadatos.

Su relevancia radica en que permite añadir nuevos hallazgos clínicos sin reentrenar el encoder, manteniendo fijo el extractor de características y optimizando únicamente la etapa de decisión. Es un enfoque ligero, reproducible y de bajo coste computacional para clasificación multi-etiqueta en imagen médica 3D, con licencia MIT y pipeline de scikit-learn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de clasificación clásica (logistic regression, ExtraTrees, random forest, histogram boosting, XGBoost) sobre embeddings de encoder CT congelado |
| Parametros totales | no disponible (no es una red neuronal única; 34 cabezas independientes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un vector de embedding por estudio CT) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | en (metadatos y documentación) |
| Licencia | MIT |
| Formato de pesos | joblib (scikit-learn 1.2.2 y XGBoost) |
| Dimension de entrada | 2.048 (Merlin) o 1.120 (CT-NEXUS) |
| Numero de hallazgos | 17 por encoder (34 cabezas en total) |
| Libreria | scikit-learn |
| Pipeline | tabular-classification |

## Arquitectura y entrenamiento

MEDA opera en dos etapas. Primero, un encoder congelado (Merlin o CT-NEXUS) convierte cada estudio CT en un único embedding de 2.048 o 1.120 dimensiones respectivamente. Segundo, sobre esos embeddings se ajusta un banco de 23 configuraciones de clasificador (regresión logística balanceada, regresión logística dispersa, PCA seguida de regresión logística, ExtraTrees, random forest, histogram boosting y XGBoost) mediante validación en tres folds internos de los casos de entrenamiento.

Para cada candidato se busca el umbral que maximiza la balanced accuracy sobre las puntuaciones out-of-fold, y se conserva el par clasificador-umbral con mayor balanced accuracy. El clasificador elegido se reajusta sobre todos los casos de entrenamiento. En inferencia, un estudio se considera positivo cuando su puntuación alcanza el umbral almacenado. La variante MEDA-Lite aplica la misma regla sobre los primeros 10 candidatos (Merlin) o 16 (CT-NEXUS), pero se definió tras observar folds de validación, por lo que sus resultados son exploratorios y no formaron parte del envío a la competición.

Los 17 hallazgos provienen de los datasets AMOS (15 hallazgos abdominales), COVID-19 CT y LUNA25 de malignidad de nódulos pulmonares: hiperplasia adrenal, ascitis, aterosclerosis, colecistitis, cáncer colorrectal, COVID-19, hígado graso, cálculos biliares, hidronefrosis, cálculos renales, calcificaciones hepáticas, quiste hepático, lesión hepática, malignidad de nódulo pulmonar, linfadenopatía, quiste renal y esplenomegalia. No se especifica en la información disponible el número de tokens ni la composición detallada del dataset de entrenamiento más allá de estas fuentes.

## Capacidades

- Clasificación binaria por hallazgo clínico sobre embeddings de CT, con umbral calibrado por hallazgo para maximizar balanced accuracy.
- Soporte multi-etiqueta: 17 hallazgos evaluados de forma independiente sobre el mismo embedding.
- Adaptación a nuevos hallazgos sin reentrenar el encoder, reajustando únicamente la cabeza de decisión.
- Compatibilidad con dos backbones de embeddings (Merlin y CT-NEXUS) mediante cabezas separadas.
- Selección automática entre 23 configuraciones de clasificador por hallazgo.
- Inferencia ligera sobre vectores tabulares, sin necesidad de GPU para la etapa de decisión.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo discriminativo tabular.
- Capacidades multilingües: no aplica; los metadatos están en inglés.
- No incluye visión, audio ni modo thinking.

## Casos de uso

- Triaje automatizado de estudios CT abdominales: dado un embedding extraído con Merlin o CT-NEXUS, el sistema devuelve la probabilidad de 15 hallazgos abdominales (ascitis, hígado graso, esplenomegalia, etc.) y aplica el umbral calibrado para priorizar casos sospechosos en la cola de lectura radiológica.
- Detección de malignidad de nódulos pulmonares en programas de cribado: la cabeza correspondiente a LUNA25 permite clasificar estudios con umbral optimizado para sensibilidad, útil en pipelines de segunda lectura.
- Investigación en imagen médica con presupuesto computacional limitado: al operar sobre embeddings precalculados, permite evaluar rápidamente nuevos hallazgos sin reentrenar el encoder, ideal para estudios académicos.
- Extensión de un foundation model CT existente: un equipo que ya dispone de Merlin o CT-NEXUS puede añadir clasificadores específicos de su cohorte con MEDA sin tocar los pesos del encoder.
- Benchmarking reproducible de encoders CT: al fijar features, pacientes y folds, MEDA permite comparar de forma controlada el rendimiento de distintos encoders sobre los mismos 17 hallazgos.
- Selección de umbral en entornos clínicos con prevalencia baja: el procedimiento de búsqueda de umbral por balanced accuracy es adecuado para clases desbalanceadas típicas de patologías poco frecuentes.
- Integración en pipelines de scikit-learn: al guardarse como `.joblib` y exponer `predict.py`, se puede incorporar en servicios de inferencia tabular existentes sin infraestructura de deep learning.

## Benchmarks y rendimiento

Resultados publicados en la model card, medias sobre 17 hallazgos y cinco folds externos, con las mismas features, pacientes y folds para todos los métodos.

| Encoder | Regla de decision | Balanced acc. | AUROC | AUPRC | Sensibilidad | F2 | G-mean |
|---|---|---:|---:|---:|---:|---:|---:|
| Merlin | LP (0.5) | 0.611 | 0.680 | 0.410 | 0.360 | 0.366 | 0.514 |
| Merlin | Balanced LP + cutoff | 0.628 | 0.679 | 0.409 | 0.580 | 0.463 | 0.608 |
| Merlin | MEDA | 0.650 | 0.701 | 0.422 | 0.631 | 0.490 | 0.635 |
| CT-NEXUS | LP (0.5) | 0.583 | 0.642 | 0.348 | 0.318 | 0.323 | 0.474 |
| CT-NEXUS | Balanced LP + cutoff | 0.602 | 0.642 | 0.347 | 0.558 | 0.439 | 0.574 |
| CT-NEXUS | MEDA | 0.618 | 0.665 | 0.373 | 0.614 | 0.464 | 0.602 |

La ganancia pareada en balanced accuracy sobre Balanced LP es de 0,023 con Merlin (intervalo del 95 %: 0,012 a 0,033; p ajustada por Holm = 0,001) y de 0,016 con CT-NEXUS (intervalo del 95 %: 0,005 a 0,027; p ajustada por Holm truncada en la información disponible). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM para inferencia: no se requiere GPU para las cabezas MEDA; operan sobre vectores tabulares con scikit-learn y XGBoost en CPU.
- GPU: solo necesaria para extraer embeddings con Merlin o CT-NEXUS (no incluidos en el repositorio). Para esa etapa se recomienda consultar la documentación de cada encoder; no se especifica en la información disponible.
- Cabe en cualquier GPU consumer para la etapa de extracción de features, aunque el requisito exacto depende del encoder elegido.
- Opciones de despliegue: scripts Python con scikit-learn 1.2.2 y `predict.py`; no se contemplan vLLM, llama.cpp, Ollama ni TGI por no ser un modelo generativo.
- Latencia y throughput: no disponibles; al ser clasificadores tabulares sobre vectores de 1.120 o 2.048 dimensiones, la inferencia es del orden de milisegundos por estudio en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Hallazgos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MEDA | Cabezas de clasificación sobre embeddings congelados | Embeddings 2.048 (Merlin) o 1.120 (CT-NEXUS) | 17 por encoder | MIT | Hugging Face + GitHub |
| Merlin (encoder base) | Foundation model CT | Volumen CT | no disponible | no disponible | Referenciado como backbone |
| CT-NEXUS (encoder base) | Foundation model CT | Volumen CT | no disponible | no disponible | Referenciado como backbone |
| Logistic regression balanceada | Clasificador lineal | Embeddings | 17 | MIT (implementación) | scikit-learn |

No se dispone en la información proporcionada de otros métodos de adaptación comparables con métricas publicadas sobre los mismos 17 hallazgos. La comparación interna de la model card se limita a LP con umbral 0,5 y Balanced LP con cutoff seleccionado.

## Limitaciones y advertencias

- El repositorio no incluye los encoders Merlin ni CT-NEXUS; sin ellos no se pueden generar embeddings y el modelo es inutilizable de forma autónoma.
- Los resultados se limitan a 17 hallazgos y a las cohortes AMOS, COVID-19 CT y LUNA25; la generalización a otras poblaciones, equipos o protocolos de adquisición no está validada.
- Balanced accuracy media de 0,618-0,650: el rendimiento es modesto y no apto para diagnóstico autónomo sin supervisión clínica.
- Riesgo de sesgo poblacional y de calibración deficiente en clases con prevalencia muy distinta a la del entrenamiento; el umbral está fijado por hallazgo y no se recalibra en producción.
- MEDA-Lite se definió tras observar folds de validación, por lo que sus métricas son exploratorias y no comparables con las del envío a competición.
- Dependencia de versiones fijas: las cabezas se guardaron con scikit-learn 1.2.2; cambios de versión pueden romper la carga de los `.joblib`.
- Licencia MIT permite uso comercial, pero el modelo es un artefacto de investigación y no un dispositivo médico regulado; cualquier uso clínico requiere validación regulatoria independiente.
- Idiomas: la documentación y metadatos están solo en inglés; no aplica soporte multilingüe.
- No es un modelo generativo: no admite tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Dharini24/MEDA
- Repositorio de código: https://github.com/rdharini2001/MEDA
- Paper en OpenReview: https://openreview.net/forum?id=jcUMMVgmUL
- Competición CVPR 2026: https://www.codabench.org/competitions/12650/
- Repositorio de la competición y certificados: https://github.com/kmin940/CVPR26-3DCTFMCompetition/tree/main/Certificates_by_model_team
