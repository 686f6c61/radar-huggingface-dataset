# cellenv/sim-evoked-baseline

## Resumen

`cellenv/sim-evoked-baseline` es un modelo de regresión tabular publicado por cellenv que predice cuántos picos (spikes) dispara cada electrodo de una rejilla de 8x8 en los 100 ms posteriores a un estímulo eléctrico, a partir de las tasas espontáneas de la cultura y de los parámetros del pulso. Forma parte del proyecto Cellenv, orientado a la llamada "inteligencia de organoides", y se distribuye como línea base sencilla frente a la que deben medirse modelos más elaborados sobre el conjunto de datos `cellenv/sim-evoked`.

No es una red neuronal ni un modelo de lenguaje: se trata de un modelo paramétrico de 11 parámetros —un núcleo espacial de 3x3 en picos por nanoculombio más una escala y un desplazamiento para la tasa espontánea— implementado en NumPy y serializado en safetensors. Su relevancia radica en que fija una referencia reproducible, con métricas y código mínimo, para experimentos de estimulación sobre cultivos simulados.

Advertencia central de la model card: se ha entrenado sobre un simulador, no sobre células vivas, y no debe utilizarse para decidir si una estimulación es segura; esa responsabilidad recae en la "safety envelope" del repositorio, que no emplea ningún modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo parametrico de regresion tabular (nucleo espacial 3x3 y terminos de escala y desplazamiento) |
| Parametros totales | 11 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: ventana fija de prediccion de 100 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (documentacion; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, con codigo de inferencia en `modeling.py` (solo NumPy y safetensors) |

## Arquitectura y entrenamiento

El modelo predice, para cada uno de los 64 electrodos de una rejilla 8x8, el numero esperado de picos en los 100 ms posteriores a un pulso. Para ello combina la tasa espontanea medida en cada electrodo con un nucleo espacial 3x3 que indica cuantos picos por nanoculombio aporta cada desplazamiento respecto al electrodo estimulado, mas un parametro de escala y otro de desplazamiento sobre la tasa espontanea. La prediccion se devuelve como 64 valores.

El entrenamiento se realizo con `hf/model/train.py` del repositorio Cellenv (version 0.2.0), mediante maxima verosimilitud de Poisson con pesos no negativos, eligiendo el tamano del nucleo sobre las culturas de validacion. Los datos provienen integramente del simulador `cellenv/sim-evoked`; el fichero `metrics.json` incluye las metricas y el SHA-256 de los ficheros de datos usados. El nucleo aprendido situa 5,14 picos/nC en el centro y entre 1,42 y 1,77 en las celdas vecinas, frente a los 6,11 centrales y 2,14 perifericos del simulador: el modelo suma las respuestas de electrodos vecinos mientras el simulador toma la mayor, de modo que sobreestima donde las respuestas se solapan y subestima en el resto.

## Capacidades

- Prediccion de picos esperados por electrodo en una ventana fija de 100 ms tras un pulso, para rejillas 8x8.
- Soporte de estimulacion en 1 a 4 canales simultaneos, con amplitudes de 0,5 a 3 µA y anchuras de pulso de 100 a 400 µs.
- Entrada basada en las tasas espontaneas de la cultura (64 valores) y en los canales y parametros del pulso.
- Inferencia en CPU con NumPy, sin GPU y sin dependencias de aprendizaje profundo.
- Linea base de referencia para comparar modelos de respuesta evocada sobre `cellenv/sim-evoked`.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Evaluacion comparativa de modelos de respuesta evocada: sirve como referencia cuantitativa (p. ej. participacion del techo de 0,968 en todos los ensayos de test) frente a la que medir cualquier modelo candidato sobre `cellenv/sim-evoked`.
- Validacion de pipelines de simulacion: permite comprobar que el entorno de datos y las metricas producen valores coherentes con los publicados (RMSE de 0,240 frente al simulador) antes de invertir en modelos mas complejos.
- Analisis de diseno experimental en simulacion: estimar el numero esperado de picos por electrodo para distintas combinaciones de canales, amplitud y anchura dentro del rango soportado.
- Estudio del efecto de la superposicion espacial: cuantificar la sobreestimacion cuando varios canales estimulados tienen respuestas solapadas (RMSE de 0,285 frente a 0,192 cuando las respuestas estan separadas).
- Docencia y prototipado en neuroingenieria: ejemplo minimo y legible (11 parametros, `modeling.py` corto con NumPy y safetensors) para ilustrar regresion de Poisson con restricciones de no negatividad.
- Integracion en cuadernos de analisis de datos de matrices multielectrodo: carga mediante `snapshot_download` y prediccion directa sin infraestructura de GPU.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre las 4 culturas de test, que no participaron ni en el ajuste ni en la eleccion del tamano del nucleo:

| Subconjunto de test | Ensayos | Participacion del techo | RMSE | RMSE ignorando el pulso |
|---|---|---|---|---|
| Todos los ensayos de test | 1.280 | 0,968 | 0,240 | 0,752 |
| Un canal | 320 | 0,978 | 0,098 | 0,446 |
| Varios canales, respuestas separadas | 160 | 0,986 | 0,192 | 0,902 |
| Varios canales, respuestas solapadas | 800 | 0,961 | 0,285 | 0,815 |

La "participacion del techo" situa la verosimilitud logaritmica de Poisson del modelo entre ignorar el pulso (0) y conocer las tasas propias del simulador (1); solo los datos simulados permiten tal techo. El RMSE se calcula frente a los picos esperados por el simulador, por lo que excluye el ruido de disparo. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo tiene 11 parametros y se ejecuta en CPU con NumPy y safetensors.
- GPU recomendadas: ninguna; cualquier CPU es suficiente.
- Cabe en cualquier equipo, incluidos portatiles sin GPU y entornos sin acelerador.
- Opciones de despliegue: carga directa con `huggingface_hub.snapshot_download` e importacion de `modeling.EvokedModel`; no hay integracion publicada con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; por la naturaleza del calculo (evaluacion de un nucleo 3x3 sobre 64 entradas) el coste por prediccion es despreciable frente a cualquier carga de datos.

## Comparativa con modelos similares

No se han identificado alternativas publicas comparables en la informacion disponible; la model card solo menciona el simulador subyacente y los datos de `cellenv/sim-evoked` como referencia.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cellenv/sim-evoked-baseline | 11 | 100 ms tras pulso | Participacion del techo 0,968; RMSE 0,240 | Apache-2.0 | Hugging Face |
| Simulador de cellenv/sim-evoked | no disponible | 100 ms tras pulso | Techo de referencia (participacion 1) | no disponible | Dataset en Hugging Face |
| Otros modelos de respuesta evocada | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre un simulador y no sobre celulas vivas: no dice nada sobre culturas reales y sus pesos no son un punto de partida valido para modelar una.
- No debe decidir si una estimulacion es segura; esa funcion corresponde a la safety envelope del repositorio, que no usa modelos.
- Dominio restringido: un unico simulador, un unico tamano de rejilla (8x8), una unica ventana de 100 ms, 1 a 4 canales, 0,5 a 3 µA y 100 a 400 µs.
- Supone respuestas lineales en carga e invariantes en el tiempo; las culturas reales saturan, se adaptan y muestran rafagas.
- La grabacion de linea base debe proceder de la misma cultura.
- El modelo suma respuestas de electrodos vecinos en lugar de tomar la mayor, lo que sesga al alza los casos con solapamiento (RMSE 0,285) y al alza la prediccion en esas zonas.
- No hay datos de sesgo, alucinacion ni comportamiento multilingue porque el modelo no procesa texto.
- El codigo del repositorio debe revisarse antes de importarlo, como cualquier codigo descargado del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cellenv/sim-evoked-baseline
- Conjunto de datos: https://huggingface.co/datasets/cellenv/sim-evoked
- Repositorio Cellenv: https://github.com/cellenv/cellenv
- Safety envelope: https://github.com/cellenv/cellenv/blob/main/docs/safety-envelope.md
