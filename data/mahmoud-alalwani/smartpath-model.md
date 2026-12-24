# Mahmoud-ALALwani/smartpath-model

## Resumen

SmartPath es un modelo de clasificación supervisada, no una red neuronal ni un modelo de lenguaje. Lo publica el usuario Mahmoud-ALALwani en Hugging Face dentro del proyecto homónimo de plataforma de aprendizaje adaptativo. Su función es predecir el nivel de dominio de una habilidad técnica por parte de un estudiante a partir de tres variables categóricas: la especialización informática del alumno, la habilidad evaluada y el nivel de dificultad de esa habilidad.

Técnicamente se trata de un `RandomForestClassifier` de scikit-learn serializado con joblib/pickle, acompañado de un `ColumnTransformer` que transforma las tres entradas categóricas en 77 características procesadas. La salida es una de tres clases: dominio alcanzado, necesita apoyo o en desarrollo. El modelo está orientado a la minería de datos educativos y a alimentar sistemas de recomendación de rutas de aprendizaje.

Su relevancia es acotada: no es un modelo fundacional ni compite con LLM, sino un artefacto tabular pequeño pensado para integrarse en la lógica de negocio de una plataforma educativa. El repositorio ocupa 0,0 GB, no registra descargas ni likes y no declara pipeline de Hugging Face. Su interés principal es como ejemplo de clasificador ligero, desplegable en CPU, para entornos de tutoría personalizada en árabe e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Random Forest Classifier (scikit-learn) con ColumnTransformer previo |
| Parametros totales | no disponible (no se publica numero de arboles ni profundidad maxima) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (entrada tabular de 3 campos categoricos) |
| Tipos de cuantizacion | no disponible (pesos en joblib/pickle; la cuantizacion no aplica a este tipo de modelo) |
| Idiomas soportados | ar, en (etiquetas y categorias del dominio) |
| Licencia | MIT |
| Formato de pesos | joblib / pickle (`smartpath_model.pkl` y `smartpath_preprocessor.pkl`) |

## Arquitectura y entrenamiento

El modelo es un bosque aleatorio de clasificación implementado sobre scikit-learn. Antes de la predicción, un `ColumnTransformer` ajustado durante el entrenamiento convierte los tres campos categóricos de entrada (especialización, habilidad y nivel de dificultad) en una representación de 77 características. El clasificador se serializa en `smartpath_model.pkl` y el transformador en `smartpath_preprocessor.pkl`; ambos archivos son obligatorios, ya que el modelo depende del preprocesador para reproducir exactamente la codificación vista en entrenamiento.

La información proporcionada no detalla el volumen del conjunto de datos, la composición del dataset, el número de árboles, la profundidad máxima, el criterio de impureza (Gini o entropía) ni si hubo validación cruzada, ajuste de hiperparámetros o técnicas de balanceo de clases. Tampoco se documenta ningún proceso de refuerzo, ajuste fino o RLHF, algo esperable en un clasificador tabular. Las especializaciones contempladas cubren áreas de informática como ciberseguridad, inteligencia artificial, ciencias de la computación, ingeniería de software, redes de computadores, tecnologías de la información y ciencia de datos; los niveles de dificultad son tres (fácil, intermedio y avanzado).

## Capacidades

- Clasificación de nivel de dominio de una habilidad técnica en tres clases: dominio alcanzado, necesita apoyo y en desarrollo.
- Procesamiento de entradas categóricas de dominio educativo: especialización, habilidad y dificultad.
- Identificación de brechas de habilidades para orientar rutas de aprendizaje personalizadas.
- Integración con sistemas de recomendación y motores de rutas formativas mediante la salida de clases.
- Ejecución en CPU con dependencias mínimas (scikit-learn, joblib, pandas, numpy).
- Soporte de etiquetas en árabe e inglés en las categorías de entrada y salida.
- No dispone de generación de texto, razonamiento libre, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de pruebas diagnósticas en una plataforma de tutoría: se envían especialización, habilidad y dificultad al modelo y se obtiene la etiqueta de dominio para decidir si el estudiante accede al siguiente módulo o a refuerzo. Encaja porque el modelo está diseñado exactamente para este flujo de tres campos.
- Generación de rutas de aprendizaje adaptativas: la etiqueta "necesita apoyo" puede disparar la recomendación de ejercicios o contenidos de refuerzo mediante reglas de negocio complementarias. El modelo actúa como señal de entrada, no como motor de recomendación en sí.
- Panel de analítica para docentes: agregando las predicciones por especialización, habilidad y dificultad se obtienen visualizaciones de brechas formativas por cohorte. Al ejecutarse en CPU y con una huella minúscula, permite recalcular predicciones de forma masiva.
- Sistemas de alerta temprana de abandono: las predicciones sobre habilidades clasificadas como "en desarrollo" o "necesita apoyo" en varias habilidades consecutivas pueden alimentar un indicador de riesgo académico por estudiante.
- Integración como microservicio ligero: el par de archivos pickle puede cargarse en un endpoint FastAPI o dentro de un proceso batch para evaluar listados de estudiantes sin infraestructura de GPU ni latencia apreciable de inferencia.
- Prototipado rápido de productos de *edtech* en árabe: el modelo sirve como base para validar la lógica de tutoría adaptativa antes de invertir en modelos más complejos o en LLM, con la ventaja de que las etiquetas de resultado ya están localizadas en árabe.
- Investigación en minería de datos educativos: sirve como referencia reproducible de clasificación de dominio en datos categóricos, útil para comparar con otros clasificadores tabulares en el mismo conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB; es un modelo de scikit-learn basado en CPU que se carga en memoria RAM. El repositorio ocupa 0,0 GB.
- GPU recomendadas: ninguna; no aplica a modelos de Random Forest de scikit-learn.
- GPU de consumo: no requerida. Puede ejecutarse incluso en entornos sin GPU, contenedores pequeños o máquinas de desarrollo modestas.
- Despliegue: no procede vLLM, llama.cpp, Ollama ni TGI, ya que no hay pesos en formato GGUF ni un transformer. Las opciones razonables son un script de Python con joblib, un servicio REST con FastAPI o Flask, o un proceso batch de evaluación.
- Dependencias declaradas: Python 3, `scikit-learn`, `joblib`, `pandas` y `numpy`, recomendando versiones compatibles con las usadas durante el entrenamiento.
- Latencia y throughput: no disponibles. En la práctica, la inferencia de un Random Forest sobre 3 campos categóricos es del orden de milisegundos o inferior en CPU, pero no se publica ninguna medición oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmartPath (`Mahmoud-ALALwani/smartpath-model`) | Random Forest (scikit-learn) | no disponible | no aplica (tabular) | MIT | Hugging Face, 0 descargas |
| Otros clasificadores de dominio educativo basados en scikit-learn | árboles / boosting tabular | no disponible | no aplica | variable | no disponible en la informacion proporcionada |
| Modelos LLM educativos multilingues | transformer | miles de millones | miles de tokens | variable | no comparable en esta ficha |
| Modelos de Knowledge Tracing (p. ej., BKT, DKT) | estadistico / red recurrente | no disponible | secuencial (historial del alumno) | variable | no disponible en la informacion proporcionada |

No se dispone de información sobre modelos comparables publicados junto con este repositorio ni de métricas cruzadas que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgo desconocido: no se documenta la composición del dataset de entrenamiento ni la distribución por especialización, habilidad o género, por lo que no se puede evaluar el sesgo por cohortes.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de predicciones erróneas: el modelo clasifica en tres clases y su salida no debe interpretarse como una evaluación definitiva de las capacidades del estudiante, tal como advierte la propia model card.
- Sesgo de dominio: las habilidadades y especializaciones contempladas son las incluidas en el entrenamiento; cualquier valor fuera de ese conjunto requerirá tratamiento específico del preprocesador.
- Restricciones de contexto: el modelo no recibe texto libre ni historial de aprendizaje; cualquier entrada debe reducirse a las tres variables categóricas esperadas.
- Idioma: las etiquetas están en árabe y en inglés, pero el modelo no procesa lenguaje natural, solo categorías predefinidas.
- Licencia MIT: permite uso comercial y modificación, con la obligación habitual de mantener el aviso de copyright y la licencia.
- Compatibilidad de versiones: el par de archivos pickle depende de las versiones de scikit-learn empleadas en el entrenamiento; cargarlo con versiones distintas puede provocar errores o predicciones inconsistentes.
- Despliegue: al no haber pipeline declarado en Hugging Face ni tarjeta de inferencia, no hay endpoint gestionado; el usuario debe cargar manualmente ambos archivos.
- Mantenimiento: el repositorio no registra descargas ni likes y no indica versión de modelo, por lo que la trazabilidad a largo plazo depende del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Mahmoud-ALALwani/smartpath-model
- Model card (incluida en el repositorio anterior)
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
