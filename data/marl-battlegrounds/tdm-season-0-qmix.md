# MARL-BattleGrounds/tdm-season-0-qmix

## Resumen

QMIX (Team Deathmatch, Season 0) es el clasico algoritmo de aprendizaje por refuerzo multiagente QMIX entrenado sobre MARL-BattleGrounds (MARL-BGs), un benchmark en JAX en el que dos equipos de cinco agentes (Mage, Warrior, Hunter, Rogue y Priest) combaten en partidas de Team Deathmatch. Lo publica el proyecto MARL-BattleGrounds junto con el articulo arXiv 2610.14883, y su codigo de aprendiz deriva de Mava (InstaDeep).

El modelo resuelve el problema del control descentralizado con informacion global de entrenamiento: cada agente decide de forma independiente a partir de su observacion local, sin mensajes entre companeros de equipo, pero el entrenamiento utiliza una funcion de mezcla monotona sobre las utilidades por agente. La instantanea que jugo la Season 0 corresponde al paso 219.095.040 y quedo en cuarta posicion de nueve participantes en la tabla oficial de la temporada.

Su relevancia ahora es de caracter instrumental: el repositorio publica 336 instantaneas portables exportadas con `jax.export` a lo largo de 250.675.200 transiciones de entorno, lo que permite reproducir enfrentamientos, evaluar agentes intermedios y arrancar nuevos entrenamientos contra una escalera de rivales. No es un modelo de lenguaje: no procesa texto ni idiomas, sino observaciones y acciones del entorno TDM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | QMIX: funcion de valor de accion por agente con mezclador monotono sobre utilidades individuales, ejecutada de forma descentralizada |
| Parametros totales | No disponible (el repositorio no publica el recuento de parametros; el tamano total del repo es de 2,8 GB repartido entre 336 instantaneas y registros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); el alcance de la observacion lo define el entorno `tdm-alpha-v2` |
| Tipos de cuantizacion | No disponible (los ficheros son programas JAX exportados con pesos; no se documentan cuantizaciones de bajo bit) |
| Idiomas soportados | No aplica (no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | Ficheros portables `.zip` con un programa de decision exportado con `jax.export` y sus pesos; metadatos en `config.json` y `steps.csv` |

## Arquitectura y entrenamiento

QMIX es una extension de value-based MARL que factoriza la funcion de valor conjunta como un mezclador monotono de los valores individuales de cada agente. La informacion global solo se emplea durante el entrenamiento; en inferencia cada uno de los cinco agentes del equipo aplica su propia funcion de decision, sin intercambio de mensajes y sin coordinacion centralizada. Los ficheros publicados contienen un programa de decision por agente exportado con `jax.export`, compatible con ejecucion bajo `jit` y `vmap` sin el codigo de entrenamiento.

El entrenamiento se compone de dos ejecuciones encadenadas: la primera cubre desde el paso 0 hasta el 40.108.032 y la segunda continua hasta el 250.675.200. Un paso equivale a una transicion de entorno, es decir, un tick de partida. La semilla de entrenamiento es 12259871 y el parametro `input_scale` del metodo es 0,01, valor que debe coincidir si se reanuda el entrenamiento desde cualquier instantanea. Las evaluaciones de validacion se realizaron contra un panel fijo de rivales (`Recurrent MAPPO` en su version `step-250675200`, `tdm-alpha`, `tdm-beta` y `tdm-gamma`), con 128 partidas por cada combinacion de mapa y oponente sobre los mapas 42, 43, 44 y 46, registrando margen de puntos, bajas y muertes por partida. No se documenta el uso de RLHF ni de DPO, habituales en modelos de lenguaje, pero ajenos a este paradigma.

## Capacidades

- Toma de decisiones descentralizada para equipos de cinco agentes con roles heterogeneos (Mage, Warrior, Hunter, Rogue y Priest).
- Control basado en valor con asignacion de credito cooperativa aprendida mediante el mezclador monotono de QMIX.
- Inferencia sin comunicacion entre companeros: `Teammate Messages: None`.
- Ejecucion vectorizada sobre JAX: los ficheros soportan `jit` y `vmap` sin el codigo de entrenamiento.
- Seleccion de instantaneas por paso durante el entrenamiento: `@final`, `@100M` o un paso exacto como `@99_950_592`.
- Evaluacion integrada en el paquete mediante `marl_bgs.evaluate` sobre entornos como `tdm-alpha-v2`.
- Reanudacion de entrenamiento desde cualquier instantanea como actor inicial, con reinicio limpio del critico, el mezclador y el estado del optimizador.
- Reproducibilidad determinista en CPU o en GPU en modo determinista, con la misma version de MARL-BGs y el mismo JAX.

## Casos de uso

- Evaluacion reproducible de baselines MARL: cargar la instantanea de la Season 0 y medirla sobre los mapas de test 47-51 frente a TDM-Alpha, TDM-Beta y TDM-Gamma para obtener cifras comparables con el resto de participantes.
- Referencia para nuevos metodos: usar la instantanea como oponente fijo en el banco de pruebas al implementar variantes de QMIX o de otros algoritmos value-based.
- Arranque en caliente de entrenamientos: configurar `initial_actor` con `@final` para iniciar un nuevo run desde los pesos del modelo y reiniciar critico, mezclador y optimizador.
- Curriculum de aprendizaje progresivo: entrenar contra una escalera de instantaneas de bajo a alto rendimiento, seleccionando cada rival por su resultado de validacion registrado en `steps.csv`.
- Analisis de curvas de aprendizaje: recorrer las 336 instantaneas para estudiar la relacion entre pasos de entrenamiento y margen de puntos, bajas y muertes por partida.
- Auditoria de reproducibilidad en entornos de investigacion: verificar los ficheros contra `steps.csv` (bytes y SHA-256) antes de ejecutar experimentos y replicar partidas con semillas identicas en modo determinista.
- Integracion en torneos automaticos: cualquier nombre del repositorio es aceptado como oponente, companero o candidato en evaluaciones y en el `BattleClient`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato competitivo documentado es la clasificacion de la Season 0: posicion 4 de 9 en la tabla oficial de la temporada. Los registros de validacion (margen de puntos, bajas y muertes por partida frente a `Recurrent MAPPO`, `tdm-alpha`, `tdm-beta` y `tdm-gamma`, 128 partidas por par mapa-oponente sobre los mapas 42, 43, 44 y 46) existen en `steps.csv` y en `training-records/*/validation_results.json`, pero sus valores numericos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio no publica el recuento de parametros ni el consumo por instantanea. Cada fichero contiene exclusivamente la funcion de decision de un agente y sus pesos, y el conjunto de 336 instantaneas ocupa 2,8 GB en disco.
- GPU recomendadas: el chequeo de release se ejecuto en una unica RTX 5090 en modo GPU normal con 1.080 partidas, lo que indica que el modelo funciona en hardware de consumo.
- Compatibilidad con GPU de consumo: viable, dado que la verificacion oficial se hizo con una GPU consumer de generacion reciente; no se documentan cifras para tarjetas anteriores.
- Modos de ejecucion: CPU o GPU dentro del paquete `marl-battlegrounds` (la ejecucion en GPU en modo determinista permite replicar exactamente las partidas). No se soportan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput estimados: no disponibles. Solo se documentan escalas de ejecucion (1.080 partidas en una RTX 5090) y las compatibilidades de version de JAX, no medidas de latencia ni de partidas por segundo.
- Nota de entorno: los ficheros funcionan con versiones de JAX hasta 6 meses posteriores a la que los genero, segun las garantias de compatibilidad de `jax.export`.

## Comparativa con modelos similares

| Modelo | Metodo | Ejecucion | Politica de comunicacion | Resultado Season 0 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tdm-season-0-qmix (este modelo) | QMIX | Descentralizada | Sin mensajes | 4 de 9 | Apache-2.0 | Publicado (336 instantaneas, @final en paso 250.675.200) |
| Recurrent MAPPO (`recurrent-mappo-combat-support-pooled-step-250675200`) | MAPPO recurrente | No disponible en la informacion | No disponible | No disponible (usado como rival de validacion) | No disponible | Publicado en el dataset de resultados, en `training-opponents/models/` |
| Resto de participantes de Season 0 | No disponible | No disponible | No disponible | Puestos 1-3 y 5-9 | No disponible | Tabla oficial de la Season 0 |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni generativo de texto: no tiene capacidades linguisticas, de vision, de tool calling ni de razonamiento simbolico.
- Al ser un metodo value-based entrenado por refuerzo, hereda los sesgos del entorno de entrenamiento (mapas, reglas y distribucion del benchmark); el rendimiento fuera de los mapas y versiones del entorno de MARL-BGs no esta garantizado.
- La reproducibilidad de partidas depende criticamente de la version de JAX y de MARL-BGs: una version con otro JAX reproduce el mismo modelo pero no necesariamente las mismas partidas.
- El estado de entrenamiento no se publica, por lo que no se puede continuar el run original; solo iniciar uno nuevo desde alguna instantanea.
- La seleccion de instantaneas es estricta: si un paso no tiene fichero, la API devuelve error y lista las cercanas; hay que consultar `steps.csv` (336 entradas entre el paso 0 y el 250.675.200).
- El procedimiento `initial_actor` exige que el metodo (`qmix`) y el `input_scale` (0,01) coincidan con los del modelo; una configuracion distinta invalida el arranque.
- La instantanea de la Season 0 es el paso 219.095.040, no la final; quien evalue `@final` estara midiendo un modelo distinto al que compitio en la temporada.
- La informacion proporcionada no indica si el entorno `tdm-alpha-v2` requiere dependencias adicionales ni si funciona fuera de Linux; no se debe asumir compatibilidad con otros sistemas.
- La licencia Apache-2.0 permite uso comercial, pero cualquier despliegue productivo heredaria la semantica del simulador de combate del benchmark y no un comportamiento de juego validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-0-qmix
- Repositorio de codigo MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Articulo arXiv 2610.14883 (referenciado en las etiquetas del modelo): no disponible como URL directa en la informacion proporcionada
- Fuentes de los metodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guia de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Reglas del leaderboard y ejecucion: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Dataset de resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results
- Resultados de la Season 0: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-0-results/blob/main/season-0-ratings/RESULTS.md
- Mava (codigo de aprendiz original): https://github.com/instadeepai/Mava
- Garantias de compatibilidad de `jax.export`: https://docs.jax.dev/en/latest/export/export.html#compatibility-guarantees
