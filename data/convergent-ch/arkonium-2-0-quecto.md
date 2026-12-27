# Convergent-ch/Arkonium-2.0-Quecto

## Resumen

Arkonium 2.0 Quecto es un motor de ajedrez de tamano minimo desarrollado por Convergent, un laboratorio de IA independiente con sede en Suiza. A diferencia de los motores basados en redes neuronales, Quecto no emplea ningun tipo de red neuronal ni GPU: su evaluacion se compone de exactamente 720 parametros aprendidos (2,8 KB en float32) sobre los que se ejecuta una busqueda alfa-beta clasica implementada en Python puro con las librerias `python-chess` y NumPy.

El modelo resuelve el problema de disponer de un motor de ajedrez funcional y ligero para entornos con recursos muy limitados. Su fuerza medida es de 1629 puntos en la escala UCI_Elo de Stockfish 18 (intervalo de confianza del 95 %: [1525, 1742]) a 1 segundo por jugada sobre CPU, lo que lo situa en un nivel de club aficionado bajo pese a su tamano extremadamente reducido.

Es relevante por su caracter didactico y experimental: demuestra que una evaluacion de posicion aprendida con regresion logistica sobre 3 millones de posiciones de Lichess puede combinarse con una busqueda alfa-beta clasica para obtener un motor jugable con solo 720 parametros, sin dependencias de aprendizaje profundo en tiempo de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evaluacion lineal con features de tablero (piece-square tables, estructura de peones, seguridad del rey, etc.) y busqueda alfa-beta clasica |
| Parametros totales | 720 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (motor de ajedrez basado en estado de tablero, no en secuencia de texto) |
| Tipos de cuantizacion | no disponible; pesos en float32 (2,8 KB) y JSON (6,6 KB) |
| Idiomas soportados | no aplica (interfaz UCI, sin procesamiento de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`quecto-2.0.json`) |

## Arquitectura y entrenamiento

La evaluacion se calcula siempre desde el punto de vista del bando que mueve y es simetrica: features del bando que mueve menos las mismas features del oponente con el tablero invertido, mas un termino de tempo. El valor se interpola entre medio juego y final segun la fase derivada del material restante: `eval = phase * middlegame + (1 - phase) * endgame`, y la puntuacion esperada se obtiene con una sigmoide sobre ese valor.

Los 720 parametros se reparten en tres grupos: 280 pesos de medio juego (piece-square tables de 6 tipos de pieza x 32 casillas con simetria izquierda/derecha, peligro del rey 5x7, defensa del rey 5x7, peones pasados por fila, peones doblados/aislados/conectados, par de alfiles, torres en columnas abiertas y semiabiertas, escudo de peones del rey, amenazas, torre en septima fila y tempo), 248 pesos de final (piece-square tables, peligro del rey, peones pasados y libres, estructura de peones, par de alfiles, columnas de torre, amenazas, torre en septima y tempo) y 192 pesos de prior de movimientos (tipo de pieza movida x casilla destino, 6x32 con simetria) que solo se usan para ordenar movimientos en la busqueda.

El entrenamiento se realiza con `training/train_quecto.py` en unos 15 minutos sobre 3 millones de posiciones con evaluaciones de Stockfish del dataset Lichess/chess-position-evaluations (CC0), con 100 000 posiciones de validacion de un shard separado. Los 528 pesos de valor se ajustan por regresion logistica de la puntuacion esperada sobre las features taperadas con Adam durante 6 epocas (entropia cruzada binaria de validacion 0,6197 frente a 0,6931 de una prediccion constante; MSE de valor 0,1195). Los 192 pesos del prior se entrenan con softmax sobre los movimientos legales de 600 000 posiciones, obteniendo un top-1 de validacion del 12,5 % frente al 7,0 % de un movimiento legal aleatorio. La busqueda incluye profundizacion iterativa con principal variation search, tabla de transposiciones, busqueda de quiescencia sobre capturas y promociones de dama, extension de jaque, poda de movimiento nulo (profundidad 3 o mas, R=3) y killer moves; el orden de movimientos es hash move, capturas por MVV-LVA, killers y, por ultimo, el prior aprendido.

## Capacidades

- Juego de ajedrez completo mediante interfaz UCI, compatible con cualquier GUI de ajedrez que cargue `quecto.bat` (Windows) o `python engine.py`.
- Soporte de comandos UCI `go movetime`, `go wtime/btime/winc/binc` y `go depth`.
- Busqueda alfa-beta con profundizacion iterativa, principal variation search, tabla de transposiciones, quiescencia, extension de jaque, poda de movimiento nulo y killer moves.
- Evaluacion posicional simetrica con 720 parametros aprendidos (medio juego y final con interpolacion por fase).
- Prior de movimientos aprendido para ordenar la busqueda.
- Uso programatico desde Python: `engine.Engine()` expone el metodo `go(board, movetime=...)`.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni razonamiento multi-paso fuera del arbol de busqueda de ajedrez.

## Casos de uso

- Analisis de partidas en entornos sin GPU: Quecto puede cargarse como motor UCI en cualquier GUI de ajedrez y analizar posiciones en CPU con solo Python, `python-chess` y NumPy instalados, lo que resulta adecuado para portatiles antiguos o contenedores ligeros.
- Docencia de motores de ajedrez: al tener solo 720 parametros y un codigo de busqueda legible en Python, es un caso de estudio ideal para explicar como se combinan evaluacion aprendida y busqueda alfa-beta en un curso de IA o de programacion de motores.
- Experimentacion en aprendizaje por refuerzo y regresion logistica sobre features de ajedrez: el repositorio incluye scripts de entrenamiento (`train_quecto.py`) y evaluacion (`rate.py`) que permiten reproducir el pipeline completo con el dataset Lichess/chess-position-evaluations.
- Bot de ajedrez para foros, chats o demos web: su tamano (2,8 KB de pesos) y la ausencia de dependencias pesadas permiten integrarlo en servicios ligeros donde un motor como Stockfish completo seria excesivo.
- Evaluacion rapida de posiciones en pipelines de datos: el metodo `go` con `movetime` bajo permite obtener jugadas o evaluaciones de forma programatica desde Python para tareas de filtrado o etiquetado de posiciones.
- Benchmark de referencia para motores minimos: sirve como linea base reproducible (protocolo de 48 partidas contra Stockfish 18 con `UCI_LimitStrength` en cuatro niveles, 1 s por jugada, seed 57501) para comparar futuras variantes de la familia Arkonium u otros motores de parametros reducidos.
- Prototipado de interfaces UCI: al implementar los comandos basicos de UCI en Python puro, puede usarse como esqueleto para probar integraciones con GUIs o herramientas de analisis antes de sustituirlo por un motor compilado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Fuerza estimada (escala UCI_Elo de Stockfish 18, 1 s/jugada) | 1629 [1525, 1742] (IC 95 %) |
| Partidas del protocolo | 48 (6 pares de aperturas por nivel, colores intercambiados) |
| Stockfish 18 en 1320 | 11 victorias, 0 tablas, 0 derrotas, 1 sin terminar |
| Stockfish 18 en 1500 | 3 victorias, 0 tablas, 7 derrotas, 2 sin terminar |
| Stockfish 18 en 1700 | 4 victorias, 2 tablas, 5 derrotas, 1 sin terminar |
| Stockfish 18 en 1900 | 3 victorias, 1 tabla, 7 derrotas, 1 sin terminar |
| Entropia cruzada binaria de validacion (valor) | 0,6197 (prediccion constante: 0,6931) |
| MSE de valor (validacion) | 0,1195 |
| Top-1 del prior de movimientos (validacion) | 12,5 % (movimiento legal aleatorio: 7,0 %) |
| Velocidad de busqueda | 4 000-6 000 nodos por segundo en Python puro |

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta integramente en CPU.
- GPU recomendadas: no aplica; el campo `player_device` de `results/rating-1s.json` lee "cuda" por un valor por defecto del script de rating, pero Quecto no usa GPU.
- Cabe en cualquier CPU consumer: los pesos ocupan 2,8 KB en float32 (6,6 KB en JSON) y las dependencias son Python, `python-chess` y NumPy.
- Opciones de despliegue: ejecucion directa con `python engine.py` o `quecto.bat` en Windows como motor UCI; integracion programatica desde Python con `engine.Engine()`. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de ajedrez.
- Latencia y throughput: la busqueda alcanza aproximadamente 4 000-6 000 nodos por segundo en Python puro, entre 50 y 100 veces mas lenta que un motor compilado; el protocolo de fuerza usa 1 segundo por jugada.

## Comparativa con modelos similares

| Modelo | Parametros | Fuerza (escala Stockfish 18) | Control de tiempo | Licencia |
|---|---|---|---|---|
| Arkonium 2.0 Quecto | 720 | 1629 | 1 s | Apache-2.0 |
| Arkonium 2.0 Nano | 79 565 | no disponible en esta ficha | no disponible | no disponible en esta ficha |
| Arkonium 1.6-Lite | 3,7 M | aprox. 2790 (estimacion) | no disponible | no disponible en esta ficha |
| Arkonium 0.9 | 25,2 M | 2910 | 0,5 s | no disponible en esta ficha |
| Arkonium 2.0 Lightning | 5,4 M | 2922 | 0,1 s | no disponible en esta ficha |
| Arkonium 1.6-Max | 58,3 M | 3096 | 1,5 s | no disponible en esta ficha |

Las valoraciones se midieron con controles de tiempo distintos, por lo que la tabla refleja la composicion de la familia Arkonium mas que una clasificacion estricta. Quecto es el miembro mas pequeno de la familia y el unico sin red neuronal.

## Limitaciones y advertencias

- Velocidad: la busqueda esta escrita en Python y es entre 50 y 100 veces mas lenta que un motor compilado; segun el autor, la mayor parte de la fuerza restante vendria de una busqueda mas rapida y no de mas parametros.
- Escala de fuerza: la valoracion de 1629 corresponde a la escala `UCI_Elo` de Stockfish 18 y no es comparable con ratings FIDE ni con ratings online.
- Tamano de muestra: el intervalo de confianza es amplio (48 partidas), lo que reduce la precision de la estimacion.
- Prior de movimientos debil: el top-1 del prior es del 12,5 %, por lo que solo debe usarse para ordenar movimientos en la busqueda y no como politica autonoma.
- Sin capacidades de lenguaje natural: no es un modelo de lenguaje, no procesa texto ni idiomas, y no dispone de tool calling, vision ni agentes.
- Licencia Apache-2.0: permite uso comercial y modificacion, siempre que se conserven los avisos de copyright y licencia; el dataset de entrenamiento Lichess/chess-position-evaluations es CC0.
- Caveat de produccion: la ausencia de GPU y de dependencias de aprendizaje profundo simplifica el despliegue, pero el rendimiento en nodos por segundo limita su uso en escenarios que requieran analisis profundo en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Quecto
- Pagina del modelo en Convergent: https://convergent-web.vercel.app/models/arkonium-2-0-quecto
- Pagina "About" de Convergent: https://convergent-web.vercel.app/about
- Listado de modelos de Convergent: https://convergent-web.vercel.app/models
- Dataset Lichess/chess-position-evaluations: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Arkonium 1.6-Max: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Arkonium 2.0 Lightning: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Arkonium 0.9: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Arkonium 1.6-Lite: https://huggingface.co/Convergent-ch/Arkonium-1.6-Lite
- Arkonium 2.0 Nano: https://huggingface.co/Convergent-ch/Arkonium-2.0-Nano
