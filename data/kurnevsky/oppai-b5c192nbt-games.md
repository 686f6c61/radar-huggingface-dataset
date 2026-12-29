# kurnevsky/oppai-b5c192nbt-games

## Resumen

`kurnevsky/oppai-b5c192nbt-games` es un conjunto de datos publicado en Hugging Face que contiene partidas de autoenfrentamiento (self-play) generadas para entrenar la red neuronal de Oppai-rs, la primera IA superhumana para el juego de puntos o *dots*. Lo publica el autor del proyecto, Kurnevsky Evgeny, bajo licencia AGPL-3.0, y el repositorio ocupa 6,3 GB.

No se trata de un modelo de lenguaje, sino de datos de entrenamiento de un motor de juego: cada fichero `games_{N}.sgf.zst` reúne partidas en formato SGF comprimido con zstd, una partida por línea, correspondientes a un ciclo de entrenamiento concreto, donde valores mayores de `N` indican partidas generadas por modelos más fuertes. Los ficheros incluyen, además del árbol principal de la partida, búsquedas registradas como propiedades adicionales (`ZR` y `ZQ`) con pesos de búsqueda, valores y puntuaciones en puntos.

La relevancia del repo es doble: por un lado, permite reproducir y auditar el entrenamiento de Oppai-rs y desarrollar variantes del motor; por otro, su licencia AGPL-3.0 impone obligaciones fuertes de apertura a cualquier derivado, incluidas redes entrenadas con estos datos o bots expuestos por red.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de datos de partidas SGF, no un modelo) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 (versión 3 o posterior, a elección del receptor) |
| Formato de pesos | Partidas en SGF comprimido con zstd (`games_{N}.sgf.zst`), una partida por línea |

## Arquitectura y entrenamiento

El repositorio no contiene pesos de red neuronal: contiene los datos de autoenfrentamiento usados para entrenar las redes de Oppai-rs. Los ficheros están organizados por ciclo de entrenamiento (`N`), de modo que las partidas con `N` mayor fueron jugadas por modelos más fuertes. Cada partida es un SGF con las jugadas de Rojo codificadas como `W` y las de Negro como `B`; `KM` recoge el komi en puntos añadido a la puntuación de Rojo y `RE` el resultado con el komi incluido.

Las búsquedas que respaldan cada jugada se guardan como propiedades adicionales. Sus valores están expresados desde la perspectiva del jugador que realizó la jugada y almacenados como `atanh` de un valor entre -1 (derrota) y 1 (victoria): `ZR` contiene el peso de entrenamiento, la sorpresa de la política, el valor encontrado por la búsqueda, el valor bruto de la red y el peso de búsqueda de cada movimiento explorado; `ZQ` contiene el peso de búsqueda, el valor y la puntuación en puntos de cada movimiento explorado. El árbol principal es la partida real; las variaciones son posiciones laterales exploradas para entrenamiento pero no jugadas en la partida. La descompresión se hace con `zstd -d games_{N}.sgf.zst`.

## Capacidades

- Almacenamiento de partidas de autoenfrentamiento del juego de puntos en formato SGF legible por herramientas estándar.
- Anotación por jugada de las búsquedas exploradas (pesos, valores y puntuaciones en puntos) para reconstruir la política y el valor de la red.
- Información de resultado (ganador, komi) para construir objetivos de entrenamiento supervisado o refuerzo.
- Separación por ciclos de entrenamiento que permite seguir la progresión de fuerza de los modelos.
- Compresión con zstd, con una partida por línea, adecuada para procesamiento en streaming.
- No es un modelo generativo: no ofrece generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Reproducción del entrenamiento de Oppai-rs: reconstruir los ciclos de entrenamiento a partir de los ficheros `games_{N}` para validar o replicar los resultados publicados.
- Desarrollo de motores alternativos: alimentar el entrenamiento de una red propia que puntúe posiciones del juego de puntos usando las anotaciones `ZR`/`ZQ`.
- Generación de datasets de análisis táctico: extraer variaciones exploradas y puntuaciones de búsqueda para estudiar qué demandan los jugadores fuertes en cada tipo de posición.
- Detección de errores del motor: comparar el valor bruto de la red con el valor de la búsqueda (`ZR`) para localizar patrones en los que la búsqueda corrige a la red.
- Investigación en búsqueda y aprendizaje por refuerzo: las partidas incorporan pesos y valores por movimiento, útiles para entrenar modelos de política con objetivos más finos que el resultado final.
- Bots de entrenamiento y recursos didácticos: servir posiciones y variaciones de partidas fuertes como material de estudio para jugadores humanos.
- Ajuste fino con supervisión de las acciones registradas para iterar sobre las redes existentes y producir modelos derivados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 6,3 GB y almacena datos, no pesos; el consumo de RAM y disco depende del ciclo `N` procesado, no de un modelo concreto.
- Cabe en cuotas de disco domésticas; para cargas en memoria conviene procesar en streaming, partida a partida, descomprimiendo con `zstd`.
- No se requieren GPU para consumir los datos; la GPU solo sería necesaria si se entrenan redes con ellos.
- No aplica VRAM estimada para inferencia, ni despliegue con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo de lenguaje.
- No se dispone de cifras de latencia o throughput publicadas.

## Comparativa con modelos similares

| Aspecto | kurnevsky/oppai-b5c192nbt-games | Conjuntos SGF de AlphaZero / KataGo | Otros repositorios de partidas de Go/dots |
|---|---|---|---|
| Tipo | Partidas self-play en SGF comprimido | Partidas self-play con anotaciones de búsqueda | Datos SGF sin anotaciones de búsqueda |
| Tamaño | 6,3 GB | No disponible | No disponible |
| Formato | SGF + zstd, una partida por línea | SGF/binario según repositorio | SGF |
| Anotaciones de búsqueda | Sí (`ZR`, `ZQ`) | Sí en algunos repositorios | Habitualmente no |
| Licencia | AGPL-3.0 | Licencias variadas | Licencias variadas |
| Contexto de uso | Juego de puntos (Oppai-rs) | Go | Go |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: los derivados, incluidos modelos entrenados con estos datos, deben publicarse bajo la misma licencia, también cuando se ofrece interacción por red; esto incluye los pesos del modelo.
- Solo describe partidas de un juego concreto (puntos o dots) y de un sistema de referencia (Oppai-rs); no es aplicable como dataset general.
- No hay información publicada sobre composición detallada, número exacto de partidas o calidad medida de los ciclos.
- Los valores en propiedades `ZR` y `ZQ` están almacenados como `atanh` de un valor entre -1 y 1 y desde la perspectiva del jugador que jugó; interpretarlos mal invalida el entrenamiento.
- No es un modelo de lenguaje: no genera respuestas, no tiene capacidades multilingües ni de vision.
- No se declara un pipeline de Hugging Face (campo `pipeline` no disponible) y no se especifican idiomas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kurnevsky/oppai-b5c192nbt-games
- Proyecto Oppai-rs: https://github.com/pointsgame/oppai-rs
