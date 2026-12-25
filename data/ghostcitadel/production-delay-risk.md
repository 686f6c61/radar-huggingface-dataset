# ghostcitadel/production-delay-risk

## Resumen

`ghostcitadel/production-delay-risk` es un clasificador binario basado en LightGBM que estima, en el momento de liberar una orden de fabricación, si esa orden incumplirá su fecha de finalización comprometida. Lo desarrolla el usuario `ghostcitadel` y se entrena desde cero sobre datos sintéticos de fabricación del conjunto `ghostcitadel/the-last-bolt`, un entorno simulado y cerrado con planificación APS. Su propósito declarado es la investigación y la educación, no su uso en una planta real.

El modelo es tabular y de tamaños reducidos: no es una red neuronal ni un modelo generativo, sino un conjunto de árboles potenciados para clasificación binaria. Se distribuye como fichero de texto de LightGBM (`ml/delay_risk_lgbm.txt`) junto con `features.json`, que define el orden de las nueve características de entrada. La salida es la probabilidad de que una orden llegue tarde.

Su relevancia práctica radica en dos detalles metodológicos. Primero, la fecha límite operativa es el `planned_end` del APS, no la fecha prometida por el ERP, que es uniformemente holgada y solo incurre en un 0,05 % de retrasos. Segundo, la prevalencia de etiquetas positivas es muy alta (≈ 0,87), por lo que la precisión global apenas supera la de un clasificador trivial que prediga siempre "tarde"; el valor está en la ordenación de probabilidades para priorizar órdenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gradient boosting sobre árboles de decisión (LightGBM), clasificación binaria |
| Parametros totales | No disponible (modelo basado en árboles; no se publica recuento de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo tabular, sin contexto secuencial) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (sin especificaciones lingüísticas; entrada y salida tabulares) |
| Licencia | Apache-2.0 |
| Formato de pesos | Fichero de texto de LightGBM (`ml/delay_risk_lgbm.txt`) más `features.json` con la lista de características |

## Arquitectura y entrenamiento

El modelo es un clasificador binario LightGBM entrenado sobre nueve características disponibles en la fecha de liberación de la orden: `qty`, `lead_days`, `open_wip` (órdenes de fabricación abiertas en el sistema), `down_14d` (tiempo de parada acumulado de máquina en los últimos 14 días), `ontime_30d` (en realidad, la proporción de puntualidad de todas las liberaciones anteriores, no solo de 30 días), `dow` (día de la semana), `month`, `new_product_stage` y `family_code` (Urban 0, Cargo 1, Long 2, Heavy 3).

El entrenamiento usa las semillas 1 y 2 con una partición cronológica 70/15 de entrenamiento y validación dentro de cada semilla, y la semilla 3 como prueba independiente. Se excluyen las órdenes sin actividad MES (414, 371 y 384 por semilla) y las canceladas o censuradas; esas exclusiones se reportan en el JSON de métricas. La etiqueta es el incumplimiento del `planned_end` del APS. No se menciona uso de RLHF, DPO ni técnicas de ajuste posteriores, algo coherente con un modelo de boosting supervisado.

El autor documenta que el modelo realmente depende de tres variables: cantidad, día de la semana y órdenes abiertas. Esas tres por sí solas logran el mismo ROC-AUC (0,911 / 0,893 / 0,925 en las tres semillas). Detecta además un patrón relevante: toda orden liberada en sábado o domingo llega tarde, porque el plan no contempla fines de semana. Asimismo señala pequeñas fugas de información futura: `ontime_30d` cuenta órdenes anteriores aún no terminadas con su resultado posterior (≈ 3 % de los casos) y `down_14d` incluye el día de liberación. Sin esa última característica el ROC-AUC se mantiene en 0,909 / 0,890 / 0,925.

## Capacidades

- Predicción binaria de riesgo de retraso por orden de fabricación, con probabilidad asociada.
- Uso exclusivamente tabular: entrada de una fila por orden liberada y salida de una probabilidad.
- Ordenación de órdenes por riesgo para priorización operativa.
- Integración sencilla en Python mediante la librería `lightgbm` y `pandas`.
- Interpretabilidad de características mediante ganancia (las tres principales por ganancia son `open_wip`, `dow` y `qty`).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de modo de razonamiento.

## Casos de uso

- Priorización diaria de órdenes en planificación: al liberar órdenes, el modelo asigna una probabilidad de retraso y permite ordenar la cola de trabajo por riesgo, usando la ordenación y no el corte a 0,5.
- Estudio de sensibilidad al calendario: permite cuantificar el efecto de liberar órdenes en fin de semana y justificar reglas de planificación que eviten sábados y domingos.
- Investigación educativa sobre clasificación desbalanceada: la prevalencia del 87 % y la advertencia del autor sobre precisión trivial lo convierten en un caso didáctico para enseñar métricas de ranking (ROC-AUC, PR-AUC) frente a exactitud.
- Análisis de características en entornos simulados: útil para comparar qué variables aportan señal predictiva (cantidad, día de la semana, WIP abierto) frente a las que no en este conjunto sintético.
- Línea base para experimentos de modelado: los resultados publicados permiten comparar contra regresión logística (ROC-AUC 0,886) y una heurística de carga de trabajo (exactitud 0,639) en el mismo entorno.
- Prototipado de pipelines de datos tabulares: sirve de plantilla reproducible para cargar un fichero de LightGBM, leer `features.json` y ejecutar inferencia en un cuaderno o script.
- Auditoría de fugas de información: el propio modelo documenta fugas leves (`ontime_30d`, `down_14d`) y su impacto casi nulo, útil como ejemplo de revisión crítica de características temporales.

## Benchmarks y rendimiento

Datos reportados por el autor en la semilla de prueba 3 (validación cronológica entre paréntesis):

| Metrica | Valor |
|---|---|
| ROC-AUC | 0,922 (val-crono 0,850) |
| PR-AUC | 0,988 |
| Brier | 0,078 |
| Precision (umbral 0,5) | 0,886 |
| Recall (umbral 0,5) | 0,997 |
| F1 (umbral 0,5) | 0,939 |
| Exactitud (umbral 0,5) | 0,886 |
| Exactitud de "siempre tarde" | 0,875 |

| Comparativa interna | Valor |
|---|---|
| ROC-AUC solo con qty, dow y open_wip | 0,911 / 0,893 / 0,925 (semillas 1, 2 y 3) |
| ROC-AUC sin `down_14d` | 0,909 / 0,890 / 0,925 |
| Regresión logística (referencia) | ROC-AUC 0,886 |
| Heurística de carga de trabajo (referencia) | Exactitud 0,639 |
| AUC por familia de producto | 0,90–0,93 |
| AUC antes de introducción de producto nuevo | 0,946 |
| AUC después de introducción de producto nuevo | 0,902 |

El autor advierte que la calibración se degrada en la región de baja probabilidad (figura 6 de la model card).

## Requisitos de hardware

- VRAM en GPU: no aplicable; la inferencia se ejecuta en CPU con LightGBM.
- GPU recomendadas: no disponible ni relevante para este tipo de modelo.
- Modelo apto para cualquier equipo de consumo: el único requisito práctico es Python con `lightgbm` y `pandas`.
- Opciones de despliegue: librería nativa `lightgbm` en Python, carga directa del fichero de texto (`lgb.Booster(model_file=...)`); no se documentan servidores de inferencia como vLLM, TGI o Ollama, que no aplican a este formato.
- Latencia y throughput: no disponibles; por la naturaleza del modelo y el tamaño de la entrada (una fila de nueve características), la inferencia por lote es trivial en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ghostcitadel/production-delay-risk | LightGBM, clasificación tabular | No disponible | No aplica | ROC-AUC 0,922; F1 0,939 (umbral 0,5) | Apache-2.0 | Hugging Face |
| Regresión logística (referencia del autor) | Lineal, clasificación tabular | No disponible | No aplica | ROC-AUC 0,886 | No disponible | Solo resultados reportados |
| Heurística de carga de trabajo (referencia del autor) | Regla heurística | No aplica | No aplica | Exactitud 0,639 | No disponible | Solo resultados reportados |

No se dispone de comparativas con modelos públicos equivalentes de predicción de retrasos en fabricación; los únicos baselines disponibles son los publicados por el propio autor en el mismo entorno sintético.

## Limitaciones y advertencias

- La etiqueta mide adherencia al plan (`planned_end` del APS), no retraso económico real percibido por el cliente.
- El mundo simulado es cerrado: los resultados no son extrapolables a una planta real y el autor lo declara explícitamente como no apto para uso en producción industrial.
- Sesgo de prevalencia: el 87 % de las órdenes son tardías, por lo que la exactitud global del modelo (0,886) supera solo marginalmente a la de predecir "siempre tarde" (0,875). Debe usarse la ordenación de probabilidades, no el corte a 0,5.
- Calibración degradada en la región de baja probabilidad.
- Pequeñas fugas de información futura en `ontime_30d` (≈ 3 % de órdenes anteriores sin terminar contabilizadas con su resultado posterior) y en `down_14d` (incluye el día de liberación); su impacto en ROC-AUC es pequeño pero deben tenerse en cuenta.
- El modelo depende casi por completo de `qty`, `dow` y `open_wip`; las demás características aportan poca o ninguna señal.
- Las relaciones aprendidas son asociaciones predictivas, no estimaciones causales.
- Licencia Apache-2.0: permite uso comercial, pero la idoneidad del modelo está limitada por su entrenamiento en datos sintéticos.
- No se documentan idiomas, sesgos demográficos ni restricciones adicionales; el aviso del autor restringe el uso a investigación y educación.

## Enlaces

- Hugging Face: https://huggingface.co/ghostcitadel/production-delay-risk
- Dataset asociado: https://huggingface.co/datasets/ghostcitadel/the-last-bolt
