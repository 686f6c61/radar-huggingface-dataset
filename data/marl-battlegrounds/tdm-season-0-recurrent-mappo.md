# MARL-BattleGrounds/tdm-season-0-recurrent-mappo

## Resumen

`tdm-season-0-recurrent-mappo` es un modelo de aprendizaje por refuerzo multiagente (MARL) entrenado con el algoritmo Recurrent MAPPO en el entorno MARL-BattleGrounds (MARL-BGs), un benchmark en JAX donde dos equipos de cinco agentes con cinco clases especialistas (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan en partidas de Team Deathmatch. Lo desarrolla el proyecto MARL-BattleGrounds (autor de Hugging Face: MARL-BattleGrounds; repositorio en GitHub bajo Ulixes-8).

El repositorio libera una función de decisión exportada con `jax.export` junto a sus pesos por cada checkpoint: 642 saves desde el paso 0 hasta el paso 250.675.200 transiciones de entorno. El save que jugó la Season 0 es `models/step-219_103_232.zip`, que obtuvo la posición 3 de 9 en la tabla de la temporada. La ejecución es descentralizada: cada agente decide por separado y sin mensajes entre compañeros de equipo.

Su relevancia ahora es la reproducibilidad y la portabilidad: los ficheros corren bajo `jit` y `vmap` sin el código de entrenamiento, se validan contra `steps.csv` mediante SHA-256 y reproducen las partidas del torneo original con los mismos seeds, versiones de MARL-BGs y modo determinista. El repo ocupa aproximadamente 2,6 GB e incluye registros completos de entrenamiento divididos en dos tramos (0-40M y 40M-250M pasos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política Recurrent MAPPO exportada con `jax.export`; una función de decisión por agente, con recurrencia) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos exportados en el formato nativo de `jax.export`; no se mencionan opciones de cuantizacion) |
| Idiomas soportados | No disponible (modelo de control multiagente, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ZIP portable por save, con la función de decisión exportada con `jax.export` y sus pesos (`models/step-XXX_XXX_XXX.zip`) |

Otros datos relevantes de la ficha: método `mappo` (Recurrent MAPPO), ejecución descentralizada, sin mensajes entre compañeros, seed de entrenamiento 20261002, librería `marl-battlegrounds`, pipeline `reinforcement-learning` y tamaño del repositorio de 2,6 GB.

## Arquitectura y entrenamiento

El modelo es una política multiagente entrenada con Recurrent MAPPO, una variante de MAPPO (Multi-Agent PPO) con componente recurrente en la política. El código del learner está adaptado de Mava, incorporando ValueNorm del código oficial de MAPPO; la documentación del proyecto (`docs/method_sources.md`) detalla los commits exactos, licencias y cambios. La exportación usa `jax.export`, de modo que cada save contiene una única función de decisión por agente y sus pesos, ejecutable bajo `jit` y `vmap` sin necesidad del código de entrenamiento. La ejecución es descentralizada: el modelo decide para cada agente de forma independiente y sin intercambio de mensajes entre compañeros de equipo.

El entrenamiento se dividió en dos ejecuciones encadenadas: la primera cubre los pasos 0 a 40.108.032 y la segunda los pasos 40.108.032 a 250.675.200; el repositorio incluye los registros de ambas (`training-records/0-40m/` y `training-records/40m-250m/`) con ajustes, curvas de aprendizaje, logs de actualización y partidas de validación. Cada paso corresponde a una transición de entorno, es decir, un tick de una partida. La validación se realizó contra un panel fijo de oponentes (Recurrent MAPPO, `tdm-alpha`, `tdm-beta` y `tdm-gamma`), con 128 partidas en los mapas de validación 42, 43, 44 y 46, registrando margen de puntos, kills y deaths por partida. No se dispone de datos sobre número total de tokens, composición del dataset, RLHF o DPO, al ser un modelo de refuerzo sobre un entorno simulado.

## Capacidades

- Control multiagente descentralizado en Team Deathmatch: cinco agentes por equipo, cada uno controlando una clase especialista (Mage, Warrior, Hunter, Rogue, Priest).
- Política recurrente: incorpora historial interno de la observación para decisiones dependientes del tiempo, dentro de la formulación Recurrent MAPPO.
- Evaluación reproducible: los saves se ejecutan contra entornos y oponentes del benchmark MARL-BGs (`marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`).
- Reutilización como oponente o compañero de equipo en el ecosistema MARL-BGs (incluido BattleClient).
- Continuación de entrenamiento desde cualquier save: se puede iniciar una nueva ejecución con `initial_actor` apuntando a un save concreto (`@final`, `@100M` o el paso exacto).
- Selección de save por paso: la nomenclatura `@` permite elegir entre los 642 saves liberados.
- No incluye capacidades de lenguaje, visión, audio, generación de texto ni tool calling: es un modelo de política de refuerzo, no un modelo multimodal ni de conversación.

## Casos de uso

- Evaluación de algoritmos MARL: usar el save de la Season 0 como referencia fija (baseline) para comparar nuevas variantes de MAPPO, PPO u otros métodos bajo los mismos mapas, oponentes y seeds.
- Investigación en teoría de juegos y cooperación multiagente: analizar el comportamiento emergente de cinco clases especialistas en un entorno de combate por equipos con ejecución descentralizada y sin mensajes.
- Entrenamiento de agentes adversarios: emplear cualquiera de los 642 saves como ladder de oponentes durante el entrenamiento de modelos propios, según indica la guía de modelos liberados del proyecto.
- Arranque en caliente de nuevos experimentos: inicializar la política de una nueva ejecución con `initial_actor` apuntando a un save concreto (por ejemplo `@100M`) para reducir pasos de entrenamiento.
- Reproducibilidad de resultados publicados: verificar el save de la Season 0 con los test maps 47-51 y los mismos seeds, comprobando que reproduce las 1.080 partidas frente a TDM-Alpha, TDM-Beta y TDM-Gamma.
- Integración en pipelines de investigación con JAX: exportar y ejecutar las funciones de decisión bajo `jit` y `vmap` en CPU o GPU sin arrastrar el código de entrenamiento ni el estado del learner.
- Benchmarking de hardware y throughput de entornos MARL en JAX: medir rendimiento de simulaciones multiagente con cargas de 5v5 y observaciones por agente (validado en una RTX 5090 durante la release check).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento publicado es el resultado del torneo: el save de la Season 0 (`step-219_103_232`) obtuvo la posición 3 de 9 en la tabla de la temporada. Los resultados de validación por save (margen de puntos, kills y deaths por partida frente a Recurrent MAPPO, `tdm-alpha`, `tdm-beta` y `tdm-gamma`, promediados sobre los mapas de validación 42, 43, 44 y 46) están en `steps.csv` y en `training-records/*/validation_results.json`, pero sus valores no se recogen en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indican parámetros totales ni tamaño de la política).
- GPU recomendadas: la release check se realizó en una RTX 5090 en modo GPU normal; no se especifican otras GPU validadas.
- Cabe en GPU consumer: sí, según la validación de release en una RTX 5090; no hay datos sobre GPU de gama inferior.
- Opciones de despliegue: librería `marl_battlegrounds` (con extra `[training]` para entrenamiento), ejecución con JAX (`jit` y `vmap`) en CPU o GPU; los ficheros corren en versiones de JAX hasta seis meses más nuevas que la que los generó. No se mencionan vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.
- Nota de compatibilidad: una misma versión de MARL-BGs reproduce las mismas partidas en CPU o en GPU en modo determinista; cambiar la versión de JAX mantiene el modelo pero no garantiza las mismas partidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tdm-season-0-recurrent-mappo` | No disponible | No disponible | Posición 3 de 9 en Season 0 | Apache 2.0 | Hugging Face (repo de 2,6 GB, 642 saves) |
| `recurrent-mappo-combat-support-pooled-step-250675200` | No disponible | No disponible | Usado como oponente de validación | No disponible en la informacion proporcionada | Dataset de resultados MARL-BattleGrounds (`training-opponents/models/`) |
| `tdm-alpha` / `tdm-beta` / `tdm-gamma` | No disponible | No disponible | Oponentes de validación del benchmark | No disponible en la informacion proporcionada | Ecosistema MARL-BGs |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos MARL externos al benchmark; no disponible.

## Limitaciones y advertencias

- El modelo es específico del entorno MARL-BattleGrounds y del modo Team Deathmatch; no es transferible a otras tareas ni a modelos de lenguaje.
- Ejecución descentralizada sin mensajes entre compañeros: no coordina explícitamente decisiones entre agentes del mismo equipo.
- No se libera el estado de entrenamiento (critic, mixer, optimizador); no es posible continuar la ejecución original, solo arrancar una nueva desde un save. El método y el `input_scale` deben coincidir con los del modelo original (`PPOConfig(input_scale=0.01)` en el ejemplo de la model card).
- Reproducibilidad condicionada: las mismas partidas solo se garantizan con la misma versión de MARL-BGs, los mismos seeds y CPU o GPU en modo determinista. Con otra versión de JAX el modelo se ejecuta pero las partidas no se replican.
- Compatibilidad de ficheros limitada a versiones de JAX hasta seis meses más nuevas que la que exportó cada save.
- La nitidez de la evaluación depende del panel de validación y de los mapas indicados; no se publican métricas de rendimiento estándar (MMLU, HumanEval, GSM8K, etc.) al no ser aplicables.
- Licencia Apache 2.0: uso comercial permitido con las condiciones de la licencia; el código adaptado de Mava y del código oficial de MAPPO puede arrastrar sus propias atribuciones (detalladas en `docs/method_sources.md`).
- Riesgo de alucinación no aplicable; el riesgo relevante es el sobreajuste a los mapas y oponentes del benchmark, no cuantificado en la información disponible.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-recurrent-mappo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Documentación de fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos liberados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Web del benchmark y reglas del leaderboard: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Paper referenciado en los tags: arXiv:2610.14883 (https://arxiv.org/abs/2610.14883)
- Mava (código base del learner): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Documentación de `jax.export`: https://docs.jax.dev/en/latest/export/export.html
