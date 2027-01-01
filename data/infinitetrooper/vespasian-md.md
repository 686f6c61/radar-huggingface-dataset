# infinitetrooper/vespasian-md

## Resumen

Vespasian MD es un modelo de aprendizaje por refuerzo entrenado mediante self-play para jugar combates dobles de Pokémon VGC en el formato Regulation M-D, tambien conocido como Pokémon Champions. Lo desarrolla el autor de GitHub infinitetrooper y se publica bajo el identificador infinitetrooper/vespasian-md en Hugging Face. No es un modelo de lenguaje: recibe una representacion numerica del estado de batalla tal como la ve un jugador (incluyendo calculos de daño y velocidad) y devuelve una eleccion entre las acciones legales y una probabilidad de victoria.

Su relevancia practica esta en el tamaño: 5,0 millones de parametros en un archivo de 20 MB, ejecutable en un portatil sin tarjeta grafica. Demuestra que un transformer pequeno entrenado por self-play puede alcanzar un 74,6 % de victorias frente a un bot que siempre elige el movimiento de maximo daño, y un Elo maximo de 1715 en partidas puntuadas best-of-one de Pokémon Showdown con look-ahead.

La libreria asociada es `vespasian` y no es compatible con Ollama, LM Studio ni `transformers`, porque necesita el codigo del proyecto que transforma la batalla en las entradas numericas que el modelo consume. La licencia es MIT y el proyecto es un trabajo de fans no oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer entrenado por self-play (aprendizaje por refuerzo) |
| Parametros totales | 5,0 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor distribuye pesos en safetensors sin cuantizar) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`vespasian-md.safetensors`) junto con `config.json` |

Otros datos de distribucion: tamaño en disco de 20 MB, checksum sha256 `21a405dbee45e988be3ff35d2bce14fc0a36d913e21df55e847159043837e584`, descargas registradas 61 y 1 like en el momento de la consulta. Entrada: estado de batalla con hechos calculados de daño y velocidad. Salida: accion legal seleccionada y probabilidad de victoria.

## Arquitectura y entrenamiento

El modelo es un transformer de 5,0 millones de parametros entrenado por self-play, es decir, el propio modelo genera partidas contra versiones de si mismo para mejorar su politica de decision. El autor publica el codigo de entrenamiento en el repositorio de GitHub `infinitetrooper/vespasian`.

No se han publicado detalles en la informacion disponible sobre el numero de tokens o partidas de entrenamiento, la composicion exacta del dataset, el numero de capas o dimensiones del transformer, ni si se aplicaron tecnicas como RLHF, DPO o PPO de forma especifica. Tampoco se documenta si existe decodificacion especulativa u otras optimizaciones de inferencia. Lo que si se sabe es que el modelo recibe el estado de batalla con calculos de daño y velocidad ya resueltos, y que su salida combina una accion legal con una estimacion de probabilidad de victoria. El proyecto se apoya en Pokémon Showdown y en las estadisticas de uso de Smogon.

## Capacidades

- Jugar partidas dobles de Pokémon VGC en el formato Regulation M-D (Pokémon Champions).
- Seleccionar una accion legal entre las disponibles en cada turno, con una probabilidad de victoria asociada.
- Mantener una politica de decision entrenada por self-play, capaz de superar a un bot heuristico de maximo daño en el 74,6 % de 1.000 partidas.
- Operar con look-ahead al integrarse en el cliente de Pokémon Showdown, que evalua un turno antes de mover.
- Ejecutarse en local contra un servidor privado de Pokémon Showdown lanzado por el propio script de instalacion.
- Aceptar equipos personalizados en formato de Import/Export de Showdown mediante el parametro `--team`.
- Funcionar como bot online en Showdown, previo registro del bot segun la documentacion del proyecto.
- No es un modelo de lenguaje: no genera texto, no hace tool calling, no tiene capacidades multilingues ni vision.

## Casos de uso

- Entrenamiento personal de jugadores de VGC: un jugador puede lanzar el script, abrir Showdown en su navegador y desafiar al bot para practicar el formato Regulation M-D con un rival que decide razonablemente, sin depender de la cola publica.
- Evaluacion de equipos propios: con `./play.sh --team my-team.txt` se puede enfrentar el modelo a un equipo concreto de Import/Export para medir su rendimiento contra composiciones especificas antes de llevarlo a un torneo.
- Investigacion en aprendisaje por refuerzo: el modelo y su codigo son un caso de estudio reproducible de self-play en un entorno de decision discreto con estado parcialmente observable, util para experimentos academicos sobre politica de decision.
- Benchmarking de bots de juegos: el resultado del 74,6 % frente a un bot de maximo daño sirve como linea base para comparar otros agentes en el mismo entorno de Showdown.
- Despliegue como bot en servidores de Showdown: la documentacion `docs/play.md` explica como registrarlo y conectarlo como bot, util para comunidades que quieren rivales automatizados en el ladder.
- Pruebas de infraestructura de simulos de juego: al ejecutarse en un portatil sin GPU y ocupar 7 GB en disco en Linux, sirve para prototipar pipelines de simulacion de combates sin procurement de hardware.
- Demostracion educativa de inferencia minima: un modelo de 20 MB ejecutable en portatil es util para explicar en clase la diferencia entre un transformer de lenguaje y un transformer de politica.

## Benchmarks y rendimiento

Los siguientes resultados los declara el autor del modelo; ninguno esta marcado como verificado (`verified: false`).

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Pokémon VGC doubles, Regulation M-D | 1.000 partidas contra un bot que siempre elige el maximo daño | Porcentaje de victorias | 74,6 % |
| Pokémon VGC doubles, Regulation M-D | Partidas puntuadas best-of-one en Pokémon Showdown, con look-ahead | Elo maximo alcanzado | 1715 |

El autor advierte que Showdown empareja a los bots solo con otros bots y con personas que eligen jugar contra bots, por lo que el Elo de 1715 no es comparable con el de jugadores humanos. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no relevante; el modelo pesa 20 MB y el autor indica que funciona en un portatil sin tarjeta grafica.
- GPU recomendadas: ninguna requerida. El script de instalacion cubre Mac con chip M y Linux de 64 bits con Intel o AMD.
- Cabe en GPU de consumo: el modelo cabe en cualquier GPU e incluso se ejecuta en CPU.
- Espacio en disco: la primera instalacion ocupa alrededor de 7 GB en Linux; en Mac y Linux se instala todo en la carpeta `~/.vespasian` sin uso de `sudo`.
- Opciones de despliegue: el proyecto proporciona el script `get/md-v2.sh` y el ejecutable `./play.sh` con parametros `--team` y `--model-file`. No es compatible con vLLM, llama.cpp, Ollama, TGI, LM Studio ni `transformers`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La primera ejecucion tarda varios minutos; las siguientes arrancan en segundos.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables (otros bots de Pokémon Showdown, agentes de refuerzo para juegos de cartas o turnos, o modelos de 5 millones de parametros de dominio especifico). No disponible.

## Limitaciones y advertencias

- El modelo solo esta especializado en Pokémon VGC doubles en el formato Regulation M-D; no sirve para otros formatos ni para tareas fuera del dominio.
- El resultado del 74,6 % se ha medido contra un bot heuristico de maximo daño, no contra jugadores expertos; el Elo de 1715 no es comparable con ratings humanos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues y no es compatible con los pipelines estandar de `transformers`, Ollama o LM Studio.
- Requiere el codigo del proyecto `infinitetrooper/vespasian` para transformar la batalla en las entradas numericas; no existe un envoltorio compatible con las librerias habituales.
- Licencia MIT: uso comercial permitido segun la licencia, pero el proyecto es un trabajo de fans no oficial y no esta afiliado ni respaldado por The Pokémon Company, Nintendo, Creatures Inc., GAME FREAK inc., Smogon ni Pokémon Showdown.
- Pokemon y los nombres relacionados son marcas registradas de sus respectivos titulares; cualquier despliegue publico debe revisar las implicaciones de marca.
- El autor no documenta sesgos, datos de entrenamiento ni tasas de alucinacion (no aplica un modelo de lenguaje), pero tampoco hay auditoria externa de los resultados declarados.
- El checksum sha256 permite verificar la integridad del archivo `vespasian-md.safetensors`, pero no hay indicacion de verificacion independiente de los benchmarks.

## Enlaces

- [Hugging Face: infinitetrooper/vespasian-md](https://huggingface.co/infinitetrooper/vespasian-md)
- [Repositorio GitHub: infinitetrooper/vespasian](https://github.com/infinitetrooper/vespasian)
- [Script de instalacion: get/md-v2.sh](https://github.com/infinitetrooper/vespasian/blob/main/get/md-v2.sh)
- [Documentacion de despliegue como bot: docs/play.md](https://github.com/infinitetrooper/vespasian/blob/main/docs/play.md)
- [Pokémon Showdown](https://github.com/smogon/pokemon-showdown)
- [Smogon (estadisticas de uso)](https://www.smogon.com/)
