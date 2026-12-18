# ImVanderr/Customer-Classification

## Resumen

Customer-Classification es un modelo de clasificacion tabular multclase publicado por el usuario ImVanderr en Hugging Face. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un artefacto de scikit-learn serializado con joblib que predice la categoria de servicio de un cliente (Kategori A, B, C o D) a partir de su perfil demografico. El proyecto se enmarca en la asignatura Business Data Science (MN1135) del Programa de Estudios de Gestion de la Universitas Universal, semestre 2026/2027.

El modelo se entrena sobre el dataset publico Customer Classification (Telecust1), disponible en Kaggle, compuesto por 1.000 filas y 11 caracteristicas de entrada que, tras aplicar One-Hot Encoding, se convierten en 15 columnas. Las variables incluyen datos numericos continuos (tenure, age, income, employ) y categoricos (region, marital, ed, retire, gender, address, reside). El rendimiento reportado es modesto: accuracy de 0,37 y macro F1 de 0,3635 sobre un 20% de datos de prueba estratificados (200 filas), lo que supera el azar (0,25 para cuatro clases) pero queda lejos de un clasificador utilizable en produccion.

Su relevancia es limitada y fundamentalmente academica: sirve como ejemplo reproducible de un pipeline completo de clasificacion tabular (descarga de datos, preprocesado con escalado y One-Hot Encoding, entrenamiento y evaluacion), y como caso de estudio de las limitaciones de los modelos basados solo en demografia estatica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de clasificacion tabular de scikit-learn (algoritmo concreto no disponible) |
| Parametros totales | No disponible (no es una red neuronal; el numero de parametros depende del estimador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo tabular, no secuencial) |
| Tipos de cuantizacion | No aplica; artefactos serializados en joblib |
| Idiomas soportados | No disponible (las etiquetas de clase son Kategori A, B, C, D) |
| Licencia | MIT |
| Formato de pesos | joblib (model_customer.joblib, scaler.joblib, feature_names.joblib) |

## Arquitectura y entrenamiento

La informacion disponible no especifica que estimador de scikit-learn se utiliza (regresion logistica, arbol de decision, random forest, SVM, etc.). El pipeline incluye al menos un escalador (scaler.joblib) aplicado a las cuatro variables numericas continuas (tenure, age, income, employ) y un conjunto de nombres de caracteristicas (feature_names.joblib) que define el orden de las 15 columnas tras el One-Hot Encoding. No se documenta el proceso de seleccion de hiperparametros ni si hubo validacion cruzada.

El entrenamiento se realizo sobre el dataset Telecust1 (1.000 filas, 11 caracteristicas de entrada, variable objetivo custcat con cuatro clases). La evaluacion se hizo sobre un 20% de datos de prueba (200 filas) con estratificacion de clases. No se reporta el numero de epocas ni iteraciones (no aplica en la mayoria de estimadores clasicos), ni datos sobre tecnicas de regularizacion, balanceo de clases o ingenieria de caracteristicas adicional. Se documenta una correlacion de 0,670 entre age y employ, lo que indica multicolinealidad entre dos de las variables numericas.

## Capacidades

- Clasificacion multclase tabular en cuatro categorias de servicio (Kategori A, B, C, D).
- Prediccion de probabilidades por clase mediante predict_proba.
- Procesamiento de 11 caracteristicas de entrada (4 numericas continuas y 7 categoricas o discretas).
- Integracion con el ecosistema Python mediante joblib y huggingface_hub.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Clasificacion de clientes en una cartera academica o de demostracion: el modelo permite asignar un perfil demografico a una de las cuatro categorias de servicio usando solo 15 columnas de entrada, adecuado para practicas docentes de pipelines tabulares.
- Segmentacion exploratoria en un cuaderno de ciencia de datos: sirve para ilustrar el flujo completo de carga de artefactos desde Hugging Face, reindexado de columnas, escalado y prediccion con scikit-learn.
- Comparacion de tecnicas de preprocesado en un curso: al ser el pipeline reproducible (scaler, feature_names, modelo), permite medir el impacto de cambios en el One-Hot Encoding o en el escalado sobre las metricas macro.
- Analisis de limitaciones de modelos basados solo en demografia: el propio autor documenta que la ausencia de variables de comportamiento (gasto mensual, uso de cuota) limita la separacion entre clases, lo que lo convierte en un caso de estudio sobre la importancia de las features.
- Prueba de integracion con huggingface_hub en entornos de investigacion: permite validar el flujo de descarga de artefactos joblib desde un repositorio de Hugging Face en un entorno controlado.
- Referencia para auditoria de multicolinealidad: la correlacion de 0,670 entre age y employ sirve como ejemplo practico para discutir tecnicas de seleccion de variables o regularizacion.

## Benchmarks y rendimiento

| Metrica (macro promedio) | Valor |
|---|---|
| Accuracy | 0,37 |
| Macro F1-score | 0,3635 |
| Macro Recall | 0,3649 |
| Macro Precision | 0,371 |
| Macro ROC-AUC | 0,6746 |

Evaluado sobre el 20% de datos de prueba (200 filas) con estratificacion de clases. No se han publicado resultados de benchmarks adicionales ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU y el repositorio ocupa 0,0 GB.
- GPU recomendadas: no aplica; no requiere aceleracion por GPU.
- Cabe en cualquier equipo consumer, incluido un portatil basico, dado el tamano del dataset (1.000 filas) y de los artefactos joblib.
- Opciones de despliegue: ejecucion directa en Python con scikit-learn y joblib; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos tabulares.
- Latencia y throughput estimados: no disponibles; por la naturaleza del modelo (scikit-learn sobre 15 columnas) se espera latencia de milisegundos por prediccion en CPU, aunque no se reporta medicion.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de clasificacion tabular para el dataset Telecust1 ni alternativas publicadas por el mismo autor.

## Limitaciones y advertencias

- Accuracy limitada (~0,37): aunque supera el azar (0,25 para cuatro clases), el modelo no alcanza un nivel utilizable en produccion.
- Ausencia de datos de comportamiento: el modelo solo usa demografia estatica y no incluye variables transaccionales (gasto mensual, uso de cuota), lo que reduce la separabilidad entre clases.
- Multicolinealidad: correlacion de 0,670 entre age y employ, que puede afectar la estabilidad de los coeficientes en estimadores lineales.
- Sesgos potenciales: al entrenarse con datos demograficos (edad, ingresos, genero, region, estado civil), el modelo puede reproducir sesgos presentes en el dataset original; no se documenta analisis de equidad.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe riesgo de predicciones erroneas con alta confianza en perfiles fuera de la distribucion de entrenamiento.
- Contexto e idioma: no aplica; el modelo no procesa texto libre.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el dataset de origen en Kaggle puede tener sus propias condiciones que el autor no detalla.
- Caveat para produccion: el modelo se creo como proyecto academico y no se documenta validacion externa, calibracion de probabilidades ni monitorizacion de deriva.

## Enlaces

- Hugging Face: https://huggingface.co/ImVanderr/Customer-Classification
- Dataset de origen (Kaggle): https://www.kaggle.com/datasets/prathamtripathi/customersegmentation
