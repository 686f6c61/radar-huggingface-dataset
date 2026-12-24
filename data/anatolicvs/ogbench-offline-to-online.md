# anatolicvs/ogbench-offline-to-online

## Resumen

`anatolicvs/ogbench-offline-to-online` es un repositorio de politicas de aprendizaje por refuerzo (RL) para dos tareas de OGBench en MuJoCo, publicado por el usuario anatolicvs como material final de la Parte III de la leccion `reinforcement_learning/offline_to_online` del proyecto intelligentmachinevision. No es un modelo de lenguaje: es un banco de 112 redes neuronales (14 filas de configuracion x 8 semillas de entrenamiento) que actuan como politicas de control para un brazo roboticos que manipula cubos y un robot cuadrupedo que empuja un balon.

Cada politica se entrena primero de forma offline sobre un dataset fijo durante 500.000 actualizaciones y despues de forma online en el simulador durante 100.000 pasos, con el objetivo de medir el efecto del ajuste online sobre politicas aprendidas offline. El repositorio compara siete metodos (SAC+BC, FQL, FQL con datos offline, FQL con WSRL, IFQL, DSRL y QSM) frente al metodo propio de la leccion, QCFQL, que combina flow Q-learning con chunks de 5 acciones y seleccion por muestreo (16 o 10 muestras segun la tarea).

Su relevancia actual es doble: por un lado, ofrece pesos verificables (SHA-256 en `manifest.json`) y un script de evaluacion reproducible; por otro, documenta explicitamente la variabilidad estadistica entre semillas, algo poco habitual en publicaciones de RL. El repositorio ocupa 0,8 GB (827,1 MB de pesos en safetensors) y no incluye idiomas ni tokenizador porque no procesa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de RL (criticos Q y politica) con flow matching; QCFQL usa flow Q-learning sobre chunks de 5 acciones |
| Parametros totales | No disponible (no se publica el recuento de parametros; el repo contiene 112 politicas y 827,1 MB de pesos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (politicas de control por observacion, no modelos de secuencia) |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precision completa; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors` por politica) mas `config.json`, `manifest.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El repositorio contiene las redes finales de 14 configuraciones (7 metodos x 2 tareas) x 8 semillas (2 a 9). Las tareas son `cube-double-play-singletask-task1-v0`, donde un brazo robotico mueve uno de dos cubos, y `antsoccer-arena-navigate-singletask-task1-v0`, donde un cuadrupedo empuja un balon. Cada politica recibe 500.000 actualizaciones offline sobre un dataset fijo y a continuacion 100.000 pasos online en el simulador MuJoCo. Los archivos `model.safetensors` guardan solo las redes que actuan en inferencia; en IFQL y QCFQL se incluyen tambien los criticos, necesarios porque ambos metodos seleccionan acciones por muestreo y evaluacion con el critico.

El metodo propio, QCFQL, aplica flow Q-learning (arXiv 2502.02538) sobre chunks de 5 acciones (arXiv 2507.07969) y elige la mejor entre 16 muestras (2 criticos en `cube-double`, 10 en `antsoccer`); ademas, cada batch online incluye datos offline (arXiv 2302.02948). IFQL elige la mejor de 32 acciones segun el menor valor de sus dos criticos. SAC+BC parte de arXiv 2106.06860, WSRL de arXiv 2412.07762, DSRL de arXiv 2506.15799 y QSM de arXiv 2312.11752. El entrenamiento por defecto es estadisticamente reproducible pero no bit a bit (dos ejecuciones de una misma semilla difieren en los 108 tensores de pesos); con `--deterministic 1` se desactiva `torch.compile` y se obtienen pesos identicos bit a bit en un A100-PCIE-40GB con CPU AMD EPYC 75F3, aunque el grafo CUDA de la actualizacion permanece activo.

## Capacidades

- Control roboticos en MuJoCo: generacion de acciones para manipulacion de cubos (`cube-double`) y navegacion con empuje de balon (`antsoccer`).
- Aprendizaje offline a online: politicas inicializadas con datos fijos y refinadas con interaccion propia en el entorno.
- Seleccion de acciones por muestreo y critico (IFQL y QCFQL), con 16 o 10 muestras segun la tarea.
- Evaluacion reproducible mediante `ogbench_policy.py evaluate`, con semillas deterministas por episodio (`100000 + 1000 k + i`).
- Verificacion de integridad de pesos mediante SHA-256 (`manifest.json`, `SHA256SUMS`).
- Carga ligera: `ogbench_policy.py` solo requiere PyTorch, NumPy, safetensors y OGBench.
- No soporta generacion de texto, tool calling, agentes conversacionales, vision ni multilingue: es exclusivamente un artefacto de RL.

## Casos de uso

- Comparativa de metodos offline-to-online: usar las 112 politicas como linea base reproducible frente a un metodo nuevo, con intervalos de confianza al 95 % ya calculados sobre 8 semillas.
- Investigacion de flow matching en RL: evaluar QCFQL e IFQL con sus criticos incluidos para estudiar la seleccion de acciones por muestreo en tareas continuas.
- Validacion de pipelines de evaluacion: ejecutar `verify` y `evaluate` para comprobar que un entorno MuJoCo reproduce los resultados publicados (5.597 de 5.600 episodios con longitud y resultado identicos en 4 tipos de CPU x86).
- Docencia y formacion: la correspondencia con la leccion de intelligentmachinevision permite usar los pesos como referencia practica de la Parte III del curso.
- Estudio de estabilidad entre semillas: analizar la varianza de exito (por ejemplo, QCFQL pasa de 98,0 % a 100,0 % en repeticiones de la semilla 2 en `cube-double`) para calibrar protocolos de evaluacion en RL.
- Prototipado de control robotico simulado: integrar una politica en un bucle propio con `load_policy` y `env.step` para probar politicas inicializadas sin entrenar desde cero.
- Auditoria de reproducibilidad: emplear `--deterministic 1` en entrenamientos nuevos para obtener pesos identicos bit a bit en hardware fijo y contrastar con los publicados.

## Benchmarks y rendimiento

Resultados de exito de los archivos del repositorio: 50 episodios por politica (400 en total por fila, 8 semillas), con intervalo bootstrap al 95 % y comparacion con la tabla de la leccion.

| Tarea | Metodo | Configuracion | Exitos | Exito (%) | Intervalo 95 % (%) | Tabla de la leccion (%) |
|---|---|---|---:|---:|---|---|
| `cube-double` | SAC+BC | `sacbc_a30` | 54 de 400 | 13,5 | [4,5; 24,0] | 13,5 ± 13,1 |
| `cube-double` | FQL con datos offline | `offline_a300_k100000` | 364 de 400 | 91,0 | [84,0; 96,5] | 92,0 ± 6,8 |
| `cube-double` | FQL con WSRL | `wsrl_a300_w20000` | 299 de 400 | 74,8 | [69,5; 80,5] | 78,5 ± 6,1 |
| `cube-double` | IFQL | `ifql_e0.95` | 59 de 400 | 14,8 | [0,5; 34,0] | 16,8 ± 24,8 |
| `cube-double` | DSRL | `dsrl_n0.8` | 55 de 400 | 13,8 | [1,5; 30,2] | 13,1 ± 17,1 |
| `cube-double` | QSM | `qsm_i30_a100` | 0 de 400 | 0,0 | [0,0; 0,0] | 0,0 ± 0,0 |
| `cube-double` | QCFQL (metodo propio) | `yours_utd2` | 397 de 400 | 99,2 | [98,2; 100,0] | 98,9 ± 1,2 |
| `antsoccer` | FQL | `fql_a30` | 0 de 400 | 0,0 | [0,0; 0,0] | 0,1 ± 0,3 |
| `antsoccer` | FQL con datos offline | `offline_a10_k1000000` | 226 de 400 | 56,5 | [50,2; 63,0] | 59,1 ± 8,2 |
| `antsoccer` | FQL con WSRL | `wsrl_a10_w20000` | 162 de 400 | 40,5 | [31,8; 48,8] | 38,8 ± 8,2 |
| `antsoccer` | IFQL | `ifql_e0.85` | 2 de 400 | 0,5 | [0,0; 1,2] | 1,4 ± 1,9 |
| `antsoccer` | DSRL | `dsrl_n1.0` | 0 de 400 | 0,0 | [0,0; 0,0] | 0,0 ± 0,0 |
| `antsoccer` | QSM | `qsm_i10_a10` | 2 de 400 | 0,5 | [0,0; 1,5] | 0,4 ± 0,4 |
| `antsoccer` | QCFQL (metodo propio) | `yours_c10` | 247 de 400 | 61,8 | [56,5; 66,8] | 60,4 ± 5,0 |

## Requisitos de hardware

- GPU: no se publica requisito de VRAM; el entrenamiento de referencia se hizo en NVIDIA A100-PCIE-40GB. Los pesos totales son 827,1 MB, por lo que una politica individual en inferencia cabe con holgura en cualquier GPU consumer (RTX 3060 6 GB en adelante); no se especifica VRAM exacta.
- Cabe en GPU consumer: si, con alta probabilidad en RTX 3060/4060/4090 y superiores, dado el tamano del repo; no hay dato oficial de consumo.
- Despliegue: evaluacion con `ogbench_policy.py` (PyTorch + NumPy + safetensors + OGBench) y dependencias `ogbench==1.2.0`, `mujoco==3.4.0`, `dm-control==1.0.34`, `gymnasium==1.2.3`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- CPUs: la evaluacion reparte episodios entre todos los nucleos; se probo en 4 tipos de CPU x86.
- Reproduccion exacta: requiere la misma CPU y GPU (se verifico en AMD EPYC 75F3 con A100-PCIE-40GB) ademas de `--deterministic 1`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / repositorio | Tipo | Tareas | Politicas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/ogbench-offline-to-online` | Banco de politicas RL con evaluation reproducible | 2 (MuJoCo) | 112 (7 metodos x 2 tareas x 8 semillas) | Apache 2.0 | Hugging Face |
| IFQL (arXiv 2502.02538) | Metodo de RL con flow Q-learning | No disponible | No evaluado como artefacto independiente | No disponible | Paper |
| FQL (arXiv 2502.02538) | Metodo de RL con flow matching | No disponible | No evaluado como artefacto independiente | No disponible | Paper |
| SacBC (arXiv 2106.06860) | Metodo de RL offline | No disponible | No evaluado como artefacto independiente | No disponible | Paper |

No se conocen repositorios comparables con pesos publicados y protocolo de verificacion equivalente en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento conversacional; usarlo fuera de entornos MuJoCo/OGBench carece de sentido.
- Las politicas solo se han validado en dos tareas concretas; su traslado a robos reales o a entornos distintos de OGBench no esta documentado.
- Reproducibilidad estadistica: los pesos publicados provienen del modo por defecto; repeticiones de una misma semilla en `cube-double/qcfql` dieron 98,0 % y 100,0 % frente al 100,0 % publicado, y en `antsoccer/fql-offline-data` 33,0 % frente al 60,0 %.
- Diferencias exactas de evaluacion: 3 de 5.600 episodios no coincidieron entre los 4 tipos de CPU x86 (pertenecen a `antsoccer/qsm/seed_3` y `antsoccer/qsm/seed_9`).
- Riesgo de sobreajuste al simulador: el ajuste online usa estados de MuJoCo generados en CPU, por lo que el rendimiento depende del tipo de CPU y del simulador.
- Licencia Apache 2.0: permite uso comercial, pero no hay datos de seguridad ni de robustness fuera de las tareas publicadas.
- No se documentan sesgos demograficos (no aplica) ni cuantizacion; el usuario debe validar el hardware y las versiones de paquetes exactas de `evaluation.json`.
- Las tablas de resultados corresponden a 50 episodios por politica; diferencias pequenas entre metodos pueden quedar dentro de los intervalos de confianza.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/ogbench-offline-to-online
- Repositorio de la leccion: https://github.com/anatolicvs/intelligentmachinevision
- Referencia flow Q-learning: https://arxiv.org/abs/2502.02538
- Referencia chunks de acciones: https://arxiv.org/abs/2507.07969
- Referencia datos offline en batch online: https://arxiv.org/abs/2302.02948
- Referencia WSRL: https://arxiv.org/abs/2412.07762
- Referencia IFQL: https://arxiv.org/abs/2502.02538
- Referencia DSRL: https://arxiv.org/abs/2506.15799
- Referencia QSM: https://arxiv.org/abs/2312.11752
- Referencia SAC+BC: https://arxiv.org/abs/2106.06860
