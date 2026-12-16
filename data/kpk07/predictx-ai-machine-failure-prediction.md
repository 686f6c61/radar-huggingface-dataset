# KPK07/predictx-ai-machine-failure-prediction

## Resumen

PredictX AI es un clasificador binario basado en XGBoost que predice fallos en maquinaria industrial a partir de lecturas de sensores. Lo desarrolla Keerthi Pranavi Kodali (usuario KPK07 en Hugging Face) y se publica bajo licencia Apache 2.0. No es un modelo de lenguaje ni una red neuronal profunda: es un modelo de gradient boosting sobre caracteristicas tabulares, disenado para mantenimiento predictivo en entornos industriales.

El modelo se entrena sobre el dataset AI4I 2020 Predictive Maintenance Dataset (UCI, DOI 10.24432/C5HS5C), un conjunto sintetico con variables como temperatura del aire, temperatura de proceso, velocidad de rotacion, par motor y desgaste de herramienta. La salida es una probabilidad de fallo con un umbral de decision fijado en 0.60, orientada a soporte de decisiones de mantenimiento.

Su relevancia radica en que ejemplifica el uso de modelos tabulares ligeros y explicables (con analisis SHAP) para mantenimiento predictivo, un caso de uso industrial muy extendido donde no siempre se justifica un modelo profundo. El repositorio incluye el modelo serializado en JSON, la configuracion de caracteristicas y las metricas de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XGBoost (gradient boosted decision trees), clasificador binario |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, 8 caracteristicas de entrada) |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`predictx_xgboost.json`) |

## Arquitectura y entrenamiento

El modelo es un clasificador XGBoost afinado mediante `RandomizedSearchCV`. Recibe 8 caracteristicas: temperatura del aire (K), temperatura de proceso (K), velocidad de rotacion (rpm), par (Nm), desgaste de herramienta (min) y tres variables one-hot para el tipo de maquina (Type_H, Type_L, Type_M). La tarea es clasificacion binaria con objetivo "machine failure" (0 = sin fallo, 1 = fallo) y umbral de decision 0.60.

El flujo de entrenamiento incluye limpieza y preprocesado de datos, eliminacion de identificadores y de columnas con fuga de informacion sobre el modo de fallo, codificacion one-hot del tipo de maquina, division estratificada en train/validacion/test, comparacion entre regresion logistica, Random Forest y XGBoost, ajuste de hiperparametros, seleccion del umbral de clasificacion y explicabilidad basada en SHAP. No se documenta el numero de arboles, profundidad ni otros hiperparametros finales.

## Capacidades

- Clasificacion binaria de fallo de maquina a partir de 8 caracteristicas tabulares de sensores.
- Salida de probabilidad de fallo con umbral configurable (0.60 por defecto, definido en `feature_config.json`).
- Explicabilidad mediante SHAP, segun la metodologia descrita en la model card.
- No soporta generacion de texto, codigo, matematicas, vision, audio ni tool calling.
- No es un modelo de lenguaje: no tiene capacidades multilingues ni de razonamiento conversacional.
- No soporta agentes ni razonamiento multi-paso.

## Casos de uso

- Monitorizacion de maquinaria en planta: el modelo evalua lecturas de sensores (temperatura, par, velocidad, desgaste) y emite una probabilidad de fallo para priorizar inspecciones antes de que ocurra una averia.
- Mantenimiento preventivo programado: integrado en un pipeline de datos que recibe lecturas periodicas, permite programar revisiones cuando la probabilidad supera el umbral de 0.60.
- Analisis de causa raiz con SHAP: al ser explicable, permite identificar que variables (por ejemplo, desgaste de herramienta o par) contribuyen mas a una prediccion de fallo, util para ingenieria de mantenimiento.
- Prototipado de sistemas de alerta temprana: como modelo ligero basado en JSON, se puede desplegar en servicios ligeros o en el borde para emitir alertas en tiempo casi real.
- Evaluacion comparativa de algoritmos: sirve como referencia de un pipeline completo (limpieza, one-hot, tuning, umbral, SHAP) replicable en otros datasets tabulares industriales.
- Docencia y experimentacion en IA industrial: el repositorio incluye modelo, configuracion y metricas, lo que facilita reproducir el flujo en cursos o pruebas de concepto de mantenimiento predictivo.

## Benchmarks y rendimiento

Metricas reportadas por el autor en el conjunto de test (1.500 registros, 51 casos de fallo):

| Metrica | Valor |
|---|---:|
| Accuracy | 0.9800 |
| Precision | 0.6909 |
| Recall | 0.7451 |
| F1 Score | 0.7170 |
| PR-AUC | 0.8128 |
| ROC-AUC | 0.9748 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; es un modelo de arboles tabular que se ejecuta en CPU.
- GPU recomendadas: no requiere GPU. Funciona en CPU estandar.
- Cabe en cualquier equipo consumer: si, al ser un modelo XGBoost en JSON de tamano reducido.
- Opciones de despliegue: inferencia con la libreria XGBoost (Python), carga del JSON `predictx_xgboost.json` junto con `feature_config.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos tabulares).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Caracteristicas de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PredictX AI (este) | XGBoost binario | 8 tabulares | Apache 2.0 | Hugging Face |
| Regresion logistica (linea base del autor) | Modelo lineal | 8 tabulares | no disponible | referenciado en la model card |
| Random Forest (linea base del autor) | Ensemble de arboles | 8 tabulares | no disponible | referenciado en la model card |

La model card indica que se compararon regresion logistica, Random Forest y XGBoost, pero no se publican las metricas de las alternativas. No se dispone de otros modelos comparables con datos verificables en la informacion proporcionada.

## Limitaciones y advertencias

- El dataset de origen (AI4I 2020) es sintetico; el modelo no refleja necesariamente el comportamiento de maquinaria real.
- No ha sido validado en maquinaria industrial en produccion, segun reconoce el autor.
- Las predicciones son salidas experimentales de soporte a la decision y no sustituyen a sistemas de seguridad industrial ni a decisiones de mantenimiento profesionales.
- Precision moderada (0.6909) y recall (0.7451): con solo 51 casos positivos en test, las metricas tienen alta incertidumbre y el modelo puede generar falsos positivos y falsos negativos.
- El umbral de 0.60 esta fijado en la configuracion; cambiarlo altera el equilibrio precision/recall y debe recalibrarse segun el coste de cada error.
- Depende de que las 8 caracteristicas de entrada se proporcionen en el orden y formato esperados (incluida la codificacion one-hot del tipo de maquina).
- No es un modelo de lenguaje: no admite prompts, texto libre ni conversacion.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de origen tiene licencia CC BY 4.0 y requiere atribucion.

## Enlaces

- Hugging Face: https://huggingface.co/KPK07/predictx-ai-machine-failure-prediction
- Dataset original (UCI): https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset
- DOI del dataset: 10.24432/C5HS5C
- GitHub del autor: https://github.com/Keerthi1027
- Kaggle del autor: https://www.kaggle.com/datasets/keerthikodali7/predictx-ai-industrial-predictive-dataset
