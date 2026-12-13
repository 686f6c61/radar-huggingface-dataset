# dClimate/persistence-baseline

## Resumen

Persistence baseline es una referencia de pronostico trivial publicada por dClimate bajo el identificador `dClimate/persistence-baseline`. No es un modelo de aprendizaje automatico: no tiene parametros, no se ha entrenado con datos y no contiene pesos en el sentido habitual. Su funcion es tomar el analisis de temperatura a 2 metros en el instante T+0 y arrastrarlo sin cambios a todas las horas de adelanto, generando un pronostico de referencia con el que comparar sistemas meteorologicos reales.

Su relevancia es metodologica. En meteorologia, la persistencia es el control estandar: un sistema de pronostico solo demuestra habilidad cuando supera a la persistencia, y el margen con el que lo hace en cada plazo es una medida mas informativa que un error absoluto aislado. Cualquier evaluacion de un modelo numerico o de un modelo de IA para prediccion del tiempo deberia incluir esta linea base para que los resultados sean interpretables.

El repositorio es minimo: un script `predict.py` que implementa el comportamiento y un fichero `earthboi.yaml` que declara variables, plazos y rejilla. La licencia es MIT, lo que facilita su integracion en pipelines de evaluacion sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica; regla de persistencia (copia del analisis en T+0) |
| Parametros totales | 0 (sin parametros entrenables) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | No disponible; el repositorio contiene `predict.py` y `earthboi.yaml`, sin ficheros de pesos |

## Arquitectura y entrenamiento

No hay arquitectura neuronal ni proceso de entrenamiento. El modelo implementa una transformacion determinista: lee el campo `2m_temperature` de un analisis en rejilla en formato netCDF con dimensiones `(time, latitude, longitude)`, toma el ultimo paso temporal disponible y lo replica en la dimension de plazo de pronostico. La salida es `temperature_2m` con dimensiones `(lead_hour, latitude, longitude)` sobre la misma rejilla de entrada y en kelvin, la unidad del campo de origen.

La convencion de rejilla esta fijada en la model card: latitud descendente de +90 a -90 y longitud ascendente en convencion 0-360. No hay RLHF, DPO ni decodificacion especulativa; la unica "innovacion" es la ausencia total de coste computacional y de dependencia de datos de entrenamiento, lo que convierte al componente en un control reproducible y libre de sesgos de modelo.

## Capacidades

- Generacion de pronosticos de referencia de temperatura a 2 metros por persistencia para cualquier plazo declarado en `earthboi.yaml`.
- Lectura de analisis meteorologicos en netCDF con rejilla regular latitud-longitud.
- Preservacion exacta de la unidad de entrada (kelvin) y de la geometria de la rejilla.
- Calculo de la linea base para evaluaciones de habilidad por plazo de adelanto (comparacion de errores a +6 h, +24 h, +120 h, etc.).
- Deteccion de fallos de evaluacion: si el error no crece con el plazo, el problema esta en el sistema de evaluacion, no en el pronostico.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni capacidades multilingues.

## Casos de uso

- Evaluacion de modelos de pronostico meteorologico: servir como control en cada experimento para calcular el margen de habilidad de un modelo numerico o de un modelo de IA por plazo de adelanto, en lugar de reportar errores absolutos sin referencia.
- Validacion de pipelines de evaluacion: comprobar que el error del sistema evaluado crece con el plazo; si no lo hace, el bug esta en la evaluacion y no en el modelo, tal como advierte la model card.
- Integracion en suites de CI para modelos meteorologicos: ejecutar la persistencia como test de cordura en cada version del pipeline, con coste practicamente nulo y sin dependencias de GPU.
- Benchmarking de modelos de difusion o transformers aplicados al tiempo: aportar la linea base estandar de la literatura para que las comparaciones publicadas sean homogeneas.
- Docencia y formacion: ilustrar el concepto de autocorrelacion atmosferica y la diferencia entre error y habilidad usando un sistema sin parametros.
- Analisis de sensibilidad por region y plazo: al replicar el analisis en toda la rejilla, permite estudiar en que zonas y plazos la persistencia es mas dificil de batir (tipicamente +6 h) y donde cualquier sistema competente la supera con claridad (+24 h).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe el comportamiento cualitativo esperado por plazo:

| Plazo | Comportamiento tipico |
|---|---|
| +6 h | Dificil de superar por mucho margen; la atmosfera esta fuertemente autocorrelacionada |
| +24 h | Superado claramente por cualquier pronostico competente |
| +120 h | El error se aproxima al de la climatologia |

## Requisitos de hardware

- VRAM: 0 GB; no requiere GPU.
- GPU recomendadas: ninguna; la ejecucion es de CPU.
- Cabe en cualquier GPU consumer y en cualquier maquina sin acelerador.
- Despliegue: ejecucion directa de `predict.py` en un entorno Python con soporte de netCDF; no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el coste dominante es la lectura y escritura de ficheros netCDF, no el calculo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dClimate/persistence-baseline | 0 | No aplica | Linea base de referencia; sin metricas publicadas | MIT | Hugging Face |
| Climatologia de referencia | 0 | No aplica | Linea base alternativa; error tipicamente mayor que persistencia a corto plazo | No disponible | No disponible |
| Modelos numericos de prediccion (p. ej. IFS, GFS) | No disponible | No aplica | Superan la persistencia desde +24 h | No disponible | No disponible |

No se dispone de datos comparativos cuantitativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo predictivo util para operacion: su error crece con el plazo hasta aproximarse a la climatologia en torno a +120 h.
- Solo cubre la variable `2m_temperature`; no genera precipitacion, viento, presion ni otras variables.
- Depende de la calidad y disponibilidad del analisis de entrada; un analisis erroneo se propaga sin correccion a todos los plazos.
- Asume una rejilla concreta (latitud descendente de +90 a -90, longitud ascendente en 0-360) y devuelve la salida en kelvin; cualquier conversion de unidades o remuestreo debe hacerse fuera del modelo.
- No tiene capacidades de lenguaje, vision ni agentes; no debe evaluarse con benchmarks de NLP.
- Licencia MIT: permite uso comercial y modificacion, pero no ofrece garantias; no hay sesgos de entrenamiento porque no hay entrenamiento, aunque si hereda los sesgos del analisis de origen.
- Riesgo de malinterpretacion: usar el error absoluto de la persistencia como si fuera el rendimiento de un sistema real; su unico valor es comparativo.

## Enlaces

- Hugging Face: https://huggingface.co/dClimate/persistence-baseline
- Repositorio de codigo: no disponible
- Paper: no disponible
- Blog o demo: no disponible
