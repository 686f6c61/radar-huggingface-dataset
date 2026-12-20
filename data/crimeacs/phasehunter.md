# crimeacs/PhaseHunter

## Resumen

PhaseHunter 1.0 es un modelo de deep learning para el "phase picking" sismico: detecta y localiza las llegadas de ondas P y S en sismogramas de tres componentes, y ademas estima un intervalo de incertidumbre del 68% para cada llegada. Lo desarrolla el usuario crimeacs y se distribuye bajo licencia Apache 2.0 a traves de Hugging Face, con codigo, tests y benchmark en un repositorio de GitHub.

El modelo es una U-Net con atencion en el cuello de botella, de 2,6 millones de parametros, que trabaja sobre entradas de tres componentes a 100 Hz y produce, para cada muestra, una probabilidad de llegada de P, de S y de "sin llegada". Se entreno con unos 2 millones de registros procedentes de cinco conjuntos de datos (STEAD, INSTANCE, GEOFON, ETHZ e Iquique) a traves de SeisBench, en 8 horas sobre una unica GPU NVIDIA L40S.

Su relevancia radica en que combina precision competitiva frente a PhaseNet, EQTransformer y SeisT en la mayoria de metricas, con una cuantificacion explicita de la incertidumbre (intervalos del 68% que contienen el pick del analista entre el 63% y el 70% de las veces), algo poco habitual en modelos de picking sismico. Es un modelo pequeno, entrenable en una sola GPU y desplegable en CPU o GPU de consumo, orientado a pipelines de analisis sismico automatizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con atencion en el cuello de botella |
| Parametros totales | 2.665.428 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: ventana de sismograma de 3 componentes a 100 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de senal sismica, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`), archivo `phasehunter-v1-a73e0383.pt` |

## Arquitectura y entrenamiento

PhaseHunter 1.0 es una U-Net con un modulo de atencion en la parte central. Recibe tres componentes de sismograma muestreadas a 100 Hz y genera, para cada muestra temporal, tres probabilidades: llegada de onda P, llegada de onda S y ausencia de llegada. Ademas de la deteccion, el modelo produce un intervalo de confianza del 68% para cada tiempo de llegada estimado.

El entrenamiento se realizo con aproximadamente 2 millones de registros de cinco conjuntos de datos: STEAD, INSTANCE, GEOFON, ETHZ e Iquique, cargados via SeisBench. Los registros que aparecian en los conjuntos de validacion o test de otros datasets fueron eliminados del entrenamiento para evitar fuga de datos. Se entrenaron tres modelos con semillas aleatorias distintas y se publico el de mejor puntuacion de validacion. El coste computacional fue de 8 horas en una sola GPU NVIDIA L40S. Las reglas de evaluacion (pass/fail) se fijaron antes del entrenamiento y el modelo se evaluo una unica vez sobre los conjuntos de test.

## Capacidades

- Deteccion y localizacion de llegadas de ondas P y S en sismogramas de tres componentes a 100 Hz.
- Estimacion de incertidumbre: intervalo del 68% para cada tiempo de llegada, calibrable sobre datos propios.
- Clasificacion de "sin llegada" por muestra, lo que permite discriminar ruido de eventos sismicos.
- Puntuacion de deteccion (`probability`) util para ordenar detecciones y aplicar umbrales configurables.
- Procesamiento por lotes de streams de sismogramas mediante la funcion `pick_stream`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene modo de razonamiento ni capacidades multilingues.

## Casos de uso

- Monitorizacion sismica en tiempo real: el modelo puede procesar streams continuos de estaciones sismicas y emitir picks de P y S con su incertidumbre, permitiendo a los sistemas de alerta temprana filtrar ruido y priorizar eventos.
- Analisis de replicas tras un terremoto principal: en escenarios de alta densidad de eventos (como las primeras horas tras el M6.4 de Ridgecrest en 2019), el modelo detecta entre el 56% y el 57% de los picks de analista cuando se permiten 2.000 detecciones, comparable a PhaseNet y EQTransformer.
- Reubicacion de hipocentros: los tiempos de llegada con intervalos de confianza del 68% pueden alimentar algoritmos de localizacion que propaguen la incertidumbre a las coordenadas del evento.
- Control de calidad de catalogos sismicos: el modelo sirve para revisar picks rutinarios de red y detectar discrepancias, ya que en California del Norte mostro mayor consistencia entre terremotos similares (P 14-15 ms frente a 19 ms; S 40-46 ms frente a 71 ms).
- Investigacion en sismologia: como modelo pequeno (2,6 M de parametros) entrenable en 8 horas en una L40S, es adecuado para experimentos de fine-tuning sobre datos regionales o para comparar estrategias de cuantificacion de incertidumbre.
- Despliegue en estaciones con recursos limitados: al ser un modelo de pocos parametros y con pesos PyTorch, puede ejecutarse en CPU o en GPU de consumo para procesamiento en el borde (edge) o en estaciones remotas.
- Generacion de catalogos de eventos: combinando el umbral de probabilidad con la deteccion de "sin llegada", el modelo rechaza mas del 99,9% de ruido en STEAD y entre el 97,1% y el 98,6% en ETHZ, INSTANCE y GEOFON manteniendo el 95% de los terremotos.

## Benchmarks y rendimiento

Error absoluto medio (MAE) / error cuadratico medio (RMSE) frente al pick del analista, en segundos. En negrita, la mejor puntuacion.

| Conjunto de test | Fase | PhaseHunter 1.0 | Mejor otro modelo | Picks | Analista dentro del intervalo 68% |
|---|---|---|---|---|---|
| STEAD | P | 0,049 / **0,153** | 0,050 / 0,178 | 65.440 | 68% |
| STEAD | S | **0,084** / **0,201** | 0,093 / 0,227 | 94.627 | 69% |
| ETHZ | P | **0,041** / **0,174** | 0,081 / 0,268 | 9.766 | 70% |
| ETHZ | S | **0,086** / 0,329 | 0,110 / 0,342 | 6.353 | 66% |
| INSTANCE | P | **0,168** / **0,532** | 0,205 / 0,674 | 342.513 | 67% |
| INSTANCE | S | **0,184** / **0,462** | 0,221 / 0,561 | 209.935 | 67% |
| GEOFON | P | **0,343** / **0,766** | 0,385 / 0,846 | 89.227 | 68% |
| GEOFON | S | **0,555** / **0,998** | 0,619 / 1,093 | 1.334 | 63% |

Notas de la evaluacion:

- "Mejor otro modelo" es el menor valor entre las tablas de Munchmeyer et al. (2022), los pesos descargables de PhaseNet y EQTransformer para ese dataset y los tres tamanos de SeisT (`combined_s`, `_m` y `_l` en SeisBench 0.13).
- PhaseHunter gana en 14 de 16 puntuaciones; los dos empates son el MAE de P en STEAD y el RMSE de S en ETHZ frente a SeisT.
- En GEOFON, SeisT es mejor discriminando P de S (Matthews correlation 0,88 frente a 0,86).
- No se compararon PhaseNet+, EQCCT ni Skynet.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,66 millones de parametros los pesos ocupan del orden de decenas de MB, por lo que la huella de memoria es minima y el cuello de botella sera el tamano de los lotes de sismogramas.
- GPU de entrenamiento: el autor uso una unica NVIDIA L40S durante 8 horas para entrenar cada modelo.
- GPU de inferencia recomendadas: cualquier GPU moderna (A100, H100, RTX 4090, L40S) es sobrada; el modelo cabe en GPU de consumo e incluso en CPU.
- Opciones de despliegue: paquete Python `phasehunter` (instalable con `pip install "phasehunter[data] @ git+https://github.com/crimeacs/PhaseHunter"`), carga de pesos con `phasehunter.load()` y procesamiento con `pick_stream`. Integracion con ObsPy para lectura de ficheros MiniSEED y con SeisBench para acceso a datasets.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento relativo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhaseHunter 1.0 | 2.665.428 | 3 componentes a 100 Hz | Mejor en 14/16 metricas frente a PhaseNet, EQTransformer y SeisT | Apache 2.0 | Pesos en Hugging Face, codigo en GitHub |
| PhaseNet | no disponible | 3 componentes | Peor que PhaseHunter en la mayoria de metricas comparadas | no disponible | Pesos descargables via SeisBench |
| EQTransformer | no disponible | 3 componentes | Peor que PhaseHunter en la mayoria de metricas comparadas | no disponible | Pesos descargables via SeisBench |
| SeisT (`combined_s`, `_m`, `_l`) | no disponible | 3 componentes | Empata en 2 metricas; mejor en discriminacion P/S en GEOFON (MCC 0,88 frente a 0,86) | no disponible | SeisBench 0.13 |

## Limitaciones y advertencias

- Los intervalos de confianza publicados llevan una unica calibracion para datos de origen desconocido; en validacion cubrieron entre el 65% y el 71% de los picks en la mayoria de casos, pero solo el 59% para ondas S en ETHZ y GEOFON. Es recomendable recalibrar sobre datos propios.
- La probabilidad de deteccion ordena bien las detecciones pero no esta calibrada; el umbral debe elegirse sobre los datos del usuario.
- No supera al analista: en un test con terremotos de California de 2019 a 2025, PhaseHunter coloco las llegadas con una precision comparable a los picks rutinarios de la red, no superior.
- En replicas densas (primera hora tras el M6.4 de Ridgecrest en 2019), encontro entre el 56% y el 57% de 2.803 picks de analista con un limite de 2.000 picks, empatando con PhaseNet y EQTransformer; SeisT no se evaluo en ese escenario.
- PhaseHunter se entreno con cinco datasets conjuntos, mientras que PhaseNet y EQTransformer se entrenaron con uno cada uno; SeisT se entreno con STEAD, INSTANCE, CREW y CEED, por lo que ETHZ y GEOFON son nuevos para el. La comparativa no es completamente homogenea.
- Los dos checkpoints de 2023 incluidos en `ckpts/` tienen barras de error varias veces demasiado estrechas y el modelo de ETHZ solo funciona si la onda P llega aproximadamente un segundo despues del inicio de la ventana; no deben usarse para produccion.
- No se compararon PhaseNet+, EQCCT ni Skynet.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar los terminos completos antes de integrarlo en productos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crimeacs/PhaseHunter
- Repositorio de codigo, tests y benchmark: https://github.com/crimeacs/PhaseHunter
- SeisBench: https://github.com/seisbench/seisbench
- Munchmeyer et al. (2022): https://doi.org/10.1029/2021JB023499
- SeisT (IEEE TGRS 2024): https://doi.org/10.1109/TGRS.2024.3371503
