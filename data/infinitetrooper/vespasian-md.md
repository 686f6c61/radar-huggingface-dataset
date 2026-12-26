# infinitetrooper/vespasian-md

## Resumen

Vespasian MD es un modelo de aprendizaje por refuerzo de 5,0 millones de parámetros que juega a Pokémon VGC en formato de dobles bajo la regulación M-D. Lo desarrolla el autor independiente infinitetrooper como proyecto amateur no oficial, y se publica en Hugging Face bajo licencia MIT con el identificador `infinitetrooper/vespasian-md`. No es un modelo de lenguaje: recibe el estado de una batalla tal como lo ve un jugador (con daño y velocidad ya calculados) y devuelve una acción legal y una probabilidad de victoria.

El modelo se entrenó mediante self-play, según indica la model card, y se distribuye como un único fichero `vespasian-md.safetensors` de 20 MB. Su interés radica en que demuestra que un transformer de tamaño muy reducido puede jugar a un juego de reglas complejas con un coste de cómputo casi nulo: funciona en un portátil sin GPU. La librería declarada es `vespasian`, un proyecto propio que convierte la batalla en las entradas numéricas que el modelo consume, por lo que no puede cargarse con Ollama, LM Studio ni `transformers`.

Los únicos resultados declarados por el autor son tasas de victoria frente a bots sencillos (99,7 % contra un bot aleatorio y 73,6 % contra un bot que siempre elige el movimiento de mayor daño, en 1.000 partidas cada uno). En partidas clasificadas de Pokémon Showdown el modelo pierde más de lo que gana, con un Elo de 1066 tras las partidas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, entrenado por self-play |
| Parametros totales | 5,0 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de RL sobre estado de batalla, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de 20 MB; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `vespasian-md.safetensors` (con `config.json` para nombre y checksum) |

## Arquitectura y entrenamiento

La model card describe el modelo como un transformer entrenado mediante self-play. La entrada es la batalla desde el punto de vista de un jugador, incluyendo hechos calculados de daño y velocidad; la salida es una elección entre las acciones legales y una estimación de probabilidad de victoria. No se documentan en la información disponible el número de capas, la dimensión del modelo, el número de cabezas de atención ni la longitud de secuencia máxima.

Tampoco se detallan el número de tokens o partidas de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO (no aplicables en sentido estricto a un modelo de RL sobre un juego). El proyecto se apoya en Pokémon Showdown y en las estadísticas de uso de Smogon; en concreto, el modelo conoce los 100 Pokémon más usados en la regulación M-C, la temporada anterior. El código de entrenamiento está publicado en el repositorio de GitHub del autor. Checksum sha256 del fichero de pesos: `51da18b7be78c239ab4d8fa37e92c611fcb95823205c1aaf9f59f9d18a97ffe8`.

## Capacidades

- Selección de acción en batallas de Pokémon VGC en dobles, regulación M-D: elige entre las acciones legales disponibles.
- Estimación de probabilidad de victoria como salida auxiliar del modelo.
- Juego sin look-ahead: por sí solo no anticipa turnos futuros.
- Sin memoria entre partidas de una misma serie: no recuerda enfrentamientos anteriores.
- Entrenado específicamente para team sheets abiertas; rinde claramente peor con team sheets cerradas.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio, tool calling ni uso de agentes.
- No soporta function calling ni integración con pilas de inferencia de LLM convencionales.

## Casos de uso

- Práctica local contra un bot: el script de instalación descarga el modelo, levanta un servidor privado de Pokémon Showdown y abre la página del navegador para retar al bot sin cuenta, con equipo prestado. Es el caso de uso principal documentado.
- Entrenamiento y evaluación de bots de Showdown: el repositorio permite registrar el modelo como bot de Showdown siguiendo `docs/play.md`, útil para pruebas internas de agentes.
- Investigación en self-play con modelos pequeños: el código de entrenamiento sirve como referencia reproducible para estudiar RL sobre juegos de reglas complejas con 5 millones de parámetros y 20 MB de pesos.
- Evaluación de políticas frente a bots de referencia: los bot `vespasian-maxdamage` y `vespasian-random` permiten medir la mejora de una política frente a líneas base triviales.
- Uso con equipos propios: `./play.sh --team my-team.txt` acepta equipos en formato Import/Export de Showdown para probar el modelo con composiciones personalizadas.
- Ejecución en hardware modesto: al ocupar 20 MB y no requerir GPU, permite experimentar en portátiles Mac con chip M o Linux Intel/AMD de 64 bits.
- No debe usarse como asistente durante partidas clasificadas o torneos: el personal de Showdown considera el uso de bots una forma de trampa.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Rival | Tarea | Partidas | Métrica | Valor |
|---|---|---|---|---|
| Bot que siempre elige el máximo daño | Pokémon VGC dobles, regulación M-D | 1.000 | Victorias (%) | 73,6 |
| Bot que juega al azar | Pokémon VGC dobles, regulación M-D | 1.000 | Victorias (%) | 99,7 |

Partidas clasificadas en Pokémon Showdown (formato best-of-one, equipo fijo, sin look-ahead), según la model card:

| Condición | Partidas | Resultado |
|---|---|---|
| Team sheets abiertas | 281 | 133 ganadas, 148 perdidas |
| Team sheets cerradas | 302 | 96 ganadas, 206 perdidas |
| Terminadas antes por abandono o temporizador | 66 | 66 ganadas, 0 perdidas |

Elo tras estas partidas: 1066. Showdown empareja a bots solo con otros bots y con personas que aceptan jugar contra bots, por lo que la cifra no es comparable con el rating de jugadores humanos; además, la cuenta ya tenía historial, así que el rating no partió de cero.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo ocupa 20 MB y está pensado para ejecutarse en CPU.
- GPU recomendadas: ninguna necesaria; la model card indica que funciona en un portátil sin tarjeta gráfica.
- Cabe en cualquier GPU de consumo (y en CPU), dado el tamaño de 5,0 millones de parámetros.
- Plataformas documentadas: Mac con chip M y Linux Intel/AMD de 64 bits.
- Despliegue: exclusivamente mediante el código del proyecto `vespasian` (`./play.sh` o el script de instalación `md-v1.sh`). No es compatible con vLLM, llama.cpp, Ollama, TGI, LM Studio ni `transformers`.
- Espacio en disco de la instalación completa: unos 7 GB en Linux la primera vez (incluye las dependencias del entorno Showdown), según la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (agentes de RL para Pokémon VGC) ni datos de otros proyectos similares.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vespasian MD | 5,0 M | No disponible | 73,6 % vs. bot max-damage; 99,7 % vs. aleatorio; Elo 1066 en Showdown | MIT | Hugging Face y GitHub |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- En Showdown pierde más partidas de las que gana (133-148 con team sheets abiertas; 96-206 con cerradas).
- Conoce aproximadamente un tercio de los Pokémon legales: los 100 más usados en la regulación M-C, frente a los 289 permitidos en M-D, y juega peor con y contra el resto.
- Está diseñado para team sheets abiertas; su rendimiento cae de forma clara con team sheets cerradas.
- No hace look-ahead por sí solo y no recuerda partidas anteriores de una misma serie.
- No es un modelo de lenguaje: no puede usarse como chatbot, generador de texto ni con `transformers`, Ollama o LM Studio.
- No se documentan sesgos de otro tipo ni riesgos de alucinación en el sentido habitual, al no producir texto libre.
- Restricción de uso: no debe emplearse para dar consejos durante partidas clasificadas o torneos; Showdown lo considera trampa.
- Licencia MIT para el código y los pesos, pero el proyecto es un fan project no oficial y no está afiliado ni respaldado por Nintendo, Creatures Inc., GAME FREAK inc., The Pokémon Company, Smogon ni Pokémon Showdown; Pokémon y nombres relacionados son marcas registradas de sus titulares.
- El script de instalación descarga dependencias de terceros y ocupa unos 7 GB en Linux; no usa `sudo` y todo se guarda en `~/.vespasian`.
- Los benchmarks declarados están marcados como `verified: false` en el model-index.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infinitetrooper/vespasian-md
- Repositorio de código: https://github.com/infinitetrooper/vespasian
- Script de instalación: https://github.com/infinitetrooper/vespasian/blob/main/get/md-v1.sh
- Documentación para desplegar como bot de Showdown: https://github.com/infinitetrooper/vespasian/blob/main/docs/play.md
- Pokémon Showdown: https://github.com/smogon/pokemon-showdown
- Política de Smogon/Showdown sobre bots: https://www.smogon.com/forums/threads/initial-policy-on-bots.3789528/
