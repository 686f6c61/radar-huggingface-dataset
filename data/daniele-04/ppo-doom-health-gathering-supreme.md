# Daniele-04/ppo-doom-health-gathering-supreme

## Resumen

`ppo-doom-health-gathering-supreme` es una política de refuerzo recurrente entrenada con APPO (Asynchronous Proximal Policy Optimization) en Sample Factory para el escenario ViZDoom "Health Gathering Supreme", donde un agente debe recoger botiquines mientras el suelo le drena la salud. Lo desarrolla el usuario Daniele-04 como trabajo práctico de la Unidad 8 del curso Deep Reinforcement Learning de Hugging Face, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

A diferencia de un modelo de lenguaje, no procesa texto ni tiene parámetros en el sentido habitual de un transformer: es una política de control con un codificador convolucional ligero sobre observaciones RGB y un GRU de 128 unidades que recibe 386 entradas derivadas de la percepción. El interés radica en la reproducibilidad del protocolo de evaluación y en la documentación del entrenamiento: 33.374.208 fotogramas de entorno en el checkpoint seleccionado, con métrica declarada de 18,98 ± 4,96 de recompensa media en 10 episodios de entrega.

La ficha se limita a los datos publicados por el autor; no hay información sobre licencia, idiomas ni benchmarks comparativos con otros agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política recurrente: codificador de percepción + MLP de dos capas + GRU de 128 unidades; entrenada con APPO (Sample Factory) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; memoria recurrente vía estado oculto del GRU, con longitudes de secuencia de 64 decisiones en la rama final |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (repositorio Sample Factory; tamaño del repo 0.0 GB) |

Otras especificaciones declaradas: 386 entradas de política (dos observaciones RGB resumidas en 16 sectores, forma y apariencia de componentes conectados, memoria angular con decaimiento y acciones recientes), 5 acciones, repetición de acción cada 4 tics, observación original de 160 × 120 píxeles, checkpoint seleccionado `vigilance_033374208_t0`.

## Arquitectura y entrenamiento

La política es una red recurrente entrenada desde píxeles. Un codificador estima la rotación de la imagen a partir de giros previos y resume dos observaciones RGB en 16 sectores, junto con la forma y apariencia de componentes conectados, una memoria angular con decaimiento y las acciones recientes, hasta componer 386 entradas. Un MLP de dos capas alimenta un GRU de 128 unidades y la cabeza de política emite 5 acciones, ejecutando la más probable cada 4 tics. El agente no tiene acceso al mapa, a variables del juego ni a etiquetas de objetos, y no usa movimientos programados, lecturas de posición, entradas de salud ni coordenadas del nivel.

El entrenamiento emplea la recompensa estándar de Sample Factory con bonificaciones por recogida de salud. En la fase seleccionada, una caída grande de salud costaba 1,2 puntos adicionales de entrenamiento y la terminación temprana 1,5; el entorno de evaluación excluye esas dos penalizaciones. El escenario paga 0,01 por tic simulado hasta 2.100 tics, con máximo de 21,00. El checkpoint seleccionado corresponde a 33.374.208 fotogramas de entorno; el experimento completo, con 12 ejecuciones incluyendo comparativas y entrenamiento posterior, usó 167.534.592 fotogramas. En la rama `horizon` se aumentaron las longitudes de rollout y recurrencia de 32 a 64 decisiones, se subió el factor de descuento a 0,994 y se bajó la tasa de aprendizaje. Un experimento adicional comparó una bonificación estándar de recogida (1 por cambio positivo de salud en paso no terminal) frente a una escalada (0,5 más la mitad de la fracción de una recuperación de 20 HP, con tope en 1): la variante escalada obtuvo 18,01 de media frente a 18,53 de la estándar, con diferencia de -1,1 puntos a favor de la estándar.

## Capacidades

- Control de agente en el escenario ViZDoom Health Gathering Supreme: navegar y recoger botiquines mientras la salud decrece por el suelo.
- Percepción desde píxeles RGB (160 × 120 originales) sin acceso a estado interno del motor.
- Memoria temporal mediante GRU para decisiones dependientes de la trayectoria reciente.
- Política estocástica con 5 acciones discretas y repetición de acción cada 4 tics.
- Evaluación reproducible con protocolo separado (desarrollo, selección final, panel del curso y conjunto de test independiente) y estado recurrente reiniciado en cada episodio.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión general, tool calling, agentes multi-paso ni capacidades multilingües.

## Casos de uso

- Investigación educativa en deep RL: el repositorio sirve como referencia reproducible de la Unidad 8 del curso de Hugging Face, con pesos, resultados, protocolo de evaluación y registro de entrenamiento publicados.
- Reproducción de experimentos de APPO: los archivos `training.json`, `selection.json` y `training_windows.csv` permiten reconstruir la genealogía del checkpoint y comparar ventanas de entrenamiento.
- Estudio de bonificaciones de recompensa: el experimento documentado sobre bonificación estándar frente a escalada para curación parcial ofrece un punto de partida para analizar el efecto de shaping en recompensas.
- Evaluación de agentes en ViZDoom: el protocolo con episodios independientes, motor reiniciado y estado recurrente a cero puede reutilizarse como banco de pruebas para comparar políticas en este escenario.
- Análisis de variabilidad de políticas: los 512 episodios con mediana de 21,00 y percentil 5 de 9,59 documentan la dispersión de resultados y sirven para dimensionar paneles de evaluación.
- Integración en pipelines de Sample Factory: el checkpoint puede ejecutarse con el bucle `enjoy` estándar de Sample Factory v2.1.1, que reportó 18,25 de recompensa original en diez episodios.
- Estudio de la memoria recurrente: la comparación entre longitudes de secuencia de 32 y 64 decisiones permite analizar el impacto de la recurrencia en escenarios con agotamiento de salud.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Evaluación | Episodios | Alcanzan el límite | Recompensa media | Desviación estándar poblacional | Media − SD |
|---|---:|---:|---:|---:|---:|
| Selección final | 64 | 50 | 19,61 | 2,98 | 16,63 |
| Entrega del curso | 10 | 8 | 18,98 | 4,96 | 14,02 |
| Episodios held-out | 512 | 367 | 19,00 | 4,00 | 15,00 |

Métrica declarada en el model-index: `mean_reward` = 18,98 ± 4,96 sobre el conjunto `doom_health_gathering_supreme`. El intervalo de Wilson al 95 % para alcanzar el límite de tiempo es del 67,6 % al 75,4 %. Los 512 episodios individuales tienen mediana de 21,00 y percentil 5 de 9,59. La comprobación adicional con el bucle `enjoy` de Sample Factory obtuvo 18,25 de recompensa original en diez episodios (la función Python devolvió 48,45 porque incluía bonificaciones de entrenamiento).

Experimento de bonificación de curación parcial (desde 27.713.536 fotogramas, ~6 millones adicionales, tasa de aprendizaje 0,00009):

| Política | Alcanzan 60 s | Terminan antes de 30 s | Media | SD | Media − SD |
|---|---:|---:|---:|---:|---:|
| Checkpoint inicial | 79/128 | 15 | 18,22 | 4,39 | 13,83 |
| Bonificación estándar | 84/128 | 13 | 18,53 | 4,34 | 14,19 |
| Bonificación escalada | 82/128 | 19 | 18,01 | 4,92 | 13,09 |

## Requisitos de hardware

- No se publican requisitos de VRAM ni de GPU en la información disponible.
- La política es pequeña (codificador de percepción, MLP de dos capas y GRU de 128 unidades), por lo que cabe previsiblemente en GPU de consumo, aunque no hay datos confirmados.
- GPU recomendadas: no disponible.
- Opciones de despliegue: Sample Factory (bucle `enjoy`, v2.1.1) y el flujo de exportación al Hub de Sample Factory; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el autor reporta que la grabación de un episodio completo (2.100 fotogramas a 35 fps) dura 21,00 unidades de recompensa, sin cifras de inferencia por fotograma.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-doom-health-gathering-supreme | APPO recurrente | ViZDoom Health Gathering Supreme | 18,98 ± 4,96 (10 episodios) / 19,00 (512 episodios) | no disponible | Hugging Face, 0 descargas |
| Políticas de referencia del curso (Unidad 8) | APPO / PPO | ViZDoom Health Gathering Supreme | no disponible | no disponible | Curso Deep RL de Hugging Face |
| Otras políticas ViZDoom en el Hub | no disponible | ViZDoom | no disponible | no disponible | Hugging Face |

No hay en la información proporcionada datos de otros agentes comparables en el mismo escenario, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- La métrica declarada en el model-index (18,98 ± 4,96) procede de solo 10 episodios; el propio autor advierte que diez episodios dan una imagen limitada de la variabilidad, con percentil 5 de 9,59 en los 512 episodios held-out.
- La recompensa máxima del escenario es 21,00; el agente alcanza el límite de tiempo en 367 de 512 episodios, pero no en todos.
- El agente depende exclusivamente de píxeles y memoria recurrente: no tiene acceso al mapa, a la salud ni a coordenadas, lo que limita su generalización fuera de este escenario.
- El checkpoint se entrenó con bonificaciones de recompensa que la evaluación excluye (grandes caídas de salud y terminación temprana), por lo que las cifras de entrenamiento y de evaluación no son directamente comparables.
- El valor 48,45 devuelto por la función Python de `enjoy` incluye bonificaciones de entrenamiento y no debe interpretarse como rendimiento en el objetivo original.
- El experimento de bonificación escalada empeoró el resultado (-1,1 puntos), por lo que esa variante no se recomienda.
- No hay datos sobre sesgos, alucinación ni comportamiento fuera del escenario ViZDoom; estos conceptos no aplican a una política de control, pero tampoco se documenta su robustez ante cambios en el entorno.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/ppo-doom-health-gathering-supreme
- Replay (MP4): https://huggingface.co/Daniele-04/ppo-doom-health-gathering-supreme/resolve/main/replay.mp4
- Curso Deep RL, Unidad 8, parte II: https://huggingface.co/learn/deep-rl-course/en/unit8/hands-on-sf
- Comprobador del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Sample Factory `enjoy.py` (v2.1.1): https://github.com/alex-petrenko/sample-factory/blob/v2.1.1/sample_factory/enjoy.py
- Archivos del repositorio citados en la model card: `results.json`, `selection.json`, `training.json`, `protocol.json`, `episodes.csv`, `training_windows.csv` (rutas relativas al repositorio de Hugging Face).
