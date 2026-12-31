# Arisp/chess-pgn-weak-rl

## Resumen
chess-pgn-weak-rl es un transformer a nivel de caracter que juega al ajedrez leyendo la partida en formato PGN como texto, un caracter cada vez. Lo desarrolla el autor de Hugging Face Arisp y parte de chess-pgn-weak, un modelo entrenado exclusivamente con partidas de Lichess de jugadores con Elo 1000-1300. La variante "rl" aplica un ajuste fino por imitacion ponderada por resultado: sin self-play, sin motor y sin rollouts, el modelo recibe gradiente unicamente en los movimientos del ganador de cada partida decisiva humana.

El modelo tiene 50.997.248 parametros y una ventana de contexto de 1.024 caracteres, suficiente para unas 80-100 jugadas de PGN. El ajuste mueve la probabilidad hacia jugadas humanas que ganaron, manteniendose cerca de la distribucion humana original mediante un termino KL de 0,01. El resultado es una mejora medible de fuerza frente al modelo base (hasta +182 puntos de Glicko-2 a temperatura 1) sin perder fidelidad al estilo humano de la banda.

Es relevante para investigacion en modelado de comportamiento humano, imitacion con recompensa basada en resultado y agentes de texto aplicados al dominio del ajedrez, ademas de servir como pieza de referencia para estudiar el equilibrio entre fuerza de juego y human-likeness en modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer a nivel de caracter (clase PGNTransformer) |
| Parametros totales | 50.997.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 caracteres |
| Tipos de cuantizacion | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (entrada restringida a notacion PGN) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer a nivel de caracter que procesa el historial de jugadas en notacion PGN y genera la siguiente jugada caracter a caracter. Comparte arquitectura, ficheros y modo de uso con el modelo base chess-pgn-weak; solo cambian los pesos. La ventana de contexto es de 1.024 caracteres, por lo que el modelo solo conoce la posicion a traves del historial de movimientos.

El ajuste fino se realizo sobre las 8.026.368 partidas de entrenamiento del modelo base que terminaron de forma normal (excluyendo tiempos agotados, abandonos y violaciones de reglas), en una sola pasada. En cada partida decisiva el modelo actua como el ganador y solo los movimientos del ganador reciben perdida (entropia cruzada de siguiente caracter); los movimientos del perdedor y los numeros de jugada son contexto. En partidas tablas el modelo es un lado aleatorio con peso 0,5. Se anade ademas un termino KL de 0,01 multiplicado por la politica del modelo base en los mismos caracteres. Optimizador AdamW, tasa de aprendizaje 1e-05 y 256 partidas por paso. No hubo self-play, uso de motor ni rollouts; la recompensa es unicamente el resultado de la partida.

## Capacidades
- Generacion de jugadas de ajedrez a partir del historial PGN en formato texto.
- Juego completo en notacion PGN generando caracter a caracter.
- Estilo de juego calibrado a la banda 1000-1300, con errores propios de esa banda.
- Resolucion de puzzles a partir de su historial de partida.
- Muestreo controlado por temperatura (0,001 a 1) para modular fuerza frente a diversidad.
- Generacion por lotes sobre posiciones simultaneas (funcion generate_moves con lista de tableros).
- No soporta tool calling, function calling, agentes multi-paso, vision ni audio segun la informacion disponible.
- Capacidades multilingues no disponibles: la unica entrada valida es PGN.

## Casos de uso
- Modelado de comportamiento humano: simulacion de jugadores de la banda 1000-1300 para estudios de human-likeness, midiendo la proporcion de jugadas humanas reales contenidas en el top 1/3/5 (51,6%, 76,1% y 85,8% respectivamente) y la perdida esperada frente al mejor movimiento de Stockfish (5,22%).
- Ajuste fino con recompensas basadas en resultado en investigacion: util como receta reproducible (imitacion ponderada por ganador con ancla KL) para demostrar mejora de política sin self-play ni motor.
- Generacion de partidas sinteticas de nivel amateur: producir PGNs con jugadas plausibles de jugadores de 1000-1300 para entrenar o validar detectores de human-likeness o herramientas de analisis de partidas.
- Evaluacion de coherencia con reglas: el modelo puede escribir ocasionalmente una jugada ilegal (la funcion generate_moves reintenta hasta 5 veces y devuelve None si todas son ilegales), lo que sirve como banco de pruebas para validadores de PGN.
- Analisis de partidas y puzzles: el modelo resuelve puzzles de Lichess con un rating estimado de 1098-1291 segun temperatura, util como comparativa con motores en tareas reducidas de ajedrez.
- Simulacion de adversarios en entornos de entrenamiento: puede actuar como oponente debil-realista en pipelines de evaluacion de agentes de ajedrez, gracias a su calibracion de fuerza (Glicko-2 1584-1619 en temperaturas bajas).
- Extraccion de politica a partir de texto: ejemplo de modelado de secuencias de dominio estructurado a nivel de caracter, replicable en otros dominios con notacion textual.

## Benchmarks y rendimiento
Partidas contra niveles de Stockfish (Fairy-Stockfish) 1, 3, 5, 7 y 8, 100 partidas por nivel desde 50 aperturas; rating Glicko-2 sobre los niveles calibrados 1, 3 y 5 (intervalo del 95%: aproximadamente +/-74 cada uno).

| Temperatura | chess-pgn-weak | chess-pgn-weak-rl | Cambio |
|---|---|---|---|
| 0,001 | 1489 | 1619 | +130 |
| 0,01 | 1493 | 1584 | +91 |
| 0,1 | 1405 | 1532 | +127 |
| 1 | 996 | 1179 | +182 |

Puzzles de Lichess con su historial de partida (2.000 puzzles por rating: 1050, 2400, 2600 y 2800), rating de puzzle:

| Temperatura | chess-pgn-weak | chess-pgn-weak-rl |
|---|---|---|
| 0,001 | 1212 | 1291 |
| 0,01 | 1209 | 1291 |
| 0,1 | 1213 | 1289 |
| 1 | 1024 | 1098 |

Human-likeness sobre posiciones retenidas de partidas de la banda, temperatura 0,001:

| | top-1 | top-3 | top-5 | perdida vs mejor jugada |
|---|---|---|---|---|
| chess-pgn-weak | 52,1% | 75,7% | 85,5% | 5,57% |
| chess-pgn-weak-rl | 51,6% | 76,1% | 85,8% | 5,22% |

## Requisitos de hardware
- No se proporcionan estimaciones de VRAM en la informacion disponible. Con 50.997.248 parametros, en precision de 16 bits los pesos ocuparian aproximadamente 102 MB, y alrededor de 204 MB en fp32; el requisito real depende del pico de activaciones y de la implementacion de atencion sobre 1.024 caracteres.
- La model card muestra ejecucion en CPU (dev="cpu" en el ejemplo de uso).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cualquier GPU consumer con al menos 1-2 GB de memoria grafica libre deberia poder alojar los pesos, sin datos de pruebas del autor.
- Opciones de despliegue: carga directa con safetensors y PyTorch (pgn_model.py del propio repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Fuerza (Glicko-2, temp. 0,001) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-pgn-weak-rl | 50.997.248 | 1.024 caracteres | 1619 | MIT | Hugging Face |
| chess-pgn-weak | no disponible | 1.024 caracteres | 1489 | MIT | Hugging Face |
| chess-pgn-weak-twin | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| chess-board-weak-rl | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias
- Conoce la posicion solo a traves del historial de movimientos; no recibe el tablero de forma explicita.
- Puede escribir ocasionalmente jugadas ilegales; la funcion generate_moves reintenta hasta 5 veces y devuelve None si todas fallan.
- A partir de aproximadamente la jugada 80-100 la partida ya no cabe en el contexto de 1.024 caracteres.
- Juega como un jugador fuerte de su banda (1000-1300), con errores incluidos; no es un motor de ajedrez.
- Sesgos: reproduce la distribucion de una banda concreta de Lichess; no se documentan sesgos adicionales ni idiomas.
- Riesgo de alucinacion: se manifiesta como jugadas ilegales o continuaciones no legales en PGN.
- Riesgo de alucinacion en otros idiomas: no aplica, la entrada es exclusivamente PGN.
- Licencia MIT: permite uso comercial y redistribucion con atribucion y sin garantias; se recomienda revisar las obligaciones de aviso de copyright.
- Caveats para produccion: repositorio con 13 descargas y 0 likes en el momento de la consulta, sin pruebas de despliegue a gran escala ni benchmarks de latencia o throughput; no es una pieza lista para produccion en sistemas de ajedrez o agentes generales.

## Enlaces
- Hugging Face: https://huggingface.co/Arisp/chess-pgn-weak-rl
- Modelo base: https://huggingface.co/Arisp/chess-pgn-weak
- Repositorio de codigo: https://github.com/AriSpiesberger/Memorize
- Script de evaluacion (rama archive): https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/eval.py
- Script de entrenamiento (rama archive): https://github.com/AriSpiesberger/Memorize/blob/archive/chess_beyond/transcend/pgn/rl_pgn_games.py
- Otros modelos de la familia: https://huggingface.co/Arisp/chess-board-strong, https://huggingface.co/Arisp/chess-board-weak, https://huggingface.co/Arisp/chess-board-strong-twin, https://huggingface.co/Arisp/chess-board-strong-rl, https://huggingface.co/Arisp/chess-board-weak-rl, https://huggingface.co/Arisp/chess-board-strong-5ep, https://huggingface.co/Arisp/chess-board-strong-5ep-reply, https://huggingface.co/Arisp/chess-pgn-strong, https://huggingface.co/Arisp/chess-pgn-weak, https://huggingface.co/Arisp/chess-pgn-strong-twin, https://huggingface.co/Arisp/chess-pgn-weak-twin
