# leminhohoho/hltv-kill-prediction

## Resumen

HLTV kill-prediction es un artefacto predictivo publicado en Hugging Face por el usuario leminhohoho que aborda un problema concreto de analitica de esports en Counter-Strike 2: predecir, para cada pareja de los diez jugadores de un mapa, quien terminara con mas kills. No es un modelo de lenguaje generativo ni un transformer de proposito general, sino un conjunto de dos sistemas especializados sobre datos tabulares de HLTV: un ensemble pre-partido (tres semillas de XGBoost mas una regresion logistica sobre 88 caracteristicas) y un transformer sobre tokens por ronda que incorpora informacion en juego a medida que avanzan los asaltos.

El modelo pre-partido alcanza un 61,1 % de exactitud por pareja sobre 107.300 parejas en validacion con origen expansivo por trimestres, frente a un 58,0 % de una linea base ingenua de tasa de kills de carrera y un 59,4 % de una linea base de mercado/rating. El modelo en juego escala con las rondas observadas: 68,6 % con k=3, 72,1 % con k=5, 76,1 % con k=8, 81,6 % con k=12, 86,1 % con k=15 y 90,7 % con k=18. El autor documenta que la exactitud pre-partido esta limitada cerca del 60 % por la varianza entre jugadores (ICC = 0,045), de modo que el margen restante solo se explota de forma selectiva por confianza.

El repositorio (0,1 GB) incluye pesos, tensores de entrada, predicciones cross-validated, resultados en JSON y un informe en PDF (`REPORT_P4_kills.pdf`), ademas de scripts de inferencia que no requieren base de datos ni reentrenamiento. La licencia es MIT. Es relevante para quienes trabajan en analitica deportiva, modelos tabulares con validacion temporal estricta y evaluacion de transformers sobre secuencias cortas de eventos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble XGBoost (3 semillas) + regresion logistica (pre-partido); transformer sobre tokens por ronda (en juego); transformer de conjunto de 10 jugadores (alternativo) |
| Parametros totales | no disponible (el transformer en juego usa d=96; el numero de parametros no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; el transformer en juego procesa hasta k rondas (k=3 a k=18 evaluados) |
| Tipos de cuantizacion | no disponible (pesos XGBoost JSON y checkpoints PyTorch en punto flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo tabular, sin procesamiento de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | JSON (boosters XGBoost), joblib (scaler + regresion logistica y metadatos), `.pt` (checkpoints PyTorch), `.npz` (tensores), `.parquet` (caracteristicas pre-partido) |

## Arquitectura y entrenamiento

El sistema pre-partido combina tres boosters XGBoost entrenados con semillas distintas (700 rondas de boosting, 88 caracteristicas) y una regresion logistica con estandarizacion previa (`C=0.3`). La puntuacion final es `0.5 * media(xgb seeds) + 0.5 * logistica`. Las caracteristicas cubren perfiles estaticos por jugador y contexto compartido del mapa. El modelo en juego es un transformer sobre tokens por ronda: cada jugador y cada ronda se representa con 23 caracteristicas (kills, muertes, dano, impactos, flashes, granadas, resultado y lado de la ronda, kills y muertes acumuladas, indice de ronda, y perfiles pre-partido como `f20_kp24`, `f20_share`, `f20_awp_sh`, `f20_opener`, `f20_surv`, `pmap_share`, `r_shrunk` y `gshare`), con una mascara de validez `M` que se corta tras la ronda K. La dimension del modelo es d=96 y se entrenan cuatro semillas por checkpoint.

Los datos provienen de paginas de partidos de HLTV: 8.235 mapas y 1.185.199 kills etiquetadas, de las cuales el 99,0 % estan vinculadas a un `player_id`. La validacion usa origenes expansivos por trimestre (10 trimestres de test, partidos mas recientes de 2026), lo que evita fuga temporal. El autor senala explicitamente que los pesos en `artifacts/` son reentrenamientos sobre todos los datos para produccion y que puntuar partidos dentro de la ventana de entrenamiento produce resultados in-sample. Tambien documenta un fallo temprano que genero un falso 98 % por desajuste de mascara, corregido aplicando la mascara antes de exponer caracteristicas de rondas posteriores. No se menciona RLHF, DPO ni ajuste por preferencias; es aprendizaje supervisado sobre etiquetas de kills.

## Capacidades

- Prediccion por pareja de jugadores de quien obtiene mas kills en un mapa de CS2, con salida de ordenacion y recuento estimado.
- Regimen pre-partido: puntuacion antes de que se juegue ninguna ronda, a partir de 88 caracteristicas tabulares.
- Regimen en juego: actualizacion de la prediccion a medida que se conocen k rondas (k=3, 5, 8, 12, 15, 18 evaluados), con checkpoints especificos por k.
- Puntuacion selectiva por confianza: 90 % de exactitud sobre el 1 % de parejas mas seguras y 80 % sobre el 8 % mas seguro en regimen pre-partido.
- Prediccion alternativa mediante un transformer de conjunto de 10 jugadores (`set_predict.py`), con correlacion r=0,62 y rendimiento inferior.
- Herramientas de linea de comandos para puntuar el modelo guardado por mapa (`--map-ix`), por partido (`--match`) o sobre todo el conjunto (`--all`), con exportacion a CSV.
- No soporta tool calling, agentes, razonamiento multi-paso generativo, vision, audio ni capacidades multilingues; es un modelo predictivo tabular, no un LLM.

## Casos de uso

- Analisis previo de enfrentamientos en retransmisiones y medios especializados: el modelo pre-partido genera probabilidades por pareja de jugadores antes del inicio del mapa, utiles para graficos de "quien dominara el marcador de kills" con una exactitud calibrada del 61,1 %.
- Prediccion en directo durante la retransmision: con el checkpoint k=12 se alcanza un 81,6 % de exactitud por pareja, lo que permite actualizar paneles de favoritos ronda a ronda sin recalcular desde cero.
- Evaluacion de jugadores y scouting: las 88 caracteristicas pre-partido y los perfiles por jugador permiten comparar rendimiento esperado entre jugadores de distintos equipos en un mismo mapa.
- Apuestas deportivas y mercados de props: la puntuacion selectiva por confianza (90 % en el 1 % mas seguro) permite filtrar solo las parejas con mayor certeza, reduciendo el volumen de apuestas de baja confianza.
- Investigacion en validacion temporal: el repositorio incluye predicciones cross-validated (`tokS_ck{K}.npz`) y resultados en JSON, lo que sirve como referencia reproducible para estudiar fuga de informacion en modelos secuenciales.
- Creacion de contenido y narrativa de partido: los scripts `inplay_predict.py` permiten generar ordenaciones de kills por mapa que alimentan visualizaciones o resumenes automaticos post-partido.
- Benchmarking interno de modelos tabulares frente a transformers: el propio autor compara XGBoost, regresion logistica y transformer sobre el mismo problema, lo que facilita replicar la comparacion con otros metodos.

## Benchmarks y rendimiento

| Regimen | Modelo | Exactitud por pareja | Notas |
|---|---|---|---|
| Pre-partido | XGBoost (3 semillas) + logistica, 88 caracteristicas | 61,1 % | n=107.300 parejas, 10 trimestres con origen expansivo |
| Pre-partido | Linea base: tasa de kills de carrera | 58,0 % | referencia ingenua |
| Pre-partido | Linea base: mercado/rating | 59,4 % | referencia de mercado |
| Pre-partido | Techo Gamma-Poisson por jugador | 60,4 % | cota teorica documentada; ICC = 0,045 |
| En juego | Transformer, k=3 | 68,6 % | primeros 3 asaltos conocidos |
| En juego | Transformer, k=5 | 72,1 % | |
| En juego | Transformer, k=8 | 76,1 % | |
| En juego | Transformer, k=12 | 81,6 % | |
| En juego | Transformer, k=15 | 86,1 % | |
| En juego | Transformer, k=18 | 90,7 % | |
| Alternativo | Transformer de conjunto de 10 jugadores | r=0,62 | mas debil que el transformer por rondas |

Los empates en recuento de kills se producen en el 5,7 % de las parejas y se puntuan como medio acierto. No se publican resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja. El transformer en juego (d=96, hasta 18 rondas por jugador) y los boosters XGBoost caben holgadamente en menos de 2 GB de VRAM; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien funciona en CPU sin problema, dado el tamano reducido.
- Cabe en cualquier GPU consumer y en entornos sin GPU: los boosters XGBoost y la regresion logistica se ejecutan en CPU con `joblib` y `xgboost`.
- Opciones de despliegue: scripts incluidos (`tools/prematch_predict.py`, `tools/inplay_predict.py`, `tools/set_predict.py`) con dependencias `torch`, `xgboost`, `scikit-learn`, `joblib`, `numpy`, `pandas` y `pyarrow`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera inferencia en milisegundos por mapa, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HLTV kill-prediction (este) | Ensemble XGBoost + transformer tabular | no disponible (d=96 en transformer) | hasta 18 rondas | 61,1 % pre-partido; 90,7 % en juego con k=18 | MIT | Hugging Face, 0 descargas |
| Linea base de tasa de kills de carrera | Estadistico simple | no aplica | no aplica | 58,0 % | no disponible | referenciado en el informe |
| Linea base de mercado/rating | Estadistico simple | no aplica | no aplica | 59,4 % | no disponible | referenciado en el informe |
| Modelo Gamma-Poisson por jugador | Estadistico probabilistico | no aplica | no aplica | 60,4 % (techo) | no disponible | referenciado en el informe |

No se han identificado en la informacion disponible otros modelos publicos comparables de prediccion de kills por pareja en CS2 con pesos descargables. Las alternativas anteriores son las lineas base citadas por el propio autor en el informe.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos demograficos ni de otro tipo; el modelo se entrena exclusivamente con datos de HLTV y puede heredar sesgos de cobertura (equipos y regiones sobrerrepresentados en la plataforma).
- Riesgo de alucinacion: no aplica en el sentido generativo, pero existe riesgo de sobreconfianza: los pesos en `artifacts/` son reentrenamientos sobre todos los datos y puntuar partidos dentro de la ventana de entrenamiento produce resultados in-sample mucho mejores que los reales.
- Limitacion de contexto: el regimen pre-partido esta acotado cerca del 60 % por la varianza entre jugadores (ICC = 0,045); el autor afirma que un 80 % pre-partido es imposible y que la unica via es la selectiva por confianza.
- Empates: el 5,7 % de las parejas empatan en kills y se puntuan como medio acierto, lo que afecta a la interpretacion de la exactitud.
- Dependencia de datos externos: el modelo requiere caracteristicas construidas a partir de paginas de HLTV; no incluye la base de datos ni el pipeline de extraccion, solo los artefactos y scripts de puntuacion.
- Restricciones de licencia: MIT permite uso comercial, pero los datos subyacentes de HLTV pueden tener sus propias condiciones de uso que el autor no detalla.
- Caveat de produccion: el autor advierte de un fallo historico de fuga por desajuste de mascara que produjo un falso 98 %; cualquier reentrenamiento debe respetar el corte de mascara por checkpoint.
- Cobertura: 99,0 % de kills vinculadas a `player_id`; el 1,0 % restante queda fuera, lo que puede introducir pequenos sesgos en mapas con datos incompletos.

## Enlaces

- Hugging Face: https://huggingface.co/leminhohoho/hltv-kill-prediction
- Informe completo: `REPORT_P4_kills.pdf` (incluido en el repositorio)
- Resultados en JSON: `results/*.json` (incluidos en el repositorio)
- Predicciones cross-validated: `tokS_ck{K}.npz` (incluidos en el repositorio)
- Scripts de inferencia: `tools/prematch_predict.py`, `tools/inplay_predict.py`, `tools/set_predict.py`, `tools/kp_paths.py`
- No se han encontrado en la busqueda web papers, blogs, repositorios o demos adicionales fuera del repositorio de Hugging Face.
