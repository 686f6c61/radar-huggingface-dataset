# anatolicvs/ogbench-offline-to-online

## Resumen

`anatolicvs/ogbench-offline-to-online` es un repositorio de artefactos de aprendizaje por refuerzo (RL) publicado por el usuario anatolicvs, no un modelo de lenguaje. Contiene 112 politicas entrenadas sobre dos tareas de OGBench en simulacion MuJoCo: `cube-double-play-singletask-task1-v0` (un brazo robot manipula uno de dos cubos) y `antsoccer-arena-navigate-singletask-task1-v0` (un robot cuadrupedo empuja un balon). Cada politica se entrena primero con un dataset fijo (500.000 actualizaciones offline) y despues en el simulador con sus propias acciones (100.000 pasos online), lo que lo convierte en un banco de referencia para el problema offline-to-online en RL.

El repositorio cubre 7 metodos por tarea (SAC+BC, FQL, FQL con WSRL, IFQL, DSRL, QSM y QCFQL, el metodo propio de la leccion) con 8 semillas de entrenamiento (de 2 a 9), sumando 827,1 MB de pesos en formato safetensors. Su relevancia radica en que documenta de forma reproducible la brecha entre metodos: en `cube-double`, QCFQL alcanza un 99,2 % de exito frente al 13,5 % de SAC+BC, y en `antsoccer` un 61,8 % frente al 0,0 % de FQL sin datos offline en cada lote online.

El metodo propio, QCFQL, aprende Q-values de flujo (flow matching) sobre bloques de 5 acciones y selecciona la mejor entre 16 muestras, incorporando datos offline en cada lote online. El repositorio incluye un cargador (`ogbench_policy.py`) que solo requiere PyTorch, NumPy, safetensors y OGBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de RL (actores y criticos) para control continuo; QCFQL usa flow matching para Q-values sobre bloques de 5 acciones |
| Parametros totales | No disponible (827,1 MB de pesos repartidos en 112 politicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; observaciones de estado MuJoCo) |
| Tipos de cuantizacion | No disponible (pesos en precision de entrenamiento, safetensors) |
| Idiomas soportados | No aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por politica) |

## Arquitectura y entrenamiento

Cada politica es una red de control continuo entrenada en dos fases. La fase offline consume un dataset fijo durante 500.000 actualizaciones; la fase online interactua con el simulador MuJoCo durante 100.000 pasos adicionales. Los metodos comparados incluyen SAC+BC (arXiv 2106.06860), FQL (arXiv 2502.02538), FQL con datos offline en cada lote online (arXiv 2302.02948), FQL con WSRL (arXiv 2412.07762), IFQL (arXiv 2502.02538), DSRL (arXiv 2506.15799) y QSM (arXiv 2312.11752).

QCFQL, el metodo propio, aprende Q-values de flujo para bloques de 5 acciones (arXiv 2507.07969) y elige la mejor de 16 muestras mediante dos criticos; por eso sus ficheros incluyen tambien los criticos. Las politicas QCFQL se entrenaron con `utd2` en `cube-double` y `c10` en `antsoccer`. El repositorio documenta reproducibilidad: los pesos son exactos via SHA-256, la evaluacion es exacta en 5.597 de 5.600 episodios sobre 4 tipos de CPU x86, y el entrenamiento con `--deterministic 1` produce pesos identicos bit a bit en un tipo de GPU (NVIDIA A100-PCIE-40GB) y CPU (AMD EPYC 75F3).

## Capacidades

- Control continuo de robots en MuJoCo para dos tareas: manipulacion de cubos con brazo robot y navegacion con robot cuadrupedo empujando un balon.
- Aprendizaje offline-to-online: las politicas parten de datos fijos y se adaptan con interaccion propia en el simulador.
- Seleccion de acciones por bloques de 5 pasos en QCFQL, con 16 muestras evaluadas por dos criticos.
- Carga y evaluacion reproducibles mediante `ogbench_policy.py` (comandos `verify` y `evaluate`).
- Evaluacion determinista por semilla de episodio: `100000 + 1000*k + i` fija estado inicial y ruido de la politica.
- No es un modelo de lenguaje: no tiene generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Benchmark de metodos offline-to-online en RL: comparar SAC+BC, FQL, IFQL, DSRL, QSM y QCFQL bajo el mismo protocolo (500.000 actualizaciones offline + 100.000 pasos online) para medir que metodo reduce mejor la brecha offline-online.
- Investigacion en flow matching para RL: usar las politicas QCFQL como referencia reproducible de Q-values de flujo sobre bloques de 5 acciones y seleccion entre 16 muestras.
- Desarrollo de algoritmos de RL robotico: partir de `ogbench_policy.py` para integrar una politica en un bucle propio de entrenamiento o evaluacion sobre `cube-double` y `antsoccer`.
- Validacion de reproducibilidad experimental: emplear `manifest.json` y `SHA256SUMS` para verificar la integridad de pesos y replicar la tabla de resultados con semillas fijas.
- Docencia y formacion en RL: la leccion `reinforcement_learning/offline_to_online` de intelligentmachinevision usa estos artefactos para ilustrar el efecto de incluir datos offline en cada lote online (91,0 % frente a 13,5 % en `cube-double`).
- Estudio de estabilidad entre semillas: los intervalos bootstrap del 95 % sobre 8 semillas permiten analizar varianza de metodos como IFQL (14,8 % con intervalo [0,5, 34,0]) frente a QCFQL (99,2 % con [98,2, 100,0]).

## Benchmarks y rendimiento

Resultados de exito sobre 50 episodios por politica (400 episodios por metodo y tarea, 8 semillas):

| Tarea | Metodo | Configuracion | Exitos | Exito (%) | Intervalo 95 % (%) | Tabla de la leccion (%) |
|---|---|---|---:|---:|---|---|
| `cube-double` | SAC+BC | `sacbc_a30` | 54 de 400 | 13,5 | [4,5, 24,0] | 13,5 ± 13,1 |
| `cube-double` | FQL con datos offline en cada lote | `offline_a300_k100000` | 364 de 400 | 91,0 | [84,0, 96,5] | 92,0 ± 6,8 |
| `cube-double` | FQL con WSRL | `wsrl_a300_w20000` | 299 de 400 | 74,8 | [69,5, 80,5] | 78,5 ± 6,1 |
| `cube-double` | IFQL | `ifql_e0.95` | 59 de 400 | 14,8 | [0,5, 34,0] | 16,8 ± 24,8 |
| `cube-double` | DSRL | `dsrl_n0.8` | 55 de 400 | 13,8 | [1,5, 30,2] | 13,1 ± 17,1 |
| `cube-double` | QSM | `qsm_i30_a100` | 0 de 400 | 0,0 | [0,0, 0,0] | 0,0 ± 0,0 |
| `cube-double` | QCFQL (metodo propio) | `yours_utd2` | 397 de 400 | 99,2 | [98,2, 100,0] | 98,9 ± 1,2 |
| `antsoccer` | FQL | `fql_a30` | 0 de 400 | 0,0 | [0,0, 0,0] | 0,1 ± 0,3 |
| `antsoccer` | FQL con datos offline en cada lote | `offline_a10_k1000000` | 226 de 400 | 56,5 | [50,2, 63,0] | 59,1 ± 8,2 |
| `antsoccer` | FQL con WSRL | `wsrl_a10_w20000` | 162 de 400 | 40,5 | [31,8, 48,8] | 38,8 ± 8,2 |
| `antsoccer` | IFQL | `ifql_e0.85` | 2 de 400 | 0,5 | [0,0, 1,2] | 1,4 ± 1,9 |
| `antsoccer` | DSRL | `dsrl_n1.0` | 0 de 400 | 0,0 | [0,0, 0,0] | 0,0 ± 0,0 |
| `antsoccer` | QSM | `qsm_i10_a10` | 2 de 400 | 0,5 | [0,0, 1,5] | 0,4 ± 0,4 |
| `antsoccer` | QCFQL (metodo propio) | `yours_c10` | 247 de 400 | 61,8 | [56,5, 66,8] | 60,4 ± 5,0 |

## Requisitos de hardware

- Inferencia: no se especifican requisitos de VRAM; el repositorio pesa 827,1 MB en total y cada politica individual es una fraccion de ese tamano. El cargador requiere PyTorch, NumPy, safetensors y OGBench, y puede ejecutarse en CPU.
- GPU recomendadas: no disponibles para inferencia. Para reentrenamiento en modo determinista se documento una NVIDIA A100-PCIE-40GB junto a un AMD EPYC 75F3 de 32 nucleos.
- GPU de consumo: no hay datos publicados sobre ejecucion en RTX 4090 u otras GPU de consumo.
- Despliegue: evaluacion mediante `ogbench_policy.py` (comandos `verify` y `evaluate`), con dependencias `ogbench==1.2.0`, `mujoco==3.4.0`, `dm-control==1.0.34`, `gymnasium==1.2.3`, `torch`, `safetensors` y `huggingface_hub`. `evaluate` reparte los episodios entre todos los nucleos del procesador.
- Latencia y throughput: no disponibles; el coste dominante es la simulacion MuJoCo, que se ejecuta en CPU.

## Comparativa con modelos similares

La comparativa natural son los propios metodos incluidos en el repositorio, evaluados bajo el mismo protocolo:

| Metodo | Tarea `cube-double` (%) | Tarea `antsoccer` (%) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| QCFQL (propio) | 99,2 | 61,8 | Apache 2.0 | Pesos en este repo |
| FQL con datos offline en cada lote | 91,0 | 56,5 | Apache 2.0 | Pesos en este repo |
| FQL con WSRL | 74,8 | 40,5 | Apache 2.0 | Pesos en este repo |
| IFQL | 14,8 | 0,5 | Apache 2.0 | Pesos en este repo |
| DSRL | 13,8 | 0,0 | Apache 2.0 | Pesos en este repo |
| SAC+BC | 13,5 | No evaluado en este repo | Apache 2.0 | Pesos en este repo |
| QSM | 0,0 | 0,5 | Apache 2.0 | Pesos en este repo |

No se dispone de comparativa con modelos externos fuera de OGBench.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo generativo general: solo produce acciones de control para dos tareas concretas de MuJoCo.
- Las politicas estan especializadas en `cube-double-play-singletask-task1-v0` y `antsoccer-arena-navigate-singletask-task1-v0`; no se documenta transferencia a otras tareas.
- Los pesos provienen del modo de entrenamiento por defecto (estadistico): dos ejecuciones de la misma semilla difieren en cada peso. Repeticiones del seed 2 terminaron en 33,0 % (`antsoccer/fql-offline-data`), 98,0 % y 100,0 % (`cube-double/qcfql`), frente al 60,0 %, 100,0 % y 100,0 % publicados.
- La reproducibilidad exacta del entrenamiento requiere el mismo tipo de CPU, porque la fase online aprende de estados MuJoCo generados en CPU.
- En la evaluacion, 3 de 5.600 episodios difirieron entre tipos de CPU (`antsoccer/qsm/seed_3` y `antsoccer/qsm/seed_9`).
- El metodo QCFQL evalua 16 muestras por bloque de 5 acciones con dos criticos, lo que incrementa el coste de inferencia frente a metodos de un solo actor.
- La licencia Apache 2.0 permite uso comercial, pero los resultados solo son validos en los entornos de simulacion documentados.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/ogbench-offline-to-online
- Repositorio de la leccion: https://github.com/anatolicvs/intelligentmachinevision
- SAC+BC: arXiv 2106.06860
- FQL / IFQL: arXiv 2502.02538
- FQL con datos offline en cada lote: arXiv 2302.02948
- FQL con WSRL: arXiv 2412.07762
- DSRL: arXiv 2506.15799
- QSM: arXiv 2312.11752
- QCFQL (flow Q-values): arXiv 2507.07969
