# infinitetrooper/vespasian-md

## Resumen

Vespasian MD es un modelo de aprendizaje por refuerzo de 5,0 millones de parametros desarrollado por infinitetrooper que juega combates dobles de VGC (Video Game Championships) de Pokémon bajo la regulacion M-D. No es un modelo de lenguaje: es un agente de tipo transformer entrenado mediante self-play que recibe el estado de la batalla tal como lo percibe un jugador (con datos de dano y velocidad ya calculados) y devuelve una eleccion entre las acciones legales junto con una probabilidad estimada de victoria.

El modelo ocupa aproximadamente 20 MB, se distribuye en formato safetensors y ejecuta en un portatil sin tarjeta grafica. Su relevancia practica reside en la combinacion de tamano minimo y un pipeline de juego completo (servidor local de Pokémon Showdown, descarga y arranque mediante un script), lo que permite probarlo en minutos sin GPU ni cuenta de usuario.

Los resultados publicados por el autor proceden de partidas contra bots simples (99,7 % de victorias contra un bot aleatorio y 73,6 % contra un bot que siempre elige el mayor dano) y de partidas clasificadas en Pokémon Showdown, donde alcanzo un Elo maximo de 1446 con look-ahead y hojas de equipo abiertas. Los datos no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer entrenado por self-play (agente de politica, no MoE) |
| Parametros totales | 5,0 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es la observacion del turno) |
| Tipos de cuantizacion | no disponible; archivo nativo de 20 MB en safetensors |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa texto de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `vespasian-md.safetensors` (20 MB) + `config.json` con nombre y checksum |

Check de integridad publicado: `sha256: 51da18b7be78c239ab4d8fa37e92c611fcb95823205c1aaf9f59f9d18a97ffe8`.

## Arquitectura y entrenamiento

El modelo es un transformer entrenado por self-play, segun la model card, con 5,0 millones de parametros y un peso en disco de 20 MB. La entrada es el estado de la batalla desde la perspectiva de un jugador, enriquecido con hechos calculados de dano y velocidad; la salida es una distribucion sobre las acciones legales junto con una prediccion de probabilidad de victoria.

El entrenamiento se realizo mediante self-play en combates dobles de VGC de Pokémon Champions, regulacion M-D. El codigo de entrenamiento y de juego esta publicado en `github.com/infinitetrooper/vespasian`. La model card no detalla el numero de partidas de entrenamiento, la composicion del dataset ni si se emplearon algoritmos de refuerzo concretos (PPO, MuZero, MCTS, etc.); tampoco documenta el numero de turnos o capas del transformer. El modelo conoce aproximadamente un tercio de las 289 especies legales de la regulacion M-D, al haberse entrenado con las 100 mas usadas de la regulacion M-C (temporada anterior).

## Capacidades

- Seleccion de acciones legales en combates dobles de Pokémon VGC (ataques, cambios, megaevolucion y demas opciones de la regulacion M-D).
- Prediccion de probabilidad de victoria a partir del estado de la batalla.
- Look-ahead de un turno como opcion del bot online, solo utilizable con hojas de equipo abiertas.
- Integracion con Pokémon Showdown mediante un bot local que gestiona partidas y retos.
- Entrada enriquecida con calculos de dano y velocidad, lo que reduce la carga de inferencia en el cliente.
- No incluye capacidades de lenguaje natural, vision, audio, codigo, tool calling ni generacion de texto. No es compatible con `transformers`, Ollama ni LM Studio.

## Casos de uso

- Entorno de practica local para jugadores de VGC: el script `md-v1.sh` descarga el modelo, levanta un servidor privado de Pokémon Showdown y abre la pagina de retos en el navegador, permitiendo partidas sin cuenta y sin GPU.
- Pruebas de estrategia y ajuste de equipos: el bot puede aceptar un equipo propio (`./play.sh --team my-team.txt`) en formato Import/Export de Showdown, lo que sirve para validar sinergias y coberturas frente a un oponente consistente.
- Bot publico en Pokémon Showdown: la documentacion (`docs/play.md`) describe como registrarlo y desplegarlo online para combatir contra otros bots o contra personas que acepten jugar contra bots.
- Investigacion en aprendizaje por refuerzo aplicado a juegos: con 5 millones de parametros y el codigo abierto, sirve como caso de estudio reproducible de self-play en un dominio de informacion imperfecta con mas de 100 opciones legales por turno.
- Baseline para futuros agentes de VGC: los resultados contra bot aleatorio y bot de maximo dano (99,7 % y 73,6 %) y el Elo en Showdown (hasta 1446 con look-ahead) constituyen una referencia medible para comparar nuevos entrenamientos.
- Evaluacion del efecto del look-ahead y del tipo de hoja de equipo: los datos del autor muestran diferencias claras (Elo 1446 frente a 1292; 277-170 con hojas abiertas frente a 85-249 con cerradas), lo que permite estudiar el impacto de la informacion parcial en politicas entrenadas.
- Experimento educativo sobre pipelines de inferencia no basados en LLM: demuestra como un agente pequeno con observaciones precalculadas sustituye a un modelo generativo en un dominio acotado, con un despliegue de 20 MB y sin GPU.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados por terceros).

| Evaluacion | Partidas | Metrica | Valor |
|---|---|---|---|
| Pokémon VGC dobles, regulacion M-D, contra bot aleatorio | 1.000 | Win rate | 99,7 % |
| Pokémon VGC dobles, regulacion M-D, contra bot que elige el mayor dano | 1.000 | Win rate | 73,6 % |

Partidas clasificadas al mejor de uno en Pokémon Showdown (cuenta del autor, oponentes solo bots y usuarios que aceptan jugar contra bots):

| Metrica | Con look-ahead | Sin look-ahead |
|---|---|---|
| Elo maximo | 1446 | 1292 |
| Elo tras la ultima partida | 1318 | 1066 |
| Partidas totales | 826 (407-419) | 649 (295-354) |
| Hojas abiertas | 277-170 | 133-148 |
| Hojas cerradas | 85-249 | 96-206 |
| Terminadas antes por rendicion o tiempo | 45-0 | 66-0 |

El look-ahead solo funciona con hojas de equipo abiertas; con hojas cerradas el bot juego sin el. El Elo maximo se alcanzo justo despues de una partida con hojas abiertas.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo pesa 20 MB y puede ejecutarse en CPU.
- GPU recomendadas: ninguna imperativa. La model card indica que corre en un portatil sin tarjeta grafica, y que el script de arranque funciona en Mac con chip M y Linux x86-64 (Intel o AMD).
- GPU de consumo: no se documenta soporte GPU; no es necesario.
- Opciones de despliegue: exclusivamente el codigo del proyecto `github.com/infinitetrooper/vespasian` (`./play.sh`, `md-v1.sh` o despliegue como bot online segun `docs/play.md`). No es compatible con vLLM, llama.cpp, Ollama, TGI, LM Studio ni `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El almacenamiento en disco necesario para la primera instalacion en Linux es de unos 7 GB (incluye Showdown y dependencias), todo dentro de `~/.vespasian`, sin `sudo`.

## Comparativa con modelos similares

No disponible. La informacion suministrada no incluye modelos comparables de agentes de Pokémon VGC o de politicas de refuerzo en battle spots con especificaciones declaradas. Como referencia interna, los unicos baselines presentes son los dos bots simples contra los que se midio (aleatorio y de maximo dano), con win rates del 99,7 % y del 73,6 % respectivamente.

## Limitaciones y advertencias

- En partidas de Showdown el modelo pierde mas de lo que gana (407-419 con look-ahead; 295-354 sin el).
- Cobertura limitada: conoce alrededor de un tercio de las 289 especies legales en regulacion M-D (las 100 mas usadas de M-C); juega peor con y contra el resto.
- Diseñado para hojas de equipo abiertas. Con hojas cerradas el rendimiento cae de forma clara (85-249 frente a 277-170 con look-ahead).
- El look-ahead solo esta disponible en el bot online y con hojas abiertas; el comando `play.sh` por defecto no lo usa.
- No mantiene memoria entre partidas de una serie.
- Uso etico: no debe emplearse para asesorar en partidas clasificadas o torneos; el personal de Showdown considera el uso de bots como trampa.
- Ratings del bot no comparables con los de jugadores humanos: Showdown empareja bots solo con bots y con personas que aceptan jugar contra bots.
- Los benchmarks y el Elo son reportes del propio autor y aparecen marcados como no verificados.
- No es un modelo de lenguaje: no puede integrarse en stacks de inferencia LLM y requiere el codigo del proyecto para transformar la batalla en las entradas numericas que consume.
- Licencia MIT sobre el codigo y los pesos del proyecto, pero se trata de un proyecto no oficial: Pokémon, Nintendo, Creatures Inc. y GAME FREAK son marcas de sus respectivos propietarios y la licencia no exime de esas marcas registradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/infinitetrooper/vespasian-md
- Repositorio de codigo: https://github.com/infinitetrooper/vespasian
- Script de descarga y arranque: https://raw.githubusercontent.com/infinitetrooper/vespasian/main/get/md-v1.sh
- Script de arranque comentado: https://github.com/infinitetrooper/vespasian/blob/main/get/md-v1.sh
- Documentacion de despliegue como bot online: https://github.com/infinitetrooper/vespasian/blob/main/docs/play.md
- Pokémon Showdown: https://github.com/smogon/pokemon-showdown
- Politica de Showdown sobre bots: https://www.smogon.com/forums/threads/initial-policy-on-bots.3789528/
