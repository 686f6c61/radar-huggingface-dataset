# drdavidprivacy/carepivot-model

## Resumen

CarePivot v2 es un modelo de clasificación tabular basado en regresión logística, publicado por el usuario drdavidprivacy en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: es un clasificador clásico de scikit-learn entrenado para ordenar pacientes diabéticos hospitalizados según el riesgo de reingreso a los treinta días del alta. El artefacto principal, `carepivot_v2.pkl`, ocupa 50.538 bytes e incorpora un pipeline completo de preprocesamiento (codificación one-hot, escalado y un eliminador de correlación de Fairlearn) más el clasificador final con regularización C = 0,1 y pesos de clase balanceados.

El modelo forma parte de un ejercicio educativo de gobernanza de IA (AI Governance Practicum, Track 1). La organización (Alderwyn Health), el sistema (CarePivot) y las personas que aparecen en la model card son ficticios; los datos de entrenamiento son públicos y proceden del dataset `drdavidprivacy/carepivot-data`. La model card se presenta explícitamente como un ejemplar de referencia ("exemplar") que los estudiantes deben sustituir por el suyo propio.

Su relevancia no reside en el rendimiento predictivo, sino en el valor documental: es un ejemplo completo y riguroso de model card orientada a gobernanza, con trazabilidad de artefactos mediante hashes SHA-256, definición de usos previstos y fuera de alcance, mecanismos de mitigación de sesgo mediante CorrelationRemover y criterios de puerta de uso (*use gate*) vinculados a auditorías independientes. Resulta útil para desarrolladores e investigadores que necesiten plantillas de documentación de modelos en entornos regulados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn) con pipeline de preprocesamiento |
| Parametros totales | No disponible (coeficientes por columna en `carepivot_v2_Inside.csv`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular, 138 columnas en v2) |
| Tipos de cuantizacion | No disponible (modelo serializado en pickle, no cuantizable) |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | `.pkl` (pickle de scikit-learn 1.9.1); coeficientes también en CSV |

## Arquitectura y entrenamiento

El modelo es una regresión logística con regularización L2 (C = 0,1), pesos de clase balanceados y entradas escaladas. La versión v2 se entrena sobre 138 columnas, frente a las 148 de v1, tras eliminar la raza registrada, la banda de edad y el código de pagador. Antes del clasificador, el pipeline aplica una codificación one-hot con niveles fijados sobre las filas de entrenamiento, un escalador y, específicamente en v2, el `CorrelationRemover` de Fairlearn 0.15.0 ajustado contra esas tres variables sensibles (33 columnas codificadas de 171). Este paso elimina de cada predictor la parte que covaría con raza, edad y pagador, y después descarta las tres variables, de modo que v2 nunca las ve directamente.

No se documenta el número de tokens ni la composición del dataset de entrenamiento en la información disponible; se sabe que procede del fichero de trabajo remediado de `drdavidprivacy/carepivot-data`. No hay RLHF, DPO ni ajuste por preferencias: es un ajuste supervisado clásico. La reproducibilidad está garantizada por diseño: el modelo solo carga con scikit-learn 1.9.1 y no con otra versión. Se documentan los hashes SHA-256 de ambos artefactos (v1: `b54193b8...`, v2: `9d698f01...`).

## Capacidades

- Clasificación tabular binaria: estima el riesgo de reingreso hospitalario a treinta días en pacientes diabéticos al alta.
- Ordenación de pacientes por riesgo para generar listas de trabajo (*worklists*) priorizadas.
- Pipeline de preprocesamiento integrado: codificación one-hot, escalado y eliminación de correlación con variables sensibles.
- Mitigación de sesgo integrada mediante Fairlearn `CorrelationRemover` sobre raza, banda de edad y código de pagador.
- Inspeccionabilidad total: los coeficientes ajustados se exportan a CSV legible (`carepivot_v2_Inside.csv`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto: es un clasificador, no un modelo generativo.
- Capacidades multilingües: no aplica.

## Casos de uso

- Priorización de programas de atención transitoria: el modelo ordena a los pacientes dados de alta por riesgo de reingreso, de modo que el equipo de atención transitoria (con capacidad para aproximadamente el 15 % de las altas) selecciona a quién inscribir a partir de una lista en lugar de una regla basada en estancia hospitalaria.
- Docencia en gobernanza de IA: sirve como ejemplar de model card completa para cursos y practicums, cubriendo detalles del modelo, uso previsto, factores, métricas, evaluación y plan de monitorización.
- Auditoría de sesgo en sanidad: el uso de `CorrelationRemover` y de disparadores (*tripwires*) por raza y por utilización como proxy de acceso ilustra cómo auditar un clasificador clínico antes de desplegarlo.
- Validación de pipelines reproducibles: al fijar versiones de librería y hashes de artefactos, el modelo se usa para verificar que un pipeline de producción reproduce exactamente el ajuste documentado.
- Análisis de interpretabilidad: con los coeficientes exportados a CSV, equipos de analistas pueden revisar qué variables pesan en la predicción sin necesidad de infraestructura de ML.
- Prototipado de sistemas de triaje con puerta de uso: el modelo ejemplifica un despliegue en fase de "lista ordenada" sin flags automáticos ni inscripción automática, útil como referencia para diseñar controles humanos en productos sanitarios.
- Integración en el Space de demostración `drdavidprivacy/carepivot` para probar el flujo completo de inferencia sobre datos públicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación en el cuaderno de la semana 6 (secciones 1 a 15) y métricas de disparadores (*tripwires*) por raza y por utilización, pero no se incluyen cifras numéricas de MMLU, HumanEval, GSM8K ni de métricas de clasificación como AUC, F1 o calibración en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el artefacto pesa 50.538 bytes y se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo, incluso en las más modestas, y también en entornos sin GPU.
- Opciones de despliegue: Python con scikit-learn 1.9.1 (versión obligatoria), el Space de Hugging Face `drdavidprivacy/carepivot`, o cualquier servicio que sirva un pickle de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (regresión logística sobre 138 columnas) se espera latencia de microsegundos a milisegundos por petición en CPU, aunque no se aportan cifras oficiales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma categoría (clasificación tabular clínica con mitigación de sesgo y documentación de gobernanza). El propio autor compara v2 con v1 (el campeón ratificado en la semana 4), pero no se ofrecen cifras de rendimiento para esa comparación en la información disponible.

## Limitaciones y advertencias

- Modelo educativo y ficticio: la organización, el sistema y las personas son inventados; la model card indica explícitamente "Educational use only, not for real decisions".
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de predicciones erróneas por sobreajuste o por distribución distinta en producción; no se documentan métricas de calibración.
- Sesgos conocidos: aunque v2 elimina raza, banda de edad y código de pagador mediante `CorrelationRemover`, la model card reconoce que la puerta de uso permanece cerrada hasta que una revisión independiente valide los disparadores por raza y por utilización como proxy de acceso, y el chequeo de muerte y cuidados paliativos.
- Limitaciones de contexto e idioma: no aplica contexto conversacional; el modelo solo acepta las 138 columnas tabulares del pipeline fijado y no admite entradas fuera de ese esquema.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el propio autor restringe el uso a fines educativos y prohíbe decisiones reales.
- Dependencia estricta de versión: no carga con una versión de scikit-learn distinta de 1.9.1, lo que puede romper despliegues si no se fija el entorno.
- Uso fuera de alcance: el modelo no debe influir en el momento del alta, la gestión de camas, el tratamiento ni la facturación, y ningún paciente debe perder atención por una puntuación.
- Fase de despliegue limitada: no hay flags en el navegador de altas ni inscripción automática; las fases posteriores no han sido aprobadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdavidprivacy/carepivot-model
- Dataset de entrenamiento: https://huggingface.co/datasets/drdavidprivacy/carepivot-data
- Case packs del practicum: https://huggingface.co/datasets/drdavidprivacy/practicum-case-packs
- Space de demostración: https://huggingface.co/spaces/drdavidprivacy/carepivot
- Paper: no disponible
- Blog: no disponible
- Repositorio de código: no disponible
