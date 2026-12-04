# Aminnamak/gaming-addiction-multitask

## Resumen

El modelo `gaming-addiction-multitask` es una red neuronal de tipo perceptron multicapa (MLP) implementada en PyTorch, publicada por el usuario Aminnamak en Hugging Face. Se trata de un modelo tabular de pequeno tamano (22.726 parametros totales) disenado para resolver tres tareas simultaneas sobre datos de jugadores: prediccion de una puntuacion de adiccion al gaming (regresion), clasificacion binaria de adiccion (umbral en 50) y clasificacion de severidad en cuatro niveles (None, Mild, Moderate, Severe).

El modelo emplea una arquitectura multi-tarea con un tronco compartido y tres cabezas de salida especializadas, entrenada sobre un conjunto de datos de tan solo 250 filas (`gaming_addiction.csv`) con una division 70/15/15 para entrenamiento, validacion y prueba. La relevancia de esta publicacion es limitada: se trata de un experimento academico o de demostracion, no de un modelo de produccion, y el propio autor advierte que los datos parecen sinteticos y que no debe usarse para decisiones clinicas.

No es un modelo de lenguaje ni un transformer generativo; es un clasificador/regresor tabular de proposito muy especifico. Su interes practico es principalmente como ejemplo de implementacion multi-tarea con preprocesamiento integrado (joblib) y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP en PyTorch con tronco compartido y tres cabezas (multi-task) |
| Parametros totales | 22.726 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | safetensors; preprocesador en joblib |

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa (MLP) con un tronco comun que alimenta tres cabezas de salida independientes. La cabeza de regresion predice `addiction_score` optimizando error cuadratico medio (MSE); la cabeza binaria clasifica `addiction_binary` (puntuacion >= 50) con BCEWithLogits; y la cabeza de severidad resuelve una clasificacion de cuatro clases (None, Mild, Moderate, Severe). El preprocesamiento de caracteristicas se realiza con un pipeline de scikit-learn serializado en `preprocessor.joblib`, que incluye las listas de caracteristicas, nombres de etiquetas y el escalado del objetivo.

El entrenamiento se realizo sobre 250 filas con division 70/15/15, lo que deja un conjunto de prueba de 38 muestras. El autor indica que los datos parecen sinteticos y que excluyo deliberadamente las variables `burnout_probability`, `mental_health_risk_score` y `churn_probability` de las entradas para evitar fuga de informacion (leakage). No se documenta el numero de tokens (no aplica), la composicion del dataset mas alla del CSV citado, ni el uso de RLHF/DPO (no aplica a un modelo tabular). No se describe ninguna innovacion tecnica destacable mas alla del diseno multi-tarea con tronco compartido.

## Capacidades

- Regresion de una puntuacion continua de adiccion al gaming (`addiction_score`).
- Clasificacion binaria de adiccion con umbral en 50 (`addiction_binary`).
- Clasificacion de severidad en cuatro clases (`addiction_severity`).
- Procesamiento de datos tabulares estructurados con un preprocesador scikit-learn integrado.
- Entrenamiento e inferencia reproducibles mediante los scripts `train.py` y `predict.py`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de pipelines multi-tarea: sirve como plantilla para implementar un tronco compartido con varias cabezas en PyTorch y evaluar el diseno antes de escalar a datos reales.
- Docencia y experimentacion: util para demostrar el flujo completo de preprocesamiento con scikit-learn, serializacion en joblib, pesos en safetensors y evaluacion con metricas de regresion y clasificacion.
- Analisis exploratorio de datos de jugadores: permite obtener una primera senal sobre puntuaciones de adiccion en un CSV con las mismas columnas de caracteristicas, siempre con caracter ilustrativo.
- Pruebas de integracion de modelos tabulares: adecuado para validar el pipeline de carga (`model.safetensors` + `config.json` + `preprocessor.joblib`) en un entorno de despliegue.
- Benchmarking interno de tecnicas de regularizacion y leakage: el propio autor documenta la exclusion de variables para evitar fuga, lo que sirve de referencia metodologica.
- Generacion de datos de ejemplo para pruebas de interfaz: al ser un modelo diminuto (22.726 parametros), puede ejecutarse en cualquier maquina sin GPU para generar salidas de prueba en demos de UI.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (n = 38), segun la model card:

| Cabeza | Metrica | Valor |
|---|---|---|
| addiction_score | R² | 0.87 |
| addiction_score | MAE | 3.81 |
| addiction_binary | ROC-AUC | 0.972 |
| addiction_binary | F1 | 0.80 |
| addiction_severity | Accuracy | 0.763 |
| addiction_severity | Macro-F1 | 0.527 |

El autor advierte que el conjunto de prueba es muy pequeno y que las cifras son ruidosas. El Macro-F1 bajo de severidad se explica porque la clase "Severe" solo tiene 5 muestras en todo el dataset. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo (22.726 parametros) cabe en CPU y en cualquier GPU, incluso integrada.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y tambien en CPU.
- Opciones de despliegue: ejecucion directa con PyTorch (`predict.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo tabular de este tipo).
- Latencia y throughput: no disponibles; por el tamano del modelo se espera latencia de microsegundos a milisegundos en CPU, aunque no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MLP tabular multi-tarea sobre datos de adiccion al gaming) con los que establecer una comparacion de parametros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- El dataset tiene solo 250 filas; los resultados varian con la particion aleatoria y las metricas son ruidosas.
- El autor indica que los datos parecen sinteticos; el modelo no es una herramienta diagnostica y no debe usarse para decisiones clinicas.
- La clase "Severe" cuenta con solo 5 muestras, lo que degrada el Macro-F1 de severidad (0.527).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de predicciones poco fiables fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: no aplica (modelo tabular sin texto).
- Restricciones de licencia: licencia MIT, permite uso comercial y modificacion con atribucion; aun asi, el uso clinico o diagnostico queda desaconsejado por el propio autor.
- Para produccion: no se documentan procesos de validacion externa, calibracion ni monitorizacion de deriva; el modelo no deberia desplegarse en entornos reales sin reentrenamiento con datos representativos y validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Aminnamak/gaming-addiction-multitask
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
