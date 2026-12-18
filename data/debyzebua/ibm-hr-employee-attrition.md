# debyzebua/ibm-hr-employee-attrition

## Resumen

`debyzebua/ibm-hr-employee-attrition` es un clasificador binario tabular publicado en Hugging Face por el usuario debyzebua. Su objetivo es predecir la rotación de empleados (attrition) a partir de 31 variables demográficas y laborales del conocido dataset IBM HR Analytics Employee Attrition & Performance. No es un modelo de lenguaje: se serializa en formato joblib y se ejecuta con scikit-learn 1.6.1.

El modelo se entrenó sobre las 1470 filas del dataset de Kaggle y reporta métricas perfectas (accuracy, precision, recall y F1 de 1.0000) en el conjunto de prueba, lo que constituye una señal de alerta clara de sobreajuste o fuga de datos. El repositorio ocupa 0.0 GB, no tiene descargas ni likes, y la model card está redactada en indonesio.

Su relevancia es limitada: sirve como ejemplo didáctico de pipeline de clasificación tabular, pero no es apto para producción sin una revalidación exhaustiva y sin corregir la fuga de información que sugiere el resultado perfecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador tabular de scikit-learn, tipo concreto no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (etiqueta del repo); los datos son numéricos y categóricos en inglés |
| Licencia | MIT |
| Formato de pesos | joblib (serialización de scikit-learn) |

## Arquitectura y entrenamiento

No se especifica el algoritmo concreto (regresión logística, random forest, gradient boosting, etc.) ni los hiperparámetros. La model card solo indica que se trata de una clasificación binaria sobre la variable objetivo `Attrition` (Yes/No) y que se usó scikit-learn 1.6.1. El dataset de entrenamiento es el IBM HR Analytics Employee Attrition & Performance, con 1470 filas y 31 características de entrada.

No se documenta el proceso de partición train/test, validación cruzada, ni técnicas de preprocesado (codificación de categóricas, escalado, tratamiento de desbalance). Tampoco hay información sobre calibración de probabilidades ni sobre selección de umbral. La aparición de `AttritionBin` como feature de entrada, junto con la variable objetivo `Attrition`, sugiere una posible fuga de datos que explicaría las métricas perfectas reportadas.

## Capacidades

- Clasificación binaria tabular: predice si un empleado abandonará la empresa (Yes) o permanecerá (No).
- Procesamiento de 31 características mixtas (numéricas y categóricas) relacionadas con demografía, salario, satisfacción, antigüedad y condiciones laborales.
- Inferencia local mediante joblib y scikit-learn, sin necesidad de GPU.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües en sentido estricto: los valores categóricos del dataset están en inglés.

## Casos de uso

- Análisis exploratorio de rotación en RRHH: el modelo puede usarse como punto de partida para identificar qué variables correlacionan con el abandono, siempre que se audite antes la fuga de datos.
- Prototipado docente: sirve para ilustrar un flujo completo de clasificación tabular con scikit-learn, joblib y Hugging Face Hub en cursos de machine learning.
- Pruebas de integración de pipelines: útil para validar que un sistema de inferencia batch puede cargar un artefacto joblib desde el Hub y devolver predicciones.
- Reproducción de tutoriales: coincide con el dataset clásico de Kaggle, por lo que encaja en cuadernos de ejemplo sobre attrition prediction.
- Evaluación de riesgos de fuga de datos: el caso reportado de métricas perfectas lo convierte en un ejemplo útil para enseñar a detectar leakage en pipelines de clasificación.
- Base para reentrenamiento: puede servir como referencia inicial para construir un modelo de attrition más robusto con partición estratificada, validación cruzada y métricas realistas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el conjunto de prueba:

| Metrica | Valor |
|---|---|
| Accuracy | 1.0000 |
| Precision | 1.0000 |
| Recall | 1.0000 |
| F1-Score | 1.0000 |

No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la información disponible. Las métricas perfectas son sospechosas y probablemente reflejan fuga de datos o una partición inadecuada; no deben interpretarse como rendimiento real en producción.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo tabular de scikit-learn que se ejecuta en CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier CPU consumer; el repositorio ocupa 0.0 GB.
- Opciones de despliegue: carga directa con joblib en Python, o exposición mediante FastAPI, Flask o un servicio batch. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles; dependen del tamaño del clasificador subyacente y del hardware, pero para 1470 filas serían del orden de milisegundos en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de clasificación tabular de attrition publicados en Hugging Face con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Métricas perfectas (1.0000 en todas las medidas) que sugieren sobreajuste severo o fuga de datos; no son creíbles en un problema real de attrition con 1470 filas.
- La presencia de `AttritionBin` como feature de entrada, junto con la variable objetivo `Attrition`, es un indicio fuerte de leakage.
- No se documenta el algoritmo, los hiperparámetros, la partición train/test ni el preprocesado, lo que impide reproducir o auditar el entrenamiento.
- El dataset IBM HR es sintético y pequeño (1470 filas), por lo que el modelo no generaliza a plantillas reales de empresa.
- Sesgos potenciales derivados de variables sensibles incluidas como features (Gender, MaritalStatus, Age), con implicaciones legales y éticas en decisiones de RRHH.
- Licencia MIT permite uso comercial, pero el modelo no está validado para producción y su uso en decisiones de despido o retención conlleva riesgo legal y ético.
- La model card está en indonesio y la etiqueta de idioma del repo es `id`, lo que puede dificultar su integración en equipos hispanohablantes o angloparlantes.
- Repositorio sin descargas ni likes; no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debyzebua/ibm-hr-employee-attrition
- Dataset original en Kaggle: https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset
