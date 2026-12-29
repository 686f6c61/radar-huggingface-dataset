# MARL-BattleGrounds/tdm-season-1-feedforward-mappo

## Resumen

`tdm-season-1-feedforward-mappo` es un conjunto de diez equipos entrenados con MAPPO feedforward (sin memoria recurrente) para el modo Team Deathmatch del benchmark MARL-BattleGrounds (MARL-BGs), un entorno multiagente escrito en JAX en el que dos equipos de cinco agentes —Mago, Guerrero, Cazador, Pícaro y Sacerdote— combaten entre sí. Lo publica la organización MARL-BattleGrounds como referencia de la temporada 1 del benchmark, con un repositorio que reúne 528 checkpoints procedentes de diez ejecuciones de entrenamiento con semillas 20261201 a 20261210.

El interés del repositorio es que constituye una línea base reproducible de MARL a gran escala: cada ejecución cubre 250.675.200 pasos de entorno (transiciones de un tick de juego) y se publica un checkpoint por ejecución como representante de la temporada 1, seleccionado por margen de puntos en validación. La ejecución es descentralizada (cada agente decide por separado) y los agentes no intercambian mensajes entre compañeros, lo que lo convierte en una referencia limpia frente a métodos con comunicación o con memoria.

El modelo no es un modelo de lenguaje ni tiene capacidades de generación de texto: es una política de control multiagente para un simulador de combate por equipos. Su relevancia ahora radica en que permite reproducir el entrenamiento, arrancar nuevas ejecuciones desde los pesos publicados y enfrentar los equipos en torneos contra los modelos de la temporada 0 del benchmark.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política feedforward (MAPPO, sin recurrencia) para control multiagente en JAX |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la observación es por tick de entorno) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de control, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpetas de checkpoint por `seed-<seed>/step-<step>/` cargadas con la librería `marl-battlegrounds`; tamaños y formatos de fichero individuales no disponibles |

## Arquitectura y entrenamiento

El método es MAPPO feedforward (`ff_mappo`), es decir, PPO con crítico centralizado y política descentralizada, sin memoria recurrente ni mensajes entre compañeros. El código del learner está adaptado de Mava (InstaDeep) con `ValueNorm` tomado del código oficial de MAPPO (marlbenchmark/on-policy); la documentación del proyecto enumera los commits, licencias y cambios exactos. El entorno y el entrenamiento corren sobre JAX, por lo que el entrenamiento requiere GPU.

Cada una de las diez ejecuciones parte de una semilla distinta (20261201–20261210, una por ejecución) y entrena 250.675.200 pasos de entorno, aproximadamente un checkpoint cada 5 millones de pasos, hasta un total de 528 checkpoints publicados por ejecución (del paso 0 al 250.675.200). El equipo se entrena contra sí mismo y contra sus propios checkpoints anteriores, sin selección automática de mejor checkpoint; la validación se añade mediante la lista de `validation_opponents` en los ficheros de lanzamiento del paper, que incluyen 36 checkpoints de los seis modelos de la temporada 0 y los tres equipos scripted anteriores. Tras el entrenamiento, los dos mejores checkpoints y el último de cada ejecución juegan 480 partidas de validación en los mapas 42 a 46 contra los seis modelos de la temporada 0; el de mayor margen de puntos se designa checkpoint de la temporada 1. El estado del optimizador y del crítico no se publica, por lo que no es posible reanudar las ejecuciones originales.

## Capacidades

- Control multiagente descentralizado: cinco políticas (Mago, Guerrero, Cazador, Pícaro y Sacerdote) que deciden individualmente en cada tick del entorno Team Deathmatch.
- Combate por equipos en el benchmark MARL-BattleGrounds con el mapa y reglas `tdm-alpha-v2`.
- Evaluación integrada: el sistema cargado puede evaluarse con `marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`.
- Uso como oponente o compañero de entrenamiento en ejecuciones nuevas de MARL-BGs.
- Uso en torneos del benchmark, cargando el checkpoint desde su carpeta local.
- Reentrenamiento desde los pesos publicados mediante `training.tuned_config("ff_mappo", seed=1, initial_actor=...)`.
- No soporta generación de texto, visión, audio ni tool calling, por tratarse de un modelo de control, no de un modelo de lenguaje.

## Casos de uso

- Línea base reproducible de MAPPO en MARL: reproducir las diez ejecuciones con `training.tuned_config("ff_mappo", seed=...)` y comparar curvas frente a métodos con memoria o con comunicación de agentes.
- Evaluación de nuevos métodos en Team Deathmatch: usar los checkpoints de temporada 1 como oponentes fijos con `validation_opponents` para medir el margen de puntos de un método candidato en los mapas de validación.
- Aprendizaje por imitación o inicialización en caliente: arrancar una ejecución nueva con `initial_actor` apuntando a un checkpoint de temporada 1 para partir de una política ya capaz (entre 2,89 y 4,16 puntos de margen por partida en validación) en lugar de desde cero.
- Torneos y ranking del benchmark: inscribir uno o varios checkpoints en torneos de MARL-BattleGrounds y medir su rendimiento frente a los modelos de temporada 0 y los equipos scripted.
- Investigación sobre comunicación entre agentes: comparar esta referencia sin mensajes (`Teammate Messages: None`) frente a métodos que sí intercambian información entre compañeros, controlando el resto de variables.
- Estudio de estabilidad multi-semilla: las diez semillas publicadas permiten medir la varianza entre ejecuciones (márgenes de 2,89 a 4,16 puntos por partida) sin tener que entrenar desde cero.
- Análisis de checkpoints intermedios: los 528 checkpoints por ejecución (uno cada ~5 millones de pasos) permiten trazar la evolución de la política a lo largo del entrenamiento.

## Benchmarks y rendimiento

Resultados de validación declarados en `runs.csv` para los checkpoints de temporada 1 de cada ejecución. Puntos, bajas y muertes son por partida, promediados sobre mapas 42–46 y los seis modelos de temporada 0, con 480 partidas por checkpoint:

| Semilla | Checkpoint (paso) | Margen de puntos | Bajas | Muertes |
|---|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 3,09 | 17,1 | 14,5 |
| 20261202 | 250.675.200 | 3,98 | 17,7 | 14,3 |
| 20261203 | 240.156.672 | 3,17 | 17,0 | 14,4 |
| 20261204 | 229.621.760 | 3,71 | 16,9 | 14,1 |
| 20261205 | 229.621.760 | 2,89 | 16,8 | 14,2 |
| 20261206 | 250.675.200 | 3,49 | 16,5 | 13,1 |
| 20261207 | 113.819.648 | 3,30 | 16,2 | 13,4 |
| 20261208 | 240.156.672 | 3,79 | 16,7 | 13,2 |
| 20261209 | 240.156.672 | 3,58 | 17,1 | 13,7 |
| 20261210 | 240.156.672 | 4,16 | 16,5 | 13,3 |

No se han publicado resultados de benchmarks en la información disponible más allá de estas tablas de validación. Los resultados de la temporada 1 están anunciados para el 1 de enero de 2027.

## Requisitos de hardware

- El repositorio no publica el número de parámetros de las políticas, por lo que no es posible estimar la VRAM de inferencia a partir del tamaño del modelo. El tamaño total del repositorio (unos 1,4 GB en miles de ficheros pequeños, repartidos entre 528 checkpoints por ejecución) no es un indicador directo de la memoria de inferencia.
- Entrenamiento: el autor indica explícitamente que una ejecución completa de 250 millones de pasos requiere GPU; no se especifican modelos concretos (A100, H100, RTX 4090) ni el tiempo de entrenamiento.
- Inferencia y evaluación: el paquete ofrece extra `cuda13` para GPU NVIDIA (`pip install "marl-battlegrounds[training,cuda13]>=1.1.0"`); también existe instalación sin extra de CUDA.
- Despliegue: la carga se realiza con `training.load_system(carpeta)` desde una carpeta local obtenida con `snapshot_download`, y la evaluación con `marl_bgs.evaluate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Advertencia operativa: descargar un checkpoint cada vez, porque el repositorio supera el límite de peticiones de Hugging Face por ventana de cinco minutos.

## Comparativa con modelos similares

No se dispone de datos comparativos detallados de los modelos de temporada 0 (seis modelos publicados por el mismo proyecto) ni de los tres equipos scripted, más allá de que actúan como oponentes de validación. La comparativa cualitativa disponible es:

| Modelo | Método | Ejecución | Mensajes entre compañeros | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tdm-season-1-feedforward-mappo | MAPPO feedforward (JAX) | Descentralizada | No | Apache 2.0 | Pública en Hugging Face |
| Modelos de temporada 0 (seis) | no disponible | no disponible | no disponible | no disponible | Referenciados en el repositorio MARL-BattleGrounds |
| Equipos scripted (tres) | Reglas programadas | no disponible | no disponible | no disponible | Incluidos en el proyecto |

No se dispone de parámetros, contexto ni métricas de rendimiento de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de control específico del simulador MARL-BattleGrounds y del mapa `tdm-alpha-v2`; no es transferible a tareas de lenguaje ni a otros entornos sin reentrenamiento.
- Política feedforward sin memoria: no puede mantener estado interno más allá de la observación actual, lo que limita estrategias que requieran historial.
- Sin comunicación entre compañeros (Teammate Messages: None): no coordina explícitamente mediante mensajes.
- No se publica el estado del optimizador, el crítico ni el mixer: las ejecuciones originales no se pueden reanudar, solo iniciar nuevas desde los pesos de la política.
- La selección de checkpoint de temporada 1 se basa en una validación de 480 partidas y 4 checkpoints por ejecución; puede no coincidir con el mejor rendimiento en el conjunto de test de la temporada 1, cuyos resultados se publican el 1 de enero de 2027.
- Existe varianza notable entre semillas (margen de puntos de 2,89 a 4,16), por lo que conviene evaluar con varias semillas antes de extraer conclusiones.
- Descarga operativamente delicada: ~1,4 GB repartidos en miles de ficheros pequeños, con límite de peticiones en Hugging Face; hay que descargar checkpoint a checkpoint.
- La licencia Apache 2.0 permite uso comercial, pero el código del learner deriva de Mava y del código oficial de MAPPO, con licencias y cambios documentados en `docs/method_sources.md`, que deben revisarse antes de redistribuir.
- No hay información sobre sesgos ni sobre riesgo de alucinación en el sentido habitual, al no ser un modelo generativo de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-feedforward-mappo
- Proyecto MARL-BattleGrounds (GitHub): https://github.com/Ulixes-8/MARL-BattleGrounds
- Sitio y leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Fuentes del método: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de lanzamiento del paper (líneas base TDM): https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Paper: arXiv:2610.14883 (referenciado en las etiquetas del repositorio)
