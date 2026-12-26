# ChessDS/chessds-chomp

## Resumen

ChessDS CHOMP (Chess Human Outcome and Move Prediction) es un motor de ajedrez en formato UCI desarrollado por ChessDS que no busca la mejor jugada por fuerza bruta, sino que predice el comportamiento humano: para cada posicion devuelve la probabilidad de cada movimiento legal y un pronostico del resultado de la partida (victoria, tablas o derrota) condicionado a las puntuaciones de ambos jugadores. Se compone de dos modelos combinados (modelo de jugadas y modelo de resultado) empaquetados junto con todo el analisis que consumen: Stockfish 18 a los ajustes de entrenamiento y cuatro redes neuronales (DSC-315M, Leela BT4 ajustada por ChessDS, Leela Chess Zero BT4-it332 y la red de politica v12 de ChessDS).

El modelo resuelve tareas de analisis antropomorfico de ajedrez: estimar que jugaria un jugador fuerte concreto en una posicion dada y que probabilidad hay de cada resultado, en lugar de calcular la linea objetivamente optima. Esto lo hace relevante para plataformas de analisis de partidas, motores de recomendacion de jugadas humanas, prediccion de resultados y estudios de comportamiento en ajedrez.

La version 1.1 incorpora la opcion `GameSpeed` con los valores `classical` (por defecto, salida de la version 1), `rapid` y `blitz`, adaptando las predicciones al control de tiempo. El repositorio ocupa 23,4 GB y no requiere GPU para funcionar. La licencia es GPL-3.0-or-later.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de redes neuronales para ajedrez: modelo de jugadas + modelo de resultado, apoyados en cuatro redes (DSC-315M, Leela BT4 ajustada por ChessDS, Leela Chess Zero BT4-it332 y red de politica v12 de ChessDS) y analisis Stockfish 18 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje con contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (motor de ajedrez, interfaz de probabilidades de jugadas) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (repositorio de 23,4 GB; libreria `chessds-chomp`) |

## Arquitectura y entrenamiento

El sistema combina dos modelos: uno de prediccion de jugadas (probabilidad sobre cada movimiento legal, condicionado a las puntuaciones de ambos jugadores) y uno de prediccion de resultado (probabilidades de victoria, tablas y derrota). Para alimentar ambos modelos se ejecutan pasadas de cuatro redes neuronales especializadas y un analisis Stockfish 18 a los ajustes usados en entrenamiento. La red DSC-315M aporta cabeza de victoria/derrota/tablas y, en la version 1.1 con `rapid` y `blitz`, recibe el control de tiempo de la partida; `blitz` anade informacion adicional.

El entrenamiento se evaluo sobre 58.402 partidas clasicas en reserva con jugadores de 2400 o mas (4.764.307 posiciones) para el modelo de jugadas y 80.341 partidas en reserva (6.537.913 posiciones) para el modelo de resultado. La lista de las 58.402 partidas se publica en el repositorio BT4_FT_ChessDS_Dec_26 (`final_holdout_games.csv`); la de las 80.341 no es publica. En modo `exact` el motor reproduce los inputs de entrenamiento: sobre 10 partidas en reserva coincidio en 835 posiciones del modelo de jugadas y 845 del modelo de resultado, con diferencias maximas de probabilidad de 0,00235 y 0,00239. En modo `fast` (por defecto) el acierto de primera eleccion fue del 95,9% y la log loss aumento 0,009 en jugadas y 0,013 en resultados.

## Capacidades

- Prediccion de jugada humana: devuelve la probabilidad de cada movimiento legal para un jugador de una puntuacion determinada; `bestmove` corresponde al movimiento mas probable, no al mejor objetivamente.
- Pronostico de resultado de partida: probabilidades de victoria, tablas y derrota en cada posicion, condicionadas a las puntuaciones de ambos jugadores.
- Soporte de protocolo UCI, con opcion `GameSpeed` (`classical`, `rapid`, `blitz`).
- Analisis asistido por Stockfish 18 a los ajustes de entrenamiento.
- Inferencia sin GPU.
- Ajuste de dominio para ajedrez clasico, rapido y blitz.
- No busca la mejor jugada ni resuelve posiciones por calculo de arbol; no es un motor de fuerza.

## Casos de uso

- Analisis de comportamiento en partidas: estimar la probabilidad que tiene cada movimiento jugado frente a lo que se esperaba de un jugador de esa puntuacion, util para informes post-partida y coaching.
- Motores de recomendacion de jugada humana en plataformas de entrenamiento: proponer jugadas plausibles para un nivel dado en lugar de la linea optima de motor, gracias a la condicion en puntuacion de ambos jugadores.
- Prediccion de resultados de torneos y partidas: obtener probabilidades calibradas de victoria, tablas y derrota por posicion, con un error de calibracion de 0,0023 en la evaluacion publicada.
- Estudios de ajedrez y ciencia social computacional: medir desviaciones de comportamiento por franjas de Elo, respaldado por la comparativa sobre 4.764.307 posiciones de partidas 2400+.
- Adaptacion a ritmos de juego: la opcion `GameSpeed` permite aplicar el modelo a partidas rapidas y blitz con mejoras medibles en top-1 y log loss frente a la version 1.
- Integracion en GUIs de ajedrez via UCI: cualquier interfaz compatible con UCI puede usar el motor para mostrar probabilidades y pronosticos.
- Analisis de partidas del archivo The Week in Chess: la evaluacion publica sobre rapid y blitz 2026 sugiere utilidad para analizar torneos recientes con jugadores 2400+.

## Benchmarks y rendimiento

### Prediccion de resultado

| Partidas | Modelo | Entropia normalizada | Log loss | Error de calibracion |
|---|---|---:|---:|---:|
| 80.341 partidas en reserva (6.537.913 posiciones) | CHOMP result model | 0,7066 | 0,7438 | 0,0023 |
| | DSC-315M sola | 0,7373 | 0,7760 | 0,0060 |
| | Leela BT4-it332 sola | 0,8120 | 0,8547 | 0,0712 |

### Prediccion de jugada

| Partidas | Modelo | Top-1 | Top-3 | Log loss |
|---|---|---:|---:|---:|
| 58.402 partidas clasicas en reserva, ambos 2400+ (4.764.307 posiciones) | CHOMP move model | 67,78% | 92,34% | 0,8869 |
| | BT4 ajustada sola | 66,26% | 91,49% | 0,9353 |
| | DSC-315M sola | 64,00% | 90,39% | 0,9992 |
| | Leela BT4-it332 sola | 58,85% | 86,63% | 1,2740 |

### Rapidas y blitz

| Partidas | Modelo | Top-1 | Top-3 | Log loss jugada | Log loss resultado |
|---|---|---:|---:|---:|---:|
| 204 partidas blitz, noviembre-diciembre 2026 (18.489 posiciones) | CHOMP 1.1, `GameSpeed blitz` | 65,20% | 91,21% | 0,9629 | 0,8616 |
| | CHOMP 1 | 63,52% | 90,05% | 1,0352 | 0,9901 |
| 557 partidas blitz anteriores (51.822 posiciones) | CHOMP 1.1, `GameSpeed blitz` | 64,86% | 90,90% | 0,9711 | 0,8239 |
| | CHOMP 1 | 63,35% | 90,02% | 1,0330 | 0,9277 |
| 272 partidas rapidas, noviembre-diciembre 2026 (26.036 posiciones) | CHOMP 1.1, `GameSpeed rapid` | 67,23% | 92,07% | 0,8991 | 0,7465 |
| | CHOMP 1 | 66,88% | 91,93% | 0,9051 | 0,7654 |
| 677 partidas rapidas anteriores (62.334 posiciones) | CHOMP 1.1, `GameSpeed rapid` | 67,04% | 92,13% | 0,9069 | 0,8231 |
| | CHOMP 1 | 66,80% | 92,05% | 0,9144 | 0,8546 |

Sobre las partidas rapidas y blitz: partidas presenciales de The Week in Chess entre jugadores de 2400 o mas, de julio a diciembre de 2026, con posiciones de mas de una jugada legal antes del final. Las puntuaciones por posicion estan publicadas en el dataset comparacion-scores-2026-12-rapid-blitz.

## Requisitos de hardware

- GPU: no necesita GPU; la model card indica explicitamente "It needs no GPU".
- CPU: la carga principal es Stockfish 18 mas las pasadas de cuatro redes neuronales por posicion, ademas de un repositorio de 23,4 GB; no se publican requisitos concretos de RAM o nucleos.
- VRAM estimada: no disponible (no se usa GPU).
- Opciones de despliegue: motor UCI con libreria `chessds-chomp`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables).
- Latencia y throughput: no disponibles. Los benchmarks mencionan los modos `exact` y `fast`, con `fast` por defecto y un acierto de primera eleccion del 95,9% frente a `exact`, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChessDS CHOMP 1.1 | Predictor de jugada humana y resultado | no disponible | no disponible | Top-1 67,78% (2400+, clasico); log loss resultado 0,7438 | GPL-3.0-or-later | Hugging Face (repo 23,4 GB) |
| Leela Chess Zero BT4-it332 | Red de ajedrez (politica y valor) | no disponible | no disponible | Top-1 58,85% en la misma evaluacion sin busqueda | no disponible en la informacion proporcionada | publica |
| DSC-315M | Red de ajedrez (valor y politica) | 315M (segun nombre de la red) | no disponible | Top-1 64,00% en la misma evaluacion | no disponible en la informacion proporcionada | publica segun la model card |
| Stockfish 18 | Motor de busqueda alfa-beta | no disponible | no disponible | No comparable en prediccion humana | GPL-3.0 (habitual) | Uso como componente de analisis dentro de CHOMP |

La comparativa se limita a los modelos citados en la model card; no hay datos publicados de otros predictores de comportamiento humano comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un motor de fuerza: `bestmove` es la jugada mas probable para un humano con esa puntuacion, no la mejor objetivamente; no sirve para resolver posiciones ni para jugar al maximo nivel.
- El modelo depende de Stockfish 18 y de cuatro redes neuronales; la calidad de sus predicciones esta ligada a la fidelidad de esos componentes y a los ajustes de analisis de entrenamiento.
- Los datos de entrenamiento son fondos de partidas de jugadores de 2400 o mas y partidas rapidas y blitz de The Week in Chess de 2026; el comportamiento fuera de esos rangos de Elo o de formatos no esta documentado.
- El error de calibracion del modelo de resultado es muy bajo (0,0023) pero la log loss por posicion no es despreciable (0,7438), por lo que las probabilidades deben tratarse como estimaciones, no como certezas.
- En modo `fast` (por defecto) el modelo puede diferir de `exact`: 95,9% de acierto en primera eleccion y aumento de log loss de 0,009 en jugadas y 0,013 en resultados.
- La licencia GPL-3.0-or-later impone obligaciones de copyleft para uso y redistribucion; verificar compatibilidad antes de integrarlo en productos propietarios.
- No se publica la lista de las 80.341 partidas de evaluacion del modelo de resultado, lo que limita la reproducibilidad completa de esa metrica.
- La model card no documenta sesgos de comportamiento por genero, federacion, estilo de juego o categoria de jugador, ni el efecto de la variacion de puntuaciones en los extremos.
- El repositorio (23,4 GB) y el requisito de ejecutar Stockfish y cuatro redes por posicion implican un coste de computo y almacenamiento considerable; no se publican cifras de latencia.
- No se especifican requisitos de sistema operativo, dependencias ni versiones de las redes; la libreria `chessds-chomp` es propia del autor y su soporte es desconocido en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChessDS/chessds-chomp
- Repositorio de partidas de reserva clasicas (BT4_FT_ChessDS_Dec_26): https://huggingface.co/ChessDS/BT4_FT_ChessDS_Dec_26
- Dataset de puntuaciones rapid/blitz 2026-12: https://huggingface.co/datasets/ChessDS/comparison-scores-2026-12-rapid-blitz
- Sitio del proyecto: https://chessds.com/
