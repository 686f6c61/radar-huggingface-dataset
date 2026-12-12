# mtg-kernel/archon-2-pauper

## Resumen

Archon 2 (identificador interno `c12`) es una red de politica y valor para jugar a Magic: The Gathering en formato Pauper, desarrollada por el proyecto mtg-kernel. Se trata de un modelo de aprendizaje por refuerzo de aproximadamente 1,23 millones de parametros que opera sobre el motor de reglas open source mtg-kernel y que aprende exclusivamente a partir de la senal de victoria o derrota al final de cada partida, sin datos humanos ni imitacion de bots heuristicos.

El modelo pertenece a la primera generacion de redes de la familia Archon y representa el bloque 12 de la linea c, partiendo de la inicializacion sembrada `engineering-fresh-initialization-002-b` tras 4.000 pasos de optimizacion. Su relevancia es acotada pero interesante para investigacion en IA aplicada a juegos de cartas complejos: demuestra que una red minúscula (hidden size 64, embeddings de carta de 16 dimensiones) puede superar a bots no aprendices en un entorno con reglas completas.

No es un modelo de lenguaje: no genera texto ni procesa lenguaje natural. Es un checkpoint de entrenamiento (pesos mas estado de Adam) que se carga en un motor escrito en Rust y se evalua en el banco Spellbench. Su utilidad practica esta ligada al ecosistema mtg-kernel y a la investigacion en RL sobre juegos de informacion imperfecta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica y valor (`kernel-policy-value-net-8`), hidden size 64, embeddings de carta de 16 dimensiones |
| Parametros totales | ~1,23 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; opera sobre estados de juego) |
| Tipos de cuantizacion | no disponible; pesos en formato float32 little-endian (`parameters.f32le`) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | JSON de checkpoint con estado de Adam y fichero `parameters.f32le`; configuracion en JSON (`c12.scorer.json`, `play-import-b.json`) |

## Arquitectura y entrenamiento

La red es una policy-value network de tamano reducido (hidden size 64, embeddings de carta de 16 dimensiones) que consume el estado del juego tal como lo expone el motor mtg-kernel y produce una distribucion softmax sobre acciones legales junto con una estimacion de valor. El checkpoint publicado incluye pesos y estado del optimizador Adam, y esta disenado para cargarse en el binario `spellbench_scorer_v1` compilado desde el repositorio mtg-kernel en el commit `92ec2393db34bea805a85991163458b9ff890f57`.

El entrenamiento es RL puro desde inicializacion aleatoria: la unica recompensa es el resultado terminal (victoria o derrota), sin datos de partidas humanas ni imitacion de bots heuristicos. Se entrenó durante 4.000 pasos de optimizacion sobre los ocho mazos del tablero mas el mazo Terror. La entrada calificada en Spellbench es solo politica: muestrea de la softmax (`sampled-wide-v1`) sin busqueda (no hay MCTS ni rollout). El proyecto verifica la integridad del checkpoint mediante un hash de estado de modelo (`5c14c025e3cc87fb2c3eea28e1dbd770d7d257344174296d6259020f720da9de`) que debe coincidir al cargar.

## Capacidades

- Juego de Magic: The Gathering en formato Pauper sobre el motor mtg-kernel, seleccionando acciones legales segun la politica aprendida.
- Estimacion de valor de estado (funcion de valor) ademas de la politica de accion.
- Toma de decisiones en entornos de informacion imperfecta con reglas completas del juego.
- Evaluacion calificada en el banco Spellbench (`pauper-kernel-v2`).
- Inferencia determinista respecto al checkpoint: el hash de estado de modelo permite verificar que se carga exactamente el archivo calificado.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Investigacion en aprendizaje por refuerzo sobre juegos de cartas: sirve como linea base reproducible de RL desde cero para comparar algoritmos, ya que el checkpoint y el entorno estan versionados y el hash de estado permite verificar la carga exacta.
- Evaluacion comparativa de bots en Pauper: se puede enfrentar contra Basilisk 1, Archon 3, Archon 1 o `gorge-ar8` en el tablero Spellbench para medir progreso de la familia Archon.
- Desarrollo y prueba de motores de reglas: al ser un agente que solo emite acciones legales, es util para detectar fallos de implementacion en mtg-kernel (acciones invalidas, estados inconsistentes) durante el desarrollo del motor.
- Generacion de trazas de juego para analisis: las partidas del agente pueden registrarse para estudiar decisiones de politica en situaciones concretas del formato Pauper.
- Docencia en RL aplicado: su tamano (1,23 M de parametros) y su entrenamiento puramente por recompensa terminal lo hacen apto para demostraciones practicas de policy gradient y value learning en un dominio no trivial.
- Benchmarking de infraestructura de inferencia: el pipeline Rust mas Python con verificacion de hash permite validar despliegues reproducibles de agentes en entornos de investigacion.
- Comparacion de linajes de modelos: permite estudiar la evolucion Archon 1 a Archon 2 a Archon 3 y la posterior familia Basilisk bajo un mismo banco y protocolo de evaluacion.

## Benchmarks y rendimiento

Spellbench `pauper-kernel-v2`, snapshot 2026-10-28, con el bot aleatorio uniforme anclado a 1000 Elo. Archon 2 jugo 896 partidas calificadas.

| Entrante | Elo (IC 95%) |
|---|---|
| Basilisk 1 (red posterior de mtg-kernel) | 1431,0 (1350,1 a 1521,2) |
| Archon 3 (g115) | 1381,1 (1315,4 a 1462,7) |
| gorge-ar8 (bot no aprendiz) | 1259,6 (1181,2 a 1348,6) |
| Archon 2 (c12) | 1211,2 (1150,9 a 1287,9) |
| Archon 1 (a48) | 1178,7 (1114,4 a 1254,0) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo (~1,23 M de parametros) cabe holgadamente en CPU y en cualquier GPU consumer, pero el cuello de botella es el motor de reglas en Rust, no la red.
- GPU recomendadas: no aplica; el flujo verificado se ejecuta en CPU (build de 8 minutos en 4 nucleos).
- Cabe en GPU consumer: si, aunque no es el modo de despliegue documentado.
- Opciones de despliegue: compilacion del binario `spellbench_scorer_v1` desde mtg-kernel (Rust 1.94.1, Visual Studio Build Tools con carga de trabajo C++), mas el bot Python `kernel_flat_bot.py` del repositorio spellbench. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de disco: aproximadamente 1 GB; Python 3.11 o superior en el PATH; Git Bash en Windows (el redirect de PowerShell rompe el catalogo por UTF-16).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Elo Spellbench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Archon 2 (c12) | ~1,23 M | no aplica | 1211,2 | MIT | Publico en Hugging Face |
| Archon 1 (a48) | no disponible | no aplica | 1178,7 | MIT (presumible, no confirmado) | Publico en Hugging Face |
| Archon 3 (g115) | no disponible | no aplica | 1381,1 | no disponible | no disponible |
| Basilisk 1 | no disponible | no aplica | 1431,0 | no disponible | Publico en Hugging Face |
| Basilisk 2 | no disponible | no aplica | no disponible | no disponible | Publico en Hugging Face |
| gorge-ar8 (bot no aprendiz) | no aplica | no aplica | 1259,6 | no disponible | no disponible |

Basilisk 3, el modelo actual mas fuerte del proyecto, no esta publicado (el proyecto libera todos los modelos excepto el tope actual). Los datos de parametros y contexto de los demas modelos no figuran en la informacion disponible.

## Limitaciones y advertencias

- Ambito muy restringido: solo juega Pauper sobre mtg-kernel; no es un modelo de lenguaje ni sirve para tareas generales.
- Requiere el motor exacto con el que fue calificado (commit `92ec2393db34bea805a85991163458b9ff890f57`); otros motores o versiones pueden invalidar la carga o el comportamiento.
- El checkpoint incluye estado de Adam y esta pensado para cargarse con `spellbench_scorer_v1`; no es un archivo de pesos portable a otros frameworks.
- Solo se ha verificado el flujo en Windows 11 x86_64 con Git Bash; otras plataformas no estan probadas.
- La entrada calificada es solo politica, sin busqueda; el rendimiento en juego real puede diferir del Elo reportado si se anade o quita busqueda.
- Riesgo de alucinacion: no aplica en el sentido de lenguaje, pero la politica puede elegir acciones legales pero suboptimas; el Elo de 1211,2 con IC amplio (1150,9 a 1287,9) indica alta incertidumbre.
- Sesgos: el entrenamiento cubre ocho mazos del tablero mas Terror; el rendimiento fuera de ese conjunto de mazos no esta caracterizado.
- Licencia MIT permite uso comercial del artefacto, pero el contenido es fan no oficial y no esta afiliado ni patrocinado por Wizards of the Coast; Magic: The Gathering y los nombres de cartas son marcas de Wizards of the Coast.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por terceros es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mtg-kernel/archon-2-pauper
- Motor mtg-kernel: https://github.com/jackmaiorino/mtg-kernel
- Banco Spellbench: https://github.com/jackmaiorino/spellbench
- Datos del tablero pauper-kernel-v2: https://github.com/jackmaiorino/spellbench/tree/main/benchmarks/pauper-kernel-v2
- Basilisk 1: https://huggingface.co/mtg-kernel/basilisk-1-pauper
- Basilisk 2: https://huggingface.co/mtg-kernel/basilisk-2-pauper
- Git for Windows: https://git-scm.com/download/win
- rustup: https://rustup.rs
