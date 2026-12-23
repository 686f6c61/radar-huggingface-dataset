# laveena990/academic-performance-model-b

## Resumen

`academic-performance-model-b` es un clasificador de secuencias basado en una LSTM de dos capas desarrollado por el usuario de Hugging Face laveena990. Su objetivo es predecir el resultado académico final de un estudiante (Distinction, Pass, Fail o Withdrawn) a partir de secuencias semanales de clics en el LMS y datos de evaluaciones, usando el conjunto de datos OULAD (Open University Learning Analytics Dataset) hasta el día 150 del curso.

El modelo adapta el enfoque del artículo "Predicting Student Performance Using Clickstream Data and Machine Learning" (Liu et al., Education Sciences, 2023). Recibe un tensor de forma `(batch, num_weeks, 6)` con seis canales semanales (clics, días activos, sitios únicos, entregas, nota media y entregas tardías) y produce una clasificación en cuatro clases. Es un modelo pequeño (LSTM de 64 unidades ocultas) pensado para investigación educativa y prototipado rápido, no para despliegue a gran escala.

Su relevancia es limitada: se trata de un modelo de nicho con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados ni idiomas declarados, y con un tamaño de repositorio de 0.0 GB. Resulta útil como referencia metodológica para quien trabaje con predicción de abandono o rendimiento académico sobre datos de clickstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LSTM de 2 capas (`nn.LSTM(6, 64, dropout=0.3)`) + LayerNorm(64) + cabeza MLP |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada secuencial por semanas, hasta el día 150) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (librería `pytorch`); formato de fichero no especificado |

## Arquitectura y entrenamiento

El modelo es una red recurrente LSTM de dos capas con 64 unidades ocultas y dropout de 0.3, seguida de una capa `LayerNorm(64)`. La cabeza de clasificación es un perceptrón de dos capas: `Linear(64 -> 32)`, activación ReLU, dropout de 0.3 y `Linear(32 -> 4)` para las cuatro clases de salida. La entrada es un tensor `(batch, num_weeks, 6)` con seis canales semanales: `weekly_clicks` (transformado con log1p), `weekly_active_days`, `weekly_unique_sites`, `weekly_submissions`, `weekly_avg_score` y `weekly_late_submissions`.

El entrenamiento se realiza sobre el conjunto OULAD, limitado a las primeras 150 jornadas del curso. La model card indica que se adapta el trabajo de Liu et al. (2023), pero no detalla el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en este tipo de modelos tabulares/secuenciales). Tampoco se especifica la función de pérdida ni el esquema de validación. Una innovación destacable es el adaptador de distribución temporal que mapea entradas tabulares de un solo estudiante a secuencias semanales cuando no se dispone de registros brutos por semana.

## Capacidades

- Clasificación de secuencias temporales en cuatro clases: Distinction, Pass, Fail y Withdrawn.
- Procesamiento de series semanales con seis canales de clickstream y evaluación.
- Predicción de rendimiento académico a partir de datos del LMS hasta el día 150.
- Adaptación de entradas tabulares de un estudiante a secuencias semanales mediante un adaptador temporal.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No es un modelo de lenguaje: no tiene capacidades multilingües ni de agentes.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Predicción temprana de abandono universitario: el modelo clasifica como Withdrawn a estudiantes con patrones de clics decrecientes y entregas tardías, permitiendo a tutores activar intervenciones antes del día 150.
- Sistemas de alerta académica en plataformas LMS: integrado en un pipeline que agrega semanalmente los logs de Moodle o Canvas y genera alertas para estudiantes en riesgo de Fail.
- Investigación educativa comparativa: reproduce el enfoque de Liu et al. (2023) sobre OULAD para validar metodologías de predicción basadas en clickstream frente a modelos tabulares clásicos.
- Prototipado de dashboards para coordinadores docentes: alimenta visualizaciones de riesgo por asignatura y cohorte usando las probabilidades de las cuatro clases.
- Evaluación de políticas de retención: permite simular el impacto de intervenciones comparando predicciones antes y después de cambios en la actividad del estudiante.
- Docencia y formación de científicos de datos: sirve como ejemplo didáctico de pipeline completo con PyTorch, LSTM y adaptador temporal sobre un dataset público real.
- Análisis de cohortes históricas: al ser un modelo pequeño y con licencia MIT, puede reentrenarse con datos propios de una institución para estudios longitudinales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo es una LSTM de 64 unidades con una cabeza MLP de 32 neuronas, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU sin problemas. Cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobrada.
- Cabe en consumer GPU: sí, en cualquier modelo, e incluso en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`inference.predict_student`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera latencia de milisegundos en CPU, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| academic-performance-model-b | LSTM 2 capas (64 ocultas) | no disponible | secuencia semanal hasta día 150 | MIT | Hugging Face (0 descargas) |
| Enfoque original Liu et al. (2023) | Modelos ML sobre clickstream OULAD | no disponible | no disponible | no disponible | Publicación en Education Sciences |
| Modelos tabulares clásicos (XGBoost, Random Forest) sobre OULAD | Árboles / boosting | no disponible | no aplica | variable | Ampliamente disponibles |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el modelo se entrena sobre OULAD, un dataset de una única institución (Open University), por lo que puede no generalizar a otras universidades o sistemas LMS.
- Riesgo de alucinación: no aplica en el sentido habitual (no es un modelo generativo), pero sí existe riesgo de clasificaciones erróneas en estudiantes con patrones atípicos.
- Limitaciones de contexto o idioma: solo procesa seis canales semanales; la model card advierte que se adaptó a esos seis canales porque `vle.csv` con metadatos de tipo de actividad no estaba disponible en el workspace del autor. No se declaran idiomas soportados.
- Restricciones de licencia: licencia MIT, permite uso comercial y modificación con atribución; sin restricciones adicionales conocidas.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, sin benchmarks publicados ni validación externa; el repositorio ocupa 0.0 GB, lo que sugiere que los pesos pueden no estar incluidos o el tamaño es mínimo. No se recomienda su uso en producción sin reentrenamiento y validación con datos propios.
- La entrada tabular de un solo estudiante se mapea a secuencias semanales mediante un adaptador temporal, lo que introduce una capa de aproximación que puede degradar la fidelidad de la predicción.

## Enlaces

- Hugging Face: https://huggingface.co/laveena990/academic-performance-model-b
- Artículo de referencia: Liu et al., "Predicting Student Performance Using Clickstream Data and Machine Learning", Education Sciences, 2023 (no se proporciona URL directa en la información disponible).
- Dataset OULAD: no se proporciona URL directa en la información disponible.
