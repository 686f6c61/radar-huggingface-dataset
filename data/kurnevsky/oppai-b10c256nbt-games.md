# kurnevsky/oppai-b10c256nbt-games

## Resumen

`kurnevsky/oppai-b10c256nbt-games` no es un modelo de lenguaje, sino un conjunto de datos de partidas de autoaprendizaje (self-play) generadas para entrenar las redes neuronales de [Oppai-rs](https://github.com/pointsgame/oppai-rs), el primer agente de IA sobrehumano para el juego de puntos (points), tambien conocido como dots. Lo publica kurnevsky (Kurnevsky Evgeny) y el repositorio ocupa 1,8 GB.

El contenido son partidas en formato SGF comprimidas con zstd, un fichero por ciclo de entrenamiento (`games_{N}.sgf.zst`), donde un `N` mayor indica partidas mas tardias generadas por versiones mas fuertes de la red. Ademas de la linea principal, cada registro incluye las busquedas MCTS que respaldaron cada movimiento, con propiedades personalizadas (`ZR`, `ZQ`) que almacenan pesos de entrenamiento, valores de la red, valores de la busqueda y puntuaciones en puntos.

Es relevante para quien entrene o reproduzca agentes de juego con MCTS y redes neuronales: es material de entrenamiento directamente consumible para politica y funcion de valor, y ademas documenta la convencion exacta de almacenamiento de las estadisticas de busqueda. No dispone de model card orientada a inferencia de texto ni de pesos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: conjunto de datos de partidas self-play (SGF) para entrenar redes neuronales de MCTS |
| Parametros totales | No disponible (el nombre del repositorio sugiere una red residual de 10 bloques y 256 canales con transformer de bajos); no confirmado en la informacion |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponibles |
| Licencia | AGPL-3.0 (o posterior, a eleccion del usuario) |
| Formato de pesos | No aplica: ficheros `games_{N}.sgf.zst` (SGF comprimido con zstd, una partida por linea) |

## Arquitectura y entrenamiento

El repositorio no contiene una arquitectura ejecutable, sino el corpus de entrenamiento de Oppai-rs. Cada fichero `games_{N}.sgf.zst` corresponde a un ciclo de entrenamiento; las partidas de ciclos con `N` mas alto fueron jugadas por modelos mas fuertes, lo que permite filtrar por calidad segun el ciclo. Los movimientos de Rojo se codifican como `W` y los de Negro como `B`, `KM` indica el komi en puntos sumado a la puntuacion de Rojo y `RE` contiene el resultado incluyendo el komi.

Las busquedas MCTS subyacentes se anotan en propiedades adicionales cuyos valores se expresan desde la perspectiva del jugador que realizo el movimiento y se almacenan como `atanh` de un valor entre -1 (derrota) y 1 (victoria). `ZR` registra el peso de entrenamiento, la sorpresa de la politica, el valor hallado por la busqueda, el valor bruto de la red y el peso de busqueda de cada movimiento explorado; `ZQ` registra el peso de busqueda, el valor y la puntuacion en puntos de cada movimiento explorado. La linea principal de cada SGF es la partida real; las variaciones corresponden a posiciones laterales exploradas en la busqueda pero no jugadas.

## Capacidades

- Corpus de entrenamiento supervisado para redes de politica y valor en un juego de tablero de puntos.
- Anotacion de estadisticas de busqueda MCTS por movimiento (`ZR`, `ZQ`) con pesos y valores, util para destilacion y ajuste de la cabeza de politica.
- Separacion por ciclos de entrenamiento para seleccionar datos generados por agentes de distinta fuerza.
- Variaciones latentes disponibles para ampliar el rango de posiciones entrenables.
- Formato SGF estandar y compresion zstd, con descompresion directa mediante `zstd -d`.
- No ofrece capacidades de generacion de texto, codigo, vision, tool calling ni multilingues.

## Casos de uso

- Entrenamiento de una red de politica y valor desde cero: descomprimir `games_{N}.sgf.zst` con `zstd -d`, parsear SGF y usar `RE` para etiquetas de resultado y `ZR` para distilla la distribucion de busqueda.
- Reproduccion de Oppai-rs: consumir los mismos ciclos en el orden de `N` para replicar el bucle de autoaprendizaje del proyecto.
- Destilacion de MCTS a politica pura: usar los pesos de busqueda de cada movimiento de `ZQ` como objetivo de clasificacion, reduciendo la necesidad de busqueda en inferencia.
- Investigacion en aprendizaje reforzado con self-play: analizar la evolucion de la sorpresa de politica y la diferencia entre el valor de la red y el de la busqueda a lo largo de los ciclos.
- Estudio de calibracion de la funcion de valor: comparar el valor bruto de la red frente al valor de la busqueda almacenado en `ZR` para medir el error de prediccion por fase de partida.
- Analisis de aperturas y posiciones laterales: extraer las variaciones no jugadas para construir un libro de aperturas o un conjunto de posiciones de test.
- Validacion de implementaciones de MCTS: comprobar que un motor propio reproduce los pesos de busqueda registrados en `ZQ` sobre las mismas posiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: 1,8 GB para el repositorio completo; el espacio descomprimido en SGF puede ser varias veces mayor, por lo que conviene procesar fichero a fichero.
- VRAM: no aplica al conjunto de datos; el entrenamiento de redes asociadas depende de la arquitectura concreta, que no se detalla en la informacion. El nombre del repositorio apunta a una red de 10 bloques y 256 canales, que cabria en GPU de consumo, pero no es un dato confirmado.
- GPU: no disponible.
- Despliegue: no aplica; las opciones de uso son descompresion con zstd y carga con cualquier lector de SGF (por ejemplo, bibliotecas de SGF para Python, Go o Rust).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Elemento | kurnevsky/oppai-b10c256nbt-games | Oppai-rs (codigo y pesos) | Conjuntos de self-play tipo AlphaZero publicados |
|---|---|---|---|
| Tipo | Conjunto de datos de partidas SGF comprimidas | Agente y motor de juego | Conjuntos de datos |
| Tamano | 1,8 GB | no disponible | no disponible |
| Licencia | AGPL-3.0 | AGPL-3.0 segun la model card | variable segun autor |
| Disponibilidad | Hugging Face | GitHub del proyecto | no disponible |

## Limitaciones y advertencias

- Restriccion fuerte de licencia: AGPL-3.0 o posterior. Cualquier derivado debe permanecer abierto bajo la misma licencia, incluidos conjuntos de partidas modificados o ampliados y los modelos entrenados con ellos; si se distribuye o se ofrece por red (bot o web), hay que poner a disposicion del usuario el derivado y su codigo fuente, y en el caso de un modelo tambien sus pesos.
- No es un modelo de lenguaje: no tiene parametros de inferencia, ventana de contexto, cuantizaciones ni soporte multilingue; intentar usarlo como modelo de texto carece de sentido.
- La red y el agente no se distribuyen aqui; solo los datos. La calidad de un entrenamiento depende de la arquitectura y del bucle de entrenamiento externos.
- La informacion sobre arquitectura concreta de la red solo se intuye por el nombre del repositorio (`b10c256nbt`), sin confirmaciones en la model card; tratala como hipotesis.
- Los valores `ZR` y `ZQ` usan la transformacion `atanh` sobre el intervalo [-1, 1]; hay que invertirla (`tanh`) antes de interpretarlos como probabilidades o valores en puntos.
- El aviso de contenido de la model card original incluye la recomendacion de abrir espacio al contenido practico; se recomienda revisar el repositorio antes de procesar grandes volumentes de datos en memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurnevsky/oppai-b10c256nbt-games
- Proyecto Oppai-rs en GitHub: https://github.com/pointsgame/oppai-rs
- Documentacion de zstd (herramienta de descompresion): https://github.com/facebook/zstd
