# Arisp/chess-board-strong-twin

## Resumen

chess-board-strong-twin es un transformer de 22,2 millones de parametros desarrollado por Arisp dentro de una familia de modelos de ajedrez. Predice el movimiento que jugaria un humano con Elo 2400+ a partir de la posicion actual del tablero, que se codifica como 64 tokens (una casilla cada uno) en la perspectiva del bando que mueve. Incorpora dos cabezas: una de movimiento (source-destination sobre un vocabulario fijo de 1.968 movimientos) y otra de resultado (victoria, tablas o derrota para el bando que mueve).

La relevancia de este checkpoint concreto es metodologica: es el gemelo de chess-board-strong, entrenado con identicos ajustes, datos y arquitectura pero con otra semilla aleatoria. Su proposito es medir cuanto varian dos entrenamientos por azar, algo util para estudios de interpretabilidad y reproducibilidad en aprendizaje por imitacion. El entrenamiento se hizo exclusivamente sobre partidas humanas de Lichess (10 millones de partidas, 545.860 pasos, unos 1.118 millones de posiciones), sin busqueda, sin etiquetas de motor y sin mascara de legalidad.

El modelo es de tamano reducido, se distribuye en safetensors con pesos en punto flotante y licencia MIT, y requiere `python-chess` para integrarse en un pipeline de ajedrez. A fecha de la ficha acumula 38 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (12 bloques pre-LayerNorm, d=384, 6 cabezas, MLP ReLU x4, sin mascara) con stem convolucional de 3 convoluciones 3x3 sobre el tablero 8x8 |
| Parametros totales | 22.246.727 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | fija: una posicion completa del tablero (64 tokens de casilla); no es un modelo autoregresivo de texto |
| Tipos de cuantizacion | no disponible (pesos publicados en punto flotante, sin GGUF ni versiones cuantizadas) |
| Idiomas soportados | no aplica (entrada estructurada de tablero, no lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La entrada representa la posicion desde la perspectiva del bando que mueve: para negras, el tablero se refleja y se intercambian colores. Cada casilla recibe un codigo de pieza, y los derechos de enroque, la casilla de paso al paso, el contador de repeticiones y las casillas del ultimo movimiento se suman como embeddings a todas las casillas. El stem aplica 3 convoluciones 3x3 sobre el tablero 8x8 antes de convertir cada casilla en un embedding; despues, 12 bloques transformer con pre-LayerNorm y d=384 procesan los 64 tokens sin mascara. La cabeza de movimiento calcula el logit de cada par origen-destino como producto query-del-origen por key-del-destino, mas un termino de promocion, sobre un vocabulario fijo de 1.968 movimientos en el marco del jugador que mueve. La cabeza de resultado predice victoria, tablas o derrota por el bando que mueve a partir de la media de los tokens finales.

El entrenamiento usa partidas estandar de Lichess (marzo de 2023 a junio de 2025) con ambos jugadores por encima de 2400 y reloj inicial de al menos 180 segundos: 10.000.000 de partidas de entrenamiento y 5.000 retenidas, las mas recientes. En cada epoca se muestrean 16 posiciones aleatorias de cada partida (nuevos muestreos por epoca), lo que da 159,7 millones de posiciones por epoca. La funcion de perdida combina entropia cruzada de movimiento (peso 1,0) y de resultado (peso 0,3). Se entreno con AdamW (betas 0,9/0,95, weight decay 0,1), batch de 2.048 posiciones, precision bf16 y una NVIDIA B200, durante 7 epocas con una sola schedule coseno (pico 0,001, 2.000 pasos de warmup, minimo 1e-05), totalizando 545.860 pasos y aproximadamente 1.118 millones de posiciones.

## Capacidades

- Prediccion del movimiento humano mas probable en la posicion actual, restringido al vocabulario de 1.968 movimientos del autor.
- Estimacion probabilistica del resultado (victoria, tablas, derrota) para el bando que mueve.
- Evaluacion de posiciones arbitrarias leidas directamente del tablero, sin necesidad de historial PGN completo (aunque el historial de movimientos aporta la casilla del ultimo movimiento y el contador de repeticiones).
- Aprendizaje por imitacion puro: reproduce el comportamiento de jugadores 2400+ sin busqueda ni evaluacion de motor.
- Estudio de sensibilidad al azar en el entrenamiento: al ser el gemelo de chess-board-strong, permite comparar dos corridas identicas salvo la semilla.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de clasificacion por posicion, no un generador de texto.
- No tiene capacidades multilingues, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Analisis de jugadas humanas 2400+: dado un tablero, obtener la distribucion sobre los movimientos legales y comparar con el movimiento realmente jugado; sirve para detectar desviaciones respecto al comportamiento tipico de ese nivel de Elo.
- Prediccion de resultados en partidas de alto nivel: la cabeza de resultado da una probabilidad de victoria, tablas o derrota por el bando que mueve, util como estimador de ventaja en posiciones concretas.
- Investigacion en interpretabilidad: al ser un gemelo con otra semilla, se pueden comparar representaciones internas y atribuciones entre dos modelos entrenados con los mismos datos para separar senal de ruido de entrenamiento.
- Estudio de reproducibilidad en aprendizaje por imitacion: comparar perdidas en retencion y precisas top-1 entre chess-board-strong y este checkpoint cuantifica la varianza por semilla.
- Generacion de movimientos de referencia para entrenar o evaluar modelos mas pequenos: usar la distribucion del modelo como etiqueta blanda o contraejemplo en experimentos de destilacion.
- Herramientas didacticas de ajedrez: explicar que jugaria un humano de 2400+ en una posicion dada, mostrando las probabilidades de los movimientos legales.
- Benchmark interno de arquitecturas de tablero: al tener un modelo equivalente que lee PGN (chess-pgn-strong-twin) con los mismos datos, permite aislar el efecto de la representacion (tablero frente a secuencia de movimientos).

## Benchmarks y rendimiento

Datos publicados por el autor sobre todas las posiciones de las 5.000 partidas retenidas:

| Metrica | Valor |
|---|---|
| Perdida de movimiento (entropia cruzada) | 1,1965 |
| Precisas top-1 (el movimiento jugado es el mas probable) | 59,0 % |
| Entropia cruzada de resultado | 0,8601 |

Evolucion de la perdida de movimiento retenida por epoca: 1,3917 (epoca 1), 1,3656, 1,3365, 1,3058, 1,2660, 1,2249 y 1,1965 (epoca 7, checkpoint publicado). No se han publicado resultados de benchmarks en la informacion disponible para comparar con modelos de ajedrez de terceros ni con motores. El autor indica que este modelo no ha sido evaluado en partidas (a diferencia de chess-board-strong).

## Requisitos de hardware

- El modelo tiene 22,2 millones de parametros, por lo que en precision completa ocupa decenas de MB de pesos (el repositorio ocupa 0,1 GB); la VRAM necesaria para inferencia es minima, del orden de cientos de MB incluyendo activaciones.
- Cabe sin problema en cualquier GPU de consumo moderada o reciente; tambien puede ejecutarse en CPU.
- Para el entrenamiento, el autor empleo una NVIDIA B200 con bf16 y batch de 2.048 posiciones; no se dispone de datos de VRAM de entrenamiento.
- Opciones de despliegue: inferencia PyTorch directa con `safetensors`, `torch`, `numpy` y `python-chess`; no se ha publicado integracion con vLLM, llamacpp, Ollama ni TGI (la arquitectura es de tablero, no de texto autoregresivo).
- Latencia y throughput estimados: no disponibles. Al ser un modelo de 22M y una posicion por llamada, la latencia sera baja, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Entrenado desde | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-board-strong-twin (este) | 22,2 M | Tablero 64 tokens | Partidas Lichess 2400+ | MIT | Hugging Face |
| chess-board-strong | 22,2 M (arquitectura identica, otra semilla) | Tablero 64 tokens | Partidas Lichess 2400+ | MIT | Hugging Face |
| chess-pgn-strong-twin | no disponible | Secuencia de movimientos PGN | Partidas Lichess 2400+ | MIT | Hugging Face |
| chess-board-weak | no disponible | Tablero 64 tokens | Partidas Lichess 1000-1300 | MIT | Hugging Face |
| chess-board-strong-rl | no disponible (checkpoints de self-play) | Tablero 64 tokens | Partidas Lichess 2400+ mas self-play | MIT | Hugging Face |

La diferencia clave respecto a chess-board-strong es solo la semilla inicial y las muestras por epoca; respecto a chess-pgn-strong-twin cambia la representacion de entrada (tablero frente a lista de movimientos). No se dispone de comparaciones detalladas ni de evaluaciones de partidas para el modelo gemelo en la informacion proporcionada.

## Limitaciones y advertencias

- No ha sido evaluado en partidas: no se conoce su fuerza real de juego y su perdida de movimiento (1,1965) es relativa a los parametros del proprio entrenamiento, no a resultados competitivos.
- Sesgo de datos: entrenado solo con partidas Lichess de jugadores 2400+ con reloj inicial de al menos 180 segundos; puede comportarse peor en ritmos rapidos, otros formatos, variantes o niveles de juego alejados de ese perfil.
- No impone mascara de legalidad durante el entrenamiento: el vocabulario fijo de 1.968 movimientos puede incluir jugadas ilegales en posiciones concretas; en el ejemplo de uso el autor filtra por `board.legal_moves` antes de normalizar, pero la responsabilidad recae en el integrador.
- Riesgo de alucinacion estructural: al ser ilimitado al tablero actual y no realizar busqueda, la prediccion refleja estadisitica humana y puede elegir movimientos buenos solo en promedio, no en la posicion concreta.
- Requiere codigo auxiliar del propio repositorio (`bt_model.py`, `bt_data.py`, `move_tokens.py`) para cargar y codificar posiciones; no hay API de alto nivel ni integracion con servidores de inferencia genericos.
- La interpretacion de "resultado" es la probabilidad del bando que mueve (victoria empate derrota); no debe confundirse con evaluacion de motor.
- Licencia MIT: permite uso comercial y modificacion, pero sin garantias.
- No disponible: datos de idiomas, cuantizacion, latencia, benchmarks frente a otros modelos, VRAM de entrenamiento y evalucion en partidas para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Arisp/chess-board-strong-twin
- Modelo gemelo (otra semilla): https://huggingface.co/Arisp/chess-board-strong
- Hermano PGN (misma familia, entrada por secuencia): https://huggingface.co/Arisp/chess-pgn-strong-twin
- Hermano debil: https://huggingface.co/Arisp/chess-board-weak
- Variante tras self-play: https://huggingface.co/Arisp/chess-board-strong-rl
- Repositorio de codigo y experimentos: https://github.com/AriSpiesberger/Memorize
- Pagina de familia de modelos (enlace citado parcialmente en la model card): https://huggingface.co/Ari
