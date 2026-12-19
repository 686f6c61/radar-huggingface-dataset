# clickpclick/modo-fidelity-kit

## Resumen

Modo Fidelity Kit es un paquete de artefactos de referencia para el Modo Fidelity Benchmark, un banco de pruebas que evalua si un world model aprendido es capaz de ordenar politicas de robot de la misma forma que lo hace la fisica real. Lo publica el autor clickpclick (Priyanshu Yadav) bajo licencia Apache 2.0 y esta orientado a la investigacion en robotica y world models, no a la generacion de texto.

El kit contiene dos componentes principales: diez checkpoints de Diffusion Policy entrenados sobre 1.000 demostraciones expertas de la tarea ModoPushT-v0 (observaciones de estado, acciones de posicion) y un world model de referencia (Modo World Model v0) con un autoencoder de 2,4 millones de parametros, una dinamica latente FiLM de 1,4 millones de parametros y una sonda de estado, entrenado con 2.000 episodios de interaccion aleatoria. El repositorio ocupa 0,7 GB.

Su relevancia radica en que proporciona una linea base reproducible y publica para medir la fidelidad de world models en robotica, un problema abierto para el entrenamiento de politicas en simulacion y su transferencia a entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder (2,4M parametros) + dinamica latente FiLM (1,4M parametros) + sonda de estado; checkpoints de Diffusion Policy para las politicas |
| Parametros totales | World model v0: aproximadamente 3,8M (autoencoder + dinamica + sonda); no disponible el total agregado de las 10 politicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; horizonte de evaluacion de 150 pasos) |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch `.pt` en precision nativa) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El world model de referencia (Modo World Model v0) combina un autoencoder de 2,4 millones de parametros que codifica observaciones en un espacio latente, una dinamica latente de 1,4 millones de parametros con modulacion FiLM para predecir la evolucion del estado, y una sonda de estado que extrae informacion del latente. Se entrena con 2.000 episodios de interaccion aleatoria en el entorno ModoPushT-v0 (MuJoCo).

Las politicas incluidas son diez checkpoints de Diffusion Policy con observaciones de estado y acciones de posicion, tomados cada 10.000 pasos de entrenamiento sobre 1.000 demostraciones expertas de ModoPushT-v0. La cobertura verdadera tras 150 pasos oscila entre 0,70 y 0,91, lo que las hace cercanas en calidad y dificiles de ordenar, precisamente el reto que el benchmark pretende evaluar.

## Capacidades

- Prediccion de dinamica latente para entornos de robotica de manipulacion (tarea Push-T en MuJoCo).
- Evaluacion de fidelidad de world models: ordenar politicas segun su rendimiento real mediante metricas como Spearman, MMRV y brecha media absoluta de cobertura.
- Generacion de trayectorias de politica mediante Diffusion Policy (observaciones de estado, acciones de posicion).
- Protocolo de evaluacion reproducible con 50 semillas y horizonte de 150 pasos.
- Integracion con el paquete `modo-sim` mediante una interfaz de world model personalizable (`--world-model paquete.modulo:Clase`).
- No soporta generacion de texto, codigo, vision general, tool calling ni capacidades multilingues.

## Casos de uso

- Evaluacion de world models en robotica: comparar un world model propio contra la referencia `world_model/wm.pt` usando el protocolo matched-action con 50 semillas y horizonte 150, obteniendo Spearman y MMRV directamente comparables con el leaderboard.
- Investigacion en simulacion para manipulacion: usar los diez checkpoints de Diffusion Policy como conjunto fijo de politicas con calidad cercana (cobertura 0,70-0,91) para medir si el world model discrimina entre ellas como lo hace la fisica.
- Desarrollo de metodos de ranking de politicas: emplear el kit como banco de pruebas para algoritmos de seleccion de politicas sin necesidad de entrenar politicas propias.
- Reproducibilidad de resultados publicados: replicar la linea base del leaderboard (Spearman 0,88 con semilla 0; 0,79 ± 0,06 en tres semillas) y verificar la implementacion de un world model frente a esas cifras.
- Formacion y docencia en world models: ilustrar con un caso concreto y de bajo coste (3,8M de parametros en el world model) la diferencia entre un modelo con fidelidad fisica y uno congelado (Spearman 0,05).
- Integracion en pipelines de investigacion: automatizar la evaluacion de nuevos world models en CI mediante el script `benchmarks/fidelity.py` y la cache de ground truth (`--gt-cache`).

## Benchmarks y rendimiento

Resultados de referencia del kit (protocolo matched-action v0.1, 50 semillas):

| World model | Spearman | MMRV | Brecha media abs. de cobertura |
|---|---|---|---|
| Oráculo fisico (referencia superior) | 0,80 | 0,023 | 0,025 |
| `world_model/wm.pt` (semilla de entrenamiento 0) | 0,88 | 0,018 | 0,061 |
| Misma receta, media ± desviacion en 3 semillas | 0,79 ± 0,06 | 0,032 ± 0,011 | 0,055 ± 0,004 |
| World model congelado (referencia inferior) | 0,05 | 0,180 | 0,577 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el world model de referencia tiene aproximadamente 3,8M de parametros y el repositorio completo ocupa 0,7 GB, por lo que cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte PyTorch; no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: si, dado el tamano reducido de los modelos; no se detalla un minimo.
- Opciones de despliegue: ejecucion via el paquete `modo-sim` (`pip install "modo-sim @ git+https://github.com/CLICKPCLICK/modo-sim"`) y descarga con `hf download clickpclick/modo-fidelity-kit`. No se indican integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. El kit esta pensado como referencia dentro de su propio benchmark (Modo Fidelity Benchmark), y las unicas comparaciones publicadas son internas: oráculo fisico, world model de referencia y world model congelado, con los valores de la tabla de benchmarks.

## Limitaciones y advertencias

- El kit no es un modelo de lenguaje ni un modelo generativo general: solo cubre la tarea Push-T en MuJoCo y no debe usarse fuera de ese dominio.
- Las politicas incluidas tienen coberturas verdaderas muy cercanas (0,70-0,91), lo que dificulta el ranking y puede amplificar el ruido en las metricas.
- Los resultados de referencia varian con la semilla de entrenamiento (Spearman 0,79 ± 0,06 en tres semillas frente a 0,88 con la semilla 0), por lo que una unica ejecucion no es concluyente.
- El world model de referencia se entrena con interaccion aleatoria, no con datos expertos, lo que limita su fidelidad fuera de la distribucion visitada.
- No se han publicado datos sobre sesgos, alucinacion o comportamiento multilingue porque no aplican a este tipo de artefacto.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion; no se indican restricciones adicionales.
- El proyecto esta en version v0.1 y el repositorio tiene 0 descargas en el momento de la consulta, por lo que la madurez y el soporte de la comunidad son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/clickpclick/modo-fidelity-kit
- Codigo, protocolo y leaderboard: https://github.com/CLICKPCLICK/modo-sim (ver `benchmarks/LEADERBOARD.md`)
- Informe tecnico: Priyanshu Yadav. *Modo: An Open Simulator for Checking Whether Robot World Models Rank Policies Like Physics.* Technical report, 2026. DOI: 10.5281/zenodo.25065102
