# MariiaAlp/diabetes-readmission-model

## Resumen

`MariiaAlp/diabetes-readmission-model` es un modelo de clasificación tabular publicado en Hugging Face por la usuaria MariiaAlp. Estima, en el momento del alta de un paciente con diabetes, la probabilidad de que sea reingresado como paciente hospitalizado en menos de 30 días. El objetivo declarado es servir de herramienta de priorización para el Director de Calidad Asistencial, de modo que el seguimiento limitado se asigne primero a los pacientes de mayor riesgo.

Técnicamente no es un modelo de lenguaje: se trata de un clasificador de gradient-boosted trees entrenado con scikit-learn 1.9.1 (commit `a6d0e38`, 4 de diciembre de 2026) y distribuido en formato `joblib`. El repositorio ocupa 0.0 GB, no tiene descargas registradas y cuenta con 1 like en el momento de la consulta. Su relevancia es acotada: es un artefacto de proyecto académico o de portafolio, no un modelo de producción con soporte, y su utilidad principal es metodológica (demuestra un flujo completo de validación con quality gate y comparación frente a una regla base).

Los datos provienen del conjunto UCI Diabetes 130-US Hospitals, 1999-2008 (CC BY 4.0; Strack et al., 2014), con partición 60/20/20 por paciente para evitar fuga de información entre conjuntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient-boosted trees (scikit-learn 1.9.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo tabular, sin entrada de texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | joblib |
| Pipeline declarado | tabular-classification |
| Tamano del repositorio | 0.0 GB |
| Fecha de entrenamiento | 2026-12-04 (commit `a6d0e38`) |
| Umbral operativo (top 10%) | 0.193 (calculado en validacion) |

## Arquitectura y entrenamiento

El modelo es un clasificador de árboles con boosting de gradiente implementado sobre scikit-learn 1.9.1, según indica la model card. No se especifican hiperparámetros (número de árboles, profundidad, tasa de aprendizaje, función de pérdida) ni el conjunto exacto de variables de entrada; la model card solo describe la tarea y el origen de los datos.

El entrenamiento parte del dataset UCI Diabetes 130-US Hospitals, 1999-2008, con exclusión de altas por fallecimiento y por cuidados paliativos, ya que no pueden ser objeto de seguimiento. La partición se realizó 60/20/20 (entrenamiento, validación y test) agrupando por paciente, de forma que ningún paciente aparece en dos conjuntos. Se define un umbral de riesgo de 0.193, derivado de validación, que sitúa a un paciente en el decil superior de riesgo. El proyecto incorpora un quality gate con cuatro reglas (PR-AUC de validación al menos 0.2; mejora de al menos 0.02 PR-AUC sobre la regla de estancias previas; al menos tantos reingresos detectados en el top 10% como la regla; y PR-AUC de test dentro de 0.05 del de validación), todas superadas. La revisión de equidad por raza, género y edad se documenta en `notebooks/02_classification.py`.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de reingreso hospitalario no planificado en menos de 30 días tras el alta.
- Generación de una puntuación de riesgo continua por paciente, apta para ordenar (ranking) una lista de altas.
- Aplicación de un umbral operativo (0.193) para derivar una decisión binaria de "top 10% de riesgo".
- Evaluación comparativa frente a una regla heurística de referencia basada en estancias previas.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, modo de pensamiento ni capacidades multilingües: es un modelo exclusivamente tabular.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Priorización de seguimiento post-alta: ordenar las altas del día por probabilidad de reingreso y asignar las llamadas o visitas de seguimiento disponibles a los pacientes por encima del umbral 0.193. Es el uso declarado por el autor y el que mejor encaja con las métricas reportadas (24.6% de reingresos capturados en el top 10% en test).
- Auditoría de una regla heurística existente: comparar el rendimiento del modelo con la regla de estancias previas (PR-AUC 0.232 frente a 0.175 en validación) para decidir si merece la pena sustituirla.
- Prototipo docente o de portafolio: reproducir un flujo completo de ML clínico con partición por paciente, quality gate y revisión de equidad, usando el notebook `notebooks/02_classification.py`.
- Análisis de calibración en un servicio de calidad: el Brier score (0.094 en test) permite evaluar si las probabilidades son utilizables para umbrales operativos, no solo para ordenar.
- Estudio de viabilidad de modelos de riesgo de reingreso en un hospital concreto: como referencia metodológica antes de reentrenar con datos locales.
- Evaluación de disparidades: usar la revisión por raza, género y edad documentada en el notebook para identificar subgrupos con peor calibración o recall antes de cualquier despliegue.

## Benchmarks y rendimiento

Resultados reportados en la model card:

| Metrica | Validacion | Regla de estancias previas (validacion) | Test |
|---|---|---|---|
| PR-AUC | 0.232 | 0.175 | 0.232 |
| ROC-AUC | 0.675 | 0.614 | 0.669 |
| Brier score | 0.096 | 0.098 | 0.094 |
| Reingresos encontrados en el top 10% | 24.0% | 21.7% | 24.6% |
| Pacientes seguidos que reingresaron | 27.4% | 24.7% | 27.5% |
| Tasa base (selección aleatoria) | 11.4% | no disponible | 11.2% |

Quality gate:

| Regla | Resultado | Valor |
|---|---|---|
| PR-AUC de validación al menos 0.2 | pass | 0.232 |
| Mejora de al menos 0.02 PR-AUC sobre la regla de estancias previas | pass | 0.232 vs 0.175 |
| Al menos tantos reingresos en el top 10% como la regla | pass | 0.240 vs 0.217 |
| PR-AUC de test dentro de 0.05 del de validación | pass | 0.232 vs 0.232 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, comparación con otros clasificadores tabulares) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de árboles sobre datos tabulares, la inferencia se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: sí, aunque no es necesario; el modelo puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: carga directa con `joblib` en Python y servicio mediante FastAPI, Flask o cualquier framework de serving de scikit-learn; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo compara el modelo con una regla heurística interna (estancias previas), no con otros modelos publicados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MariiaAlp/diabetes-readmission-model | no disponible | no aplica | PR-AUC 0.232 (test) | cc-by-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo estima un resultado observado; no demuestra que el seguimiento adicional cause menos reingresos (advertencia explícita de la model card).
- Datos históricos de EE. UU. (1999-2008): los niveles de riesgo pueden no transferirse a otro hospital, país o periodo.
- "No reingresado" solo significa que no consta reingreso en los registros de origen; puede haber infravaloración por reingresos fuera del sistema.
- El rendimiento discriminativo es moderado: ROC-AUC de 0.669 en test y PR-AUC de 0.232, con una tasa base del 11.2%. Un PR-AUC de 0.232 implica una precisión baja en el decil superior.
- El umbral 0.193 se fijó en validación y no se ha recalibrado en test.
- La revisión de equidad por raza, género y edad existe pero no se reportan métricas concretas de disparidad en la model card.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero el modelo no incluye garantías clínicas ni regulatorias; no debe usarse como dispositivo médico sin validación local y cumplimiento normativo.
- Repositorio con 0 descargas y 1 like: no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se documentan hiperparámetros ni lista de variables de entrada, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/MariiaAlp/diabetes-readmission-model
- Dataset de origen: UCI Diabetes 130-US Hospitals, 1999-2008 (CC BY 4.0), Strack et al. (2014); el enlace directo no aparece en la información proporcionada.
- Notebook de clasificación y revisión de equidad referenciado en la model card: `notebooks/02_classification.py` (no se proporciona URL).
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
