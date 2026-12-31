# cellenv/sim-evoked-baseline

## Resumen

`cellenv/sim-evoked-baseline` es un modelo de regresion tabular de muy pequeno tamano (11 parametros) desarrollado por el proyecto Cellenv para predecir la respuesta evocada de una red de electrodos: cuantos spikes dispara cada electrodo de una rejilla de 8x8 en los 100 ms posteriores a un pulso de estimulacion electrica. No es una red neuronal ni un transformer, sino un kernel espacial de 3x3 combinado con parametros de escala y desplazamiento para la tasa espontanea de la cultura. Se distribuye en formato safetensors y se ejecuta con NumPy puro, sin dependencias de frameworks de deep learning.

El modelo se ha entrenado exclusivamente sobre datos generados por un simulador (`cellenv/sim-evoked`), no sobre culturas reales de celulas u organoides. Su proposito es servir como linea base de referencia: cualquier modelo posterior que pretenda modelar respuestas evocadas en matriz de microelectrodos (MEA) debe superar sus resultados en el conjunto de prueba. Es relevante en el contexto de la investigacion sobre inteligencia de organoides porque establece una cota inferior reproducible y verificable (con el SHA-256 de los datos de entrenamiento registrado en `metrics.json`) antes de pasar a modelos mas complejos o a datos biologicos reales.

El alcance es deliberadamente acotado: una unica rejilla, una unica ventana temporal, entre 1 y 4 canales estimulados, amplitudes de 0,5 a 3 µA y anchuras de pulso de 100 a 400 µs. La licencia Apache-2.0 permite uso comercial, pero la model card advierte explicitamente de que el modelo no debe utilizarse para decidir si una estimulacion es segura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de regresion tabular con kernel espacial 3x3 (11 parametros en total) |
| Parametros totales | 11 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos NumPy/safetensors en precision nativa) |
| Idiomas soportados | Ingles (solo documentacion y API; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | numpy |
| Pipeline | tabular-regression |
| Tamano del repositorio | 0.0 GB |
| Dataset de entrenamiento | `cellenv/sim-evoked` |
| Fecha de creacion | 2026-12-25 |
| Ultima actualizacion | 2026-12-29 |
| Descargas | 88 |

## Arquitectura y entrenamiento

La arquitectura es un modelo lineal-espacial de 11 parametros: un kernel espacial 3x3 que define los spikes por nC en cada desplazamiento respecto al electrodo estimulado (incluyendo el central), mas un parametro de escala y otro de desplazamiento que transforman la tasa espontanea medida antes de estimular. El modelo predice para cada uno de los 64 electrodos el numero esperado de spikes en los 100 ms posteriores al pulso, a partir de las tasas espontaneas de la cultura y de los parametros de la estimulacion (canales, amplitud y anchura). La implementacion (`modeling.py`) requiere unicamente NumPy y safetensors.

El entrenamiento se realizo con `hf/model/train.py` del repositorio Cellenv (version 1.0.0) mediante maxima verosimilitud de Poisson con pesos no negativos; el tamano del kernel se selecciono sobre culturas de validacion. Los datos de entrenamiento son simulados: cuatro culturas de test no participaron ni en el ajuste ni en la eleccion del tamano del kernel. `metrics.json` registra los resultados y el SHA-256 de los ficheros de datos usados. La model card incluye el kernel aprendido (spikes por nC, con el electrodo estimulado en el centro): 5,14 en el centro y valores entre 1,42 y 1,77 en el entorno, frente a los 6,11 centrales y 2,14 periféricos del simulador. La discrepancia se debe a que el modelo suma las respuestas de electrodos vecinos mientras que el simulador toma la mayor, lo que produce sobreestimacion donde las respuestas se solapan y subestimacion en el resto.

## Capacidades

- Prediccion de respuestas evocadas: estima el numero esperado de spikes por electrodo en una rejilla 8x8 (64 electrodos) durante los 100 ms posteriores a un pulso.
- Soporte de estimulacion multicanal: entre 1 y 4 canales estimulados simultaneamente, con amplitudes de 0,5 a 3 µA y anchuras de 100 a 400 µs.
- Incorporacion de la tasa espontanea medida en la cultura antes de estimular.
- Ejecucion en CPU con NumPy puro, sin GPU ni frameworks de deep learning.
- API programatica minima: `EvokedModel.from_pretrained(path)` y `model.predict(baseline_hz, channels, amplitude_ua, width_us)`.
- No dispone de generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente: es un regresor tabular.
- No soporta conversacion multilingue ni procesamiento de lenguaje natural.

## Casos de uso

- Linea base de referencia en investigacion MEA: cualquier modelo nuevo (red neuronal, modelo jerarquico, etc.) que prediga respuestas evocadas debe superar la puntuacion de este modelo en `cellenv/sim-evoked`; sirve como punto de partida reproducible con metricas registradas y SHA-256 de datos.
- Validacion de pipelines de simulacion: al ejecutarse sobre datos simulados con verdad conocida, permite comprobar que el pipeline de carga, metricas y evaluacion (log-likelihood de Poisson, RMSE, share of ceiling) funciona antes de aplicar modelos mas complejos.
- Prototipado rapido de experimentos de estimulacion: permite estimar rapidamente, sin GPU, cuantos spikes esperaria cada electrodo para combinaciones de canales, amplitud y anchura en el rango soportado.
- Comparacion de estrategias de estimulacion multicanal: el modelo distingue entre respuestas separadas y solapadas (RMSE 0,192 frente a 0,285), por lo que sirve para estudiar como la superposicion espacial afecta a la prediccion.
- Docencia y reproduccion: el codigo `modeling.py` (safetensors y NumPy) y la metodologia (maxima verosimilitud de Poisson con pesos no negativos) son suficientemente simples para ilustrar el ciclo completo de ajuste y evaluacion en un proyecto de neurociencia computacional.
- Prueba de integracion en el ecosistema Cellenv: sirve para verificar la compatibilidad con el formato de datos `cellenv/sim-evoked` y con el flujo de descarga mediante `snapshot_download` antes de incorporar modelos de mayor tamano.
- Referencia de limites del simulador: al comparar el kernel aprendido con los valores del simulador (5,14 frente a 6,11 en el centro; 1,42-1,77 frente a 2,14 en el entorno) permite documentar la diferencia entre agregacion por suma y por maximo.

## Benchmarks y rendimiento

Resultados en las 4 culturas de test (no usadas en el ajuste ni en la eleccion del tamano del kernel):

| Conjunto de prueba | Trials | Share of ceiling | RMSE | RMSE ignorando el pulso |
|---|---|---|---|---|
| Todos los trials de test | 1.280 | 0,968 | 0,240 | 0,752 |
| Un canal | 320 | 0,978 | 0,098 | 0,446 |
| Varios canales, respuestas separadas | 160 | 0,986 | 0,192 | 0,902 |
| Varios canales, respuestas solapadas | 800 | 0,961 | 0,285 | 0,815 |

La metrica *share of ceiling* situa el log-likelihood de Poisson del modelo entre ignorar el pulso (0) y conocer las tasas reales del simulador (1); solo los datos simulados permiten definir ese techo. El RMSE se mide frente a los spikes esperados del simulador, excluyendo el ruido de spikes no predecible.

Kernel espacial aprendido (spikes por nC, electrodo estimulado en el centro):

| | | |
|---|---|---|
| 1,60 | 1,42 | 1,53 |
| 1,77 | 5,14 | 1,72 |
| 1,64 | 1,43 | 1,57 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo tiene 11 parametros y se ejecuta en NumPy, por lo que no requiere GPU ni memoria de video reseñable.
- CPU: cualquier CPU moderna es suficiente; la inferencia consiste en operaciones elementales sobre un vector de 64 tasas espontaneas y un kernel 3x3.
- GPU recomendadas: no aplica; no hay requisito de GPU (A100, H100 o RTX 4090 no aportan ventaja).
- Compatibilidad con GPU de consumo: si, en cualquier GPU (o incluso sin GPU); el cuello de botella sera la carga de Python y safetensors, no el calculo.
- Opciones de despliegue: ejecucion directa con Python, NumPy y safetensors mediante `huggingface_hub.snapshot_download` y el modulo `modeling.py` incluido en el repositorio. No esta pensado para vLLM, llama.cpp, Ollama ni TGI, que son servidores de modelos de lenguaje.
- Latencia y throughput estimados: no disponible; por la naturaleza del modelo (11 parametros en NumPy) la latencia sera del orden de microsegundos a milisegundos por prediccion, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `cellenv/sim-evoked-baseline` | Regresion tabular con kernel 3x3 | 11 | No aplica | Share of ceiling 0,968; RMSE 0,240 (test) | Apache-2.0 | Hugging Face |
| Ignorar el pulso (referencia 0) | Prediccion nula de efecto | 0 | No aplica | Share of ceiling 0 | No aplica | No aplica |
| Simulador Cellenv (techo 1) | Modelo generativo del simulador | No disponible | No disponible | Share of ceiling 1 (por definicion) | No disponible | Repositorio Cellenv |
| Otros modelos de respuesta evocada en MEA | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable documentado en la informacion disponible es el propio techo del simulador (share of ceiling = 1) y la referencia de ignorar el pulso (0). No se han identificado modelos publicos comparables de prediccion de respuestas evocadas en MEA con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Entrenado sobre un unico simulador, no sobre culturas vivas: la model card afirma explicitamente que no dice nada sobre culturas reales y que sus pesos no son un punto de partida para modelos de culturas reales.
- No debe usarse para decidir si una estimulacion es segura: esa responsabilidad recae en la safety envelope del proyecto Cellenv, que no usa ningun modelo.
- Alcance restringido: una rejilla 8x8, una ventana de 100 ms, entre 1 y 4 canales, amplitudes de 0,5 a 3 µA y anchuras de 100 a 400 µs; fuera de ese rango no hay garantia de validez.
- Hipotesis de linealidad y estacionariedad: las respuestas son lineales con la carga y no cambian con el tiempo, tanto en el simulador como en el modelo; las culturas reales saturan, se adaptan y forman bursts.
- Dependencia de la medicion basal: la tasa espontanea debe proceder de la misma cultura; usar tasas de otra cultura invalida la prediccion.
- Sesgo conocido por agregacion: el modelo suma las respuestas de electrodos vecinos mientras el simulador toma la mayor, por lo que sobreestima donde las respuestas se solapan y subestima en el resto (RMSE 0,285 en solapamiento frente a 0,192 en respuestas separadas).
- Riesgo de extrapolacion: al ser un modelo de 11 parametros ajustado por maxima verosimilitud de Poisson con pesos no negativos, cualquier configuracion fuera de las condiciones de entrenamiento puede dar predicciones sin sentido fisico.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la model card desaconseja explicitamente su uso como base para modelos de culturas reales y para decisiones de seguridad.
- Caveat para produccion: se debe leer `modeling.py` antes de importarlo, como con cualquier codigo descargado del Hub.
- Idioma: la documentacion y la API estan unicamente en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellenv/sim-evoked-baseline
- Dataset de entrenamiento: https://huggingface.co/datasets/cellenv/sim-evoked
- Repositorio Cellenv: https://github.com/cellenv/cellenv
- Script de entrenamiento: `hf/model/train.py` en el repositorio Cellenv
- Documentacion de la safety envelope: https://github.com/cellenv/cellenv/blob/main/docs/safety-envelope.md
- Licencia: https://huggingface.co/cellenv/sim-evoked-baseline/blob/main/LICENSE
- NOTICE: https://huggingface.co/cellenv/sim-evoked-baseline/blob/main/NOTICE
