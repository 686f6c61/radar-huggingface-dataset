# MARL-BattleGrounds/tdm-season-0-feedforward-mappo

## Resumen

`tdm-season-0-feedforward-mappo` es una política de aprendizaje por refuerzo multiagente (MARL) entrenada con MAPPO feedforward para el benchmark MARL-BattleGrounds (MARL-BGs), un entorno en JAX donde dos equipos de cinco agentes pertenecientes a cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest) combaten en modalidad Team Deathmatch. Lo publica la organización MARL-BattleGrounds junto con el artículo arXiv:2610.14883, y corresponde a la política que disputó la temporada 0 del benchmark, quedando en sexta posición de nueve participantes.

El modelo no es un modelo de lenguaje: es una función de decisión descentralizada que actúa por agente y ejecuta bajo `jit` y `vmap` sin necesidad del código de entrenamiento. El repositorio, de 2,3 GB, contiene 642 instantáneas (checkpoints portables exportados con `jax.export`) desde el paso 0 hasta el paso 250.675.200, además de los registros de entrenamiento en dos tramos (0-40 millones y 40-250 millones de pasos) y un `steps.csv` con resultados de validación por instantánea.

Su relevancia radica en que ofrece una política de referencia reproducible y verificable para investigar MARL cooperativo con observabilidad descentralizada, y una base para reanudar entrenamiento desde cualquiera de sus 642 instantáneas en el benchmark MARL-BGs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política feedforward MAPPO (decisiones descentralizadas por agente, sin mensajes entre compañeros) |
| Parametros totales | No disponible (el tamaño del repositorio es de 2,3 GB repartido entre 642 instantáneas y registros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (política de refuerzo, no un modelo de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | ZIP portable por instantánea (`models/step-XXX_XXX_XXX.zip`), función de decisión exportada con `jax.export` y sus pesos; verificado contra `steps.csv` por SHA-256 |

## Arquitectura y entrenamiento

La arquitectura es MAPPO feedforward con ejecución descentralizada: cada agente decide de forma independiente sin intercambio de mensajes entre compañeros de equipo. El alumno está adaptado de Mava, incorporando ValueNorm procedente del código oficial de MAPPO (marlbenchmark/on-policy); los commits y cambios exactos se documentan en `docs/method_sources.md`. La exportación mediante `jax.export` permite ejecutar cada instantánea bajo `jit` y `vmap` sin la pila de entrenamiento, lo que reduce el coste de despliegue e integración.

El entrenamiento se realizó en dos tramos sucesivos: el primero cubre del paso 0 al 40.108.032 y el segundo del 40.108.032 al 250.675.200, con semilla 12259871. Las instantáneas liberadas son 642, y la que disputó la temporada 0 es el paso 208.568.320. La validación se llevó a cabo frente a un panel fijo (`Recurrent MAPPO` en el paso 250.675.200, más `tdm-alpha`, `tdm-beta` y `tdm-gamma`) con 32 partidas por combinación en los mapas de validación 42, 43, 44 y 46, registrando margen de puntos, bajas y muertes por partida. La reproducibilidad se comprobó contra la instantánea original en 1.080 partidas sobre los mapas de test 47-51, con coincidencia total.

## Capacidades

- Control de agentes en un entorno de combate por equipos de cinco agentes y cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest).
- Toma de decisiones descentralizada por agente, sin comunicación con los compañeros de equipo.
- Ejecución vectorizada y compilada en JAX (`jit`, `vmap`) sin el código de entrenamiento.
- Reproducción determinista de partidas en CPU o en GPU en modo determinista con la misma versión de MARL-BGs, entradas y semilla.
- Uso como actor en evaluación, como oponente, como compañero de equipo o en el BattleClient de MARL-BGs.
- Reanudación de entrenamiento desde cualquiera de las 642 instantáneas mediante `initial_actor`.
- No dispone de generación de texto, razonamiento simbólico, visión, tool calling ni capacidades multilingües: es una política de refuerzo, no un modelo generativo.

## Casos de uso

- Evaluación de referencia en MARL cooperativo: usar el paso 208.568.320 como línea base contra la que comparar nuevas políticas en Team Deathmatch, reproduciendo los mapas de test 47-51.
- Entrenamiento de oponentes con curriculum: emplear el selector de instantáneas (`@final`, `@100M`, pasos concretos incluidos en `steps.csv`) para construir una escalera de adversarios de dificultad creciente.
- Investigación en descentralización vs. comunicación: comparar esta política sin mensajes entre compañeros frente a políticas con mensajería en el mismo benchmark y con las mismas condiciones de ejecución.
- Prototipado de pipelines de RL: reentrenar desde `@final` con `marl-battlegrounds[training]>=1.1.0` para estudiar la estabilidad del aprendizaje y el impacto de la escala de entrada (input_scale = 0.01).
- Análisis de clases y roles: inspeccionar las métricas de bajas/muertes y margen de puntos por instantánea en `steps.csv` para estudiar el comportamiento emergente por clase (Mage, Warrior, Hunter, Rogue, Priest).
- Integración en simulaciones vectorizadas: ejecutar la política bajo `jit` y `vmap` en lotes de partidas para experimentos de alto rendimiento.
- Reproducibilidad de resultados publicados: replicar las 1.080 partidas del chequeo de liberación con los mismos mapas (47-51), GPU (RTX 5090) y semillas, o verificar la integridad de las descargas contra el SHA-256 de `steps.csv`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de la posición en la temporada 0:

| Metrica | Resultado |
|---|---|
| Temporada 0 (Team Deathmatch) | Puesto 6 de 9 |
| Validacion determinista de liberacion | Coincidencia en 1.080 partidas frente a TDM-Alpha, TDM-Beta y TDM-Gamma (mapas de test 47-51) |
| Metricas de validacion por instantanea | `validation_point_margin`, `validation_kills`, `validation_deaths` en `steps.csv` (128 partidas por comprobación en mapas 42, 43, 44 y 46) |

No se proporcionan valores numéricos concretos de MMLU, HumanEval, GSM8K ni métricas equivalentes, dado que el modelo no es de lenguaje. No se presenta tabla comparativa detallada con los nueve participantes de la temporada 0 porque no están en la información disponible.

## Requisitos de hardware

- VRAM: no disponible. El repositorio pesa 2,3 GB repartido entre 642 instantáneas y registros; el tamaño de un único archivo de instantánea no está indicado, pero se entiende inferior a 4 MB de media (204 MB / 100 archivos aprox.) excluyendo los registros.
- GPU: se verificó en una RTX 5090 en modo normal de GPU durante el chequeo de liberación. No se indican requisitos mínimos para otras GPU.
- Cabida en GPUs de consumo: la política es feedforward y pequeña, por lo que es razonable esperar que quepa en GPUs de consumo, aunque no se publican medidas explícitas.
- Despliegue: paquete `marl_battlegrounds` (versión 1.1.0 o superior para entrenamiento); `marl_bgs.load_method` carga las instantáneas directamente. Compatibilidad con JAX hasta seis meses más nuevo que el JAX que exportó los archivos, según la política de JAX para programas exportados.
- Latencia y throughput: no disponibles. Se cita que un paso equivale a un tick de avance del entorno, pero no se proporcionan tasas medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Comunicacion entre compañeros | Temporada 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tdm-season-0-feedforward-mappo` (este) | Feedforward MAPPO, descentralizado | Ninguna | Puesto 6 de 9 | Apache 2.0 | Hugging Face, 642 instantaneas |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MAPPO con memoria recurrente | No especificado | Usado como oponente de validación | No disponible en esta ficha | Dataset `tdm-season-0-results` |
| TDM-Alpha, TDM-Beta, TDM-Gamma | Políticas de referencia del entorno | No disponible | No disponible | No disponible | Integradas en MARL-BattleGrounds |
| Otros 8 participantes de temporada 0 | No especificado | No disponible | Puestos 1-5, 7-9 | Variable | No disponible en esta ficha |

No se dispone de datos comparativos detallados de los ocho modelos rivales (parámetros, contexto, licencia o rendimiento por mapa) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: no se documentan análisis de sesgo; al ser una política entrenada mediante RL en un entorno de combate simulado, su comportamiento está acotado a las reglas de TDM del benchmark.
- Alucinación: no aplica en el sentido de un modelo de lenguaje, pero el entrenamiento con recompensa puede producir políticas que explotan terminar de forma poco deseable en el entorno; el margen de validación y las métricas de bajas/muertes recogidas en `steps.csv` sirven para auditar comportamiento.
- Reproducibilidad: el mismo archivo, entradas y configuración reproducen las mismas partidas solo en la misma versión de MARL-BGs y en CPU o GPU en modo determinista. Una versión distinta de JAX ejecuta el mismo modelo pero no las mismas partidas. Los archivos solo están garantizados durante hasta seis meses tras la versión de JAX que los exportó.
- Estado de entrenamiento: no se libera el estado de entrenamiento (crítico, mezclador, optimizador), por lo que la ejecución original no puede continuarse; debe iniciarse una nueva ejecución desde cualquier instantánea.
- Instantáneas intermedias: cada `@valor` sin coincidencia exacta lanza error; el nombre debe coincidir con un paso de `steps.csv`.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, siempre que se respeten las atribuciones correspondientes (y las de las fuentes de método citadas en `docs/method_sources.md`, incluida la licencia de Mava).
- Idioma: la documentación del repositorio está en inglés exclusivamente; no aplica soporte multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-feedforward-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes del método: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Resultados de temporada 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Reglas de leaderboard (ejecución y mensajes entre compañeros): https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (wrapper MAPPO): https://github.com/instadeepai/Mava
- MAPPO oficial (ValueNorm): https://github.com/marlbenchmark/on-policy
- Documentación de JAX export: https://docs.jax.dev/en/latest/export/export
- Artículo arXiv:2610.14883 (citado en las etiquetas del repositorio)
