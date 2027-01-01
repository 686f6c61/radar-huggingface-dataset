# MARL-BattleGrounds/tdm-season-0-qmix

## Resumen

QMIX (Team Deathmatch, Season 0) es el modelo de aprendizaje por refuerzo multiagente entrenado por MARL-BattleGrounds para el modo Team Deathmatch del banco de pruebas MARL-BattleGrounds (MARL-BGs), un entorno de combate 5v5 en JAX con cinco clases especializadas (Mage, Warrior, Hunter, Rogue y Priest). El modelo implementa el algoritmo QMIX con ejecucion descentralizada: cada agente decide de forma independiente a partir de su observacion local, sin intercambio de mensajes entre companeros de equipo.

El repositorio publica 336 instantaneas de pesos (de 0 a 250.675.200 transiciones) en formato portatil `jax.export`, junto con `steps.csv`, `config.json` y registros de entrenamiento. La instantanea empleada en la temporada (paso 219.095.040) quedo en cuarta posicion de nueve en la tabla de la Season 0. Es relevante como referencia reproducible y portable de QMIX en un benchmark multiagente rapido, exportado para ejecutarse con `jit` y `vmap` sin el codigo de entrenamiento.

El modelo no es un LLM ni un modelo de lenguaje: es una funcion de politica de refuerzo multijugador. Su utilidad esta en investigacion en aprendizaje multiagente y en servir de oponente o companero dentro de MARL-BGs, no en tareas de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QMIX (aprendizaje por refuerzo multiagente con value decomposition, ejecucion descentralizada) sobre politicas profundas en JAX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de refuerzo, no LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `zip` portable con funcion de decision exportada con `jax.export` y pesos; un archivo por instantanea y `steps.csv` con `sha256` |

Otros datos: tamano del repositorio 2,8 GB; semilla de entrenamiento 12259871; 336 instantaneas; estado final en el paso 250.675.200; instantanea de la temporada en el paso 219.095.040; libreria `marl-battlegrounds`; ejecucion descentralizada y sin mensajes entre companeros.

## Arquitectura y entrenamiento

QMIX es una familia de metodos de value decomposition para MARL: cada agente dispone de una red Q individual y un mixernotarial combina los valores Q locales en un valor Q global que se entrena con la recompensa del equipo, permitiendo una ejecucion descentralizada por agente. En esta ficha, la politica o funcion de decision se exporta con `jax.export` y contiene una red de decision por agente, compatible con `jit` y `vmap` sin codigo de entrenamiento. No se dispone de detalles internos de capas, dimensiones ocultas ni funcion de aproximacion.

El entrenamiento se estructura en dos ejecuciones: de 0 a 40.108.032 pasos y de 40.108.032 a 250.675.200 pasos, con `steps.csv` como registro. El aprendiz se adapta de Mava (InstaDeepAI), con las fuentes indicadas en `method_sources.md`. La validacion se realiza contra un panel fijo (`Recurrent MAPPO`, `tdm-alpha`, `tdm-beta`, `tdm-gamma`), con 128 partidas por comprobacion en los mapas 42, 43, 44 y 46 y metricas de margen de puntos, bajas y muertes por partida. La reproducibilidad se comprobo en 1.080 partidas frente a TDM-Alpha, TDM-Beta y TDM-Gamma en los mapas 47-51, con coincidencia exacta de la instantanea de temporada respecto a la original. La politica de estas instantaneas depende de la version de JAX: un JAX distinto reproduce el modelo pero no los resultados.

## Capacidades

- Control de politicas en un entorno multiagente 5v5 de Team Deathmatch con cinco clases (Mage, Warrior, Hunter, Rogue y Priest).
- Ejecucion descentralizada: cada agente actua con su observacion local y sin comunicacion entre companeros.
- Aprendizaje por refuerzo multijugador con recompensa de equipo mediante QMIX (value decomposition).
- Uso como oponente o companero en evaluaciones, enlaces de escalera de entrenamiento y partidas.
- Compatibilidad con `jit` y `vmap` para lotes de partidas y ejecucion vectorizada.
- Continuidad de entrenamiento desde cualquier instantanea, reiniciando critico, mixer y optimizador.
- Comprobacion de integridad (SHA-256) y replicabilidad determinista en CPU o GPU en modo determinista.

No tiene capacidades de generacion de texto, vision, audio, codigo, tool calling ni razonamiento en lenguaje natural.

## Casos de uso

- **Investigacion en value decomposition:** servir como referencia reproducible de QMIX para comparar tecnicas de mezcla de valores y politicas descentralizadas en un benchmark estandarizado.
- **Oponente de evaluacion en MARL-BGs:** utilizarlo como rival fijo (`tdm-alpha-v2`) con `marl_bgs.evaluate` para medir de forma consistente politicas candidatas.
- **Companero de equipo en partidas:** colocarlo como uno de los cinco miembros de un equipo en la ejecucion descentralizada para estudiar la coordinacion entre politicas heterogeneas.
- **Semilla para nuevos entrenamientos:** partir de `@final` o de una instantanea intermedia con `initial_actor` para entrenar variantes con la misma escala de entrada (`input_scale=0.01`).
- **Escaleras de entrenamiento (ladders):** usar la serie de 336 instantaneas para construir oponentes de dificultad progresiva y estudiar el curriculum de aprendizaje.
- **Analisis de robustez y generalizacion:** evaluar los pesos frente a mapas no vistos (por ejemplo, 47-51) y medir el margen de puntos, bajas y muertes.
- **Reproducibilidad de experimentos:** rejugar partidas identicas con la misma version de JAX y semillas para auditar resultados y registros de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son los de la liga: puesto 4 de 9 en la Season 0. La model card no aporta tablas numericas de MMLU, HumanEval u otros; tampoco cifras agregadas de margen de puntos o bajas para la instantanea de temporada, remitiendo a `RESULTS.md`, `steps.csv` y `validation_results.json` como fuentes de los valores individuales.

## Requisitos de hardware

- **VRAM estimada:** no disponible; el modelo es una funcion de decision de refuerzo exportada en JAX, no un LLM, y el repositorio (2,8 GB) contiene el conjunto de los 336 archivos, no una sola instantanea.
- **GPU recomendadas:** el entrenamiento y la evaluacion se han verificado en una RTX 5090; cualquier GPU compatible con JAX sirve, dado el bajo coste de la politica. No se proporcionan detalles de precisions ni memoria empleada.
- **GPU de consumo:** si cabe con holgura en GPU de consumo, al no ser un modelo de parametros masivos; no hay una estimacion cifrada en la informacion disponible.
- **Opciones de despliegue:** instalacion del paquete `marl-battlegrounds` (con el extra `[training]` para entrenar), carga mediante `marl_bgs.load_method`, ejecucion en JAX con `jit` y `vmap`, en CPU o GPU.
- **Latencia y throughput:** no disponible de forma numerica; la model card menciona que los archivos se ejecutan sin codigo de entrenamiento y que la carga se verifica contra `steps.csv`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QMIX Season 0 (este) | no disponible | no aplica | 4 de 9 en Season 0 | Apache 2.0 | Hugging Face, 114 descargas |
| Recurrent MAPPO (combat support pooled, step 250.675.200) | no disponible | no aplica | usado como panel de validacion; resultado no disponible | no disponible en la informacion | dataset de resultados de MARL-BattleGrounds (`training-opponents/models/`) |
| TDM-Alpha, TDM-Beta y TDM-Gamma | no disponible | no aplica | oponentes de referencia de la liga; resultados no disponibles | no disponible en la informacion | MARL-BattleGrounds |
| QMIX de referencia (algoritmo QMIX original, Rashid et al.) | no disponible | no aplica | no disponible | no disponible en la informacion | no disponible |

No se dispone de comparativa cuantitativa publicada entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- **Solo refuerzo:** no es un modelo de lenguaje; no admite texto, vision, tool calling ni generacion libre.
- **Sin comunicacion entre agentes:** las instantaneas no usan mensajes entre companeros, limitando la coordinacion frente a metodos con comunicacion.
- **Rendimiento medio en la liga:** cuarta posicion de nueve en la Season 0, por detras de tres oponentes.
- **Dependencia de la version de JAX:** la misma instantanea reproduce las mismas partidas solo con la misma version de JAX y la misma version de MARL-BGs en modo determinista; cambios de version alteran las partidas.
- **No hay estado de entrenamiento publicado:** no se puede reanudar la ejecucion original; solo iniciar entrenamientos nuevos desde las instantaneas con critico, mixer y optimizador reiniciados.
- **Restricciones de licencia:** Apache 2.0, lo que permite uso comercial siempre que se cumplan las condiciones de atribucion y distribucion de la licencia; no se indican restricciones adicionales en la informacion disponible.
- **Reproducibilidad limitada a semillas y mapas concretos:** los resultados reportados se validaron en los mapas 42-44, 46 y 47-51 y con el panel de oponentes mencionado; su generalizacion a otros mapas u oponentes no esta documentada.
- **Riesgo de sobreajuste de benchmark:** al tratarse de un entorno de simulacion especifico, los resultados no son extrapolables a entornos reales sin validacion adicional.
- **Sesgos y alucinacion:** no aplican en el sentido habitual de un LLM, pero las politicas pueden presentar sesgos propios del entorno de entrenamiento y de los mapas de validacion.
- **Idiomas:** no procede, al no operar sobre lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-qmix
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Fuentes de metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Mava (InstaDeepAI): https://github.com/instadeepai/Mava
- Resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Reglas de la liga y ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Documentacion de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
- Paper asociado (arXiv 2610.14883): https://arxiv.org/abs/2610.14883
