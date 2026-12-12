# Antiraedus/hytale-rl

## Resumen

hytale-rl es un conjunto de agentes de aprendizaje por refuerzo entrenados mediante self-play dentro de un servidor real del videojuego Hytale, no en una reimplementacion del entorno. Lo desarrolla Antiraedus (usuario Antimatter543 en GitHub) como proyecto hobby independiente y no esta afiliado a Hypixel Studios. El modelo resuelve el problema de entrenar agentes capaces de combatir en duelos uno contra uno, tanto cuerpo a cuerpo como a distancia, recibiendo entradas con el mismo formato que un jugador humano.

Tecnicamente no es un modelo de lenguaje: es una politica de control (policy) implementada en PyTorch que combina un MLP con una capa LSTM y diez cabezas de accion categoricas, entrenada con PPO y self-play. El agente final, `r9t_main_u90750.pt`, tiene 2,5 millones de parametros y acumula aproximadamente 790 millones de decisiones de entrenamiento. El repositorio pesa 0,2 GB e incluye checkpoints intermedios, explotadores (opponents especializados) y puntos de rollback.

Su relevancia es acotada pero interesante para quienes investigan RL multiagente en entornos reales: demuestra un pipeline de self-play con 16 a 32 arenas sincronizadas contra el learner dentro de un servidor de juego comercial, con tecnicas como Net2Net widening para escalar la red de 256 a 512 unidades y crecimiento de la observacion de 64 a 255 flotantes entre generaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (2 capas tanh) + LSTM + 10 cabezas categoricas + cabeza de valor |
| Parametros totales | 2,5 M (agente final r9t); 0,64 M hasta r6 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observacion es un vector de 255 flotantes en r9t) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en precision nativa) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | `.pt` (dict de PyTorch con `state_dict` bajo la clave `model`) |

## Arquitectura y entrenamiento

La red recibe una observacion egocentrica compuesta por flotantes (255 dimensiones en la generacion final) mas dos embeddings de 8 dimensiones para los identificadores de ataque y animacion. Esa entrada pasa por un MLP de dos capas con activacion tanh, seguido de una capa LSTM y diez cabezas categoricas que emiten las acciones: movimiento, yaw, pitch, salto, sprint, agacharse, ataque, guardia, habilidad y hotbar. Una cabeza adicional estima el valor del estado. La anchura era de 256 unidades hasta r6 (0,64 M de parametros) y de 512 desde r7 (2,5 M), tras aplicar Net2Net widening.

El entrenamiento usa PPO con self-play sobre agentes NPC del lado del servidor que reciben entradas con el mismo formato que un jugador. Un plugin del servidor ejecuta entre 16 y 32 arenas en lockstep con el learner. El agente final acumula unos 790 millones de decisiones. El repositorio incluye tres explotadores entrenados contra el agente principal (un arquero especializado en arco de 256 de anchura, `mainx2` y `melee`) y checkpoints fijados (`pinned/`) para evitar el olvido de oponentes. Los checkpoints antiguos se expanden a la anchura actual con pesos a cero. El entrenamiento se realizo sobre la version 0.7.1 del servidor de Hytale.

## Capacidades

- Control de combate uno contra uno en Hytale: movimiento, orientacion (yaw y pitch), salto, sprint, agacharse, ataque, guardia, uso de habilidad y seleccion de hotbar.
- Duelos cuerpo a cuerpo: el agente final no perdio ninguna ronda contra su desarrollador (jugador casual) en melee, con un resultado de 17-0.
- Uso limitado de arco: apenas emplea el arco, aunque existen explotadores especializados en arco (`archer`, arqueros de la "bow-academy") incluidos en el repositorio.
- Self-play multiagente: el pipeline permite entrenar contra copias congeladas de uno mismo y contra explotadores.
- Aprendizaje de politicas con memoria temporal gracias a la capa LSTM.
- No soporta tool calling, function calling, agentes de razonamiento multi-paso, capacidades multilingues, vision ni audio: no es un modelo de lenguaje ni un modelo multimodal.

## Casos de uso

- Investigacion en RL multiagente: usar el pipeline y los checkpoints como referencia para estudiar self-play, olvido de oponentes y el uso de checkpoints fijados en entornos de juego reales.
- Benchmark de PPO en entornos comerciales: reproducir el entrenamiento con el plugin del servidor para comparar variantes de PPO, tamanos de red o regimenes de self-play.
- Estudio de Net2Net widening: los checkpoints de r6 (`r6_final_w512_fine`) permiten analizar como afecta el ensanchamiento de 256 a 512 unidades al rendimiento del agente.
- Desarrollo de NPC de combate para servidores de Hytale: integrar la politica cargada con `load_agent` en el plugin del servidor para dotar a NPC de comportamiento de duelo entrenado.
- Analisis de explotadores: los ficheros de `archer`, `mainx2` y `melee` permiten estudiar estrategias especializadas y su tasa de victoria contra el agente principal.
- Docencia y divulgacion sobre RL: el proyecto sirve como ejemplo concreto y reproducible de self-play con multiples arenas en lockstep, con codigo y resultados publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato de rendimiento reportado es cualitativo: el agente final no perdio ninguna ronda en melee contra su desarrollador (17-0), y un humano que mantiene la distancia y dispara con arco le gana. Los resultados provienen de una unica ejecucion de entrenamiento por condicion.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,5 M de parametros el checkpoint ocupa del orden de decenas de MB en precision nativa, por lo que cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch es suficiente para inferencia. Para entrenamiento, el cuello de botella es el servidor de Hytale con 16 a 32 arenas, no la red.
- Cabe en GPU consumer: si, sin problemas, dado el tamano del modelo.
- Opciones de despliegue: carga directa con `torch.load(path, weights_only=True)` y `hytale_rl.policy.load_agent`; requiere el servidor de Hytale 0.7.1 con el plugin del repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (agentes de RL para combate en Hytale o entornos de juego equivalentes) en la informacion disponible.

## Limitaciones y advertencias

- El agente final apenas usa el arco; un humano que mantiene la distancia y dispara le gana, segun la propia model card.
- Los resultados provienen de una unica ejecucion de entrenamiento por condicion, sin replicas.
- Un checkpoint solo se comporta como fue entrenado bajo las reglas y la configuracion con las que se entreno (`runs/<run>/config.json` en el repositorio).
- Requiere el servidor de Hytale (version 0.7.1 usada en entrenamiento) y el plugin del repositorio; no funciona de forma autonoma.
- Proyecto hobby independiente, no afiliado ni respaldado por Hypixel Studios; no incluye codigo ni assets del juego.
- Licencia MIT: permite uso comercial y modificacion con atribucion, pero el uso practico queda limitado por la dependencia del servidor del juego y sus propios terminos.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingues ni de razonamiento simbolico, y no debe evaluarse con benchmarks de LLM.
- Riesgo de sobreajuste a los oponentes de entrenamiento (explotadores y checkpoints fijados); el comportamiento contra jugadores humanos diversos no esta caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/Antiraedus/hytale-rl
- Repositorio GitHub: https://github.com/Antimatter543/hytale-rl
- Informe del proyecto: https://fowdar.dev/hytale-rl/
