# Brettapps/anz-gallops-win-prob-lgbm

## Resumen

ANZ Gallops Win Probability (LightGBM) es un modelo tabular de clasificacion binaria entrenado con LightGBM para estimar la probabilidad de victoria de cada participante (runner) en carreras de caballos de pura sangre (gallops) de Australia y Nueva Zelanda. Lo desarrolla Brettapps y su salida se normaliza dentro de cada carrera para que las probabilidades sumen 1 entre todos los corredores.

No es un modelo basado en transformeres ni un modelo linguistico: es un clasificador de gradiente boosting sobre caracteristicas tabulares derivadas del mercado de apuestas Betfair (precios pre-play, volumen, porcentajes de mercado) y del contexto de la carrera (hipodromo, estado, distancia, tipo de carrera, numero de participantes). Su relevancia radica en que, en el conjunto de test mantenido fuera del entrenamiento (4.841 carreras entre septiembre y noviembre de 2026), iguala o supera ligeramente al mercado pre-carrera en log loss a nivel de carrera y en tasa de acierto del top-2.

El modelo tiene una version v1 de 81 iteraciones y un piloto posterior con caracteristicas de forma (FormFav) que no ha mostrado mejora medible por falta de volumen de datos. Se publica junto con el dataset procesado, los ficheros de metricas, la calibracion y el JSON de caracteristicas necesarias para reproducir la inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosted decision trees), clasificador binario con renormalizacion por carrera |
| Parametros totales | 81 arboles (81 iteraciones); numero de hojas y nodos no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo tabular, una fila por corredor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo numerico/tabular) |
| Licencia | no disponible |
| Formato de pesos | fichero de texto de LightGBM (`model.txt`) |

## Arquitectura y entrenamiento

La v1 es un clasificador binario de LightGBM con 81 rondas, parada temprana con paciencia 100 y tasa de aprendizaje de 0,05. El entrenamiento cubre de enero de 2023 a mayo de 2026 (657.198 corredores en 67.109 carreras), con validacion entre junio y agosto de 2026 y test entre septiembre y noviembre de 2026 (4.841 carreras, 47.244 corredores).

Las caracteristicas son exclusivamente pre-carrera: precios matched de Betfair pre-play (ultimo, minimo, maximo y media ponderada), volumen pre-play, mejor back y lay en la hora de salida, porcentajes de mercado back/lay y contexto de carrera (hipodromo, estado, distancia, tipo de carrera, tamano de campo, numero TAB, mes y fin de semana). No se emplea informacion post-off ni in-play como caracteristica: `WIN_BSP` y los precios in-play se usan solo como lineas base de evaluacion. Las probabilidades brutas se renormalizan dentro de cada carrera.

El piloto de diciembre de 2026 (directorio `formfav-pilot/`) incorpora caracteristicas de forma obtenidas de la API de FormFav (barrera, peso transportado, edad y sexo, tasas de victoria/colocacion por hipodromo, distancia y terreno, estadisticas de primera y segunda salida, ratings de clase, mapa de velocidad, ultimas posiciones y premios acumulados) sobre una ventana de 30 dias (19 de noviembre a 17 de diciembre de 2026; 1.446 carreras australianas y 13.546 corredores). Con unas 1.000 carreras de entrenamiento, las caracteristicas de forma ni ayudan ni perjudican. El cruce de FormFav con Betfair en el solapamiento del 19 al 30 de noviembre alcanzo el 88,9 % de las carreras, con una concordancia del 100 % en la etiqueta de ganador (554/554). Como la API de FormFav solo ofrece 30 dias de historico, el corpus debe acumularse de forma continua con `formfav-pilot/formfav_daily.py` para aspirar a una v2 con 5.000-10.000 carreras.

## Capacidades

- Prediccion de probabilidad de victoria por corredor en carreras de pura sangre de Australia y Nueva Zelanda.
- Normalizacion de probabilidades por carrera, de modo que la suma de los corredores es 1.
- Calibracion por tramos de probabilidad documentada en `calibration.csv`.
- Inferencia sobre lotes de corredores de una misma carrera mediante LightGBM Booster.
- Manejo de variables categoricas (hipodromo, tipo de carrera, estado) en formato `category` de pandas.
- Integracion con pipelines diarios de acumulacion de datos de forma (script `formfav_daily.py`).
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Valoracion de carreras en directo para analistas: se construye una tabla con una fila por corredor y las columnas de `features.json`, se predicen los scores y se normalizan por carrera; proporciona una referencia cuantitativa frente a los precios de mercado pre-salida.
- Comparacion sistematica contra el mercado: permite medir log loss y tasa de acierto del top-2 frente al mercado pre-carrera y al BSP final, util para backtesting de estrategias de apuestas.
- Investigacion sobre eficiencia de mercado: el modelo demuestra que una combinacion de precios matched, volumen y contexto de carrera iguala al mercado, lo que sirve como marco reproducible para estudiar el grado de eficiencia de Betfair ANZ.
- Generacion de un ranking de favoritos para productos de informacion: el top-1 y el top-2 del modelo pueden alimentar boletines o alertas sobre las carreras del dia, con la probabilidad calibrada asociada a cada corredor.
- Monitorizacion de deriva (drift): la calibracion por tramos (`calibration.csv`) permite detectar cambios en el comportamiento del mercado o en los datos de entrada a lo largo del tiempo.
- Base para un modelo v2 con caracteristicas de forma: el pipeline `formfav_daily.py` construye diariamente el corpus de FormFav y valida el cruce con Betfair, con lo que se puede iterar hacia un modelo que combine mercado y forma una vez acumuladas 5.000-10.000 carreras.
- Automatizacion de pull diario de datos: mantiene vivo el backfill local de la ventana de 30 dias de FormFav, que de otro modo se pierde al superar ese horizonte.

## Benchmarks y rendimiento

Resultados sobre test mantenido fuera del entrenamiento, septiembre-noviembre de 2026 (4.841 carreras, 47.244 corredores):

| Metrica | Modelo | Mercado pre-carrera (mejor back en salida) | BSP final |
|---|---|---|---|
| Log loss a nivel de carrera (menor es mejor) | 1.777 | 1.779 | 1.768 |
| Tasa de victoria del top-1 (mayor es mejor) | 35,7 % | 35,9 % | 36,1 % |
| Top-2 contiene al ganador (mayor es mejor) | 56,7 % | 56,4 % | 57,0 % |
| Brier por corredor (menor es mejor) | 0,079 | no disponible | no disponible |

Resultados del piloto FormFav sobre 369 carreras de test del 11 al 17 de diciembre de 2026:

| Modelo | Log loss de carrera | Top-1 | Top-2 |
|---|---|---|---|
| SP baseline (mercado bruto) | 1,704 | 37,1 % | 56,4 % |
| LightGBM solo mercado | 1,730 | 36,6 % | 56,9 % |
| LightGBM mercado + forma | 1,730 | 36,9 % | 56,9 % |
| LightGBM solo forma | 2,060 | 26,8 % | 45,5 % |

## Requisitos de hardware

- VRAM para inferencia: no disponible; al ser un modelo de arboles LightGBM de 81 iteraciones, el consumo de memoria es del orden de kilobytes o megabytes y la inferencia es predominantemente CPU.
- GPU recomendadas: no aplica; no requiere GPU y funciona en cualquier CPU de uso general.
- Cabe en cualquier equipo consumer, incluidos portatiles y entornos sin acelerador.
- Opciones de despliegue: LightGBM nativo (`lgb.Booster(model_file="model.txt")`), con preprocesado en pandas y normalizacion por carrera; despliegue como script o servicio ligero en Python.
- Latencia y throughput estimados: no disponibles; la carga del Booster es inmediata y la prediccion sobre cientos de corredores es despreciable frente al tiempo de construir las caracteristicas a partir de los datos de mercado.

## Comparativa con modelos similares

No se han identificado modelos comparables de probabilidad de victoria enumerados en la informacion disponible. Como referencias dentro de la misma tarea, el propio autor publica las lineas base de mercado con las que se compara el modelo:

| Referencia | Tipo | Log loss de carrera | Top-1 | Top-2 | Licencia |
|---|---|---|---|---|---|
| ANZ Gallops Win Prob (LightGBM) | Modelo tabular | 1,777 | 35,7 % | 56,7 % | no disponible |
| Mercado pre-carrera (mejor back en salida) | Linea base de mercado | 1,779 | 35,9 % | 56,4 % | no disponible |
| BSP final | Linea base de mercado | 1,768 | 36,1 % | 57,0 % | no disponible |
| FormFav SP baseline | Linea base de mercado | 1,704 | 37,1 % | 56,4 % | no disponible |

## Limitaciones y advertencias

- La v1 esta dirigida por el mercado: no incorpora forma, barrera, peso, jockey ni entrenador; su informacion relevante para la prediccion es sobre todo la del mercado pre-carrera.
- La v2 con caracteristicas de forma requiere meses de acumulacion de FormFav, ya que la API solo ofrece 30 dias de historico y no hay backfill profundo.
- Las probabilidades son estimaciones, no asesoria de apuestas. El mercado es muy eficiente y la ligera ventaja en log loss frente a los precios pre-carrera no implica rentabilidad sistematica.
- La BSP final supera al modelo en todas las metricas, lo que es esperable porque incorpora informacion hasta el último instante.
- El piloto con caracteristicas de forma se ha evaluado sobre solo 369 carreras de test; los resultados no son concluyentes y el efecto medido es nulo en el margen de error de este corpus.
- No hay datos de licencia publicados, por lo que no puede confirmarse el uso comercial del modelo ni su redistribucion.
- Los datos subyacentes de Betfair provienen de los CSV mensuales publicados por Betfair para investigacion; los datos brutos de FormFav no se redistribuyen y solo el modelo, las metricas y el codigo son publicos.
- La model card no aporta informacion sobre sesgos, idiomas, cuantizacion ni longitud de contexto, dado que el modelo es tabular y no textual.
- Si se omite el script de acumulacion diaria durante 30 dias, esa porcion de datos de FormFav se pierde de forma irreversible para el entrenamiento futuro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Brettapps/anz-gallops-win-prob-lgbm
- Dataset procesado: https://huggingface.co/datasets/Brettapps/anz-gallops-races-2023-2026
- Documentacion de la API de FormFav: https://formfav.com/docs
- CSVs mensuales de Betfair ANZ Thoroughbred: https://betfair-datascientists.github.io
- Modo ML Intern de Hugging Face Chat: https://hf.co/chat?mode=ml-intern
