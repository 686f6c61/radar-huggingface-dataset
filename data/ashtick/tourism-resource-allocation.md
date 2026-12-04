# Ashtick/tourism-resource-allocation

## Resumen

El modelo `Ashtick/tourism-resource-allocation` es un clasificador tabular de regresión logística tuneada que predice el nivel de asignación de recursos (personal, logística, saneamiento) necesario en una ubicación turística. Lo desarrolla Aisyah Humaira (Ashtick) como proyecto del examen final de la asignatura Business Data Science (MN1135), y se distribuye en Hugging Face con licencia MIT bajo la librería scikit-learn.

No se trata de un modelo de lenguaje ni de una red neuronal: es un estimador clásico serializado con joblib que resuelve una clasificación multiclase (low, medium, high) sobre datos tabulares horarios. Su relevancia es acotada y de carácter didáctico: sirve como ejemplo reproducible de pipeline de scikit-learn (escalado, one-hot encoding, selección de características y evaluación con validación cruzada) más que como componente listo para producción.

El modelo se entrenó sobre un conjunto de 1.000 registros horarios de tres ubicaciones entre diciembre de 2024 y enero de 2025, con 11 características tras la codificación. Su rendimiento reportado en test es muy alto (macro-F1 de 0,9883), aunque condicionado por un conjunto de test de solo 200 filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística (scikit-learn), penalización L1, solver saga, C = 10.0 |
| Parametros totales | no disponible (coeficientes de un modelo lineal; el repositorio no publica el recuento) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin ventana de contexto) |
| Tipos de cuantizacion | no aplica; pesos serializados con joblib (float de precisión completa) |
| Idiomas soportados | no disponible (no procesa texto libre; la única categoría textual es `season` con valores en inglés) |
| Licencia | MIT |
| Formato de pesos | joblib (`model_saya.joblib`, `scaler.joblib`, `feature_names.joblib`, `metadata.joblib`) |

## Arquitectura y entrenamiento

El modelo es una regresión logística multinomial con penalización L1 y solver saga, con el hiperparámetro de regularización fijado en C = 10.0. El pipeline incluye un escalador (`scaler.joblib`) aplicado a las columnas numéricas y una codificación one-hot de la variable categórica `season`, tomando `autumn` como categoría de referencia. Las nueve entradas crudas (`visitor_count`, `resource_usage_rate`, `temperature`, `air_quality_index`, `noise_level`, `visitor_satisfaction`, `peak_hour_flag`, `sensor_noise_flag`, `season`) se transforman en 11 características de modelo.

El entrenamiento se realizó sobre 800 filas (split estratificado 80:20 con `random_state = 42`) de un dataset de 1.000 registros horarios de tres ubicaciones. Se eliminaron explícitamente las columnas `resource_prediction`, `t_sne_dim1` y `t_sne_dim2` para evitar fuga de objetivo, y no se usan `timestamp` ni `location_id`. No hay información sobre técnicas de aumento de datos, búsqueda de hiperparámetros más allá del valor final de C, ni sobre calibración de probabilidades. La validación se hizo con validación cruzada de 5 particiones sobre el conjunto de entrenamiento (macro-F1 de 0,9745 con desviación estándar de 0,0134).

## Capacidades

- Clasificación multiclase tabular en tres niveles de asignación de recursos: low, medium y high.
- Predicción de probabilidades por clase mediante `predict_proba`, útil para priorizar revisiones humanas.
- Procesamiento de variables numéricas continuas y de una variable categórica (`season`) mediante one-hot encoding.
- Integración directa en pipelines de Python con scikit-learn 1.6.1 y pandas.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingües, de visión, audio ni generación de texto.
- Sin modo de pensamiento ni decodificación especulativa: es un estimador lineal determinista.

## Casos de uso

- Planificación de turnos de personal en un punto turístico: el modelo recibe el recuento de visitantes y la tasa de uso de recursos de la última hora y devuelve la clase de asignación recomendada, que el equipo de operaciones usa como señal para dimensionar turnos.
- Dimensionamiento de logística y saneamiento: con las mismas entradas horarias, permite anticipar si se necesita refuerzo de limpieza o suministros en las próximas horas, siempre como apoyo a la decisión y no como automatismo.
- Panel de alertas tempranas en un centro de control turístico: las probabilidades por clase se muestran junto a umbrales operativos para que un operador humano decida si escala la alerta.
- Análisis de sensibilidad estacional: al variar la categoría `season` y las condiciones ambientales (`temperature`, `air_quality_index`, `noise_level`) se puede explorar cómo cambia la clase predicha, útil para estudios de capacidad.
- Docencia y reproducción de pipelines de scikit-learn: el repositorio incluye escalador, lista de características y metadatos, lo que facilita usarlo como ejemplo completo de entrenamiento, serialización e inferencia.
- Prototipado rápido de un servicio de clasificación tabular: al ser un modelo lineal pequeño serializado con joblib, se puede envolver en una API ligera (por ejemplo, FastAPI) para validar el flujo de datos antes de invertir en modelos más complejos.
- Validación cruzada de sensores: si los valores de `visitor_count` o `resource_usage_rate` proceden de sensores, el modelo puede usarse como comprobación de coherencia de las lecturas frente al patrón aprendido.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de test (200 filas):

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,9883 |
| Accuracy | 0,9900 |
| Macro recall | 0,9917 |
| Macro-F1 en validación cruzada de 5 particiones (entrenamiento) | 0,9745 (desv. típ. 0,0134) |

Desglose por clase en test:

| Clase | Precision | Recall |
|---|---|---|
| low | 1,00 | 0,98 |
| medium | 0,99 | 0,99 |
| high | 0,96 | 1,00 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El modelo es un estimador lineal serializado con joblib; la inferencia se ejecuta en CPU sin requisitos de VRAM relevantes.
- No requiere GPU. Cualquier CPU moderna sirve para inferencia en lote o en línea con latencias del orden de microsegundos a milisegundos por fila.
- Cabe en cualquier entorno, incluidos contenedores pequeños y funciones serverless, dado el tamaño del repositorio (0,0 GB reportados).
- Despliegue mediante scripts de Python con scikit-learn 1.6.1 y joblib; también puede servirse con FastAPI, Flask o cualquier framework HTTP que cargue el objeto en memoria.
- No aplican opciones como vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos de lenguaje.
- Throughput y latencia concretos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ashtick/tourism-resource-allocation | Regresión logística tabular | no disponible | no aplica | Macro-F1 0,9883 en test (200 filas) | MIT | Hugging Face |
| Alternativas de clasificación tabular (XGBoost, LightGBM, Random Forest) | Modelos de árboles | no disponible | no aplica | no disponible | según implementación | amplia |
| Modelos de lenguaje de propósito general | Transformer generativo | variable | variable | no disponible para esta tarea | variable | amplia |

No se dispone de comparaciones publicadas frente a otros modelos en la información proporcionada; la comparativa anterior es meramente categórica y no incluye cifras de rendimiento de las alternativas.

## Limitaciones y advertencias

- Conjunto de datos pequeño: 1.000 filas en total y solo 200 en test, de las cuales 27 corresponden a la clase `high`; las métricas son una estimación, no una garantía.
- Entrenado con datos de un único periodo (diciembre de 2024 a enero de 2025) y tres ubicaciones; puede no generalizar a otras temporadas, lugares o sensores.
- Requiere entradas en tiempo real como `visitor_count` y `resource_usage_rate` en el momento de la predicción; sin ellas no puede operar.
- Las probabilidades son muy confiadas (a menudo cercanas a 0 o 1) y no están calibradas; deben tratarse como puntuaciones, no como riesgos calibrados.
- El modelo encuentra asociaciones, no relaciones causales; debe usarse como apoyo a la decisión y no como decisor automático.
- Dependencia estricta de scikit-learn 1.6.1, la versión usada en el entrenamiento; otras versiones pueden alterar el comportamiento del pipeline.
- No se documentan sesgos concretos, pero al provenir de tres ubicaciones y un periodo corto es probable que refleje patrones locales no representativos.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de predicciones erróneas fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial y modificación con atribución; no se especifican restricciones adicionales.
- La model card incluye un marcador de posición sin resolver para la fuente del dataset (`DATASET_LINK_HERE`), lo que dificulta la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ashtick/tourism-resource-allocation
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
