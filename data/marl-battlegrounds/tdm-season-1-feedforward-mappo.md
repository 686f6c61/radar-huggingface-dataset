# MARL-BattleGrounds/tdm-season-1-feedforward-mappo

## Resumen
Repositorio de pesos de diez equipos entrenados con MAPPO feedforward (`ff_mappo`) para el escenario Team Deathmatch de MARL-BattleGrounds (MARL-BGs), un benchmark de aprendizaje por refuerzo multiagente desarrollado por el autor del repositorio, Ulixes-8, e implementado en JAX. Cada partida enfrenta a dos equipos de cinco agentes, uno por cada clase especialista (Mage, Warrior, Hunter, Rogue y Priest), y cada semilla de entrenamiento (20261201 a 20261210) genera un equipo evaluable.

La relevancia es de referencia, no de despliegue generativo: se trata de un baseline reproducible con 528 checkpoints (paso 0 a 250.675.200, aproximadamente cada 5 millones de pasos) que sirve para evaluar algoritmos de MARL, comparar variantes entre temporadas y reutilizar los pesos como oponente o como inicialización de nuevos entrenamientos. Los datos del autor sitúan a estos equipos en las posiciones 3 a 9 de 9 de la tabla de la temporada 1.

El repositorio ocupa 1,4 GB repartidos en miles de ficheros pequeños, y no incluye estado de entrenamiento (crítico, mixer, optimizador), por lo que solo permite inferencia o reinicio de un run desde los pesos del actor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas feedforward MAPPO (actor-crítico con mezcla de valores); red neuronal sin conexiones recurrentes |
| Parametros totales | no disponible (el repositorio no publica recuentos por política) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el estado es la observación por tick de cada agente; sin ventana declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; el entorno no reporta idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Carpeta de sistema MARL-BGs por save (`seed-<seed>/step-<step>/`), cargada con `marl_battlegrounds.training.load_system`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento
El método es MAPPO (Multi-Agent PPO) feedforward con entrenamiento centralizado y ejecución descentralizada: cada agente decide por separado y no hay mensajes entre compañeros. El código del learner deriva de Mava, con ValueNorm tomado del repositorio oficial de MAPPO (`marlbenchmark/on-policy`); los commits, licencias y cambios concretos están documentados en `docs/method_sources.md`. El entorno está escrito en JAX y un paso se define como una transición, es decir, un tick de juego.

Cada semilla se entrenó durante 250 millones de pasos de juego contra sí misma y contra sus propias saves anteriores, sin selección de mejor checkpoint en la configuración `tuned_config` por defecto; los ficheros de lanzamiento del experimento añaden validación y 36 saves de los seis modelos de la temporada 0, cargados por nombre, más tres equipos scriptados previos. Tras el entrenamiento, las dos mejores saves y la última de cada run jugaron 480 partidas adicionales en los mapas de validación 42 a 46 contra los seis modelos de temporada 0. No se declara uso de RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades
- Control táctico multiagente en Team Deathmatch: cinco agentes por equipo, con una clase especialista distinta cada uno.
- Ejecución descentralizada por agente, sin mensajes entre compañeros.
- Evaluación reproducible dentro del benchmark MARL-BGs (`marl_bgs.evaluate(system, "tdm-alpha-v2", num_episodes=20)`).
- Uso como oponente de entrenamiento o de torneos y como oponente de validación.
- Inicialización de nuevos runs mediante `training.tuned_config("ff_mappo", seed=1, initial_actor=...)`: se reutilizan los pesos del actor y se reinician crítico, mixer y estado del optimizador.
- Reentrenamiento completo desde cero con la misma receta y 10 semillas documentadas.
- No dispone de generación de texto, visión, audio, tool calling ni modo de razonamiento explícito.
- No tiene capacidades multilingües declaradas.

## Casos de uso
- Reproducción de resultados de la temporada 1: cargando cada save `seed-<seed>/step-<step>` listado en `config.json` y `saves.csv` se pueden replicar las métricas de margen de puntos, bajas y muertes del autor en los mapas de validación 42 a 46.
- Baseline para investigación en MARL: la tabla de las 10 semillas ofrece referencia pública (por ejemplo, margen de puntos de 2,89 a 4,16 y entre 16,2 y 17,7 bajas por partida) frente a la que medir modificaciones de MAPPO, de arquitectura de actores o de reglas de comunicación.
- Oponente en entrenamientos propios: la ruta de la carpeta del save sirve como rival o como partner en `training`, permitiendo evaluar generalización de nuevas políticas contra políticas con aprendizaje real y no solo contra los equipos scriptados.
- Calibración de currículo y validación: los 36 saves de los seis modelos de temporada 0 más estos diez equipos permiten construir conjuntos de oponentes deterministas y comparar checkpoints intermedios.
- Reinicio de entrenamiento desde un checkpoint avanzado: partiendo de, por ejemplo, `seed-20261210/step-240_156_672`, se puede estudiar el efecto de cambiar recompensas o hiperparámetros sin repetir 250 millones de pasos.
- Análisis de robustez por semilla: las diez semillas cubren un rango de Elo de 1.011 a 1.281, lo que permite medir varianza entre runs y detectar configuraciones sensibles a la inicialización.
- Docencia y divulgación en RL: el instalador (`marl-battlegrounds[training]>=1.1.0`) y el entorno en JAX permiten reproducir un pipeline completo de entrenamiento y evaluación en una GPU con un coste acotado.

## Benchmarks y rendimiento

Métricas de validación y Elo de la temporada 1 reportadas por el autor (margen de puntos, bajas y muertes por partida):

| Semilla | Save de temporada 1 (paso) | Margen de puntos | Bajas | Muertes | Elo |
|---|---:|---:|---:|---:|---:|
| 20261201 | 240.156.672 | 3,09 | 17,1 | 14,5 | 1.172 |
| 20261202 | 250.675.200 | 3,98 | 17,7 | 14,3 | 1.228 |
| 20261203 | 240.156.672 | 3,17 | 17,0 | 14,4 | 1.132 |
| 20261204 | 229.621.760 | 3,71 | 16,9 | 14,1 | 1.061 |
| 20261205 | 229.621.760 | 2,89 | 16,8 | 14,2 | 1.154 |
| 20261206 | 250.675.200 | 3,49 | 16,5 | 13,1 | 1.187 |
| 20261207 | 113.819.648 | 3,30 | 16,2 | 13,4 | 1.011 |
| 20261208 | 240.156.672 | 3,79 | 16,7 | 13,2 | 1.185 |
| 20261209 | 240.156.672 | 3,58 | 17,1 | 13,7 | 1.281 |
| 20261210 | 240.156.672 | 4,16 | 16,5 | 13,3 | 1.104 |

Clasificación en la tabla de temporada 1: ocupan las posiciones 3 a 9 de 9. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K, al no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM: no disponible de forma explícita. Como referencia de repositorio, el conjunto completo ocupa 1,4 GB en disco, pero cada save individual se descarga por separado y es una fracción de ese tamaño.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que el entrenamiento completo de 250 millones de pasos requiere GPU y ofrece el extra de instalación `cuda13` para NVIDIA.
- GPU de consumo: el entrenamiento recomienda GPU y no se documenta si cabe en tarjetas de gama de consumo; la evaluación de partidas es presumiblemente ligera, pero no hay cifras publicadas.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI. El despliegue se realiza con el paquete `marl-battlegrounds[training]>=1.1.0`, el extra `hydra` para lanzar experimentos desde consola y el cliente `huggingface_hub` para descargar los ficheros.
- Latencia y throughput: no disponibles. El autor solo advierte que el repositorio contiene miles de ficheros pequeños y que conviene descargar un save cada vez para no superar los límites de peticiones de Hugging Face en cinco minutos.

## Comparativa con modelos similares

| Modelo | Familia | Tamaño del repo | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MARL-BGs `ff_mappo` temporada 1 (este) | MAPPO feedforward, 10 semillas | 1,4 GB (528 saves) | no disponible | Posiciones 3 a 9 de 9 en temporada 1; Elo 1.011 a 1.281 | Apache 2.0 | Hugging Face y GitHub |
| MARL-BGs temporada 0 (seis modelos del benchmark) | Otras variantes del benchmark | no disponible | no disponible | Designados como oponentes de validación y entrenamiento | no disponible en la información proporcionada | GitHub (`docs/released_models.md`) |
| Equipos scriptados de MARL-BGs (tres) | Políticas programadas | no disponible | no disponible | Usados como oponentes de entrenamiento | no disponible | Incluidos en el benchmark |
| Mava (InstaDeep) | Biblioteca de referencia para MARL | no disponible | no disponible | No es un modelo, es el framework base del learner | no disponible en la información proporcionada | GitHub |

No se han proporcionado datos de benchmarks frente a otros algoritmos MARL (por ejemplo, QMIX o IPPO) más allá de la propia tabla del benchmark.

## Limitaciones y advertencias
- Especialización total al entorno MARL-BGs: los pesos solo tienen sentido dentro de Team Deathmatch con las cinco clases del benchmark; no funcionan fuera de él.
- Ejecución descentralizada sin comunicación entre compañeros: techo de coordinación limitado frente a métodos con mensajes.
- Sin estado de entrenamiento liberado: no se puede continuar un run original, solo iniciar uno nuevo desde los pesos del actor.
- La posición en la tabla (3 a 9 de 9) indica que no es la variante más fuerte del benchmark; conviene usarla como baseline, no como referencia de rendimiento máximo.
- Variabilidad entre semillas notable: el Elo va de 1.011 a 1.281 y el margen de puntos de 2,89 a 4,16, así que una única semilla no es representativa.
- Los pesos se cargan desde una ruta de carpeta y no por nombre de modelo, lo que exige gestionar descargas y estructura de directorios; el repositorio genera miles de peticiones a Hugging Face.
- Sin datos publicados sobre sesgos, seguridad, robustez ante adversarios fuera de la distribución del entorno ni latencia en producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero las dependencias del learner (Mava, código oficial de MAPPO) tienen sus propias licencias que deben revisarse en `docs/method_sources.md`.
- El identificador arXiv (2610.14883) y las fechas de creación del repositorio (diciembre de 2026) implican un trabajo muy reciente; no se dispone de revisión independiente.

## Enlaces
- Hugging Face: https://huggingface.co/MARL-BattleGrounds/tdm-season-1-feedforward-mappo
- Dataset de resultados de la temporada 1: https://huggingface.co/datasets/MARL-BattleGrounds/tdm-season-1-results
- Repositorio MARL-BattleGrounds: https://github.com/Ulixes-8/MARL-BattleGrounds
- Fuentes de métodos: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/method_sources.md
- Guía de modelos publicados: https://github.com/Ulixes-8/MARL-BattleGrounds/blob/main/docs/released_models.md
- Scripts de experimentos de baseline: https://github.com/Ulixes-8/MARL-BattleGrounds/tree/main/scripts/paper_experiments/tdm_baselines
- Leaderboard y reglas de ejecución: https://marl-battlegrounds.com/#leaderboard-rules~execution-and-teammate-messages
- Mava (InstaDeep): https://github.com/instadeepai/Mava
- Código oficial de MAPPO: https://github.com/marlbenchmark/on-policy
- Paper referenciado (arXiv:2610.14883): https://arxiv.org/abs/2610.14883
