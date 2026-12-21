# Abdullah1Hizam/ai4i-predictive-maintenance-sklearn

## Resumen

`Abdullah1Hizam/ai4i-predictive-maintenance-sklearn` es un modelo de clasificación tabular basado en scikit-learn que predice la probabilidad de fallo de una máquina (Machine failure) a partir de variables operativas. Lo desarrolla el usuario Abdullah1Hizam y se distribuye como un pipeline completo serializado en formato `joblib`, entrenado sobre el conjunto de datos público AI4I 2020 Predictive Maintenance (`ai4i2020.csv`).

No es un modelo de lenguaje ni una red neuronal profunda: es un clasificador tabular clásico empaquetado dentro de un `Pipeline` de scikit-learn que integra preprocesado (`StandardScaler` + `OneHotEncoder`) y estimador en un único artefacto. Su relevancia es práctica: ofrece un ejemplo reproducible de mantenimiento predictivo con prevención explícita de fuga de datos (exclusión de identificadores y de las columnas de fallo secundarias TWF, HDF, PWF, OSF y RNF) e ingeniería de características físicas (diferencia de temperaturas y potencia calculada).

El repositorio es muy pequeño (0.0 GB reportados), no tiene descargas ni likes, y la model card está redactada principalmente en árabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador tabular de scikit-learn dentro de un `Pipeline` (preprocesado + estimador); el estimador concreto no se especifica en la información disponible |
| Parametros totales | No disponible (no es una red neuronal; el número de parámetros depende del estimador, no declarado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular; entrada de 8 características por muestra) |
| Tipos de cuantizacion | No disponible (artefacto `joblib`, no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (la model card está en árabe; el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `joblib` (`model_pipeline.joblib`) |

Características de entrada esperadas por el pipeline:

| Caracteristica | Tipo | Descripcion |
|---|---|---|
| Type | Categórica | Clase de máquina (L, M, H) |
| Air temperature [K] | Numérica | Temperatura ambiente en kelvin |
| Process temperature [K] | Numérica | Temperatura de proceso en kelvin |
| Rotational speed [rpm] | Numérica | Velocidad de rotación |
| Torque [Nm] | Numérica | Par mecánico |
| Tool wear [min] | Numérica | Desgaste de herramienta en minutos |
| Temp_diff_K | Derivada | `Process temperature [K] - Air temperature [K]` |
| Power_W | Derivada | `Torque [Nm] * (2 * pi * Rotational speed [rpm] / 60.0)` |

## Arquitectura y entrenamiento

El artefacto es un `Pipeline` de scikit-learn que encadena el preprocesado (`StandardScaler` para variables numéricas y `OneHotEncoder` para la variable categórica `Type`) con el clasificador final, todo serializado en un único archivo `model_pipeline.joblib`. El estimador concreto no se declara en la información proporcionada.

El entrenamiento se realizó sobre el dataset AI4I 2020 Predictive Maintenance. La model card destaca tres decisiones de diseño: (1) prevención de fuga de datos mediante la exclusión de los identificadores `UDI` y `Product ID` y de las columnas de fallo específicas `TWF`, `HDF`, `PWF`, `OSF` y `RNF`, que están directamente correlacionadas con la etiqueta objetivo; (2) ingeniería de características físicas con `Temp_diff_K` y `Power_W`; y (3) tratamiento del desbalanceo de clases mediante división estratificada (`stratify=y`) y pesos de clase o de muestra durante el ajuste. No se indica el número de filas, la proporción de particiones ni si hubo validación cruzada.

## Capacidades

- Clasificación binaria tabular: predice la probabilidad de fallo (`predict_proba`) y la etiqueta (`predict`) de una máquina a partir de variables operativas.
- Integración con pandas: la API de inferencia documentada recibe un `DataFrame` con las 8 columnas esperadas.
- Preprocesado incluido: escalado numérico y codificación one-hot de la variable `Type` dentro del propio pipeline, sin pasos manuales adicionales.
- Prevención de fuga de datos incorporada al diseño del conjunto de características.
- No soporta tool calling, ni razonamiento multi-paso, ni agentes, ni capacidades multilingües, ni visión, ni audio.
- No dispone de modo de razonamiento ni de generación de texto.

## Casos de uso

- Monitorización de maquinaria en planta: alimentar el pipeline con lecturas de sensores (temperatura, rpm, par, desgaste) cada ciclo de muestreo y obtener una probabilidad de fallo por máquina para priorizar inspecciones.
- Mantenimiento preventivo basado en umbral: usar `predict_proba` para fijar un umbral de alerta ajustable según el coste de una parada no planificada frente al de una revisión anticipada.
- Integración en cuadros de mando industriales: el artefacto `joblib` se carga en un servicio Python y se expone mediante una API REST para que los sistemas SCADA o MES consulten el riesgo por equipo.
- Prototipado y docencia: ejemplo reproducible de pipeline de scikit-learn con separación estratificada, pesos de clase y prevención de fuga de datos, útil como plantilla para otros problemas de clasificación tabular desbalanceada.
- Detección de deriva operativa: comparar la distribución de probabilidades predichas a lo largo del tiempo para identificar cambios en el régimen de funcionamiento de una máquina.
- Filtro previo a modelos más costosos: usar este clasificador como primera etapa para descartar máquinas con riesgo muy bajo antes de aplicar inspecciones o modelos más complejos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU y no requiere GPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo: el repositorio ocupa 0.0 GB según Hugging Face y el artefacto es un `joblib` de un pipeline de scikit-learn.
- Opciones de despliegue: carga directa con `joblib.load` en Python, servicio propio con FastAPI o Flask, o empaquetado en un contenedor Docker. No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del modelo (inferencia tabular sobre 8 características) se espera del orden de microsegundos a milisegundos por muestra en CPU, aunque no se publican mediciones.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables publicados en la misma categoría (clasificadores tabulares de mantenimiento predictivo sobre AI4I 2020) en los datos proporcionados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Abdullah1Hizam/ai4i-predictive-maintenance-sklearn | No disponible | No aplica | No disponible | MIT | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El estimador concreto, la métrica de evaluación y el rendimiento no están documentados, por lo que no es posible valorar su calidad predictiva sin evaluarlo uno mismo.
- Entrenado sobre un único dataset sintético (AI4I 2020); su generalización a datos reales de planta no está verificada.
- El pipeline espera exactamente las 8 columnas indicadas, incluidas las derivadas `Temp_diff_K` y `Power_W`; no calcula esas características internamente, por lo que el usuario debe generarlas antes de la inferencia.
- Riesgo de alucinación no aplica (no es un modelo generativo), pero sí existe riesgo de falsos positivos y falsos negativos en la predicción de fallos.
- La licencia MIT permite uso comercial y modificación, siempre que se conserve el aviso de copyright y la licencia.
- El repositorio no tiene descargas ni likes y la model card está en árabe, lo que puede dificultar su revisión por parte de equipos no arabófonos.
- No se documenta el tratamiento de valores atípicos ni de entradas fuera del rango del dataset de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abdullah1Hizam/ai4i-predictive-maintenance-sklearn
- Dataset AI4I 2020 Predictive Maintenance: no se proporciona enlace en la información disponible (referenciado en la model card como `ai4i2020.csv`)
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
