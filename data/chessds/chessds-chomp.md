# ChessDS/chessds-chomp

## Resumen

ChessDS CHOMP (Chess Human Outcome and Move Prediction) es un motor de ajedrez compatible con UCI que no busca la mejor jugada, sino que predice el comportamiento de jugadores humanos fuertes. Para una posición dada y las puntuaciones Elo de ambos jugadores, devuelve la probabilidad de cada jugada legal y un pronóstico del resultado de la partida (victoria, tablas o derrota). Lo desarrolla ChessDS, el equipo detrás de chessds.com, y se publica bajo licencia GPL-3.0-or-later.

El sistema combina dos modelos: un modelo de jugadas y un modelo de resultado, acompañados de todos los artefactos que consumen (análisis de Stockfish 18 con los ajustes de entrenamiento y cuatro redes neuronales: DSC-315M, Leela BT4 fine-tuneada por ChessDS, BT4-it332 de Leela Chess Zero y la red de política v12 de ChessDS). El repositorio ocupa 11,7 GB, aunque los binarios listos para ejecutar rondan los 3 GB y no requieren GPU.

Su relevancia radica en el enfoque: modela la distribución de jugadas humanas en lugar de la optimalidad, lo que lo hace útil para análisis de partidas, preparación de aperturas contra oponentes concretos, entrenamiento y motores de predicción en directo. La precisión publicada es alta: 67,78 % de top-1 y 92,34 % de top-3 en 4,76 millones de posiciones de partidas clásicas con ambos jugadores por encima de 2400 Elo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de redes neuronales (DSC-315M, Leela BT4 fine-tuneada, BT4-it332, red de politica v12) sobre caracteristicas derivadas de analisis de Stockfish 18 |
| Parametros totales | no disponible (la red DSC-315M sugiere 315M en ese componente) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: posicion de ajedrez e historial de la partida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (interfaz UCI, sin procesamiento de lenguaje natural) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible; distribucion mediante binarios listos para ejecutar (Windows x64, Linux x64, macOS arm64/x64) y paquete Python `chessds-chomp` |

## Arquitectura y entrenamiento

CHOMP no es un transformer de lenguaje: es un motor de ajedrez que integra cuatro redes neuronales con las salidas de Stockfish 18 calculadas con los ajustes exactos usados en entrenamiento. El modelo de jugadas produce una distribucion de probabilidad sobre todas las jugadas legales; el modelo de resultado pronostica victoria, tablas o derrota desde la perspectiva del lado que mueve. El motor reconstruye por si mismo todas las entradas que el entrenamiento calculo, y en modo `exact` reproduce las busquedas de Stockfish y las pasadas de red del entrenamiento.

Los datos de entrenamiento incluyen partidas clasicas con las puntuaciones Elo registradas de cada jugador. La evaluacion se realizo sobre 58.402 partidas clasicas retenidas (ambos jugadores 2400+, 4.764.307 posiciones) y sobre 816 partidas posteriores a todos los datos de entrenamiento (TWIC 1668-1673, 10 de octubre a 27 de noviembre de 2026, 71.548 posiciones). El modelo de resultado se valido sobre 80.341 partidas retenidas (6.537.913 posiciones) y sobre las 816 partidas nuevas. No se documenta en la informacion disponible el numero total de tokens ni la composicion completa del dataset, ni si hubo RLHF o DPO (no aplica en el sentido habitual).

Una innovacion destacable es el modo `fast`, pensado para cuando una GUI salta a una posicion sin el analisis de las jugadas anteriores: mantiene el 95,9 % de coincidencia en la primera eleccion y eleva la log loss solo 0,009 en jugadas y 0,013 en resultados. El modo `exact` reproduce las predicciones almacenadas con diferencias maximas observadas de 0,00235 en probabilidades de jugadas y 0,00239 en resultados.

## Capacidades

- Prediccion de jugadas humanas: probabilidad de cada jugada legal para jugadores con puntuaciones Elo dadas, con salida `MultiPV` (por defecto 5 jugadas mas probables).
- Pronostico de resultado: probabilidades de victoria, tablas y derrota para la posicion actual, desde la perspectiva del lado que mueve.
- Integracion UCI: funciona como motor en cualquier GUI de ajedrez (Nibbler, entre otras), con lineas `info string` que exponen probabilidades exactas.
- Reproduccion exacta del pipeline de entrenamiento en modo `exact`, incluyendo busquedas de Stockfish 18 y pasadas de red.
- Modo `fast` para posiciones sin historial de analisis previo.
- Sin dependencia de GPU: inferencia en CPU con AVX2.
- Multilingue: no aplica; la interfaz es UCI y los mensajes son en ingles.
- Tool calling / function calling: no disponible.
- Soporte de agentes: no disponible.

## Casos de uso

- Analisis de partidas propias: introducir la posicion y las puntuaciones Elo de ambos jugadores para obtener la probabilidad de cada jugada y detectar donde el jugador se desvio del comportamiento esperado para su nivel.
- Preparacion de aperturas contra un oponente concreto: dado el Elo del rival, el modelo estima que jugadas son mas probables en cada posicion, lo que permite orientar el repertorio hacia lineas que el rival probablemente elegira.
- Prediccion en directo de partidas: el pronostico de resultado (victoria/tablas/derrota) permite seguir la evolucion de una partida y cuantificar el cambio de expectativas tras cada jugada.
- Entrenamiento y docencia: comparar la jugada humana mas probable con la jugada optima segun Stockfish para identificar errores tipicos por franja de nivel.
- Investigacion sobre comportamiento humano en ajedrez: el modelo de jugadas ofrece una distribucion calibrada sobre jugadas legales, util para estudios de toma de decisiones y de sesgos por nivel.
- Herramientas de scouting y cobertura: generar informes sobre el estilo y las preferencias de jugadores a partir de sus puntuaciones y de las probabilidades de jugadas en posiciones tipicas.
- Integracion en GUIs y plataformas: al ser UCI, puede conectarse a Nibbler u otras interfaces para mostrar probabilidades por jugada y el pronostico de resultado durante el analisis.

## Benchmarks y rendimiento

Prediccion de jugadas (top-1, top-3 y log loss; menor log loss es mejor):

| Partidas | Modelo | Top-1 | Top-3 | Log loss |
|---|---|---:|---:|---:|
| 58.402 partidas clasicas retenidas, ambos 2400+ (4.764.307 posiciones) | CHOMP move model | 67,78 % | 92,34 % | 0,8869 |
| | BT4 fine-tuneada sola | 66,26 % | 91,49 % | 0,9353 |
| | DSC-315M sola | 64,00 % | 90,39 % | 0,9992 |
| 816 partidas posteriores al entrenamiento (TWIC 1668-1673; 71.548 posiciones) | CHOMP move model | 67,92 % | 92,38 % | 0,8817 |
| | BT4 fine-tuneada sola | 66,20 % | 91,45 % | 0,9401 |
| | DSC-315M sola | 63,29 % | 89,96 % | 1,0228 |

Pronostico de resultado:

| Conjunto | Entropia normalizada | Log loss | Error de calibracion |
|---|---:|---:|---:|
| 80.341 partidas retenidas (6.537.913 posiciones) | 0,7066 | 0,7438 | 0,0023 |
| 816 partidas nuevas (71.237 posiciones) | 0,6619 | 0,6908 | no disponible |

Fidelidad del modo `exact` frente a las predicciones almacenadas: coincidencia en 835 posiciones del modelo de jugadas y 845 del modelo de resultado en 10 partidas retenidas; diferencias maximas de 0,00235 (jugadas) y 0,00239 (resultados). En modo `fast`, coincidencia del 95,9 % en la primera eleccion y aumento de log loss de 0,009 (jugadas) y 0,013 (resultados).

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU.
- Memoria RAM: aproximadamente 4,5 GB libres.
- CPU: se requiere AVX2 en las descargas para Windows, Linux y Mac Intel.
- Sistemas operativos: Windows 10 o posterior; Linux x86-64 con glibc 2.35 o posterior; macOS 26 o posterior en Apple silicon y 14 o posterior en Intel.
- GPU recomendadas: no aplica; no se aprovecha GPU.
- Despliegue: binarios listos para ejecutar (descomprimir y seleccionar `chessds-chomp` en la GUI) o desde codigo fuente con Python 3.10+ y el paquete `chessds-chomp` (v1) mas Stockfish 18.
- Latencia: el ejemplo de la model card muestra 1,84 s en modo `fast` para una posicion; no se publican cifras de throughput.
- Cabe en cualquier equipo de consumo que cumpla los requisitos de CPU y memoria; no necesita GPU dedicada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ChessDS CHOMP | Prediccion de jugadas y resultado humanos (ensemble) | no disponible (incluye DSC-315M) | no aplica | Top-1 67,78 %, top-3 92,34 % en 2400+ | GPL-3.0-or-later | Hugging Face, binarios y codigo fuente |
| BT4 fine-tuneada por ChessDS | Red de politica (componente) | no disponible | no aplica | Top-1 66,26 %, top-3 91,49 % | no disponible | Incluida en CHOMP |
| DSC-315M | Red de politica (componente) | 315M (segun nombre) | no aplica | Top-1 64,00 %, top-3 90,39 % | no disponible | Incluida en CHOMP |
| Leela Chess Zero BT4-it332 | Red de politica | no disponible | no aplica | Usada como componente; sin metrica aislada publicada | no disponible | Proyecto Leela Chess Zero |

No se dispone de datos publicados de otros motores de prediccion de comportamiento humano comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No busca la mejor jugada: `bestmove` es la jugada mas probable para un humano con las puntuaciones dadas, no la optima segun un motor.
- Depende de las puntuaciones Elo introducidas; predicciones con ratings mal estimados o desconocidos pueden degradarse.
- El modo `fast` pierde precision respecto a `exact` (95,9 % de coincidencia en la primera eleccion y mayor log loss).
- Las listas de partidas de los conjuntos de 58.402 y 816 partidas estan publicadas, pero la lista de las 80.341 partidas del modelo de resultado no se publica, lo que limita la reproducibilidad completa de esa evaluacion.
- En modo `exact`, una de las 120 entradas del modelo de resultado (una correlacion de rangos cuyo orden de empate depende de la maquina) no se reproduce de forma identica.
- Requiere AVX2 en las descargas para Windows, Linux y Mac Intel; sin AVX2 no se puede ejecutar esa distribucion.
- Las descargas para macOS estan firmadas ad-hoc y no notarizadas: macOS las bloquea hasta eliminar la cuarentena con `xattr -dr com.apple.quarantine`.
- Licencia GPL-3.0-or-later: cualquier redistribucion o integracion debe cumplir las obligaciones de copyleft de la GPL.
- No se documentan sesgos especificos, riesgos de alucinacion en el sentido de modelos de lenguaje ni limitaciones de idioma; el ambito es exclusivamente el ajedrez.
- No se dispone de informacion sobre cuantizacion ni sobre formatos de pesos alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChessDS/chessds-chomp
- Repositorio de la red BT4 fine-tuneada y listas de partidas: https://huggingface.co/ChessDS/BT4_FT_ChessDS_Dec_26
- Codigo fuente (v1): https://github.com/ChessDS/chessds-chomp
- Sitio del proyecto: https://chessds.com/
- Proyecto Leela Chess Zero: no disponible en la informacion proporcionada
- Documentacion de Stockfish 18: no disponible en la informacion proporcionada
