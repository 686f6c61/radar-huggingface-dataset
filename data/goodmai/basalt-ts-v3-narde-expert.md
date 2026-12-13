# goodmai/basalt-ts-v3-narde-expert

## Resumen

`goodmai/basalt-ts-v3-narde-expert` (denominado internamente `TS-22`) es un modelo experto de dominio para el juego de backgammon corto (`backgammon_short`) y narde largo (`narde_long`), desarrollado por el usuario goodmai dentro del ecosistema Basalt. No es un modelo de lenguaje: se trata de una red neuronal especializada en la evaluación de posiciones y la selección de movimientos en estas dos variantes de juegos de tablero, construida sobre la arquitectura `TS-LAJEPA-MoE-v3` y entrenada como adaptador modular sobre el backbone congelado `goodmai/basalt-ts-v3-solver`.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con dimensión 512, 128 canales de operación, 6 capas condicionales y 3 capas de objetivo, con un vocabulario de 128 tokens y 4672 acciones posibles. Sobre esta base se aplican adaptadores DoRA de rango 64 junto con deltas de embedding y posicionales, más una cabeza estocástica de 5 salidas que estima el equity cubeless (`[pWin, pGammon, pBackgammon, pLoseGammon, pLoseBackgammon]`).

Su relevancia radica en que demuestra un patrón de injerto modular sin olvido catastrófico: los adaptadores se acoplan al backbone con 0 claves sin emparejar y preservan de forma byte-idéntica los 9 buckets preexistentes del modelo base (`rubik_2x2..7x7`, `draughts100`, `chess`, `chess960`), ampliando el sistema de 9 a 11 buckets de dominio. El modelo tiene 50.218.284 parámetros y un tamaño de repositorio de 0,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TS-LAJEPA-MoE-v3 (MoE con D=512, op=128, cond_layers=6, goal_layers=3, vocab=128, obs=160, goal=154, actions=4672) + adaptadores DoRA rank-64 (alpha=64.0) |
| Parametros totales | 50.218.284 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de juego, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: modelo de juego de tablero) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (backbone `model.safetensors`, adaptadores `adapter_backgammon_short.safetensors` y `adapter_narde_long.safetensors`, cabeza `stochastic_equity_head.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura `TS-LAJEPA-MoE-v3` es una red de mezcla de expertos con dimensión de modelo 512, 128 canales de operación, 6 capas condicionales y 3 capas de objetivo. El modelo recibe una observación de tamaño 160, un objetivo de tamaño 154 y produce una distribución sobre 4672 acciones posibles. Sobre el backbone congelado `goodmai/basalt-ts-v3-solver` se entrenan dos adaptadores DoRA de rango 64 (alpha=64.0) junto con deltas de embedding y posicionales, uno por variante de juego. Cada adaptador afecta a 147 capas lineales/clasificador y 6 capas de embedding/posición, con 0 claves sin emparejar.

El entrenamiento se realiza directamente sobre el backbone congelado, de modo que los adaptadores se injertan limpiamente en el sistema de buckets (de 9 a 11) sin degradar los dominios previos. La cabeza `stochastic_equity_head.safetensors` es un cabezal jerárquico de 5 salidas que estima el equity cubeless estocástico. El proceso de injerto está documentado en `graft_manifest_9_to_11.json` y verificado en `ts22_narde_eval_report.json`. No se detalla en la información disponible el volumen de tokens, la composición del dataset ni si se empleó RLHF o DPO; el entrenamiento parece basarse en imitación de un profesor de 2-ply (se reporta precisión Top-1 frente a dicho profesor).

## Capacidades

- Evaluación de posiciones en backgammon corto (`backgammon_short`) y narde largo (`narde_long`) mediante equity cubeless de 5 resultados.
- Selección de movimientos con búsqueda neural de 1-ply y 2-ply.
- Estimación de afterstate (posición resultante tras un movimiento) con precisión Top-1 del 63,2 % en backgammon corto y 43,7 % en narde largo frente a un profesor de 2-ply.
- Predicción de política legal con precisión Top-1 del 56,7 % (backgammon corto) y 41,1 % (narde largo).
- Soporte de dos variantes de juego mediante adaptadores independientes conmutables.
- Compatibilidad con el ecosistema Basalt (`SolverCheckpointLoader`, `ExpertMergeGraft`) para carga e injerto modular.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües: es un modelo de dominio cerrado.

## Casos de uso

- Análisis de partidas de backgammon corto: el modelo evalúa posiciones con un equity cubeless de 5 salidas, lo que permite generar informes de errores y comparar la calidad de las decisiones del jugador humano frente a la política del modelo.
- Entrenamiento de jugadores de narde largo: con una tasa de victoria del 92,5 % frente a un oponente aleatorio y del 55,5 % frente a un heurístico de 1-ply, el modelo sirve como sparring de nivel intermedio-avanzado para practicar esta variante.
- Motor de referencia en aplicaciones de análisis táctico: la cabeza de equity permite calcular probabilidades de gammon y backgammon, útiles para herramientas de análisis de riesgo en partidas con dado de doblado (aunque el modelo es cubeless).
- Integración en pipelines de ajedrez y juegos de tablero dentro del ecosistema Basalt: al preservar los 9 buckets existentes, el modelo puede convivir con los expertos de cubo de Rubik, damas y ajedrez en un mismo sistema de decisión.
- Investigación sobre injerto modular de expertos: el manifiesto `9 -> 11` con 0 claves sin emparejar y preservación byte-idéntica constituye un caso de estudio reproducible de ampliación de dominios sin olvido catastrófico.
- Generación de datos sintéticos de entrenamiento: la política y la cabeza de equity pueden emplearse para etiquetar posiciones y alimentar el entrenamiento de modelos más pequeños o de búsquedas de mayor profundidad.
- Evaluación comparativa de motores: los resultados H2H a 200 partidas permiten usar el modelo como baseline reproducible frente a otros motores de backgammon y narde.

## Benchmarks y rendimiento

Resultados medidos en la model card (200 partidas H2H y validación held-out):

| Variante | 1-ply vs aleatorio (200p) | 1-ply vs 1-ply pip (200p) | 1-ply vs 1-ply heur (200p) | 2-ply vs 1-ply heur (200p) | 2-ply vs 2-ply heur (100p) | Afterstate Top-1 vs profesor 2-ply | Política Top-1 legal | MAE equity cubeless vs 2-ply |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Backgammon corto | 98,0 % (196W-4L, +2,37 pts/p) | 95,0 % (189W-10L, +1,61 pts/p) | 49,5 % (99W-101L, +0,26 pts/p) | 54,0 % (108W-92L, +0,39 pts/p) | 40,0 % (40W-60L, -0,27 pts/p) | 63,2 % (Top-2: 82,0 %) | 56,7 % | 0,2655 |
| Narde largo | 92,5 % (185W-15L, +1,23 pts/p) | 82,5 % (165W-35L, +0,79 pts/p) | 55,5 % (111W-89L, +0,14 pts/p) | 58,0 % (116W-84L, +0,18 pts/p) | 44,0 % (44W-56L, -0,17 pts/p) | 43,7 % (Top-2: 62,0 %) | 41,1 % | 0,3779 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo tiene 50,2 M de parámetros en safetensors de 32 bits, lo que supone aproximadamente 200 MB de pesos; con overhead de activaciones, la inferencia cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también es viable en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: el modelo se carga mediante la librería `basalt` (tag `basalt`) y `SolverCheckpointLoader`; también se etiqueta `mlx`, lo que sugiere soporte en Apple Silicon. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (expertos de backgammon y narde en el ecosistema Basalt) en la documentación proporcionada. El propio modelo base `goodmai/basalt-ts-v3-solver` actúa como referencia arquitectónica, pero no se ofrecen sus métricas para comparar directamente.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `goodmai/basalt-ts-v3-narde-expert` | 50,2 M | no aplica | Ver tabla de benchmarks | apache-2.0 | Hugging Face |
| `goodmai/basalt-ts-v3-solver` (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros expertos Basalt (TS-20) | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de dominio cerrado: no es un modelo de lenguaje y no debe emplearse para generación de texto, código, visión ni tareas generales.
- La cabeza de equity es cubeless: no modela el dado de doblado, por lo que no es adecuada para decisiones de doblado sin un componente adicional.
- Rendimiento moderado en narde largo: la precisión Top-1 de afterstate (43,7 %) y de política (41,1 %) es notablemente inferior a la de backgammon corto, lo que refleja la mayor dificultad de la variante.
- El modelo pierde frente a un heurístico de 2-ply en la comparativa 2-ply vs 2-ply (40 % en backgammon corto, 44 % en narde largo), lo que indica que no supera a motores heurísticos de mayor profundidad en igualdad de búsqueda.
- Riesgo de sobreajuste al profesor de 2-ply: el entrenamiento por imitación limita el techo de rendimiento a la calidad del profesor.
- Idiomas y sesgos: no aplica en el sentido habitual, pero el modelo está entrenado exclusivamente sobre posiciones de estas dos variantes y no generaliza a otras.
- Licencia apache-2.0: permite uso comercial y modificación, pero se recomienda citar el trabajo original y verificar la licencia del backbone base `goodmai/basalt-ts-v3-solver`.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/basalt-ts-v3-narde-expert
- Modelo base: https://huggingface.co/goodmai/basalt-ts-v3-solver
- Referencia interna del autor: `goodmai/basalt#1323` (identificador del modelo) y `goodmai/basalt#1324` (manifiesto de injerto `ExpertMergeGraft`)
- Informe de evaluación: `ts22_narde_eval_report.json` (incluido en el repositorio)
- Manifiesto de injerto: `graft_manifest_9_to_11.json` (incluido en el repositorio)
