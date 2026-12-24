# anatolicvs/ogbench-offline-actor-critic

## Resumen

`anatolicvs/ogbench-offline-actor-critic` es un repositorio de politicas de aprendizaje por refuerzo offline desarrollado por el usuario `anatolicvs` como parte de la leccion `reinforcement_learning/offline_actor_critic` del proyecto inteligentemachinevision. No es un modelo de lenguaje, sino un conjunto de 36 redes neuronales de control entrenadas para dos tareas de manipulacion robotica en MuJoCo: `cube-single-play-singletask-task1-v0` y `antsoccer-arena-navigate-singletask-task1-v0`.

Las politicas se entrenan unicamente a partir de datasets fijos de OGBench (1.000.000 de transiciones cada uno), sin interaccion con el simulador durante el aprendizaje. Se cubren tres metodos actor-critico: FQL, IQL y SAC+BC, con 6 semillas de entrenamiento (de 10 a 15) por combinacion de metodo y tarea.

El interes del repositorio radica en su enfoque de reproducibilidad: incluye manifiestos SHA-256 de pesos y codigo, evaluacion exacta en cuatro tipos de CPU x86 y un script de evaluacion reproducible (`ogbench_policy.py`). Es util para quienes investigan RL offline aplicado a robotica y quieren politicas de referencia con resultados verificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de control actor-critico (SAC+BC, IQL, FQL) sobre observaciones de MuJoCo |
| Parametros totales | No disponible en la informacion (30,2 MB de pesos en total para 36 politicas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observacion propia del entorno) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin cuantizacion declarada) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por politica) |

## Arquitectura y entrenamiento

El repositorio agrupa tres familias de metodos actor-critico para RL offline: SAC+BC (arXiv 2106.06860), IQL (arXiv 2110.06169) y FQL (arXiv 2502.02538). Cada politica es una red resultado de un entrenamiento offline sobre un dataset fijo de OGBench: `cube-single-play-v0` y `antsoccer-arena-navigate-v0`, con 1.000.000 de transiciones cada uno. Ninguna politica interactua con el simulador durante el entrenamiento.

El codigo de entrenamiento corresponde al commit `36a8c98` del repositorio `intelligentmachinevision`, carpeta `reinforcement_learning/offline_actor_critic`, con CPython 3.12, PyTorch 2.9.1 con CUDA 12.8, OGBench 1.2.0 y MuJoCo 3.4.0. El modo `--deterministic` de `src/scripts/run.py` desactiva `torch.compile` y asigna a cada evaluacion su propia semilla, permitiendo reproducibilidad exacta bit a bit en un tipo de GPU (NVIDIA H200 NVL). El repositorio distribuye 36 politicas: 3 metodos x 2 tareas x 6 semillas (de 10 a 15).

## Capacidades

- Control de robotica en dos tareas MuJoCo: manipulacion de un cubo con brazo robotico (`cube-single`) y empuje de un balon por un robot cuadrupedo (`antsoccer`).
- Aprendizaje puramente offline: cada politica se entrena con un dataset fijo sin interaccion con el simulador.
- Tres metodos actor-critico implementados: SAC+BC, IQL y FQL, comparables entre si bajo el mismo protocolo.
- Evaluacion reproducible con episodios deterministas por semilla (`100000 + 1000*k + i`).
- Verificacion de integridad de pesos mediante SHA-256 (`manifest.json` y `SHA256SUMS`).
- Carga e inferencia con `ogbench_policy.py` dependiendo solo de PyTorch, NumPy, safetensors y OGBench.

## Casos de uso

- Evaluacion de metodos de RL offline: sirve como referencia reproducible para comparar FQL, IQL y SAC+BC en tareas OGBench con intervalos de confianza del 95 % sobre 6 semillas.
- Linea base en investigacion academica: util como punto de partida verificado (97,3 % en `cube-single` con FQL y 42,0 % en `antsoccer` con FQL) para nuevas propuestas.
- Docencia en RL offline: el repositorio acompania una leccion con codigo, datos y resultados; permite estudiar reproduccion exacta y estadistica (modo deterministico frente a modo por defecto).
- Validacion de pipelines de simulacion: `ogbench_policy.py verify` comprueba la integridad SHA-256 de cada peso antes de evaluar, util en entornos de CI para modelos de RL.
- Auditoria de reproducibilidad: el archivo `results/repeat_runs.json` de la leccion documenta pares de ejecuciones exactas y estadisticas, util para disenar protocolos de evaluacion reproducible.
- Benchmark de inferencia en robotica simulada: las politicas se pueden cargar en un bucle propio con OGBench y MuJoCo para medir latencia y comportamiento en episodios personalizados.

## Benchmarks y rendimiento

Resultados de las 36 politicas publicadas, cada una evaluada en 50 episodios (300 episodios por combinacion tarea-metodo, agregando las 6 semillas). La columna de intervalo es un IC bootstrap al 95 % sobre las 6 semillas. La ultima columna reproduce los resultados de la leccion.

| Tarea | Metodo | Weight alpha | Exitos | Exito (%) | IC 95 % (%) | Tabla de la leccion (%) |
|---|---|---:|---:|---:|---|---|
| `cube-single` | FQL | 100 | 292/300 | 97,3 | [95,0, 99,0] | 94,7 [90,7, 98,0] |
| `cube-single` | SAC+BC | 300 | 274/300 | 91,3 | [86,0, 96,0] | 93,3 [90,3, 95,3] |
| `cube-single` | IQL | 1 | 277/300 | 92,3 | [88,0, 96,3] | 90,3 [85,7, 93,7] |
| `antsoccer` | FQL | 10 | 126/300 | 42,0 | [34,0, 50,7] | 41,0 [33,0, 51,0] |
| `antsoccer` | SAC+BC | 10 | 39/300 | 13,0 | [8,0, 18,7] | 14,7 [9,7, 20,3] |
| `antsoccer` | IQL | 10 | 60/300 | 20,0 | [15,0, 24,3] | 20,3 [13,7, 27,3] |

En `antsoccer`, el intervalo de FQL queda por encima de los intervalos de los otros dos metodos. En `cube-single`, los tres metodos presentan intervalos solapados.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el paquete completo de pesos ocupa 30,2 MB, repartido en 36 politicas (del orden de decenas de KB por politica), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU de entrenamiento usada en la verificacion de reproducibilidad: NVIDIA H200 NVL (un tipo de GPU probado para el modo deterministico).
- GPU consumer: cabe en RTX 4090 y en GPUs con menos VRAM (los pesos son muy pequenos); no hay datos de rendimiento en GPUs consumer en la informacion disponible.
- Despliegue: inferencia directa con PyTorch + OGBench + MuJoCo + dm-control + gymnasium; no se mencionan vLLM, llama.cpp ni Ollama (no aplican a politicas de control).
- Latencia y throughput: no disponibles en la informacion proporcionada. Los tiempos de entrenamiento reportados son del orden de 4.500 a 7.500 segundos por ejecucion en H200 NVL.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Metodos | Parametros | Licencia | Resultados publicados |
|---|---|---|---|---|---|---|
| `anatolicvs/ogbench-offline-actor-critic` | Politicas RL offline | `cube-single`, `antsoccer` | FQL, IQL, SAC+BC | 30,2 MB en 36 politicas | Apache 2.0 | Si (ver tabla) |
| Repositorio OGBench (oficial) | Entorno + lineas base | Multiples | Multiples | No aplica | No disponible | Si |
| Otros checkpoints de RL offline en HF | Politicas RL offline | Varias | Varios | No disponible | Variable | No disponible |

No se dispone de comparativas numericas con otros checkpoints de RL offline en la informacion proporcionada; la comparativa se limita a los tres metodos entre si dentro de este mismo repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no realiza generacion de texto, razonamiento simbolico, codigo ni tareas multilingues.
- Las politicas estan especializadas en dos tareas concretas de MuJoCo; no hay evidencia de generalizacion fuera de `cube-single-play-singletask-task1-v0` y `antsoccer-arena-navigate-singletask-task1-v0`.
- El rendimiento en `antsoccer` es bajo (13 % con SAC+BC, 20 % con IQL, 42 % con FQL); solo FQL supera claramente a los otros metodos en esa tarea.
- Los pesos publicados provienen del modo por defecto, no deterministico: una nueva ejecucion exacta de la semilla 10 dio 38,0 % (FQL en `antsoccer`) y 98,0 % (FQL en `cube-single`) frente a 48,0 % y 98,0 % publicados. Para reproducibilidad bit a bit es necesario usar `--deterministic`.
- El modo `--deterministic` solo se ha verificado exacto en un tipo de GPU (NVIDIA H200 NVL).
- Los resultados dependen de las versiones exactas de las dependencias (OGBench 1.2.0, MuJoCo 3.4.0, dm-control 1.0.34, gymnasium 1.2.3, PyTorch 2.9.1 con CUDA 12.8); cambios de version pueden alterar resultados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa de terceros.
- Licencia Apache 2.0: uso comercial permitido, pero conviene revisar las licencias de OGBench y MuJoCo en el pipeline completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anatolicvs/ogbench-offline-actor-critic
- Codigo de la leccion: https://github.com/anatolicvs/intelligentmachinevision (carpeta `reinforcement_learning/offline_actor_critic`, commit `36a8c98`)
- Paper SAC+BC: arXiv 2106.06860
- Paper IQL: arXiv 2110.06169
- Paper FQL: arXiv 2502.02538
