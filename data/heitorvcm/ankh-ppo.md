# heitorvcm/ankh-ppo

## Resumen

Ankh-ppo es un agente de aprendizaje por refuerzo entrenado para jugar al juego de mesa *Ankh: Gods of Egypt* con entre 2 y 5 jugadores. Lo desarrolla el usuario de Hugging Face heitorvcm como proyecto de aficionado, sin vinculacion con CMON ni con los disenadores del juego, y se distribuye con licencia MIT. El modelo es una red neuronal unica que actua como jugador en cualquier configuracion de asientos, entrenada mediante self-play contra versiones anteriores de si misma.

Tecnicamente se trata de un agente MaskablePPO implementado con sb3-contrib sobre Stable-Baselines3, con una politica MLP de dos capas ocultas de 512 neuronas. Recibe observaciones de 6786 flotantes normalizados en [0, 1] desde el punto de vista del asiento que decide, y elige entre 332 acciones discretas con mascara de acciones valida en cada decision. El checkpoint publicado corresponde al round 40 de entrenamiento, con aproximadamente 16 millones de pasos acumulados.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigacion reproducible que demuestra como aplicar PPO con enmascaramiento de acciones a un juego de mesa de reglas complejas con informacion oculta. Resulta util como referencia para quienes trabajan en agentes para juegos de mesa, self-play y entornos con espacio de acciones condicionado por el estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MaskablePPO (sb3-contrib) con MlpPolicy, net_arch [512, 512] |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en agent.zip) |
| Idiomas soportados | en, pt (solo en documentacion y reportes; el agente no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | agent.zip (checkpoint de Stable-Baselines3, requiere el codigo del repo para cargarse) |

## Arquitectura y entrenamiento

El agente usa MaskablePPO con una politica MLP de dos capas de 512 unidades. La observacion es un vector de 6786 flotantes en [0, 1] construido por el codificador `ankh_obs.Encoder`, siempre desde la perspectiva del asiento que toma la decision, con los oponentes rellenados con ceros hasta cuatro. El espacio de acciones es discreto con 332 acciones y se aplica una mascara por decision que restringe las acciones legales. El codificador no lee informacion oculta de otros jugadores, como cartas de batalla pendientes o pujas de Plague.

El entrenamiento se realizo mediante self-play durante 40 rounds de 400 000 pasos cada uno, con un total de aproximadamente 16 millones de timesteps y unas 445 minutos en un PC de consumo con GPU. Los hiperparametros principales son n_steps=128, n_epochs=4, gamma=0.995, gae_lambda=0.95, ent_coef=0.01 y learning_rate=3e-4. Los oponentes son aleatorios hasta que existe el primer snapshot, y despues aproximadamente el 50 % de las veces el ultimo snapshot y el resto snapshots anteriores, mayoritariamente los cuatro mas recientes. La recompensa combina +1 por victoria, -1/(P-1) por derrota y -1 si todos los dioses son olvidados, con terminos densos pequenos por Devotion, guerreros y cambios de oponentes.

## Capacidades

- Jugar partidas completas de *Ankh: Gods of Egypt* con 2, 3, 4 o 5 jugadores usando una sola red.
- Seleccion de acciones legales mediante mascara sobre 332 acciones discretas.
- Manejo de informacion oculta sin filtrar datos de los oponentes en la codificacion.
- Juego local en navegador con 1 a 5 humanos mediante `play.py`, con pantalla de traspaso para elecciones secretas y modo LAN por asiento.
- Replay textual de partidas entre copias del modelo para depuracion (`replay.py`).
- Entrenamiento y reentrenamiento desde cero o desde el checkpoint publicado (`train_local.py`), con opciones de jugadores, escenarios, pool de dioses y recompensa cero-sum.
- No dispone de generacion de texto, razonamiento linguistico, codigo, vision ni tool calling.

## Casos de uso

- Investigacion en aprendizaje por refuerzo aplicado a juegos de mesa: el repositorio incluye reglas, codificador, entrenamiento y evaluacion, lo que permite reproducir y modificar el pipeline completo.
- Baseline para self-play con espacio de acciones enmascarado: sirve como punto de partida para comparar variantes de PPO, reward shaping o arquitecturas de red en un entorno con informacion oculta.
- Prototipo de oponente artificial para pruebas de reglas: los desarrolladores del juego pueden usar el agente para detectar estados ilegales o comportamientos degenerados en implementaciones del reglamento.
- Demostracion educativa de MaskablePPO con sb3-contrib: el codigo muestra como construir observaciones, mascaras y recompensas densas en un juego de mesa no trivial.
- Evaluacion de estrategias humanas: con `play.py` y modo LAN, un grupo puede enfrentarse al agente y registrar partidas para analisis cualitativo.
- Punto de partida para entrenamiento continuado: `--init-from agent.zip` permite afinar el agente con nuevos escenarios, pools de dioses o funciones de recompensa sin partir de cero.

## Benchmarks y rendimiento

Los unicos datos disponibles son las tasas de victoria del ultimo round de entrenamiento (4348 partidas contra el snapshot de ese round), no contra humanos ni contra una linea base independiente.

| Jugadores | Partidas | Tasa de victoria del agente | Azar (1/P) |
|---|---|---|---|
| 2 | 1052 | 57 % | 50 % |
| 3 | 1081 | 48 % | 33 % |
| 4 | 1123 | 30 % | 25 % |
| 5 | 1092 | 24 % | 20 % |

En conjunto, 39 % frente al 32 % esperado por azar con esa mezcla de numero de jugadores. En la evaluacion contra el snapshot anterior (160 partidas, agente determinista contra oponente con muestreo) gano el 54 %.

## Requisitos de hardware

- Inferencia: el checkpoint es una MLP pequena; cabe en CPU sin problemas y en cualquier GPU consumer con muy poca VRAM (el repo pesa 0,1 GB).
- GPU recomendadas: no se requiere GPU para jugar; para entrenar se uso un PC de consumo con GPU, sin modelo especificado.
- Cabe en cualquier GPU consumer; tambien funciona solo con CPU y numpy para el entorno de juego.
- Despliegue: no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje. El despliegue es via `play.py` (servidor local en el puerto 8765) o cargando `agent.zip` con `MaskablePPO.load` en codigo propio.
- Latencia y throughput: no disponible; el entrenamiento reportado fue de aproximadamente 445 minutos para 16 millones de pasos en un PC de consumo.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada otros agentes publicados para *Ankh: Gods of Egypt* ni modelos comparables de la misma categoria con los que establecer una comparacion de parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo se entreno contra copias anteriores de si mismo; no hay evaluacion contra jugadores humanos ni contra una linea base independiente.
- La evaluacion contra oponentes aleatorios no se registro en esta ejecucion, por lo que la tasa de victoria no mide fuerza absoluta.
- El checkpoint es inutil sin el codigo del repositorio (`ankh_obs.py`, `ankh_game.py`); checkpoints de otras versiones del codificador no cargan.
- Proyecto de aficionado sin afiliacion con CMON ni con los disenadores; el repositorio no incluye reglamento, arte ni assets del juego.
- El modo LAN no tiene contrasena; solo debe usarse en redes de confianza.
- Licencia MIT permite uso comercial del codigo y del checkpoint, pero el uso del nombre y las reglas del juego puede estar sujeto a derechos de terceros.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling ni agentes multi-paso.
- Riesgo de sobreajuste al propio self-play y a los escenarios de entrenamiento por defecto; el comportamiento fuera de esa distribucion no esta caracterizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heitorvcm/ankh-ppo
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- sb3-contrib (MaskablePPO): https://github.com/Stable-Baselines-Team/stable-baselines3-contrib
- Documentacion de MaskablePPO: https://sb3-contrib.readthedocs.io/en/master/modules/ppo_mask.html
