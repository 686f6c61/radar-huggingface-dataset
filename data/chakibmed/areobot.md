# chakibmed/areobot

## Resumen

areobot es un conjunto de pesos de redes neuronales para jugar a Terraforming Mars, un juego de mesa de gestion de recursos y terraformacion de Marte. Lo desarrolla chakibmed (chakib-belgaid en GitHub) como proyecto no oficial, no afiliado a FryxGames ni a Asmodee Digital. El modelo resuelve el problema de la toma de decisiones en un entorno de juego de informacion imperfecta y alta complejidad combinatoria, y es relevante porque demuestra como el self-play con PPO puede superar a heuristicas escritas a mano en un dominio con cientos de cartas, multiples expansiones y hasta cinco jugadores.

Tecnicamente no es un modelo de lenguaje: es una red de politica y valor especifica del dominio, con un encoder de observaciones propio del servidor de juego y una tabla de caracteristicas de cartas (`cards.json`) que el modelo indexa. El checkpoint principal (`v3-ppo-pilot-i6`, tier Hard) ocupa 6,2 MB en ONNX y procesa 172 caracteristicas por carta; el checkpoint Medium (`v2-ppo-val`) ocupa 5,6 MB y usa 88 caracteristicas. Ambos se ejecutan en el navegador mediante `onnxruntime-web` sobre WASM, con una latencia declarada de 2,77 ms por decision en un Apple M5.

La relevancia practica esta en su integracion como bot de servidor: no es un modelo de proposito general, sino un componente que requiere el codigo del repositorio para funcionar. Su interes para investigadores es el protocolo de entrenamiento por self-play con liga de checkpoints y el hecho de que no se usaron partidas humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica y valor con atencion cruzada por carta (per-card cross-attention policy/value network) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de juego, no texto; estado codificado por el observation encoder del servidor) |
| Tipos de cuantizacion | no disponible (pesos ONNX y safetensors en precision original) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`model.onnx`) y safetensors (`model.safetensors`), mas `config.json` y `cards.json` |

## Arquitectura y entrenamiento

El modelo es una red neuronal de politica y valor disenada para el juego. La version Hard (`v3-ppo-pilot-i6`) emplea atencion cruzada por carta sobre 172 caracteristicas por carta, lo que le permite razonar sobre las cartas disponibles y su interaccion con el estado de la partida. La version Medium (`v2-ppo-val`) usa una variante anterior con 88 caracteristicas por carta. El modelo no procesa texto ni imagenes: consume la codificacion de observaciones que genera el servidor de juego del repositorio, y solo funciona con su propia tabla `cards.json`, ya que los identificadores de carta indexan esa tabla concreta.

El entrenamiento se hizo exclusivamente por self-play contra el motor de juego en memoria. La version v2 partio de imitacion de un bot heuristico escrito a mano y se refino con PPO contra una liga de checkpoints anteriores y bots heuristicos. La version v3 se inicializo destilando v2 y se refino igualmente con PPO contra la liga. No se usaron registros de partidas humanas. El checkpoint Hard cubre los 12 tableros, de 2 a 5 jugadores, con y sin draft, y las expansiones Corporate Era, Prelude, Prelude 2, Venus Next, Colonies, Turmoil y Promo.

## Capacidades

- Juego completo de Terraforming Mars como bot: seleccion de cartas, acciones, produccion y decision de fin de partida en los 12 tableros.
- Soporte de 2 a 5 jugadores, con y sin fase de draft.
- Compatibilidad con las expansiones Corporate Era, Prelude, Prelude 2, Venus Next, Colonies, Turmoil y Promo en el checkpoint Hard.
- Estimacion de valor de estado ademas de la politica de accion, lo que permite usarlo como evaluador en busquedas o analisis.
- Ejecucion en navegador mediante `onnxruntime-web` (WASM), sin necesidad de GPU.
- Dos niveles de dificultad empaquetados: Hard (`v3-ppo-pilot-i6`) y Medium (`v2-ppo-val`).
- No soporta tool calling, agentes multi-paso fuera del juego, vision, audio ni capacidades multilingues.

## Casos de uso

- Bot de servidor para partidas multijugador: el modelo se integra como asiento de bot en el servidor del repositorio mediante `TMBOT_MODEL=ml/models/v3-ppo-pilot-i6`, cubriendo partidas de 2 a 5 jugadores y todas las expansiones soportadas.
- Sustituto de bots heuristicos en produccion: con un 73,3% de victorias y +18,9 puntos de victoria frente al bot heuristico integrado en 120 partidas, es una opcion directa para reemplazar la IA basica del servidor.
- Analisis de partidas y evaluacion de estados: la cabeza de valor permite puntuar posiciones y comparar lineas de juego en herramientas de analisis o visores de replay.
- Entrenamiento de agentes propios: el checkpoint puede servir como oponente de liga o como inicializacion por destilacion, tal como se hizo entre v2 y v3.
- Despliegue web sin backend pesado: al ejecutarse en WASM a 2,77 ms por decision, cabe en un cliente de navegador para demos o tutores de juego.
- Investigacion en self-play y PPO: el pipeline en `ml/` y el protocolo documentado en `ml/NOTEBOOK.md` sirven de referencia reproducible para entrenar agentes en dominios de juego con estado estructurado.
- Pruebas de regresion del motor de juego: un bot fuerte y determinista en sus pesos permite detectar cambios de comportamiento tras modificaciones en las reglas o en el encoder de observaciones.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| `v3-ppo-pilot-i6` vs `v2-ppo-full` (1.536 partidas, semillas no vistas, 12 tableros) | +7,26 ± 1,13 puntos de win rate sobre la paridad de asiento |
| Misma evaluacion, sin draft | +11,48 ± 1,62 |
| Misma evaluacion, con draft | +3,03 ± 1,58 (no significativo) |
| `v3-ppo-pilot-i6` vs bot heuristico integrado (120 partidas) | 73,3% de victorias, +18,9 VP |
| Latencia | 2,77 ms por decision en Node.js `onnxruntime-web` WASM sobre Apple Silicon M5 |

Todas las mediciones son de self-play; la fuerza frente a jugadores humanos no se ha medido.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; los pesos son de 5,6-6,2 MB y la inferencia se ejecuta en CPU.
- GPU recomendadas: no se requiere GPU. Cualquier CPU moderna sirve; el autor reporta 2,77 ms por decision en un Apple M5.
- Cabe en cualquier GPU de consumo y en entornos sin GPU, incluido navegador.
- Opciones de despliegue: `onnxruntime-web` (WASM) en el servidor de juego del repositorio, o `onnxruntime` en Python para el codigo de entrenamiento con los pesos safetensors. Tambien hay imagen Docker descrita en el README del repositorio.
- Latencia y throughput: 2,77 ms por decision medidos; el throughput agregado depende del numero de asientos de bot y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|---|
| areobot (`v3-ppo-pilot-i6`) | Red de politica/valor para Terraforming Mars | no disponible (6,2 MB ONNX) | no aplica | 73,3% vs heuristico; +7,26 ± 1,13 sobre v2 | GPL-3.0 |
| Bot heuristico integrado en terraforming-mars | Reglas escritas a mano | no aplica | no aplica | Referencia base; pierde 73,3% frente a areobot | GPL-3.0 |
| MarsBot Automa (FryxGames) | Bot oficial de solitario | no aplica | no aplica | No comparable (modo solitario, no multijugador) | Propietaria |
| Modelos de lenguaje de proposito general | LLM | miles de millones | miles de tokens | No evaluados en este dominio | Varias |

No hay datos publicos de otros agentes neuronales para este juego que permitan una comparacion cuantitativa directa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni de proposito general: solo funciona con el encoder de observaciones y la tabla `cards.json` del repositorio; no se puede usar de forma autonoma.
- La fuerza frente a humanos no se ha medido; todas las cifras son de self-play y pueden no trasladarse al juego real.
- La mejora con draft no es estadisticamente significativa (+3,03 ± 1,58), por lo que el rendimiento en ese modo es incierto.
- Riesgo de explotar sesgos del motor o de la liga de entrenamiento; no se documentan pruebas de robustez frente a estrategias atipicas.
- Proyecto no oficial y sin afiliacion con FryxGames, Asmodee Digital, Stronghold Games ni Steam; no incluye texto de reglas ni arte, solo pesos y nombres de carta con estadisticas numericas.
- Licencia GPL-3.0: cualquier uso o distribucion derivada debe cumplir sus terminos, incluida la obligacion de liberar el codigo derivado bajo la misma licencia.
- Cada modelo solo es valido con su propia tabla de cartas; mezclar `cards.json` entre checkpoints produce resultados incorrectos.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue porque el modelo no procesa lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chakibmed/areobot
- Dataset de partidas de self-play: https://huggingface.co/datasets/chakibmed/areobot-selfplay-games
- Repositorio (rama `areobot`): https://github.com/chakib-belgaid/terraforming-mars/tree/areobot
- Codigo del runner ONNX: https://github.com/chakib-belgaid/terraforming-mars/tree/areobot/src/server/bots
- Pipeline de entrenamiento: https://github.com/chakib-belgaid/terraforming-mars/tree/areobot/ml
- Protocolo de evaluacion: https://github.com/chakib-belgaid/terraforming-mars/blob/areobot/ml/NOTEBOOK.md
- Licencia de los modelos: https://github.com/chakib-belgaid/terraforming-mars/blob/areobot/ml/LICENSE-MODELS
- README del repositorio: https://github.com/chakib-belgaid/terraforming-mars/tree/areobot#readme
- Implementacion open source del juego: https://github.com/terraforming-mars/terraforming-mars
