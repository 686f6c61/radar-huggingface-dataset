# Dumi2025/hdfs-line-anomaly-roberta-base-lr2e-5

## Resumen

El modelo `hdfs-line-anomaly-roberta-base-lr2e-5` es un clasificador de texto binario obtenido mediante ajuste fino completo de `FacebookAI/roberta-base` sobre el conjunto de datos LogHub HDFS_v1. Lo desarrolla el usuario Dumi2025 y su propósito es detectar anomalías a nivel de línea de log en trazas del sistema de ficheros distribuido HDFS de Hadoop. La innovación principal no está en la arquitectura, sino en la formulación de la entrada: cada línea de log se empareja con un resumen del bloque al que pertenece, de modo que el modelo dispone de contexto agregado para decidir si la línea es normal o anómala.

Con 124.647.170 parámetros y un repositorio de 0,5 GB en formato safetensors, es un modelo compacto que puede ejecutarse en hardware de consumo. La relevancia práctica es notable: según la model card, el modelo alcanza un F1 de anomalía de 0,9597 con contexto de bloque, frente a 0,0493 cuando se evalúa la línea de forma aislada, lo que demuestra que el contexto es imprescindible para esta tarea.

El modelo se publica bajo la etiqueta `text-classification` y está pensado como componente de un pipeline de monitorización de logs, no como un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base), clasificación binaria de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de RoBERTa base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrada esperada en inglés técnico de logs HDFS) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | FacebookAI/roberta-base |
| Tarea | Clasificación binaria: 0 = Normal, 1 = Anomalía |
| Umbral de decisión | 0,5000 (`anomaly_threshold` en config.json) |
| Tamaño del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de RoBERTa base, un transformer encoder con 12 capas y aproximadamente 125 millones de parámetros. La entrada es un par de secuencias `(línea de log, resumen del bloque)`. Antes del entrenamiento se aplica una normalización que sustituye identificadores de bloque por `BLK`, direcciones IP por `IP` y números largos por `N`. El resumen del bloque enumera cada mensaje distinto del bloque una sola vez junto con su recuento, con el formato `3x mensaje ; ...`. La etiqueta asignada a cada línea es la etiqueta oficial de bloque del dataset HDFS_v1, heredada por todas las líneas de ese bloque.

Los datos de entrenamiento proceden de LogHub HDFS_v1 (DOI 10.5281/zenodo.8196385), con 20.000 bloques muestreados. El ajuste fino se realizó durante 2,0 épocas, con tamaño de lote 16, tasa de aprendizaje 2e-5 y precisión bf16, en una NVIDIA RTX PRO 4500 Blackwell sobre RunPod (ejecución `roberta-hdfs-linectx-42`, 12 de noviembre de 2026). No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación, ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación binaria de líneas de log HDFS en normal o anómala, con salida de probabilidad.
- Aprovechamiento de contexto de bloque: la comparación con la línea aislada muestra que el modelo depende del resumen del bloque para discriminar anomalías.
- Normalización de entidades volátiles (IDs de bloque, IPs, números) para reducir el sobreajuste a valores concretos.
- Procesamiento de pares de secuencias (sentence pair) propio de la cabeza de clasificación de RoBERTa.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No es un modelo generativo: no produce texto libre.
- Capacidades multilingües no documentadas; el dominio es el log técnico en inglés de HDFS.

## Casos de uso

- Monitorización de clústeres Hadoop: integrar el modelo en un colector de logs que agrupe líneas por bloque, genere el resumen y consulte al modelo para marcar líneas sospechosas antes de que escalen a fallos de nodo.
- Alertado temprano en pipelines de datos: clasificar en tiempo casi real las líneas de log de tareas de escritura y lectura de HDFS, usando el umbral de 0,5 configurado, para disparar alertas cuando la probabilidad de anomalía supera el umbral.
- Triaje de incidentes: priorizar qué bloques de un volcado de logs merecen revisión humana, ordenando por probabilidad de anomalía y reduciendo el volumen de líneas a inspeccionar.
- Enriquecimiento de sistemas de observabilidad: usar la salida del clasificador como señal adicional en plataformas tipo ELK o Grafana Loki, con el resumen de bloque como campo derivado.
- Detección de regresiones tras cambios de configuración: ejecutar el modelo sobre lotes históricos de logs antes y después de un despliegue para comparar tasas de anomalía por bloque.
- Investigación en detección de anomalías en logs: servir como línea base reproducible (semilla y run documentados) para comparar formulaciones de entrada, como línea aislada frente a contexto de bloque.
- Filtrado previo en pipelines de análisis forense: descartar líneas normales con alta confianza y conservar las anómalas para análisis posterior con modelos más costosos.

## Benchmarks y rendimiento

Resultados de validación cruzada de 5 pliegues por bloque, a nivel de línea de log, con umbral de decisión 0,5 (datos de la model card):

| Metrica | Con contexto de bloque | Linea aislada |
|---|---|---|
| f1_anomaly | 0,9597 | 0,0493 |
| precision_anomaly | 0,9282 | 0,0253 |
| recall_anomaly | 0,9934 | 0,9805 |
| roc_auc | 0,9965 | 0,5297 |
| F1 IC 95 % (bootstrap por bloque) | [0,9316, 0,9792] | no disponible |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos más memoria de activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- VRAM estimada en bf16/fp16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se realizó en una NVIDIA RTX PRO 4500 Blackwell, pero la inferencia es viable en RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU de consumo y también en CPU para inferencia por lotes con latencia aceptable.
- Opciones de despliegue: `transformers` con PyTorch, TorchServe, ONNX Runtime, o servidores de inferencia como TGI y vLLM (este último con soporte limitado para modelos encoder de clasificación).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hdfs-line-anomaly-roberta-base-lr2e-5 | 124.647.170 | no disponible | Clasificación binaria de líneas de log HDFS | no disponible | Hugging Face |
| FacebookAI/roberta-base | 124.645.121 (aprox.) | 512 tokens | Modelo base encoder, sin cabeza de clasificación | MIT (según el modelo base) | Hugging Face |
| Modelos especializados en detección de anomalías de logs (LogBERT, DeepLog) | no disponible | no disponible | Detección de anomalías en secuencias de log | no disponible | Repositorios académicos |

La comparación con alternativas especializadas no puede completarse con datos verificables en la información disponible; se indica como no disponible.

## Limitaciones y advertencias

- El modelo depende críticamente del resumen de bloque: sin él, el F1 de anomalía cae a 0,0493, por lo que un pipeline que no construya correctamente el resumen producirá resultados inútiles.
- La etiqueta de anomalía se hereda del bloque, no se anota por línea; esto puede introducir ruido en líneas individuales dentro de bloques anómalos.
- Entrenado sobre 20.000 bloques muestreados de HDFS_v1; el rendimiento en otros sistemas de logs o en versiones distintas de HDFS no está validado.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos; la precisión de anomalía es 0,9282, con margen de error en producción.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor.
- Idiomas no documentados; la entrada esperada es log técnico en inglés.
- El umbral de decisión está fijado en 0,5 en `config.json`; cambiarlo requiere recalibrar las métricas.
- No se documentan sesgos demográficos ni de otro tipo, pero el dominio es acotado y no extrapolable a texto general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Dumi2025/hdfs-line-anomaly-roberta-base-lr2e-5
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset LogHub HDFS_v1: https://doi.org/10.5281/zenodo.8196385
