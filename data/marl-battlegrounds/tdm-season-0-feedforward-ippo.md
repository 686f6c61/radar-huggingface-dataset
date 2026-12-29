# MARL-BattleGrounds/tdm-season-0-feedforward-ippo

## Resumen

Feedforward IPPO (Team Deathmatch, Season 0) es un modelo de aprendizaje por refuerzo multiagente (MARL) entrenado para el entorno Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un benchmark en JAX donde dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) se enfrentan. Lo desarrolla el proyecto MARL-BattleGrounds y se distribuye bajo licencia Apache 2.0.

El modelo resuelve el problema de coordinacion descentralizada en equipos de cinco agentes sin comunicacion entre companeros: cada agente decide de forma independiente a partir de su observacion local, usando el algoritmo Feedforward IPPO (Independent PPO) adaptado del codigo de Mava, con ValueNorm tomado de la implementacion oficial de MAPPO. Se publican 642 checkpoints portables que cubren desde el paso 0 hasta el paso 250.675.200, y la version que jugo la Season 0 corresponde al paso 219.103.232.

Su relevancia actual radica en que sirve como referencia reproducible y portable de un baseline MARL: cada archivo exportado con `jax.export` ejecuta bajo `jit` y `vmap` sin necesidad de codigo de entrenamiento, puede usarse como oponente, companero o punto de partida de nuevos entrenamientos, y la verificacion de la release reproduce exactamente el checkpoint original en 1.080 partidas. La ficha no dispone de datos sobre arquitectura de red, numero de parametros ni longitud de contexto, que no aplican o no se han publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (funcion de decision feedforward exportada con `jax.export`; algoritmo Feedforward IPPO) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (entorno de refuerzo por ticks, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en el formato propio `.zip` de MARL-BGs; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivo portable `.zip` con funcion de decision exportada con `jax.export` y sus pesos |

## Arquitectura y entrenamiento

No se ha publicado la arquitectura interna de la red de politica (capas, dimensiones ocultas ni parametros), por lo que este dato figura como no disponible. Lo que si se documenta es el esquema de aprendizaje: Feedforward IPPO, es decir, PPO independiente por agente con ejecucion descentralizada y sin mensajes entre companeros de equipo. El codigo del learner deriva de Mava (ajustes documentados en `method_sources.md`) e incorpora ValueNorm de la implementacion oficial de MAPPO.

El entrenamiento se realizo con semilla 20261001 y se dividio en dos ejecuciones encadenadas: la primera cubre los pasos 0 a 40.108.032 y la segunda continua hasta el paso 250.675.200. Un paso equivale a una transicion de entorno (un tick de una partida). El repositorio incluye los registros de entrenamiento ( hiperparametros, curvas de aprendizaje, logs de actualizacion y partidas de validacion) de ambas ejecuciones. La validacion se hizo contra un panel fijo de oponentes (Recurrent MAPPO `recurrent-mappo-combat-support-pooled-step-250675200`, `tdm-alpha`, `tdm-beta` y `tdm-gamma`) con 128 partidas por comprobacion en los mapas de validacion 42, 43, 44 y 46, midiendo margen de puntos, bajas y muertes medias por partida.

## Capacidades

- Decision descentralizada por agente en partidas 5 contra 5 del modo Team Deathmatch.
- Coordinacion implicita de equipo sin intercambio de mensajes entre companeros.
- Control de cinco roles distintos (Mage, Warrior, Hunter, Rogue y Priest) a partir de observaciones locales.
- Inferencia portable con `jax.export`: ejecuta bajo `jit` y `vmap` sin el codigo de entrenamiento.
- Uso como oponente, companero de equipo, evaluacion o BattleClient en MARL-BGs.
- Reanudacion como inicializacion de nuevos entrenamientos (`initial_actor`), manteniendo metodo e `input_scale`.
- Seleccion de checkpoints intermedios por paso (`@final`, `@100M`, `@99_942_400`, etc.).
- Reproducibilidad determinista en CPU o GPU en modo determinista con la misma version de MARL-BGs.

## Casos de uso

- Baseline de investigacion en MARL: reproducir la Season 0 con `marl_bgs.load_method` y `marl_bgs.evaluate` para comparar metodos de coordinacion descentralizada bajo condiciones identicas (mapas 47-51 y semillas fijas).
- Oponente fijo en evaluaciones: usarlo como rival en partidas de validacion contra un modelo candidato para medir margenes de puntos y bajas sin entrenar una politica nueva.
- Punto de partida de nuevos entrenamientos: inicializar el actor desde `@final` o cualquier checkpoint intermedio con `training.TrainConfig` para estudiar el efecto de la inicializacion en el aprendizaje.
- Estudio de la trayectoria de entrenamiento: aprovechar los 642 checkpoints y los registros de las dos ejecuciones para analizar curvas de aprendizaje, degradacion o mejora entre pasos 0 y 250.675.200.
- Integracion en el BattleClient: sustituir al jugador en clientes de MARL-BGs para generar trayectorias o partidas automatizadas sobre el entorno `tdm-alpha-v2`.
- Validacion de portabilidad de exportaciones JAX: usar los archivos `.zip` como caso de prueba de `jax.export` bajo diferentes versiones de JAX (compatibilidad hasta 6 meses de antiguedad).
- Investigacion sobre equipos sin comunicacion: comparar este modelo descentralizado sin mensajes con variantes que si intercambian mensajes entre companeros en la misma liga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de competicion es el puesto 5 de 9 en la tabla de la Season 0 del leaderboard de MARL-BGs (disponible en el dataset `MARL-BattleGrounds/tdm-season-0-results`). Los resultados de validacion por checkpoint existen en `steps.csv` (margen de puntos, bajas y muertes medias por partida frente a cuatro oponentes en los mapas 42, 43, 44 y 46) y en `training-records/*/validation_results.json`, pero no se han transcrito en la informacion proporcionada.

## Requisitos de hardware

- Inferencia en GPU: la verificacion de la release se ejecuto en una RTX 5090 en modo GPU normal; no se proporciona VRAM estimada ni consumo de memoria.
- Inferencia en CPU: soportada, con reproductibilidad determinista en la misma version de MARL-BGs.
- GPU recomendadas: no disponible como lista cerrada; la unica referencia documentada es NVIDIA RTX 5090.
- Modelos como A100, H100 o RTX 4090: no se documenta su uso ni compatibilidad especifica en la informacion proporcionada.
- Despliegue: mediante la libreria `marl_battlegrounds` (con `jax.export`, `jit` y `vmap`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latez y throughput: no disponibles; se documenta que cada archivo se descarga una vez y se valida contra `steps.csv` (tamano del repositorio 2,3 GB).
- Compatibilidad: los archivos ejecutan en versiones de JAX hasta 6 meses posteriores a la que los genero.

## Comparativa con modelos similares

| Modelo | Tipo / metodo | Parametros | Contexto | Resultado Season 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Feedforward IPPO (este) | MARL descentralizado, sin mensajes, feedforward IPPO | No disponible | No aplica | Puesto 5 de 9 | Apache 2.0 | Hugging Face, 642 saves |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MARL con politica recurrente, MAPPO, accion centralizada | No disponible | No aplica | No disponible | No disponible | Dataset de resultados MARL-BGs, `training-opponents/models/` |
| TDM-Alpha / TDM-Beta / TDM-Gamma | Oponentes de referencia del entorno | No disponible | No aplica | No disponible | No disponible | Entorno MARL-BGs |

No se dispone de datos de parametros, licencia ni rendimiento numerico de las alternativas en la informacion proporcionada; la tabla recoge unicamente lo documentado.

## Limitaciones y advertencias

- No se publica el estado de entrenamiento (critico, mixer, estado del optimizador), por lo que la ejecucion original no puede continuarse; solo es posible iniciar un nuevo entrenamiento desde un checkpoint.
- Para inicializar un nuevo entrenamiento, el metodo (`ff_ippo`) y el `input_scale` deben coincidir con los del modelo.
- La reproductibilidad exacta de partidas requiere la misma version de MARL-BGs y de JAX; con una version distinta de JAX el modelo juega igual pero no se reproducen las mismas partidas.
- El modelo es descentralizado y sin mensajes entre companeros: la coordinacion depende solo de las observaciones locales y del entrenamiento implicito, con la limitacion que ello supone frente a politicas centralizadas.
- No se han documentado sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; esos apartados no aplican.
- Licencia Apache 2.0: permite uso comercial siempre que se mantengan las condiciones de la licencia; los componentes derivados de Mava y del codigo oficial de MAPPO tienen sus propias licencias recogidas en `method_sources.md`.
- El rendimiento competitivo es limitado: puesto 5 de 9 en la Season 0.
- Las comprobaciones de validacion no cubren todos los checkpoints (celdas vacias en `steps.csv` indican saves no evaluados).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-feedforward-ippo
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Leaderboard y reglas: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Resultados Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodos (commits y licencias): https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Mava: https://github.com/instadeepai/Mava
- Codigo oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Documentacion de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Paper citado en tags (arXiv 2610.14883): https://arxiv.org/abs/2610.14883
