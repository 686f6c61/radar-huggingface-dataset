# Droidrive/drum-next-hit

## Resumen

Droidrive/drum-next-hit es un modelo de predicción de series temporales desarrollado por Droidrive Inc. que, a partir de las últimas 64 baquetas (hits) de un baterista en formato MIDI, predice en qué instante sonará la siguiente. El modelo devuelve una estimación puntual (`time`, en segundos sobre el reloj de entrada) junto con un intervalo de cuantiles `q10`–`q90` que acota la incertidumbre. Es una herramienta orientada a la investigación musical y a sistemas de acompañamiento en tiempo real, no a generación de audio.

Se trata de un modelo propio de PyTorch, muy pequeño (94.016 parámetros según los metadatos del Hub), distribuido en `safetensors` junto con el código auxiliar `nexthit.py` necesario para la inferencia. Su relevancia práctica reside en la tarea: la predicción de eventos rítmicos con cuantificación de incertidumbre es un problema difícil donde las líneas base heurísticas (repetir el último intervalo, tender una línea de tempo, filtro de Kalman) tienen errores medianos de entre 25,8 y 46 ms, y este modelo reduce esa cifra a 18,6 ms en bateristas no vistos durante el entrenamiento.

El modelo se entrenó con el Groove MIDI Dataset de Google Magenta y se evaluó con una partición estricta por baterista: 6 músicos para construir el modelo y 4 reservados para test. Sus limitaciones son explícitas y bien documentadas por el autor, entre ellas el comportamiento ante pausas y la ausencia de predicción sobre qué batería sonará.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal propia de PyTorch (detalle interno no disponible) |
| Parametros totales | 94.016 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 hits (se leen únicamente los últimos 64; mínimo 8 hits) |
| Tipos de cuantizacion | No disponible (las especificaciones publicadas no describen variantes cuantizadas) |
| Idiomas soportados | No aplica (entrada MIDI, no texto) |
| Licencia | MIT (código y pesos); datos de entrenamiento bajo CC BY 4.0 |
| Formato de pesos | safetensors |
| Libreria | PyTorch |
| Pipeline | time-series-forecasting |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El repositorio no documenta en detalle las capas internas del modelo, más allá de indicar que se trata de una implementación personalizada en PyTorch que requiere el módulo `nexthit.py` incluido en el propio repositorio. La entrada es una secuencia de eventos percusivos ordenados cronológicamente (mínimo 8, máximo 64 leídos), donde cada evento contiene `t` (segundos, estrictamente creciente), `vel_sum` y `vel_max` (suma y máximo de las velocidades MIDI de las notas en escala 1–127), `n` (número de notas) y `classes` (nombres de clase de batería: `kick`, `snare`, `tom_high`, `tom_lowmid`, `tom_floor`, `hh_open`, `hh_closed`, `crash`, `ride`). La salida es una distribución cuantil sobre el instante del siguiente golpe.

El entrenamiento se realizó sobre el Groove MIDI Dataset de Google Magenta, 10 bateristas tocando grooves y fills sobre una batería electrónica con metrónomo. La partición se hizo por baterista y de forma estricta: 6 bateristas (641 grabaciones, 8,3 horas) para construir el modelo y 4 bateristas (drummer3, drummer5, drummer6, drummer7; 509 grabaciones, 5,3 horas, 40,8% del total de hits) reservados y abiertos una sola vez al final para el test. El autor no especifica si hubo etapas de ajuste fino, RLHF/DPO ni otras técnicas de alineación; se trata de un modelo supervisado de predicción temporal.

## Capacidades

- Predicción del instante de la siguiente baqueta a partir de una secuencia MIDI de percusión, con estimación puntual y rango de incertidumbre (`q10`, `q50`, `q90`).
- Uso de características de temporalidad, intensidad (`vel_sum`, `vel_max`) y número de notas (`n`), además del tipo de batería tocada (`classes`), a diferencia de las líneas base que solo leen los instantes.
- Ventana de contexto de 64 hits, con un mínimo de 8 events para poder predecir.
- Agrupación de notas: todas las notas de batería que comienzan dentro de 20 ms de la primera forman un único hit, cuyo instante es el de la nota inicial.
- Método puntual seleccionable mediante el campo `point` (por ejemplo `mode:30`, el instante más probable).
- No soporta tool calling, no es un modelo de lenguaje, no tiene capacidades multilingües, de visión, audio o agentes.

## Casos de uso

- Acompañamiento musical en tiempo real: el modelo predice el instante del siguiente golpe con un error mediano de 18,6 ms, lo que permite a un sistema sincronizar arreglos, iluminación o efectos con la batería sin esperar a que el evento ocurra.
- Control de retardo y latencia en directo: al disponer de un intervalo de predicción `q10`–`q90`, un sistema puede consultar la incertidumbre antes de disparar una acción (por ejemplo, trigger de sampler) y decidir si ejecutarla o esperar.
- Análisis rítmico de grabaciones MIDI: los tiempos de golpe predichos y sus errores respecto a los reales sirven para medir desviaciones de un baterista respecto a un tempo de referencia, útil en herramientas de práctica o docencia.
- Detección de microtemporización (groove): al comparar el instante real con el predicho se puede cuantificar si un golpe llega adelantado o retrasado, lo que alimenta métricas de estilo rítmico.
- Generación de líneas de batería asistidas por un DAW: el modelo puede sugerir cuándo cae el siguiente golpe dados los ya tocados, para autocompletar patrones en herramientas de composición.
- Sistemas de seguimiento de tempo en etapas de post-producción: como estimador de bajo coste en un pipeline offline que necesite resincronizar pistas percusivas con una rejilla.
- Benchmark de referencia para investigación: el modelo está publicado con una tabla de comparación frente a cinco métodos simples (repetir último gap, media de últimos k, línea de tempo, filtro de Kalman y repetir el último compás), lo que permite usarlo como punto de partida para nuevas propuestas de predicción de eventos rítmicos.

## Benchmarks y rendimiento

Resultados sobre los 4 bateristas no vistos (131.073 golpes predichos). Error = |instante predicho − instante real| del siguiente golpe.

| Método | Error mediano (ms) | Percentil 90 (ms) | Percentil 95 (ms) | 30+ ms demasiado pronto | 30+ ms demasiado tarde |
|---|---:|---:|---:|---:|---:|
| Repetir el último intervalo | 42,0 | 177,2 | 220,8 | 29,0% | 29,6% |
| Media de los últimos k intervalos | 45,3 | 121,7 | 153,8 | 30,0% | 35,4% |
| Tendencia lineal de tempo | 46,0 | 122,6 | 155,0 | 31,9% | 34,1% |
| Filtro de Kalman de tempo | 37,7 | 163,0 | 201,3 | 28,0% | 28,2% |
| Repetir el último compás (mejor método simple) | 25,8 | 160,1 | 206,1 | 20,8% | 25,7% |
| **Modelo, instante más probable (principal)** | **18,6** | **123,5** | **163,9** | **16,8%** | **20,4%** |
| Modelo, instante mediano (secundario) | 20,0 | 114,6 | 150,8 | 15,7% | 23,0% |

Mejora frente a repetir el último compás: **27,9% menor error mediano** (intervalo del 95%: 23,2% a 32,0%, obtenido por remuestreo de las 471 grabaciones con golpes a predecir, 10.000 iteraciones). El rango 10%–90% contiene el golpe real el 77,6% de las veces (el valor teórico nominal es 80%). El repositorio no publica comparaciones frente a otros modelos neuronales.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB de pesos (94.016 parámetros en `safetensors`), más el overhead del runtime de PyTorch. No es necesario GPU: el modelo cabe con holgura en CPU.
- GPU recomendadas: no aplica; cualquier GPU consumer, incluso integrada, es suficiente. No existe una GPU objetivo declarada.
- Despliegue: no se ofrecen integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo). La única vía documentada es cargar el módulo `nexthit.py` desde Python con `torch`, `numpy`, `safetensors` y `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la documentación proporcionada. El autor advierte de que la latencia real en un sistema en directo no ha sido medida.
- La ejecución directa es manual (`NextHit(folder)` + `model.predict_next(hits)`), y el paquete no publica una API de servidor ni batching.

## Comparativa con modelos similares

| Modelo / método | Enfoque | Parámetros | Error mediano (ms) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| **Droidrive/drum-next-hit** | Red neuronal PyTorch sobre hits MIDI | 94.016 | 18,6 | MIT (pesos y código) | Hugging Face |
| Repetir el último compás | Heurístico | No aplica | 25,8 | No aplica | No aplica |
| Filtro de Kalman de tempo | Estimador secuencial clásico | No aplica | 37,7 | No aplica | Implementación propia |
| Media de los últimos k intervalos | Heurístico | No aplica | 45,3 | No aplica | No aplica |

Las líneas base provienen de la sección de resultados del propio repositorio. No se conocen modelos neuronales abiertos comparables en la misma tarea publicados por terceros; por tanto, la comparativa se limita a los métodos clásicos citados por el autor.

## Limitaciones y advertencias

- La predicción se hace sobre el instante del siguiente golpe, no sobre qué batería o platillo sonará.
- Las pausas rompen el modelo: en 1.760 pausas del test (intervalo ≥ 3 veces la mediana de los 8 anteriores y ≥ 0,25 s), el modelo predijo 93,7% de las veces demasiado pronto, peor que repetir el último compás (83,5%).
- El rango 10%–90% solo contuvo el golpe real el 77,6% de las veces (por debajo del 80% nominal) y en pausas bajó al 31,2%, por lo que la incertidumbre sobrestimada en esas condiciones no debe interpretarse como calibrada.
- El 0,12% de las predicciones del conjunto de construcción (230 de 190.811) caen menos de 20 ms después del golpe anterior; en aplicación en vivo, ese golpe aún está dentro de su ventana de agrupación de 20 ms.
- La evaluación se realizó con bateristas tocando con metrónomo. Cambios amplios de tempo y rubato libre son raros en el dataset y no se han probado.
- La latencia de extremo a extremo en un montaje en vivo no fue medida, y no se han hecho pruebas de escucha.
- Edad del modelo: los pesos están entrenados sobre un corpus MIDI pequeño (10 bateristas). La generalización a otros estilos, baterías electrónicas o kits acústicos no está verificada.
- Licencia del dataset: el modelo se entrenó sobre el Groove MIDI Dataset, publicado por Google LLC bajo CC BY 4.0. La consideración de los pesos como material derivado bajo esa licencia no está resuelta, aunque el autor incluye el reconocimiento correspondiente en `NOTICE`.
- Uso comercial: los pesos y el código de este repositorio están bajo MIT; la condición de los datos de entrenamiento conviene revisarla antes de un uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Droidrive/drum-next-hit
- Código en GitHub: https://github.com/droidrive/research/tree/main/drum-next-hit
- Groove MIDI Dataset (Google Magenta), artículo: Gillick, J., Roberts, A., Engel, J., Eck, D. y Bamman, D., "Learning to Groove with Inverse Sequence Transformations", ICML 2019.
