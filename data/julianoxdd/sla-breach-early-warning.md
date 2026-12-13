# julianoxdd/sla-breach-early-warning

## Resumen

`sla-breach-early-warning` es un clasificador tabular de gradiente boosting desarrollado por el usuario julianoxdd. Estima, en el momento en que un job de batch se libera, la probabilidad de que termine después de su deadline de SLA. La particularidad es que solo utiliza información disponible en el orquestador antes de que la ejecución comience, de modo que la alerta llega con todo el margen de actuación todavía disponible.

El modelo resuelve un problema clásico en plataformas de datos: las reglas estáticas de guardia (alertar cuando el retraso upstream más el p95 histórico supera el slack) generan un volumen elevado de falsos positivos. En la evaluación del autor, sobre un mes retenido con 594 incumplimientos, la regla estática dispara 1.319 alertas con una precisión del 29%, mientras que este modelo dispara 388 alertas con una precisión del 87% y detecta 337 incumplimientos por adelantado.

Se trata de un modelo pequeño (fichero de unos 3 MB) basado en `HistGradientBoostingClassifier` de scikit-learn 1.6.1, con 27 características numéricas de entrada y serializado con skops. No es un modelo de lenguaje ni un transformer: es un clasificador tabular de producción pensado para integrarse en pipelines de observabilidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting de árboles (`HistGradientBoostingClassifier` de scikit-learn 1.6.1) |
| Parametros totales | no disponible (modelo de árboles; fichero de aproximadamente 3 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada tabular de 27 características numéricas) |
| Tipos de cuantizacion | no aplica (modelo tabular; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | skops (`model.skops`); no se distribuye fichero pickle |

## Arquitectura y entrenamiento

El modelo es un `HistGradientBoostingClassifier` configurado con learning rate 0.06, 400 iteraciones, 31 hojas por árbol, mínimo de 40 muestras por hoja y regularización L2 de 1.0. La entrada son 27 características numéricas: 15 señales crudas del momento de liberación del job (hora programada, día de la semana, fin de mes, log10 de filas de entrada, ratio de volumen frente a los últimos 7 días, retraso upstream en minutos, cambio de esquema upstream, utilización de CPU del clúster, profundidad de cola, jobs concurrentes, p50 y p95 históricos de duración, ratio de duración de la ejecución previa, incumplimientos en las últimas 7 ejecuciones y slack del SLA), 4 ratios derivados (slack sobre p50, retraso sobre slack, ratio de finalización esperada y ratio de finalización con p95) y una codificación one-hot de la familia de job (ingest, transform, export, feature).

El entrenamiento se realizó sobre el dataset sintético `julianoxdd/batch-sla-runs` con una partición temporal: 70% inicial para entrenamiento, 15% siguiente para elegir el umbral operativo (80% de precisión) y 15% final (27 días, 2.920 ejecuciones) para evaluación. Los intervalos de confianza se obtuvieron mediante bootstrap que remuestrea días completos. No se documenta uso de RLHF ni de datos reales de producción; el autor indica explícitamente que el modelo se entrenó solo con datos sintéticos.

## Capacidades

- Clasificación binaria tabular: estima la probabilidad de incumplimiento de SLA de un job de batch en el momento de su liberación.
- Puntuación de riesgo calibrada: Brier score de 0.078 y ECE de 0.024 en el conjunto de test, lo que permite usar la probabilidad directamente como umbral operativo.
- Inferencia de alto rendimiento en CPU: puntúa miles de ejecuciones por segundo en un solo núcleo.
- Integración con orquestadores: consume únicamente señales disponibles antes de la ejecución (histórico, cola, retraso upstream, slack).
- Serialización segura con skops, con revisión de tipos no confiables antes de la carga.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo.

## Casos de uso

- Alerta temprana en plataformas de orquestación (Airflow, Dagster, Prefect): puntuar cada job al liberarse y emitir alertas por encima del umbral 0.664, de modo que el equipo de guardia disponga del slack completo para actuar antes del incumplimiento.
- Priorización del equipo de guardia: ordenar los jobs en riesgo por probabilidad estimada para que los operadores atiendan primero los de mayor riesgo, con una precisión del 86,9% en el punto operativo elegido.
- Detección de retrasos upstream: el modelo detecta el 89% de los incumplimientos causados por retraso upstream, lo que permite escalar al equipo propietario del sistema fuente antes de que el job falle su SLA.
- Planificación de capacidad ante picos de volumen: detecta el 65% de los incumplimientos por pico de volumen, útil para disparar autoescalado o reprogramar jobs antes de que arranquen.
- Enrutamiento de jobs a colas o clústeres alternativos: con la probabilidad de riesgo como señal, un scheduler puede mover jobs de alto riesgo a recursos con menor contención (el modelo detecta el 41% de los casos de contención de clúster).
- Sustitución de reglas estáticas de guardia: reemplazar la regla de p95 por un scorer aprendido reduce el volumen de alertas de 1.319 a 388 con el mismo presupuesto y multiplica la precisión del 29% al 87%.
- Auditoría y post-mortem: registrar la probabilidad estimada en el momento de liberación para analizar retrospectivamente qué señales precedieron a cada incumplimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Conjunto de test: 27 días, 2.920 ejecuciones, 594 incumplimientos.

| Scorer | PR AUC (IC 95%) | ROC AUC | Recall a 80% precision | Brier | ECE |
|---|---|---|---|---|---|
| Regla p95 (baseline) | 0.384 (0.355–0.416) | 0.679 | 0.054 | n/a | n/a |
| Regresión logística (baseline) | 0.804 (0.768–0.835) | 0.914 | 0.621 | 0.081 | 0.018 |
| Este modelo | 0.819 (0.781–0.850) | 0.918 | 0.643 | 0.078 | 0.024 |

En el punto operativo elegido (umbral 0.664), la precisión en test es del 86,9% y el recall del 56,7%. La ganancia de PR AUC frente a la regresión logística tiene un intervalo bootstrap emparejado por días de 0.002 a 0.026: positiva pero pequeña. Sobre cinco datasets regenerados de forma independiente, el modelo obtiene 0.826 de PR AUC con desviación estándar 0.007, frente a 0.811 (0.017) de la regresión logística y 0.442 (0.030) de la regla.

Recall por causa raíz en el punto operativo: retraso upstream 89%, pico de volumen 65%, contención de clúster 41%, data skew 15%, spot preemption 15%. El autor señala que las dos últimas son mayoritariamente invisibles antes del arranque, por lo que su bajo recall es un techo esperado y no un defecto a corregir.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta en CPU.
- GPU: no requiere GPU. Cualquier CPU moderna es suficiente.
- Cabe en cualquier entorno, incluidos contenedores de baja capacidad y funciones serverless: el fichero de modelo ocupa aproximadamente 3 MB.
- Despliegue: carga mediante `skops.io` con `huggingface_hub` para descargar el fichero; requiere `scikit-learn==1.6.1`, `skops`, `pandas`, `pyarrow` y `huggingface_hub`.
- Throughput: miles de ejecuciones puntuadas por segundo en un solo núcleo de CPU, según el autor.
- Latencia: no se publican cifras explícitas de latencia por petición; la puntuación por lotes es la vía recomendada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | PR AUC | ROC AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sla-breach-early-warning | Gradient boosting (sklearn) | 27 características tabulares | 0.819 | 0.918 | MIT | Hugging Face |
| Regresión logística (baseline del autor) | Modelo lineal | Mismas 27 características | 0.804 | 0.914 | no disponible | Referenciado en la model card |
| Regla p95 estática (baseline del autor) | Regla determinista | Retraso upstream y p95 histórico | 0.384 | 0.679 | no aplica | Referenciado en la model card |

No se dispone de comparación con otros modelos públicos de predicción de incumplimiento de SLA en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos: el umbral y las métricas absolutas no son transferibles a una plataforma real; es necesario reentrenar con el histórico propio del orquestador.
- El propio autor advierte que el modelo puntúa ejecuciones y no sustituye la monitorización en tiempo de ejecución.
- Las causas de data skew y spot preemption son prácticamente invisibles antes del arranque, con un recall del 15% en ambas.
- La ganancia frente a una regresión logística es pequeña (intervalo de 0.002 a 0.026 en PR AUC): la mayor parte del valor proviene del scoring aprendido sobre características de liberación, no de la capacidad del modelo.
- Riesgo de alucinación: no aplica (no es un modelo generativo), pero sí existe riesgo de calibración deficiente fuera de la distribución de entrenamiento.
- Sin soporte multilingüe ni de texto: no procesa lenguaje natural.
- La carga con skops requiere revisar los tipos no confiables antes de confiar en el fichero; el autor incluye `sio.get_untrusted_types` en el ejemplo de uso.
- Licencia MIT: permite uso comercial, pero no se ofrece garantía alguna sobre el rendimiento en producción.
- Sin descargas ni likes en el momento de la consulta: no hay validación independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/julianoxdd/sla-breach-early-warning
- Dataset: https://huggingface.co/datasets/julianoxdd/batch-sla-runs
- Código, entrenamiento, evaluación y tests: https://github.com/julianodutraa/sla-early-warning
- Imagen de portada: https://huggingface.co/julianoxdd/sla-breach-early-warning/resolve/main/assets/cover-en.png
- Figura de presupuesto de alertas: https://huggingface.co/julianoxdd/sla-breach-early-warning/resolve/main/assets/fig-budget.png
- Figura de resultados en test: https://huggingface.co/julianoxdd/sla-breach-early-warning/resolve/main/assets/fig-results.png
- Figura de recall por causa raíz: https://huggingface.co/julianoxdd/sla-breach-early-warning/resolve/main/assets/fig-causes.png
