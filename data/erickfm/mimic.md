# erickfm/MIMIC

## Resumen

MIMIC (Melee Imitation Model for Input Cloning) es una familia de agentes de *behavior cloning* para Super Smash Bros. Melee entrenados sobre repeticiones (replays) humanas de Slippi en ranked. Lo desarrolla erickfm y se publica bajo licencia MIT en Hugging Face. El modelo resuelve un problema concreto: generar entradas de mando (stick principal, c-stick, gatillos y botones) a 60 Hz a partir de una ventana de 180 fotogramas de estado de juego, de forma que un bot pueda jugar partidas reales a través de Dolphin y libmelee, tanto contra CPUs de nivel 9 como en Slippi Online Direct Connect.

Técnicamente no es un modelo de lenguaje: es un transformer causal con atención de posición relativa de Shaw, de unos 20 millones de parámetros por personaje (d_model=512, 6 capas, 8 cabezas, seq_len=180), con un codificador plano que proyecta 184 características por fotograma a 512 dimensiones. Se publican ocho checkpoints específicos por personaje (Fox, Falco, Marth, Sheik, Captain Falcon, Luigi, Peach, Jigglypuff e Ice Climbers), cada uno en su propio directorio autocontenido con pesos, configuración, transformaciones de normalización y especificación de combos de botones.

Su relevancia actual está en dos innovaciones respecto a la línea HAL de la que parte: una cabeza de botones de 7 clases que incluye una clase TRIG dedicada al airdodge/wavedash (la cabeza de 5 clases de HAL no puede representar airdodge y, por tanto, no puede hacer wavedash), y una corrección en `decode_and_press` para el pulsado digital de L sin la cual ningún bot de BC de 7 clases ejecuta wavedash. Además, el reentrenamiento de abril de 2026 adoptó un esquema de 13 columnas numéricas y nuevas transformaciones (`tanh_scale`, `linear_max`, `log_max`) para velocidad, hitlag e hitstun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención de posición relativa de Shaw (6 bloques pre-norm, d_model=512, 8 cabezas, d_ff=2048, GELU, LayerNorm); codificador plano Linear 184→512 |
| Parametros totales | ~20 M por checkpoint de personaje |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 180 fotogramas de estado de juego (ventana de entrada) |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch nativo, `model.pt`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; salida son entradas de mando) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`model.pt`), más JSON de configuración y metadatos (`config.json`, `metadata.json`, `mimic_norm.json`, `controller_combos.json`, `cat_maps.json`, `stick_clusters.json`, `norm_stats.json`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal autorregresivo sobre secuencias de 180 fotogramas. Cada fotograma de Slippi se codifica con `MimicFlatEncoder` (Linear 184→512) y se procesa con atención de posición relativa de Shaw a través de 6 bloques pre-norm (512-d, 8 cabezas, d_ff=2048, GELU, LayerNorm). La salida se reparte en cuatro cabezas con *detach*: shoulder (3 clases), c-stick (9 clases), main-stick (37 clases) y botones (7 clases). La cabeza de botones codifica A, B, Z, JUMP (X o Y), TRIG (L o R digital), A_TRIG (shield grab) y NONE.

El entrenamiento es *behavior cloning* supervisado sobre repeticiones ranked de Slippi (niveles master/diamond/platinum) del dataset `erickfm/melee-ranked-replays`, con datos por personaje. El volumen de partidas de entrenamiento varía mucho: desde 2.290 partidas para Luigi hasta 51.751 para Sheik. Los checkpoints actuales se reentrenaron el 2026-04-20 sobre un esquema de 13 columnas numéricas y nuevas transformaciones por característica (velocidad con `tanh_scale`, hitlag y hitstun con `linear_max`/`log_max`). Las pérdidas de validación reportadas oscilan entre 0,6322 (Peach, esquema antiguo) y 0,7487 (Falco). La innovación técnica principal es la corrección del *leak* de gamestate posterior al fotograma en los objetivos de entrenamiento (alineación de shards v2) y el arreglo del pulsado digital de L en `decode_and_press`, que habilita el wavedash en bots de 7 clases.

## Capacidades

- Generación de entradas de mando a 60 Hz: stick principal (37 clases), c-stick (9 clases), gatillos/hombro (3 clases) y botones (7 clases) a partir de estado de juego.
- Juego completo de Super Smash Bros. Melee por personaje: Fox, Falco, Marth, Sheik, Captain Falcon, Luigi, Peach, Jigglypuff e Ice Climbers.
- Ejecución de técnicas avanzadas que requieren airdodge, en particular wavedash, gracias a la clase TRIG y al arreglo de `decode_and_press`.
- Integración con Dolphin + libmelee para partidas contra CPU de nivel 9 y en Slippi Online Direct Connect.
- Frontend de bot de Discord (`tools/discord_bot.py`) que encola partidas direct-connect por usuario.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni capacidades multilingües: su dominio es exclusivamente el estado de juego de Melee y la emisión de entradas de mando.

## Casos de uso

- Investigación en imitation learning: servir de base reproducible para estudiar behavior cloning sobre secuencias de estado de juego de 180 fotogramas con cabezas discretas múltiples y comparar con la línea HAL.
- Benchmark de agentes en juegos de lucha: evaluar bots por personaje contra CPU de nivel 9 en Final Destination con `tools/play_vs_cpu.py`, midiendo win rate y comportamiento emergente.
- Evaluación en línea contra humanos: desplegar un bot vía `tools/play_netplay.py` con código de conexión de Slippi para recoger datos de interacción real y analizar robustez ante estilos humanos.
- Plataforma de torneos o demos comunitarias: usar el bot de Discord para encolar partidas direct-connect por usuario y ofrecer retos automatizados a la comunidad.
- Estudio de técnicas avanzadas: analizar si el modelo ejecuta wavedash, shield grab y airdodge de forma consistente para validar el diseño de la cabeza de 7 clases frente a la de 5.
- Generación de datos sintéticos de juego: usar los bots como fuente de repeticiones etiquetadas para aumentar datasets de entrenamiento o para *self-play* en pipelines de reinforcement learning.
- Reproducción de metodología: el repositorio incluye notas de investigación (`research-notes-2026-04-11c`, `2026-04-13`, `2026-04-20`) que documentan el *leak* de gamestate y el arreglo de pulsado digital, útiles como material docente sobre depuración de pipelines de BC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdidas de validación por checkpoint:

| Personaje | Run | Partidas de entrenamiento | Val loss | Step |
|---|---|---|---|---|
| Fox | `fox-20260420-baseline` | 31.030 | 0,7144 | 32768 |
| Falco | `falco-20260420-baseline` | 20.882 | 0,7487 | 31392 |
| Marth | `marth-20260420-baseline` | 11.759 | 0,6664 | 31065 |
| Sheik | `sheik-20260420-baseline` | 51.751 | 0,6566 | 26160 |
| Captain Falcon | `cptfalcon-20260420-baseline` | 17.557 | 0,7368 | watchdog |
| Luigi | `luigi-20260420-baseline` | 2.290 | 0,7460 | watchdog |
| Peach | `peach-20260420-baseline` | no disponible | 0,6322 | no disponible |
| Jigglypuff | pre-2026-04-20 | no disponible | no disponible | no disponible |
| Ice Climbers | pre-2026-04-20 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~20 M de parámetros por checkpoint, los pesos en FP32 ocupan del orden de 80 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no se especifican; cualquier GPU con soporte PyTorch y suficiente para ejecutar Dolphin en paralelo es válida. El cuello de botella real es el emulador Dolphin, no el transformer.
- Cabe en GPU consumer: sí, con gran margen, dado el tamaño del modelo.
- Opciones de despliegue: PyTorch nativo con los scripts del repositorio (`tools/play_vs_cpu.py`, `tools/play_netplay.py`, `tools/discord_bot.py`), más Dolphin + libmelee. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La restricción operativa es el bucle de emulación a 60 Hz y la latencia de Slippi Online Direct Connect, no el coste de cómputo del modelo.
- Almacenamiento: el repositorio de Hugging Face ocupa 33,7 GB, principalmente por los checkpoints de los nueve personajes y los metadatos asociados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MIMIC | ~20 M por personaje | 180 fotogramas | MIT | Hugging Face + GitHub | Cabeza de 7 clases con TRIG; wavedash habilitado; 9 personajes |
| HAL (Eric Gu) | no disponible | no disponible | no disponible | GitHub | Base arquitectónica de MIMIC; cabeza de 5 clases sin TRIG, no puede hacer wavedash |
| Alternativas de BC en Melee | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Dos checkpoints (Jigglypuff e Ice Climbers) son incompatibles con la ruta de inferencia actual de 13 columnas; están en el esquema antiguo y se reentrenarán en un ciclo posterior.
- Peach (`peach-20260420-baseline`) se entrenó con el esquema de 22 columnas previo al *schema drop* y solo es cargable mediante su configuración serializada con pickle.
- El volumen de datos de entrenamiento es muy desigual entre personajes (2.290 partidas para Luigi frente a 51.751 para Sheik), lo que puede traducirse en comportamientos menos robustos en los personajes con menos datos.
- Los checkpoints de Captain Falcon y Luigi terminaron por *watchdog*, no por convergencia planificada, lo que puede afectar a la calidad final.
- Riesgo de sobreajuste al estilo de los jugadores ranked master/diamond/platinum del dataset; el comportamiento contra estilos atípicos o niveles bajos no está caracterizado.
- No hay evaluación publicada de win rate, robustez ni tasas de alucinación de acciones; las pérdidas de validación no son un proxy directo de calidad de juego.
- La licencia MIT permite uso comercial, pero el modelo depende de Dolphin, una ISO de Melee y Slippi; el uso de la ROM y del emulador tiene sus propias implicaciones legales que el usuario debe verificar.
- Requiere un entorno complejo (Dolphin, libmelee, ISO, `setup.sh`) y no es un modelo de propósito general: no procesa texto, imágenes ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/erickfm/MIMIC
- Repositorio GitHub: https://github.com/erickfm/MIMIC
- Dataset de entrenamiento: https://huggingface.co/datasets/erickfm/melee-ranked-replays
- Proyecto HAL (base arquitectónica): https://github.com/ericyuegu/hal
- Documentación del bot de Discord: https://github.com/erickfm/MIMIC/blob/main/docs/discord-bot-setup.md
