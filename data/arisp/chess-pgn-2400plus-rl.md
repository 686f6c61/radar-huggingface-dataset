# Arisp/chess-pgn-2400plus-rl

## Resumen
Arisp/chess-pgn-2400plus-rl (que el autor tambien identifica como chess-pgn-strong-rl) es un modelo de transformer a nivel de caracter que juega al ajedrez generando la notacion PGN movida a movida, un caracter cada vez. Lo desarrolla el autor independiente Arisp y deriva mediante fine-tuning por refuerzo implicito del modelo base Arisp/chess-pgn-strong, a su vez entrenado con partidas de Lichess de jugadores con rating 2400 o superior.

Con 50.997.248 parametros y una ventana de 1.024 caracteres, el modelo no ejecuta un motor de busqueda: predice la siguiente secuencia de caracteres de la PGN condicionada por el historial de movimientos. El fine-tuning aplica imitacion ponderada por resultado (solo los movimientos del ganador reciben perdida, mas una regularizacion KL de 0,01 hacia el modelo base) sin self-play ni motor.

Es relevante porque demuestra que se puede inclinar un modelo de lenguaje a nivel de caracter hacia lineas mas ganadoras manteniendo la distribucion humana de juego: en evaluacion contra Stockfish de Lichess sube hasta +190 puntos Glicko-2 a temperatura 0,01, y mejora en puzzles a todas las temperaturas. El repositorio ocupa 0,4 GB, tiene 14 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (clase PGNTransformer, definida en el repositorio) |
| Parametros totales | 50.997.248 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no declara cuantizaciones publicadas) |
| Idiomas soportados | No disponible (el dominio es PGN de ajedrez, no texto natural) |
| Licencia | MIT |
| Formato de pesos | Safetensors (model.safetensors) con config.json; libreria pytorch |

## Arquitectura y entrenamiento
El modelo reutiliza exactamente la arquitectura del modelo base: un transformer a nivel de caracter que lee la PGN como texto plano, caracter a caracter, y genera los movimientos en notacion San. La configuracion se carga desde el campo `architecture` de config.json y la clase `PGNTransformer` se distribuye junto a los pesos. Los parametros totales en metadatos del Hub son 50.997.248 y la ventana de contexto es de 1.024 caracteres, lo que en la practica cubre unas 80 a 100 jugadas de una partida.

El entrenamiento adicional (RL) es imitacion ponderada por resultado, offline: se usaron las 6.169.600 partidas de rating 2400+ del propio set de entrenamiento del modelo base que terminaron de forma normal (no por tiempo, abandono o infraccion de reglas), en una sola pasada. En cada partida decisiva el modelo se coloca en el lado ganador y solo los caracteres de los movimientos del vencedor reciben entropia cruzada de siguiente caracter; los movimientos del perdedor y los numeros de jugada son contexto. En tablas se asigna al azar un bando con peso 0,5. Se anade una penalizacion KL de 0,01 por caracter frente al modelo base para permanecer cerca de la distribucion humana original. Optimizador AdamW, tasa de aprendizaje 1e-05 y 256 partidas por paso. No hay self-play, ni motor, ni rollouts; cada paso de gradiente solo aumenta la probabilidad de movimientos jugados por humanos, desplazando el sesgo hacia los que ganaron.

## Capacidades
- Generacion de movimientos de ajedrez en notacion SAN/PGN a partir del historial de la partida, leyendo la PGN como texto.
- Juego completo de partidas a nivel de aficionado fuerte del rango 2400+ (no es un motor), con temperatura configurable (0, 0,001, 0,01, 0,1, 1).
- Reintento de legalidad: `generate_moves` puede devolver `None` si tras cinco intentos el movimiento generado es ilegal.
- Inferencia en CPU o GPU (el ejemplo del autor usa `dev="cpu"`).
- No tiene soporte documentado de tool calling, function calling, agentes, vision, audio ni multilinguismo de texto natural.

## Casos de uso
- Analisis de estilos de juego humano: al modelar la distribucion de movimientos de jugadores 2400+ y estar regularizado hacia ella, permite estudiar que movimientos son tipicos en un rango y como cambia su probabilidad cuando se condiciona a lineas ganadoras.
- Generacion de partidas sinteticas plausibles para aumentacion de datos: se pueden muestrear partidas completas con `temperature` baja o media para construir datasets de PGN con distribucion humana verosimil, sin depender de partidas reales.
- Evaluacion comparativa de agentes: sirve como referencia humana estilizada (su top-1 coincide con el movimiento humano en un 53,9% de las posiciones) frente a la que medir la humanidad de otros modelos o bots.
- Investigacion en RL implicito y aprendizaje por imitacion ponderada: es un caso reproducible de recompensa basada en resultado sin motor, con scripts publicados (`rl_pgn_games.py` y `eval.py`).
- Docencia y divulgacion sobre ajedrez por ordenador: el modelo ilustra las diferencias entre un motor de busqueda (Stockfish) y un modelo generativo de secuencias, con metricas de rating Glicko-2 frente a niveles calibrados de Fairy-Stockfish.
- Prototipos de tutor de ajedrez orientado a lineas humanas: al no aprender jugadas que ningun humano juega, sus predicciones top-k (53,9% / 80,4% / 88,3% en top-1/top-3/top-5) pueden usarse para sugerir lo que haria un jugador fuerte en un rango dado, siempre con verificacion de legalidad.

## Benchmarks y rendimiento
Evaluacion del autor con el mismo codigo para ambos modelos (`eval.py` en la rama archive de AriSpiesberger/Memorize). Partidas contra niveles 1, 3, 5, 7 y 8 de Stockfish de Lichess (Fairy-Stockfish), 100 partidas por nivel desde 50 aperturas; rating Glicko-2 calibrado con los niveles 1, 3 y 5 (intervalo del 95% aproximado de +/-74):

| Temperatura | chess-pgn-strong | Este modelo | Cambio |
|---|---|---|---|
| 0,001 | 1790 | 1885 | +95 |
| 0,01 | 1778 | 1969 | +190 |
| 0,1 | 1735 | 1861 | +126 |
| 1 | 1278 | 1405 | +127 |

Puzzles de Lichess con su historial (2.000 por cada nivel 1050, 2400, 2600 y 2800), rating de puzzles:

| Temperatura | chess-pgn-strong | Este modelo |
|---|---|---|
| 0,001 | 1192 | 1271 |
| 0,01 | 1189 | 1269 |
| 0,1 | 1186 | 1270 |
| 1 | 1021 | 1074 |

Humanidad del movimiento (posiciones retenidas de partidas del mismo rango, temperatura 0,001):

| Metrica | chess-pgn-strong | Este modelo |
|---|---|---|
| Movimiento humano en top-1 | 53,6% | 53,9% |
| Movimiento humano en top-3 | 79,1% | 80,4% |
| Movimiento humano en top-5 | 89,7% | 88,3% |
| Score esperado perdido frente al mejor de Stockfish (profundidad 12) | 5,94% | 6,11% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto general en la informacion disponible, ya que el modelo es especifico de ajedrez.

## Requisitos de hardware
- VRAM estimada para inferencia en precision completa: en torno a 0,2 GB de pesos (50,997 millones de parametros a 32 bits) mas activaciones de una ventana de 1.024 caracteres; cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: ninguna en particular; el ejemplo del autor se ejecuta en CPU (`dev="cpu"`). Cualquier GPU con 1 GB o mas es suficiente.
- Cabe en GPU consumer: si, en practicamente todas (GTX 10xx en adelante, RTX 4090, etc.).
- Opciones de despliegue: carga directa con PyTorch y safetensors usando `config.json` y `pgn_model.py` del propio repositorio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el coste es el de generar decenas de caracteres por movimiento con un transformer de 51 millones de parametros, con reintentos si el movimiento resultante es ilegal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Notas |
|---|---|---|---|---|---|
| Arisp/chess-pgn-2400plus-rl (este) | 50.997.248 | 1.024 caracteres | 1885 Glicko-2 a temp 0,001; 1969 a 0,01; 1271 en puzzles | MIT | PGN a nivel de caracter; fine-tuning RL sobre el base |
| Arisp/chess-pgn-strong | No disponible (misma arquitectura segun el autor) | 1.024 caracteres | 1790 Glicko-2 a temp 0,001; 1192 en puzzles | MIT | Modelo base, imitacion de jugadores 2400+ |
| Arisp/chess-board-strong | No disponible | No disponible | No disponible | MIT | Ve la posicion actual en tablero en lugar de la PGN |
| Arisp/chess-board-strong-rl | No disponible | No disponible | No disponible | MIT | Variante con self-play por tablero |

El autor recomienda, si no hay preferencia clara, tomar chess-board-strong o chess-board-weak, lo que sugiere que las variantes por tablero son el punto de partida previsto frente a las variantes PGN.

## Limitaciones y advertencias
- Solo conoce la posicion a partir del historial de movimientos en texto; no se le alimenta un tablero, por lo que puede cometer errores derivados de la representacion.
- Ocasionalmente genera movimientos ilegales; la funcion `generate_moves` reintenta hasta cinco veces y devuelve `None` si no encuentra uno valido. En produccion hay que validar siempre con una libreria de ajedrez.
- La ventana de 1.024 caracteres deja de cubrir la partida a partir de aproximadamente la jugada 80-100.
- Juega como un jugador fuerte de su rango, con errores incluidos: no es un motor y no debe usarse como sustituto de Stockfish para analisis exacto.
- El objetivo del entrenamiento es la conducta humana, no la maxima fuerza: solo aprende movimientos que algun humano haya jugado, de modo que no puede descubrir recursos fuera de las lineas humanas.
- La humanidad del movimiento empeora ligeramente en top-5 y en score esperado perdido respecto al base (88,3% frente a 89,7%; 6,11% frente a 5,94%).
- Licencia MIT en el Hub; el autor no aplica restricciones comerciales declaradas, pero conviene revisar los terminos de las fuentes de partidas (Lichess) si se redistribuyen datos derivados.
- Riesgo de alucinacion en el sentido de secuencias de movimientos legales pero erroneas o poco realistas; el muestreo a temperatura 1 degrada el rendimiento (1405 Glicko-2 frente a 1885 a temperatura 0,001).
- Sesgo hacia la distribucion de jugadores 2400+ de Lichess; en otros rangos o controles de tiempo su comportamiento puede diferir.
- El nombre del modelo en el Hub (chess-pgn-2400plus-rl) y el titulo de la model card (chess-pgn-strong-rl) no coinciden, y el ejemplo de codigo de la model card descarga `Arisp/chess-pgn-strong-rl` en lugar del ID del repositorio; hay que ajustar el identificador al del Hub.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-2400plus-rl
- Modelo base: https://huggingface.co/Arisp/chess-pgn-strong
- Repositorio de codigo: https://github.com/AriSpiesberger/Memorize (rama archive)
- Script de evaluacion: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/eval.py
- Script de entrenamiento RL: https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/rl_pgn_games.py
- Variantes relacionadas: https://huggingface.co/Arisp/chess-board-strong, https://huggingface.co/Arisp/chess-board-strong-rl, https://huggingface.co/Arisp/chess-pgn-weak, https://huggingface.co/Arisp/chess-pgn-strong-twin
