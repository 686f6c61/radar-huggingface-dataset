# amazon/chronos-3-synth-tiny

## Resumen

Chronos-3-Synth (Tiny) es un modelo fundacional de prediccion de series temporales desarrollado por Amazon, distribuido bajo el identificador `amazon/chronos-3-synth-tiny`. Se trata de una variante del modelo Chronos-3 (Tiny) que ha sido entrenada exclusivamente con datos sinteticos, sin emplear ningun conjunto de datos del mundo real. Resuelve el problema del forecasting probabilistico y puntual sobre series temporales arbitrarias mediante un unico modelo preentrenado, eliminando la necesidad de entrenar modelos especificos por serie.

El modelo cuenta con aproximadamente 24,7 millones de parametros (24.742.254 segun los metadatos del Hub) y se distribuye en formato safetensors a traves de la libreria `chronos-forecasting`. Su relevancia radica en que demuestra que un modelo entrenado solo con datos sinteticos puede igualar casi exactamente el rendimiento de su equivalente entrenado con datos reales y sinteticos: la diferencia media en skill probabilistico frente a Chronos-3 (Tiny) es de solo 0,3 a 0,4 puntos porcentuales en los tres benchmarks evaluados (fev-bench, GIFT-Eval y TIME). Esto lo convierte en una alternativa interesante para entornos con restricciones de datos o para estudiar el impacto de datos sinteticos en modelos de series temporales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo fundacional de series temporales, libreria `chronos-forecasting`) |
| Parametros totales | 24.742.254 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico, no textual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo; unicamente indica que pertenece a la familia Chronos-3 y que se usa a traves de la libreria `chronos-forecasting`. No se especifica si emplea un transformer, un modelo basado en patches de series temporales u otra variante, ni se documenta la longitud de contexto ni el mecanismo de tokenizacion de series.

El aspecto diferencial de esta variante es el regimen de entrenamiento: a diferencia de `amazon/chronos-3-tiny`, que se entreno con datos reales y sinteticos combinados, `chronos-3-synth-tiny` se entreno unicamente con datos sinteticos. No se proporcionan en la informacion disponible el numero de tokens, la composicion del dataset sintetico, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco habituales en forecasting). La comparativa publicada muestra que la perdida de rendimiento por prescindir de datos reales es marginal (entre 0,3 y 0,4 puntos de skill probabilistico en el tamano tiny), lo que sugiere que el pipeline de generacion de datos sinteticos de Amazon captura gran parte de la estructura relevante de las series temporales.

## Capacidades

- Prediccion probabilistica de series temporales (forecasting con intervalos de confianza), evaluada mediante SQL en fev-bench y WQL en GIFT-Eval y TIME.
- Prediccion puntual de series temporales, evaluada mediante MASE en los tres benchmarks.
- Modelo fundacional preentrenado: no requiere entrenamiento especifico por serie, se aplica directamente sobre series nuevas.
- Uso mediante la libreria `chronos-forecasting` con la pipeline `time-series-forecasting` del Hub.
- No dispone de capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo puramente numerico orientado a series temporales.
- No se documentan capacidades multilingues ni modos especiales (thinking, audio, etc.).

## Casos de uso

- Prediccion de demanda y ventas: el modelo puede generar pronosticos probabilisticos sobre series historicas de ventas por producto o tienda, aportando intervalos de confianza utiles para planificacion de inventario y aprovisionamiento.
- Monitorizacion de infraestructura: forecasting de metricas como uso de CPU, memoria, latencia o trafico de red para anticipar saturaciones y disparar alertas proactivas antes de que se produzcan incidentes.
- Planificacion energetica: prediccion de consumo electrico o generacion renovable (solar, eolica) a partir de series historicas, con distribuciones de probabilidad que permiten dimensionar reservas y baterias.
- Deteccion temprana de anomalias: al comparar las observaciones reales con las bandas de prediccion del modelo, las desviaciones significativas senalan comportamientos anomalos en series de sensores o telemetria.
- Finanzas y prevision de ingresos: generacion de escenarios probabilisticos sobre series de ingresos, cobros o indicadores economicos para analisis de riesgo y presupuestos.
- Investigacion sobre datos sinteticos: al estar entrenado solo con datos sinteticos, sirve como referencia controlada para estudiar la transferencia de datos sinteticos a dominios reales de series temporales, comparando su rendimiento frente a Chronos-3 (Tiny).
- Forecasting en entornos con datos escasos o sensibles: al no depender de datos reales en su entrenamiento, es adecuado para casos donde la disponibilidad o la privacidad de series historicas reales limita el uso de modelos entrenados con datos del mundo real.

## Benchmarks y rendimiento

Skill probabilistico en % relativo a la linea base Seasonal Naive (mayor es mejor). SQL en fev-bench, WQL en GIFT-Eval y TIME.

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-tiny` | 49.6 | 53.5 | 45.5 |
| `chronos-3-tiny` | 49.9 | 53.9 | 45.9 |
| Delta (synth - real) | -0.3 | -0.4 | -0.4 |

Skill probabilistico de todos los tamanos synth y delta frente a Chronos-3 del mismo tamano:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 52.2 (-1.3) | 56.3 (-0.7) | 47.6 (-0.7) |
| `chronos-3-synth-base` | 51.9 (-1.2) | 56.1 (-0.4) | 47.4 (-0.7) |
| `chronos-3-synth-small` | 51.4 (-1.2) | 55.4 (-0.5) | 47.5 (-0.3) |
| `chronos-3-synth-mini` | 50.2 (-1.0) | 54.3 (-0.7) | 46.4 (-0.5) |
| `chronos-3-synth-tiny` | 49.6 (-0.3) | 53.5 (-0.4) | 45.5 (-0.4) |

Skill de prediccion puntual (MASE, %), todos los tamanos:

| Modelo | fev-bench | GIFT-Eval | TIME |
|---|---|---|---|
| `chronos-3-synth-large` | 41.5 (-1.5) | 35.3 (-1.0) | 37.9 (-0.5) |
| `chronos-3-synth-base` | 41.2 (-1.4) | 35.3 (-0.3) | 37.6 (-0.5) |
| `chronos-3-synth-small` | 40.7 (-1.2) | 34.4 (-0.5) | 37.5 (-0.2) |
| `chronos-3-synth-mini` | 39.3 (-1.0) | 32.7 (-0.8) | 36.5 (-0.2) |
| `chronos-3-synth-tiny` | 38.6 (-0.2) | 31.7 (-0.6) | 35.4 (-0.2) |

## Requisitos de hardware

- VRAM estimada para inferencia: con 24,7 millones de parametros, el modelo ocupa aproximadamente 100 MB en precision completa (fp32) y unos 50 MB en fp16/bf16, sin contar buffers de activaciones. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU para series individuales o lotes pequenos. Para inferencia por lotes a gran escala se recomienda cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) o GPUs de datacenter (A100, H100) si se procesan muchos lotes en paralelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: la libreria oficial es `chronos-forecasting`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrenamiento | fev-bench (SQL) | GIFT-Eval (WQL) | TIME (WQL) | Licencia |
|---|---|---|---|---|---|---|
| `chronos-3-synth-tiny` | 24,7 M | Solo sintetico | 49.6 | 53.5 | 45.5 | Apache 2.0 |
| `chronos-3-tiny` | no disponible | Real + sintetico | 49.9 | 53.9 | 45.9 | Apache 2.0 |
| `chronos-3-synth-mini` | no disponible | Solo sintetico | 50.2 | 54.3 | 46.4 | Apache 2.0 |
| `chronos-3-synth-small` | no disponible | Solo sintetico | 51.4 | 55.4 | 47.5 | Apache 2.0 |

La comparativa natural es con el resto de la familia Chronos-3: el modelo synth-tiny rinde practicamente igual que chronos-3-tiny (diferencias de 0,3-0,4 puntos) y queda por debajo de los tamanos superiores de la familia synth, como era de esperar por su menor numero de parametros. No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, TimesFM, Moirai o Lag-Llama).

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse solo con datos sinteticos, el modelo puede no reflejar patrones, estacionalidades o regimenes presentes unicamente en datos reales; la model card no documenta sesgos especificos.
- Riesgo de alucinacion: no aplica en el sentido textual, pero si existe riesgo de pronosticos poco fiables en series cuya distribucion se aleje de la cubierta por el generador sintetico.
- Limitaciones de contexto o idioma: no se documenta la longitud maxima de serie soportada ni el tratamiento de series multivariantes; al ser un modelo numerico, la cuestion de idiomas no aplica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y sin garantia; conviene revisar las obligaciones de la licencia en despliegues de producto.
- Caveats para produccion: el modelo es un componente de forecasting y no sustituye la validacion con datos reales del dominio; la evaluacion publicada se limita a tres benchmarks (fev-bench, GIFT-Eval, TIME) y no cubre todos los dominios posibles. No se documentan requisitos de version de la libreria `chronos-forecasting` ni el formato exacto de entrada/salida en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amazon/chronos-3-synth-tiny
- Modelo de referencia Chronos-3 (Tiny): https://huggingface.co/amazon/chronos-3-tiny
- Coleccion Chronos-3: https://huggingface.co/collections/amazon/chronos-3-models
- Libreria chronos-forecasting: no disponible en la informacion proporcionada
- Paper, blog o demo oficiales: no disponibles en la informacion proporcionada
