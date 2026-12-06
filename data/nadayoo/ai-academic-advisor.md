# nadayoo/ai-academic-advisor

## Resumen

AI Academic Advisor es una aplicación web de aprendizaje profundo desarrollada por el usuario nadayoo que predice el riesgo académico de estudiantes universitarios. El sistema clasifica a cada alumno en tres categorías (graduado, matriculado o abandono) a partir de variables académicas y de comportamiento, y añade capas de explicabilidad: análisis de riesgo, visualización de probabilidades, justificación de la predicción y recomendaciones de mejora. El objetivo declarado es asistir a tutores y estudiantes en la toma de decisiones educativas.

El componente de aprendizaje automático no es un modelo de lenguaje, sino un perceptrón multicapa (MLP) implementado con scikit-learn y serializado como `mlp_model.pkl`, acompañado de un escalador `scaler.pkl`. La arquitectura descrita en la model card consta de una capa de entrada, tres capas ocultas con activación ReLU y una capa de salida. El entrenamiento se realiza sobre dos ficheros CSV (`dataset_697.csv` y `student-mat.csv`) con variables como notas, tiempo de estudio, suspensos previos, asistencia, nivel educativo de los padres y dificultad del curso.

El repositorio tiene un tamaño de 0,0 GB según Hugging Face, no registra descargas ni interacciones y no declara licencia, idiomas ni pipeline. Se trata, por tanto, de un proyecto académico de fin de curso empaquetado como repositorio, no de un modelo fundacional listo para producción. Su relevancia actual es limitada como artefacto reutilizable, pero resulta útil como ejemplo didáctico de pipeline completo (preprocesado, entrenamiento, serialización, API Flask y frontend).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Perceptrón multicapa (MLP): capa de entrada, tres capas ocultas con ReLU, capa de salida |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, no secuencial) |
| Tipos de cuantización | no disponible (serialización en pickle, sin cuantización) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "educational and academic purposes") |
| Formato de pesos | `.pkl` (pickle de scikit-learn) junto con `scaler.pkl` |

## Arquitectura y entrenamiento

La arquitectura es un clasificador MLP supervisado de tipo tabular. La model card especifica una capa de entrada, tres capas ocultas con activación ReLU y una capa de salida, sin detallar el número de neuronas por capa, la función de pérdida, el optimizador, la tasa de aprendizaje ni el número de épocas. El preprocesado se documenta en `Preprocessing.ipynb` y se materializa en un escalador persistido (`scaler.pkl`), lo que sugiere normalización o estandarización de las variables de entrada antes de la inferencia.

Los datos de entrenamiento provienen de dos ficheros CSV: `dataset_697.csv` y `student-mat.csv`. El segundo es un conjunto ampliamente conocido en la literatura educativa (rendimiento de estudiantes de secundaria en matemáticas), mientras que el primero no se describe en detalle. Las variables de entrada incluyen GPA, unidades aprobadas y matriculadas, suspensos previos, tiempo de estudio, dificultad del curso, comportamiento de asistencia y nivel educativo de los padres. No se menciona el número de muestras, la partición train/test, el uso de validación cruzada ni técnicas de regularización. Tampoco se documenta RLHF, DPO ni ningún proceso de ajuste fino, algo esperable en un modelo de clasificación tabular.

La capa de explicabilidad no parece basarse en métodos formales como SHAP o LIME, sino en funciones adicionales invocadas desde `mapping.py` que generan texto explicativo y recomendaciones a partir de la predicción y las features de entrada. La model card no detalla el mecanismo exacto de atribución de importancia de variables.

## Capacidades

- Clasificación de estado académico en tres clases: graduado, matriculado y abandono.
- Asignación de nivel de riesgo en tres bandas: bajo, medio y alto.
- Visualización de probabilidades por clase mediante barras en la interfaz web.
- Generación de explicaciones textuales sobre los factores que contribuyen al riesgo.
- Generación de recomendaciones personalizadas de mejora.
- Exposición de la inferencia mediante una API HTTP implementada con Flask y flask-cors.
- Interfaz web interactiva en HTML, CSS y JavaScript que consume la API.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni capacidades multilingües propiamente dichas.

## Casos de uso

- Triaje de tutores académicos: el sistema recibe las variables de un alumno y devuelve una probabilidad de abandono, lo que permite priorizar entrevistas entre cientos de expedientes antes de cada semestre.
- Panel de alerta temprana en secretarías: integrando la API Flask con el sistema de gestión académica, se puede ejecutar la inferencia por lotes sobre los expedientes activos y marcar los casos de riesgo alto.
- Simulación de escenarios para el estudiante: la interfaz permite modificar variables como horas de estudio o asistencia y observar cómo cambia la probabilidad de graduarse, lo que sirve como herramienta de concienciación.
- Formación de orientadores: al mostrar las explicaciones y los factores de mayor peso, el sistema puede usarse en talleres para ilustrar qué variables correlacionan con el abandono.
- Prototipo docente de pipeline completo: sirve como plantilla para asignaturas de machine learning que necesiten cubrir preprocesado, entrenamiento de MLP, serialización y despliegue con Flask.
- Prueba de concepto de explicabilidad en entornos educativos: permite evaluar si las explicaciones generadas son comprensibles para tutores no técnicos antes de invertir en un sistema más robusto.
- Integración en un chatbot de orientación: la API puede invocarse desde un asistente conversacional que recoja los datos del alumno y devuelva el nivel de riesgo junto con recomendaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de accuracy, precisión, recall, F1, AUC ni matrices de confusión, ni comparaciones con baselines. Existe un cuaderno `Baseline.ipynb` que sugiere la existencia de un modelo de referencia, pero sus resultados no se reportan en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; un MLP tabular de este tipo se ejecuta en CPU sin GPU.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente para la inferencia.
- Cabe en cualquier equipo de consumo, incluidos portátiles de gama baja y entornos tipo Raspberry Pi.
- Opciones de despliegue: el proyecto usa Flask con `app.py`; alternativas razonables serían FastAPI o un contenedor Docker, aunque no se documentan.
- Latencia y throughput estimados: no disponibles. Para un MLP de tamaño no especificado se espera latencia de milisegundos por petición en CPU, pero no hay mediciones publicadas.
- Dependencias declaradas: `flask`, `flask-cors`, `pandas`, `numpy`, `scikit-learn`.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de predicción de abandono académico ni con clasificadores tabulares de referencia. Tampoco se aportan métricas que permitan situar el modelo frente a alternativas como XGBoost, Random Forest o regresión logística sobre los mismos datasets.

## Limitaciones y advertencias

- El repositorio no declara licencia explícita; la model card solo indica uso educativo y académico, lo que impide asumir permisos de uso comercial.
- No se documenta el número de muestras, la partición de datos ni el proceso de validación, por lo que no es posible evaluar el riesgo de sobreajuste.
- No hay métricas publicadas; no se puede afirmar que el modelo generalice a poblaciones distintas de las de entrenamiento.
- Riesgo de sesgo: variables como el nivel educativo de los padres pueden introducir sesgos socioeconómicos en las predicciones y en las recomendaciones.
- Riesgo de alucinación en sentido estricto no aplica (no es un modelo generativo), pero las explicaciones y recomendaciones generadas por funciones heurísticas pueden ser incorrectas o excesivamente genéricas.
- El uso de pickle para los pesos implica riesgos de seguridad si se cargan ficheros de origen no confiable.
- El sistema está pensado como herramienta de apoyo, no como sustituto del juicio de un tutor; decisiones académicas basadas únicamente en su salida serían inadecuadas.
- No se especifican idiomas soportados ni localización de la interfaz; la documentación está en inglés.
- El proyecto no incluye autenticación, base de datos ni despliegue en la nube, que la propia model card lista como mejoras futuras.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nadayoo/ai-academic-advisor
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, demos o repositorios de código.
