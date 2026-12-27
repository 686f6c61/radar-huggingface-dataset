# hoangnam12332/pima-diabetes-knn

## Resumen

`hoangnam12332/pima-diabetes-knn` es un clasificador binario de vecinos más cercanos (KNN) implementado con scikit-learn y entrenado sobre el conjunto de datos Pima Indians Diabetes. Predice la etiqueta `Outcome` (0 o 1) a partir de ocho mediciones clínicas de pacientes (glucosa, presión arterial, grosor de piel, insulina, IMC, función de pedigrí de diabetes, edad y número de embarazos). Lo publica el usuario `hoangnam12332` en Hugging Face como ejemplo de pipeline tabular reproducible.

No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de machine learning clásico serializado con Joblib, con un pipeline que integra imputación de valores faltantes, escalado y el estimador KNN. Su relevancia es exclusivamente didáctica y de demostración técnica: sirve para ilustrar flujos de trabajo de clasificación tabular, validación cruzada y selección de hiperparámetros en scikit-learn. El autor indica explícitamente que no es un dispositivo médico y que no debe emplearse para diagnóstico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | K-nearest neighbors (KNN) sobre pipeline de scikit-learn (imputación por mediana + StandardScaler + KNeighborsClassifier) |
| Parámetros totales | no disponible (modelo no paramétrico basado en instancias; el artefacto Joblib ocupa 0.0 GB según el repositorio) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 8 características) |
| Tipos de cuantización | no disponible (serialización Joblib; no se distribuyen pesos en formatos cuantizados) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Joblib (artefacto serializado de scikit-learn); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un `KNeighborsClassifier` de scikit-learn encapsulado en un `Pipeline`. El preprocesado convierte a valores faltantes los ceros en `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin` y `BMI`, imputa con la mediana calculada en el pliegue de entrenamiento, estandariza las características con `StandardScaler` y ajusta el clasificador KNN.

La selección de hiperparámetros se realizó mediante `GridSearchCV` con validación cruzada estratificada de 5 pliegues, evaluando `n_neighbors` en `[3, 5, 7, 11]` y optimizando ROC-AUC. El estimador final se serializó con Joblib. `predict_proba` devuelve la probabilidad estimada de `Outcome = 1`. No se emplearon técnicas de RLHF, DPO ni ajuste por refuerzo; el entrenamiento es supervisado clásico sobre datos tabulares.

## Capacidades

- Clasificación binaria tabular: predice `Outcome` (0/1) a partir de 8 características numéricas.
- Estimación de probabilidad mediante `predict_proba` (probabilidad de `Outcome = 1`).
- Manejo de valores faltantes en cinco variables biológicas mediante imputación por mediana.
- Estandarización interna de características.
- Inferencia determinista y reproducible con scikit-learn.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de pipelines de scikit-learn: sirve como ejemplo completo de `Pipeline` con imputación, escalado, `GridSearchCV` y serialización con Joblib para explicar buenas prácticas de validación.
- Demostración de clasificación tabular en notebooks: permite ilustrar métricas como recall, F1 y ROC-AUC sobre un conjunto pequeño y bien conocido.
- Pruebas de integración de artefactos Joblib: útil para verificar flujos de carga y despliegue de modelos serializados en entornos de desarrollo.
- Comparación de algoritmos en ejercicios académicos: base para contrastar KNN frente a regresión logística, árboles o SVM sobre el mismo dataset.
- Validación de pipelines de evaluación estratificada: ejemplo de partición 80/20 estratificada y validación cruzada de 5 pliegues.
- Prototipado de interfaces de inferencia tabular: entrada de 8 campos numéricos y salida de probabilidad, útil para probar APIs de scoring.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre la partición de test estratificada del 20 % (154 registros):

| Métrica | Valor |
|---|---:|
| Recall | 0.574 |
| F1-score | 0.602 |
| ROC-AUC | 0.788 |

No se han publicado resultados de benchmarks adicionales ni comparativas con otros modelos en la información disponible. El autor advierte que estas cifras describen únicamente esta partición y no establecen rendimiento clínico.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo es CPU-only y el artefacto Joblib ocupa 0.0 GB según el repositorio.
- GPU recomendadas: ninguna; scikit-learn ejecuta KNN en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU.
- Opciones de despliegue: carga directa con `joblib.load` en Python, integración en servicios web (Flask, FastAPI) o dentro de pipelines de scikit-learn. No aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del tamaño del conjunto de referencia y del hardware, pero al tratarse de un dataset pequeño cabe esperar inferencia en milisegundos en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables publicados con el mismo propósito y formato.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no es un dispositivo médico y no debe usarse para diagnosticar, cribar ni decidir tratamientos.
- El dataset es pequeño y de alcance poblacional limitado; puede no generalizar a otras poblaciones, entornos clínicos o protocolos de medición.
- Riesgo de falsos negativos y falsos positivos; las predicciones pueden ser erróneas.
- El recall de 0.574 indica que se escapan aproximadamente el 43 % de los casos positivos en la partición de test.
- Naturaleza no paramétrica de KNN: el coste de inferencia crece con el número de instancias de referencia y la sensibilidad a la escala está mitigada solo por el `StandardScaler` del pipeline.
- Licencia MIT: permite uso comercial, pero las advertencias médicas del autor deben respetarse en cualquier despliegue.
- No apto para producción clínica ni para decisiones que afecten a pacientes.

## Enlaces

- Hugging Face: https://huggingface.co/hoangnam12332/pima-diabetes-knn
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
