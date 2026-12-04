# Convergent-ch/Arkonium-2.0-Quecto

## Resumen

Arkonium 2.0 Quecto es un motor de ajedrez minimalista desarrollado por Convergent, la variante mas pequena de la familia Arkonium. No es un modelo de lenguaje ni una red neuronal profunda: su funcion de evaluacion consta de exactamente 720 parametros aprendidos (2,8 KB en float32, 6,6 KB en JSON) que se combinan con una busqueda alfa-beta clasica escrita en Python puro. En tiempo de ejecucion solo requiere Python, `python-chess` y NumPy, sin GPU ni PyTorch.

El modelo resuelve el problema de construir un motor de ajedrez funcional con un presupuesto de parametros extremo, sirviendo como referencia de lo que se puede lograr con evaluacion lineal ajustada sobre datos de Stockfish. Su relevancia es mas didactica y experimental que practica: demuestra que una evaluacion de 528 pesos (mas 192 pesos de ordenacion de jugadas) puede alcanzar una fuerza medida de 1629 Elo en la escala `UCI_Elo` de Stockfish 18 a 1 segundo por jugada.

La arquitectura combina tablas de piezas-casillas, terminos de estructura de peones, seguridad del rey y amenazas, con un taper entre medio juego y final segun el material restante. La busqueda implementa profundizacion iterativa, PVS, tabla de transposicion, busqueda de quietud, extension de jaque, poda por nulas y killer moves.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Evaluacion lineal con taper (medio juego / final) sobre busqueda alfa-beta |
| Parametros totales | 720 (528 de evaluacion + 192 de move prior) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (motor de ajedrez, no modelo de lenguaje) |
| Tipos de cuantizacion | float32 (JSON de 6,6 KB); no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON (`quecto-2.0.json`) |

## Arquitectura y entrenamiento

La evaluacion se calcula siempre desde el lado que mueve y es simetrica: caracteristicas del bando activo menos las mismas del oponente con el tablero invertido, mas un termino de tempo. El valor se interpola entre medio juego y final segun el material restante: `eval = phase * middlegame + (1 - phase) * endgame`, y la puntuacion esperada se obtiene con `sigmoid(eval)`. Los 720 parametros se reparten en 280 pesos de medio juego (tablas piezas-casillas 6x32 con simetria izquierda/derecha, peligro y defensa del rey 5x7, peones pasados por fila, doblados/aislados/conectados, par de alfiles, torres en columnas abiertas y semiabiertas, escudo de peones del rey, amenazas, torre en septima y tempo), 248 pesos de final y 192 pesos de move prior (tipo de pieza x casilla destino 6x32, solo para ordenar jugadas).

El entrenamiento (`training/train_quecto.py`) tarda unos 15 minutos. Se usan 3.000.000 de posiciones con evaluaciones de Stockfish del dataset `Lichess/chess-position-evaluations` (CC0), con validacion sobre 100.000 posiciones de un shard distinto. Los 528 pesos de valor se ajustan mediante regresion logistica de la puntuacion esperada sobre las caracteristicas con taper, con Adam durante 6 epocas: entropia cruzada binaria de validacion 0,6197 (una prediccion constante obtendria 0,6931) y MSE de valor 0,1195. Los 192 pesos del move prior se entrenan con softmax sobre las jugadas legales de 600.000 posiciones, con top-1 de validacion del 12,5 % frente al 7,0 % de una jugada legal aleatoria.

La busqueda (`engine.py`) es un motor UCI con profundizacion iterativa, principal variation search, tabla de transposicion, busqueda de quietud sobre capturas y promociones de dama, extension de jaque, poda por nulas (profundidad 3 o mas, R = 3) y killer moves. El orden de jugadas es: jugada de hash, capturas por MVV-LVA, killers y finalmente el move prior aprendido. En Python puro alcanza unos 4.000-6.000 nodos por segundo.

## Capacidades

- Juego de ajedrez completo mediante protocolo UCI, compatible con cualquier GUI de ajedrez.
- Soporte de `go movetime`, `go wtime/btime/winc/binc` y `go depth`.
- Evaluacion posicional con tablas piezas-casillas, estructura de peones, seguridad del rey y amenazas.
- Busqueda con poda y extensiones (PVS, TT, quiescence, null-move, killer moves).
- Uso programatico desde Python mediante `engine.Engine()` y `e.go(board, movetime=...)`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (no es un modelo de lenguaje).
- No requiere GPU en tiempo de ejecucion.

## Casos de uso

- Motor de referencia para ensenar arquitectura de motores de ajedrez: con solo 720 parametros y un unico fichero JSON, es un caso de estudio ideal para explicar evaluacion tapered, ordenacion de jugadas y busqueda alfa-beta en cursos y talleres.
- Analisis ligero en entornos con recursos minimos: al ejecutarse en Python puro sin GPU, puede desplegarse en Raspberry Pi, contenedores pequenos o portatiles antiguos para analisis de partidas a baja profundidad.
- Bot de ajedrez para aplicaciones educativas o jugadores principiantes: su fuerza de 1629 Elo en escala Stockfish lo hace apropiado como oponente calibrado para niveles iniciales e intermedios.
- Pruebas de integracion de protocolos UCI: sirve como motor de pruebas rapido para validar GUIs, orquestadores de torneos o pipelines de evaluacion que necesitan un motor UCI ligero y determinista.
- Baseline en investigacion sobre ajuste de evaluacion: el script de entrenamiento y los resultados de validacion permiten reproducir experimentos de regresion logistica sobre caracteristicas de ajedrez y comparar con variantes de mayor tamano de la familia Arkonium.
- Componente de generacion de datos o etiquetado rapido: puede usarse para filtrar posiciones triviales o preordenar jugadas candidatas antes de pasarlas a un motor mayor, aprovechando su bajo coste computacional.

## Benchmarks y rendimiento

Fuerza medida contra Stockfish 18 con `UCI_LimitStrength`, Threads 1, Hash 16 MB, 1 segundo por jugada, 6 parejas de aperturas por ajuste (48 partidas, semilla 57501, colores intercambiados, 200 plies tras la apertura):

| Ajuste Stockfish 18 | Victorias | Tablas | Derrotas | Sin terminar |
|---|---|---|---|---|
| 1320 | 11 | 0 | 0 | 1 |
| 1500 | 3 | 0 | 7 | 2 |
| 1700 | 4 | 2 | 5 | 1 |
| 1900 | 3 | 1 | 7 | 1 |

Estimacion: **1629 [1525, 1742]** en la escala `UCI_Elo` de Stockfish 18 (intervalo de confianza del 95 %).

Metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Entropia cruzada binaria de validacion (valor) | 0,6197 |
| Baseline de prediccion constante | 0,6931 |
| MSE de valor | 0,1195 |
| Top-1 del move prior (validacion) | 12,5 % |
| Baseline de jugada legal aleatoria | 7,0 % |

## Requisitos de hardware

- VRAM: 0 GB; el motor no usa GPU en tiempo de ejecucion.
- GPU: no requiere ninguna. El campo `player_device: "cuda"` del fichero de resultados es un valor por defecto del script de rating, no una dependencia real.
- CPU: cualquier CPU moderna es suficiente; el cuello de botella es el interprete de Python (4.000-6.000 nodos por segundo).
- Memoria RAM: minima (parametros en JSON de 6,6 KB, tabla de transposicion configurable).
- Cabe en cualquier dispositivo con Python 3, incluidos Raspberry Pi y contenedores ligeros.
- Despliegue: directo con `python engine.py` o `quecto.bat` en Windows; compatible con cualquier GUI UCI. No aplican vLLM, llama.cpp, Ollama ni TGI (no es un LLM).
- Latencia y throughput: limitados por la busqueda en Python, aproximadamente 50-100 veces mas lenta que un motor compilado; a 1 segundo por jugada la fuerza medida es 1629 Elo.

## Comparativa con modelos similares

| Modelo | Parametros | Rating (escala Stockfish 18) | Licencia |
|---|---|---|---|
| Arkonium 1.6-Max | 58,3 M | 3096 a 1,5 s | no disponible en la informacion |
| Arkonium 2.0 Lightning | 5,4 M | 2922 a 0,1 s | no disponible en la informacion |
| Arkonium 0.9 | 25,2 M | 2910 a 0,5 s | no disponible en la informacion |
| Arkonium 1.6-Lite | 3,7 M | unos 2790 (estimado) | no disponible en la informacion |
| Arkonium 2.0 Nano | 79.565 | ver su model card | no disponible en la informacion |
| **Arkonium 2.0 Quecto** | **720** | **1629 a 1 s** | **Apache-2.0** |

Las valoraciones se midieron con controles de tiempo distintos, por lo que la tabla refleja la familia mas que una clasificacion estricta. No se dispone de datos de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Velocidad: la busqueda en Python es aproximadamente 50-100 veces mas lenta que un motor compilado; la mayor parte de la fuerza restante vendria de una busqueda mas rapida, no de mas parametros.
- Escala de rating: 1629 se mide en la escala `UCI_Elo` de Stockfish 18, no es comparable con Elo FIDE ni con ratings de plataformas online.
- Tamano de muestra: el intervalo es amplio (48 partidas), lo que reduce la precision de la estimacion.
- Move prior debil: con un top-1 del 12,5 %, solo sirve para ordenar jugadas en la busqueda, no como evaluacion autonoma.
- Sin capacidades de lenguaje, vision ni tool calling: no es un modelo de IA generativa.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conviene revisar las obligaciones de aviso de licencia y cambios en el codigo derivado.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un LLM, pero la evaluacion puede estar sesgada por la distribucion del dataset de Lichess y por el ajuste a las evaluaciones de Stockfish.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-2.0-Quecto
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Arkonium 1.6-Max: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Arkonium 2.0 Lightning: https://huggingface.co/Convergent-ch/Arkonium-2.0-Lightning
- Arkonium 0.9: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Arkonium 1.6-Lite: https://huggingface.co/Convergent-ch/Arkonium-1.6-Lite
- Arkonium 2.0 Nano: https://huggingface.co/Convergent-ch/Arkonium-2.0-Nano
