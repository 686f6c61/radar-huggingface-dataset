# luluuuuu13/prediksi-resign-karyawan

## Resumen

`luluuuuu13/prediksi-resign-karyawan` es un modelo de clasificación tabular basado en un árbol de decisión de scikit-learn, optimizado mediante Grid Search con validación cruzada. Lo publica el usuario `luluuuuu13` en Hugging Face y su propósito es predecir el riesgo de renuncia de empleados (employee attrition) para que los equipos de recursos humanos puedan priorizar intervenciones de retención.

El modelo se entrenó sobre el dataset público IBM HR Analytics Employee Attrition & Performance (1.470 filas, 35 columnas originales, 44 características tras one-hot encoding). No es un modelo de lenguaje ni una red neuronal: es un artefacto `.joblib` de scikit-learn que recibe 30 características tabulares (23 numéricas y 7 categóricas) y devuelve una probabilidad de renuncia.

Su relevancia es limitada y de nicho: se trata de un ejercicio académico o de portafolio con 0 descargas, sin licencia declarada y con métricas modestas (F1 de 0,4286 y ROC-AUC de 0,6956 sobre el conjunto de prueba). Resulta útil como ejemplo reproducible de pipeline de clasificación tabular, no como componente de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árbol de decisión (Decision Tree Classifier) de scikit-learn, con hiperparámetros ajustados por Grid Search CV |
| Parametros totales | no disponible (modelo no neuronal; el número de nodos del árbol no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular; entrada fija de 30 características) |
| Tipos de cuantizacion | no aplica (artefacto `.joblib` de scikit-learn) |
| Idiomas soportados | indonesio (`id`); las características categóricas están en inglés (p. ej. `BusinessTravel`, `Department`, `JobRole`) |
| Licencia | no disponible |
| Formato de pesos | `.joblib` (requiere `scikit-learn==1.6.1`) |

## Arquitectura y entrenamiento

El modelo es un `DecisionTreeClassifier` de scikit-learn entrenado sobre el dataset IBM HR Analytics Employee Attrition & Performance, disponible en Kaggle. El conjunto original contiene 1.470 registros de empleados con 35 columnas; tras eliminar columnas constantes y aplicar one-hot encoding se obtuvieron 44 características. La tarea es clasificación binaria sobre la variable `Attrition` (1 = renuncia, 0 = permanece), con una distribución fuertemente desbalanceada: 83,9 % permanece frente a un 16,1 % que renuncia.

Los hiperparámetros del árbol se seleccionaron mediante Grid Search con validación cruzada. No se especifican en la model card los valores finales de profundidad máxima, criterio de impureza, `min_samples_split` ni el número de pliegues usados. Tampoco se documenta ninguna técnica de balanceo de clases (como `class_weight`, sobremuestreo o submuestreo), pese a que la evaluación se centra en F1 y recall precisamente por el desbalance. El modelo se distribuye junto a dos artefactos auxiliares: `feature_names.joblib` (lista ordenada de las 44 columnas esperadas) y `metadata.joblib` (incluye la lista `kolom_kategorikal`).

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de renuncia de un empleado a partir de 30 características de entrada.
- Salida probabilística mediante `predict_proba`, lo que permite ordenar empleados por riesgo y construir una lista de priorización.
- Manejo de variables numéricas y categóricas: las categóricas se codifican como variables dummy con el prefijo `NombreColumna_Valor` (p. ej. `Department_Sales`).
- Características de entrada: 23 numéricas (`Age`, `MonthlyIncome`, `JobSatisfaction`, `OverTime`-adyacentes, `YearsAtCompany`, etc.) y 7 categóricas (`BusinessTravel`, `Department`, `EducationField`, `Gender`, `JobRole`, `MaritalStatus`, `OverTime`).
- No soporta generación de texto, razonamiento, código, visión, audio, tool calling ni agentes.
- No tiene modo de razonamiento ni etiquetas think.
- Multilingüismo: no aplica; las etiquetas categóricas están en inglés y la documentación en indonesio.

## Casos de uso

- Priorización de intervenciones de retención en RRHH: el modelo devuelve una probabilidad de renuncia por empleado, lo que permite ordenar la plantilla y dirigir las entrevistas de retención (`stay interviews`) hacia los casos de mayor riesgo. Es adecuado porque su recall del 63,83 % captura la mayoría de los casos positivos, aunque genera falsos positivos.
- Análisis exploratorio de factores de riesgo: al ser un árbol de decisión, se pueden inspeccionar las divisiones para identificar qué variables (horas extra, satisfacción laboral, años en el puesto) separan mejor a los empleados que renuncian.
- Prototipo educativo de pipeline tabular: sirve como ejemplo reproducible de carga de artefactos `.joblib` desde Hugging Face, construcción de un vector de características con one-hot encoding manual y obtención de probabilidades.
- Filtro preliminar en un flujo de RRHH: puede usarse como primera criba antes de una revisión humana, siempre que se acepte su precisión del 32,26 % y se documente el riesgo de alarmas falsas.
- Auditoría de sesgo en modelos de RRHH: al estar entrenado sobre un dataset público pequeño y con variables sensibles como `Gender` o `MaritalStatus`, puede emplearse para estudiar cómo un árbol de decisión aprende correlaciones espurias.
- Integración en cuadernos de análisis de datos: el formato `.joblib` y la dependencia fijada de `scikit-learn==1.6.1` facilitan su carga en entornos de ciencia de datos para comparar con otros clasificadores tabulares.

## Benchmarks y rendimiento

Evaluación sobre el 20 % de los datos de prueba (294 muestras), según la model card:

| Metrica | Valor |
|---|---|
| F1-Score | 0,4286 |
| Recall | 0,6383 |
| Precision | 0,3226 |
| Accuracy | 0,7279 |
| ROC-AUC | 0,6956 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; es un árbol de decisión de scikit-learn que se ejecuta en CPU y ocupa unos pocos kilobytes en memoria.
- GPU: no requiere GPU. Funciona en cualquier CPU.
- Consumer GPU: no aplica; no necesita aceleración por hardware.
- Despliegue: carga directa con `joblib.load` en Python, con la restricción de `scikit-learn==1.6.1`. No es compatible con vLLM, llama.cpp, Ollama ni TGI, que son servidores de inferencia para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; para un árbol de decisión de este tamaño se espera inferencia en microsegundos por muestra, pero no hay mediciones publicadas.
- Almacenamiento: el repositorio ocupa 0,0 GB según Hugging Face (artefactos muy pequeños).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa de la misma tarea (predicción de attrition sobre el dataset IBM HR Analytics), cabría comparar con otros clasificadores tabulares (regresión logística, Random Forest, Gradient Boosting), pero no se han aportado métricas de esos modelos en la información disponible.

## Limitaciones y advertencias

- Rendimiento modesto: F1 de 0,4286, precision de 0,3226 y ROC-AUC de 0,6956. Un 36,2 % de los casos reales de renuncia no se detectan (recall del 63,83 %) y cerca de dos tercios de las alertas son falsos positivos.
- Sesgo y validez externa: el modelo solo es válido para perfiles y estructuras organizativas similares al dataset IBM HR Analytics; debe reentrenarse para otras empresas o contextos de mercado laboral.
- Correlación no implica causalidad: las relaciones aprendidas (horas extra, salario, satisfacción) son asociativas y no deben interpretarse como causas directas de la renuncia.
- Variables sensibles: el modelo usa `Gender`, `MaritalStatus` y `Age` como características, lo que puede introducir sesgos discriminatorios en decisiones de RRHH.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin marco legal claro.
- Dependencia de versión: requiere `scikit-learn==1.6.1`; otras versiones pueden no deserializar correctamente el archivo `.joblib`.
- Documentación en indonesio y modelo orientado a un caso de uso muy específico; no es un modelo de propósito general.
- No debe usarse como decisión final de despido, contratación o evaluación: la propia model card recomienda emplearlo solo como herramienta de criba previa con revisión humana.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/luluuuuu13/prediksi-resign-karyawan)
- [Dataset IBM HR Analytics Employee Attrition & Performance en Kaggle](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
