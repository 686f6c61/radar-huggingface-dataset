# jalal-morsal/mechpulse_ai4i_failure_clf_v1

## Resumen

MechPulse AI4I es un proyecto de clasificación binaria orientado a mantenimiento predictivo industrial, publicado por el usuario jalal-morsal en Hugging Face bajo el identificador `jalal-morsal/mechpulse_ai4i_failure_clf_v1`. No es un modelo de lenguaje: se trata de una iniciativa de machine learning tabular que analiza datos de sensores de maquinaria (temperatura del aire, temperatura de proceso, velocidad de rotación, par y desgaste de herramienta) para anticipar fallos mecánicos. El objetivo declarado es reducir paradas no planificadas en líneas de producción.

El repositorio contiene, según la model card, un cuaderno de análisis exploratorio (EDA) sobre el dataset público AI4I 2020 Predictive Maintenance, con 10.000 registros y 14 columnas. La propia model card indica que la fase de entrenamiento final no está cerrada, por lo que el checkpoint publicado no debe considerarse un clasificador listo para producción. La relevancia actual reside en su utilidad como línea base reproducible para tareas de mantenimiento predictivo con fuerte desbalanceo de clases (3,39 % de fallos frente a 96,61 % de operación normal).

La información disponible no permite confirmar la arquitectura del modelo entrenado, el algoritmo empleado ni los hiperparámetros, ya que la model card se centra en el análisis de datos y no en el artefacto final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo tabular de clasificación binaria; algoritmo no especificado) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular de 14 columnas) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entradas numéricas y categóricas; documentación en árabe) |
| Licencia | No disponible |
| Formato de pesos | No disponible (la model card menciona `.joblib` como formato previsto para el pipeline) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del clasificador. La model card describe únicamente la fase de análisis exploratorio de datos y propone nombres de artefactos para fases posteriores (`mechpulse_ai4i_failure_pipe_v1.joblib` para el pipeline completo y `mechpulse_ai4i_failure_grid_v1` para una búsqueda con GridSearchCV), lo que sugiere el uso previsto de la librería scikit-learn, aunque no se confirma el algoritmo concreto.

Los datos de partida son el AI4I 2020 Predictive Maintenance Dataset, con 10.000 filas y 14 columnas: 3 de tipo float64, 9 de tipo int64 y 2 de tipo texto. El conjunto está desbalanceado (339 fallos, 3,39 %). La model card recomienda métricas como recall, F1 y PR-AUC, así como pesos de clase, en lugar de accuracy. También advierte de que las 418 observaciones atípicas en velocidad de rotación y las 69 en par no deben eliminarse sin criterio, porque probablemente corresponden a cargas extremas asociadas a fallos reales. No se documenta ningún proceso de entrenamiento, validación, RLHF ni ajuste fino.

## Capacidades

- Clasificación binaria de fallo de máquina (variable objetivo `Machine failure`: 0 sano, 1 fallo).
- Análisis de variables operativas: temperatura del aire (media 300,00 K), temperatura de proceso (media 310,01 K), velocidad de rotación (media 1538,78 rpm), par (media 39,99 Nm) y desgaste de herramienta (media 107,95 min).
- Identificación de submodos de fallo mediante banderas: TWF (desgaste de herramienta, 46 casos), HDF (disipación térmica, 115), PWF (potencia, 95), OSF (sobreesfuerzo, 98) y RNF (aleatorio, 19).
- Segmentación por categoría de máquina: L (6.000 unidades, 60 %), M (2.997, 29,97 %) y H (1.003, 10,03 %).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Mantenimiento predictivo en líneas de producción: el modelo se usaría para puntuar cada lectura de sensores y emitir una alerta cuando la probabilidad de fallo supere un umbral ajustado al coste de una parada no planificada. Es adecuado porque las variables de entrada coinciden con las que registran los sistemas SCADA industriales.
- Priorización de inspecciones: con 339 fallos sobre 10.000 registros, el clasificador permite ordenar las máquinas por riesgo y asignar técnicos a las de mayor probabilidad, optimizando el uso del personal de mantenimiento.
- Detección temprana de desgaste de herramienta (TWF): los 46 casos etiquetados permiten construir un módulo específico que avise antes de que el desgaste supere umbrales críticos, reduciendo paradas por cambio de herramienta no programado.
- Monitorización de disipación térmica (HDF): los 115 eventos de HDF son el submodo más frecuente y justifican un uso centrado en vigilar la diferencia entre temperatura de proceso y temperatura ambiente.
- Control de sobreesfuerzo (OSF): los 98 casos de OSF permiten integrar el modelo en un sistema de limitación de carga que reduzca el par o la velocidad cuando el riesgo estimado sea alto.
- Análisis de causa raíz en post-mortem: tras un fallo, el modelo sirve para comprobar qué variables contribuyeron más a la predicción y priorizar acciones correctivas en el plan de mantenimiento.
- Línea base para investigación en mantenimiento predictivo: al tratarse de un cuaderno reproducible sobre un dataset público de 10.000 registros y 1,1 MB, es útil como punto de partida para comparar algoritmos bajo un mismo esquema de evaluación con desbalanceo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de entrenamiento ni de validación (accuracy, recall, F1, PR-AUC o ROC-AUC), y tampoco se han encontrado comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; un clasificador tabular sobre 14 columnas ocupa del orden de kilobytes a pocos megabytes en memoria. No se dispone de cifra oficial.
- GPU recomendadas: no son necesarias. El dataset ocupa 1,1 MB en memoria, por lo que la inferencia y el reentrenamiento caben en CPU.
- Compatibilidad con GPU de consumo: sí, cualquier equipo con CPU moderna es suficiente; no se requiere GPU dedicada.
- Opciones de despliegue: no se documentan. La model card menciona `.joblib` como formato previsto, compatible con scikit-learn, pero no se especifica ningún servidor de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (clasificadores tabulares de mantenimiento predictivo sobre AI4I 2020) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio documenta la fase de EDA y no un modelo entrenado y validado; la propia model card indica que la etapa de modelado está pendiente. No debe usarse en producción sin entrenamiento y evaluación adicionales.
- Fuerte desbalanceo de clases (3,39 % de fallos): la accuracy es una métrica engañosa y el modelo puede colapsar hacia la clase mayoritaria si no se aplican pesos de clase o remuestreo.
- Las 418 observaciones atípicas en velocidad de rotación y las 69 en par no deben eliminarse sin criterio, ya que probablemente representan condiciones de carga extrema asociadas a fallos reales; un preprocesado agresivo puede degradar el recall.
- No se especifica licencia, lo que impide determinar si el uso comercial está permitido.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas, aunque al ser un modelo tabular estos conceptos no aplican en el sentido habitual.
- La documentación está redactada en árabe, lo que puede dificultar su revisión por parte de equipos no arabófonos.
- No se dispone de información sobre el algoritmo, los hiperparámetros ni el esquema de validación, por lo que la reproducibilidad no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jalal-morsal/mechpulse_ai4i_failure_clf_v1
- Dataset AI4I 2020 Predictive Maintenance: no se proporciona enlace en la información disponible.
- Paper o blog asociado: no disponible.
- Repositorio de código: no disponible.
