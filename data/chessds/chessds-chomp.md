# ChessDS/chessds-chomp

## Resumen

ChessDS CHOMP (Chess Human Outcome and Move Prediction) es un motor de ajedrez en formato UCI que predice el comportamiento de jugadores humanos fuertes en lugar de buscar la mejor jugada. Desarrollado por ChessDS, combina dos modelos —el modelo de jugadas CHOMP y el modelo de resultado CHOMP— que para cada posicion devuelven la probabilidad de cada jugada legal y un pronostico del resultado de la partida (victoria, tablas o derrota) condicionado a las puntuaciones Elo de ambos jugadores.

Se distribuye empaquetado con todo lo que necesita: Stockfish 18 para el analisis en los ajustes de entrenamiento y cuatro redes neuronales (DSC-315M, Leela BT4 ajustada por ChessDS, Leela Chess Zero BT4-it332 y la red de politica v12 de ChessDS). No requiere GPU y el paquete completo ocupa unos 3 GB (el repositorio de Hugging Face, 11,7 GB). Su relevancia radica en que modela la toma de decisiones humana, no el juego optimo, lo que lo hace util para analisis de jugadores, entrenamiento y prediccion de resultados con calibracion muy alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (motor UCI con dos modelos: move model y result model; usa Stockfish 18 y cuatro redes neuronales como entradas) |
| Parametros totales | no disponible (incluye red DSC-315M y redes Leela BT4; el total no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (interfaz UCI, independiente del idioma) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | no disponible (distribucion como ejecutable + carpeta `data` con modelos y redes; repo de 11,7 GB) |

## Arquitectura y entrenamiento

CHOMP es un motor UCI que no realiza busqueda de la mejor jugada: `bestmove` devuelve la jugada mas probable para un jugador humano con las puntuaciones dadas. Se compone de dos modelos ensamblados: el modelo de jugadas, que produce una distribucion de probabilidad sobre todas las jugadas legales, y el modelo de resultado, que pronostica victoria, tablas o derrota antes de cada jugada. Ambos consumen como entradas el analisis de Stockfish 18 en los ajustes de entrenamiento y las salidas de cuatro redes neuronales: DSC-315M, Leela BT4 ajustada por ChessDS, Leela Chess Zero BT4-it332 y la red de politica v12 de ChessDS.

El entrenamiento se evaluo sobre 80.341 partidas retenidas (6.537.913 posiciones) para el modelo de resultado y 58.402 partidas clasicas retenidas con ambos jugadores por encima de 2400 Elo (4.764.307 posiciones) para el modelo de jugadas. El motor reconstruye sus propias entradas: en modo `exact` reproduce las busquedas de Stockfish del entrenamiento y las predicciones almacenadas (diferencias maximas observadas de 0,00235 en jugadas y 0,00239 en resultados); en modo `fast` (por defecto), la primera eleccion coincide en el 95,9% de las posiciones y el log loss sube 0,009 en jugadas y 0,013 en resultados.

## Capacidades

- Prediccion de jugadas humanas: devuelve las `MultiPV` jugadas mas probables (por defecto 5) con su probabilidad.
- Pronostico de resultado de partida (victoria, tablas, derrota) condicionado a las puntuaciones Elo de ambos jugadores.
- Interfaz UCI compatible con GUIs de ajedrez estandar.
- No realiza busqueda de la mejor jugada; su objetivo es modelar el comportamiento humano.
- Ejecucion sin GPU, con CPU que soporte AVX2 en Windows, Linux y Mac Intel.
- Modos de ejecucion `exact` y `fast` para equilibrar fidelidad y velocidad.
- No dispone de capacidades de generacion de texto, codigo, vision ni audio: es un motor de ajedrez especializado.

## Casos de uso

- Analisis de jugadores humanos: dado un historial de partidas, el modelo estima que jugadas son plausibles para un jugador de un Elo concreto, util para detectar jugadas atipicas o fuera de perfil.
- Prediccion de resultados en directo: el modelo de resultado ofrece probabilidades calibradas (error de calibracion 0,0023) condicionadas a las puntuaciones, adecuado para plataformas de seguimiento de partidas.
- Entrenamiento y estudio de aperturas: al mostrar la distribucion de jugadas humanas probables en cada posicion, ayuda a preparar repertorios orientados a lo que realmente juegan los rivales.
- Investigacion sobre comportamiento humano en ajedrez: el conjunto de metricas (entropia normalizada, log loss, calibracion) permite comparar modelos de decision humana frente a motores de juego optimo.
- Integracion en GUIs de ajedrez: al ser un motor UCI con binarios listos para Windows, Linux y Mac, se puede seleccionar directamente en cualquier GUI compatible.
- Deteccion de anomalias y fair play: comparar las jugadas reales con las probabilidades del modelo para un Elo dado puede senalar desviaciones respecto al comportamiento esperado.
- Docencia y coaching: explicar por que una jugada es probable para un humano de cierto nivel, complementando el analisis de Stockfish.

## Benchmarks y rendimiento

Pronostico de resultado (80.341 partidas retenidas, 6.537.913 posiciones):

| Modelo | Entropia normalizada | Log loss | Error de calibracion |
|---|---:|---:|---:|
| CHOMP result model | 0,7066 | 0,7438 | 0,0023 |
| DSC-315M solo | 0,7373 | 0,7760 | 0,0060 |
| Leela BT4-it332 solo | 0,8120 | 0,8547 | 0,0712 |

Prediccion de jugadas (58.402 partidas clasicas retenidas, ambos jugadores 2400+, 4.764.307 posiciones):

| Modelo | Top-1 | Top-3 | Log loss |
|---|---:|---:|---:|
| CHOMP move model | 67,78% | 92,34% | 0,8869 |
| BT4 ajustada sola | 66,26% | 91,49% | 0,9353 |
| DSC-315M solo | 64,00% | 90,39% | 0,9992 |
| Leela BT4-it332 solo | 58,85% | 86,63% | 1,2740 |

## Requisitos de hardware

- No requiere GPU; funciona en CPU.
- CPU con AVX2 obligatoria en Windows, Linux (x86-64, glibc 2.35 o superior) y Mac Intel.
- Memoria libre: unos 4,5 GB.
- Sistemas operativos: Windows 10 o superior, Linux x86-64, macOS 26 o superior en Apple silicon y macOS 14 o superior en Intel.
- Descarga lista para ejecutar de unos 3 GB (el repositorio de Hugging Face ocupa 11,7 GB).
- Opciones de despliegue: binarios precompilados para Windows x64, Linux x64 y Mac, o ejecucion desde codigo fuente con Python 3.10+ y Stockfish 18.
- Latencia: en modo `fast`, el ejemplo de la model card reporta 1,84 s por posicion; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento destacado | Licencia |
|---|---|---|---|---|---|
| ChessDS CHOMP | Prediccion de jugadas y resultado humanos (UCI) | no disponible (incluye DSC-315M y redes Leela BT4) | no disponible | Top-1 67,78%; log loss resultado 0,7438 | GPL-3.0-or-later |
| Stockfish 18 | Motor de busqueda, juego optimo | no disponible | no disponible | Se usa como entrada de analisis en CHOMP | GPL-3.0 |
| Leela Chess Zero BT4-it332 | Red neuronal de ajedrez con busqueda | no disponible | no disponible | Top-1 58,85% en prediccion humana | GPL-3.0 |
| DSC-315M | Red neuronal de ajedrez de ChessDS | 315M (segun nombre) | no disponible | Top-1 64,00%; log loss resultado 0,7760 | no disponible |

## Limitaciones y advertencias

- No busca la mejor jugada: `bestmove` es la jugada mas probable para un humano, no la optima; no debe usarse como motor de juego fuerte.
- El modelo de resultado y el de jugadas estan condicionados a las puntuaciones Elo registradas; sin ese dato (como en Leela BT4-it332) el rendimiento cae.
- Las metricas publicadas corresponden a los modelos sobre las entradas calculadas en entrenamiento; el modo `fast` introduce degradacion (log loss +0,009 en jugadas y +0,013 en resultados, coincidencia del 95,9% en primera eleccion).
- La lista de las 80.341 partidas de evaluacion del modelo de resultado no esta publicada, lo que limita la reproducibilidad completa de esa metrica.
- Las descargas para Mac estan firmadas ad-hoc y no notarizadas; macOS las bloquea hasta eliminar la cuarentena con `xattr`.
- Licencia GPL-3.0-or-later: cualquier distribucion derivada debe respetar las obligaciones copyleft de la GPL.
- No se dispone de informacion sobre sesgos, cobertura de idiomas ni riesgos de alucinacion en el sentido habitual de modelos de lenguaje, al tratarse de un motor de ajedrez especializado.

## Enlaces

- Hugging Face: https://huggingface.co/ChessDS/chessds-chomp
- Repositorio de partidas de evaluacion BT4_FT_ChessDS_Dec_26: https://huggingface.co/ChessDS/BT4_FT_ChessDS_Dec_26
- Codigo fuente: https://github.com/ChessDS/chessds-chomp
- Sitio del autor: https://chessds.com/
