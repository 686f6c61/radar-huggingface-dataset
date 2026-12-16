# anatolicvs/ogbench-offline-actor-critic

## Resumen

`anatolicvs/ogbench-offline-actor-critic` es un repositorio de 36 politicas de control entrenadas con aprendizaje por refuerzo offline (offline RL) sobre dos tareas de MuJoCo del benchmark OGBench: `cube-single-play-singletask-task1-v0` (un brazo robotico mueve un cubo) y `antsoccer-arena-navigate-singletask-task1-v0` (un robot cuadrupedo empuja un balon). Cada politica se entrena exclusivamente a partir de un dataset fijo de 1.000.000 de transiciones, sin interactuar con el simulador durante el entrenamiento.

El repositorio cubre tres metodos de la literatura: SAC+BC, IQL y FQL, con 6 semillas de entrenamiento por combinacion de metodo y tarea (semillas 10 a 15). Los pesos suman 30,2 MB en formato safetensors y se cargan mediante el script `ogbench_policy.py`, que requiere PyTorch, NumPy, safetensors y OGBench.

Su relevancia es practica: sirve como referencia reproducible y verificable (hashes SHA-256, evaluacion determinista en cuatro tipos de CPU x86, intervalos bootstrap) para comparar algoritmos de offline RL en tareas roboticas estandarizadas, y como material docente del curso `intelligentmachinevision`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes actor-critico (politicas y criticos) para offline RL; no es un modelo de lenguaje |
| Parametros totales | No disponible (el repo declara 30,2 MB de pesos en total para 36 politicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (observaciones de entorno MuJoCo, no texto) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin cuantizacion publicada) |
| Idiomas soportados | No aplica (modelo de control, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por politica) + `config.json` |
| Tamano del repo | 0,0 GB declarado en Hugging Face; 30,2 MB de pesos segun la model card |
| Pipeline | reinforcement-learning |
| Tareas | `cube-single-play-singletask-task1-v0`, `antsoccer-arena-navigate-singletask-task1-v0` |
| Metodos | SAC+BC (arXiv 2106.06860), IQL (arXiv 2110.06169), FQL (arXiv 2502.02538) |
| Semillas | 6 por metodo y tarea (10 a 15) |

## Arquitectura y entrenamiento

Cada politica es una red neuronal actor-critico entrenada con un algoritmo de offline RL concreto (SAC+BC, IQL o FQL) sobre un dataset fijo de OGBench: `cube-single-play-v0` y `antsoccer-arena-navigate-v0`, con 1.000.000 de transiciones cada uno. El entrenamiento no incluye interaccion con el simulador; las politicas aprenden unicamente de las transiciones registradas. Los ficheros `model.safetensors` contienen solo las redes que actuan en inferencia, no los criticos.

El codigo de entrenamiento corresponde al commit `36a8c98` del repositorio `anatolicvs/intelligentmachinevision`, carpeta `reinforcement_learning/offline_actor_critic`. El entorno de ejecucion es CPython 3.12, PyTorch 2.9.1 con CUDA 12.8, OGBench 1.2.0 y MuJoCo 3.4.0. El repositorio documenta un modo `--deterministic` en `src/scripts/run.py` que desactiva `torch.compile` y asigna semillas independientes a cada evaluacion; con el, dos pares de ejecuciones FQL de 1.000.000 de pasos produjeron pesos identicos bit a bit en NVIDIA H200 NVL. En modo por defecto, dos ejecuciones de una misma semilla difieren en todos los tensores.

## Capacidades

- Control continuo de robots en MuJoCo: manipulacion de un cubo con brazo robotico y navegacion con robot cuadrupedo que empuja un balon.
- Aprendizaje offline: las politicas se entrenan sin interaccion con el entorno, solo con datasets fijos de 1.000.000 de transiciones.
- Tres familias de algoritmos comparables: SAC+BC (con peso alpha configurable), IQL y FQL.
- Reproducibilidad verificable: hashes SHA-256 en `manifest.json` y `SHA256SUMS`; evaluacion determinista en cuatro tipos de CPU x86 con 1.800 de 1.800 episodios con longitudes y resultados identicos.
- API de carga sencilla: `load_policy(ruta, "tarea/metodo/seed_k")` devuelve un objeto con `reset(seed)` y `act(observation)`.
- No dispone de generacion de texto, vision, tool calling, agentes ni capacidades multilingues: es un modelo de control, no un modelo de lenguaje.

## Casos de uso

- Evaluacion reproducible de algoritmos de offline RL: el repositorio permite ejecutar `ogbench_policy.py evaluate` con 50 episodios por politica y obtener la tabla de exito con intervalos bootstrap del 95 %, util para comparar SAC+BC, IQL y FQL en igualdad de condiciones.
- Referencia docente: el curso `intelligentmachinevision` usa estas politicas como resultado final de la leccion `reinforcement_learning/offline_actor_critic`; los pesos permiten al alumnado verificar sus propias implementaciones contra un resultado conocido.
- Control de robot en simulacion sin coste de recogida de datos: al entrenarse solo con datasets fijos, el flujo no requiere lanzar el simulador durante el aprendizaje, lo que reduce el coste computacional frente a RL online.
- Comparacion de metodos en tareas de manipulacion y navegacion: `cube-single` sirve para medir precision en manipulacion (FQL alcanza 97,3 % de exito) y `antsoccer` para medir navegacion y empuje de objetos, donde las diferencias entre metodos son mayores (FQL 42,0 % frente a IQL 20,0 % y SAC+BC 13,0 %).
- Integracion en bucles propios de simulacion: el ejemplo de la model card carga una politica y la ejecuta paso a paso con `env.step(policy.act(observation))`, lo que permite conectarla a un pipeline de experimentacion propio.
- Auditoria de reproducibilidad: los ficheros `manifest.json` y `SHA256SUMS` permiten comprobar la integridad de pesos y codigo antes de usar los resultados en publicaciones o informes tecnicos.
- Punto de partida para transferencia o ajuste fino: los pesos finales de las 36 politicas pueden servir como inicializacion para experimentos posteriores de offline RL en tareas relacionadas de OGBench.

## Benchmarks y rendimiento

Resultados publicados en la model card. Cada politica jugo 50 episodios; el intervalo es un intervalo bootstrap del 95 % sobre las 6 semillas de entrenamiento. La ultima columna recoge el resultado de la tabla de la leccion, obtenido al final del entrenamiento con otros estados iniciales.

| Tarea | Metodo | Peso alpha | Exitos | Exito (%) | Intervalo 95 % (%) | Tabla de la leccion (%) |
|---|---|---:|---:|---:|---|---|
| `cube-single` | FQL | 100 | 292 de 300 | 97,3 | [95,0, 99,0] | 94,7 [90,7, 98,0] |
| `cube-single` | SAC+BC | 300 | 274 de 300 | 91,3 | [86,0, 96,0] | 93,3 [90,3, 95,3] |
| `cube-single` | IQL | 1 | 277 de 300 | 92,3 | [88,0, 96,3] | 90,3 [85,7, 93,7] |
| `antsoccer` | FQL | 10 | 126 de 300 | 42,0 | [34,0, 50,7] | 41,0 [33,0, 51,0] |
| `antsoccer` | SAC+BC | 10 | 39 de 300 | 13,0 | [8,0, 18,7] | 14,7 [9,7, 20,3] |
| `antsoccer` | IQL | 10 | 60 de 300 | 20,0 | [15,0, 24,3] | 20,3 [13,7, 27,3] |

Cada tasa de exito del repositorio cae dentro del intervalo de la tabla de la leccion. En `antsoccer`, el intervalo de FQL queda por encima de los intervalos de los otros dos metodos.

Tiempos de entrenamiento documentados (pares de ejecuciones en NVIDIA H200 NVL, en segundos, comparables solo dentro de un mismo trabajo):

| Par | Modo | Pesos finales | Exito final (%) | Segundos |
|---|---|---|---:|---:|
| `fql_antsoccer_a10_sd10_exact` | exacto | iguales bit a bit | 38,0; 38,0 | 7.525; 7.314 |
| `fql_cube_a100_sd10_default` | por defecto | 0 de 60 tensores iguales | 98,0; 100,0 | 6.698; 6.693 |
| `fql_cube_a100_sd10_exact` | exacto | iguales bit a bit | 98,0; 98,0 | 7.289; 7.452 |
| `iql_cube_a1_sd10_default` | por defecto | 0 de 60 tensores iguales | 88,0; 94,0 | 4.556; 4.553 |
| `sacbc_cube_a300_sd10_default` | por defecto | 0 de 51 tensores iguales | 92,0; 96,0 | 5.029; 5.038 |

## Requisitos de hardware

- Inferencia: los pesos suman 30,2 MB para las 36 politicas, por lo que una sola politica ocupa una fraccion minima de memoria; cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no se especifican para inferencia; para entrenamiento la model card documenta ejecuciones en NVIDIA H200 NVL (y referencias a A100 en los nombres de los pares).
- GPU consumer: si, cualquier GPU consumer es suficiente para cargar y ejecutar las politicas; la evaluacion oficial se ejecuta en CPU (los 1.800 episodios dieron resultados identicos en cuatro tipos de CPU x86).
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el unico cargador documentado es `ogbench_policy.py` con PyTorch, NumPy, safetensors y OGBench. Dependencias: `ogbench==1.2.0`, `mujoco==3.4.0`, `dm-control==1.0.34`, `gymnasium==1.2.3`, `torch`, `safetensors`, `huggingface_hub`.
- Latencia y throughput: no disponibles. La evaluacion usa todos los nucleos del procesador; los tiempos de entrenamiento documentados son de 4.500 a 7.500 segundos por ejecucion de 1.000.000 de pasos en H200 NVL.

## Comparativa con modelos similares

No se dispone de comparativas con otros repositorios de modelos publicados en la informacion proporcionada. La comparacion interna entre los tres metodos del propio repositorio es la siguiente:

| Metodo | Tarea `cube-single` (exito %) | Tarea `antsoccer` (exito %) | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| FQL | 97,3 | 42,0 | Apache 2.0 | Pesos publicados (6 semillas) |
| IQL | 92,3 | 20,0 | Apache 2.0 | Pesos publicados (6 semillas) |
| SAC+BC | 91,3 | 13,0 | Apache 2.0 | Pesos publicados (6 semillas) |

## Limitaciones y advertencias

- Ambito muy restringido: solo dos tareas de OGBench en MuJoCo y una unica tarea por entorno (`singletask-task1`); no hay evidencia de generalizacion a otras tareas, robots o dominios.
- Rendimiento bajo en `antsoccer`: incluso el mejor metodo (FQL) alcanza un 42,0 % de exito, con un intervalo del 95 % de [34,0, 50,7]; SAC+BC cae al 13,0 %.
- Entrenamiento no determinista por defecto: dos ejecuciones de la misma semilla difieren en todos los tensores; solo el modo `--deterministic` produce pesos identicos bit a bit, y se verifico en un unico tipo de GPU (NVIDIA H200 NVL).
- Los pesos publicados provienen del modo por defecto (estadistico): una repeticion exacta de la semilla 10 termino en 38,0 % en `antsoccer` y 98,0 % en `cube-single`, frente al 48,0 % y 98,0 % de las ejecuciones publicadas.
- Sin datos de sesgo, alucinacion ni comportamiento fuera de distribucion: no aplica el marco de modelos de lenguaje, pero no se documentan analisis de robustez ante observaciones ruidosas o entornos modificados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se indican restricciones adicionales.
- Dependencia de versiones concretas: la evaluacion exacta se verifico con las versiones de paquetes de `evaluation.json`; cambios de version de MuJoCo, dm-control u OGBench pueden alterar los resultados.
- El tamano del repo en Hugging Face figura como 0,0 GB, lo que puede indicar que los ficheros de pesos no estan subidos o que la metadata no se ha actualizado; conviene verificar la descarga antes de usar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/ogbench-offline-actor-critic
- Repositorio de codigo: https://github.com/anatolicvs/intelligentmachinevision (carpeta `reinforcement_learning/offline_actor_critic`, commit `36a8c98`)
- SAC+BC: arXiv 2106.06860
- IQL: arXiv 2110.06169
- FQL: arXiv 2502.02538
- OGBench: https://github.com/seohongpark/ogbench (referencia del paquete `ogbench==1.2.0`)
