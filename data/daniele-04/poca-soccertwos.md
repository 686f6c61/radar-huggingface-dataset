# Daniele-04/poca-SoccerTwos

## Resumen

poca-SoccerTwos es una política de aprendizaje por refuerzo entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment) y self-play para el entorno SoccerTwos de Unity ML-Agents, un simulador de fútbol 2 contra 2. Lo publica el usuario Daniele-04 en Hugging Face como artefacto para la Unidad 7 del curso Deep RL de Hugging Face, e incluye el peso exportado en formato ONNX junto con los registros de entrenamiento, selección y evaluación.

El modelo resuelve un problema de coordinación multiagente: dos jugadores aprenden a cooperar para marcar goles en un entorno competitivo simulado, con observaciones basadas en raycasts y decisiones discretas de movimiento y rotación. No es un modelo de lenguaje ni una red neuronal de propósito general: es un agente de control de bajo nivel con una arquitectura de política compartida y un crítico centralizado durante el entrenamiento.

Su relevancia actual reside en que documenta un protocolo de selección y evaluación riguroso (5 millones de transiciones, selección por cribado de 50 exportaciones y 15.040 partidas de selección separadas de las 3.072 partidas de test) y reporta un 45,54 % de puntos disponibles frente a seis políticas de referencia, con intervalos de confianza bootstrap. Es un ejemplo reproducible de evaluación estadísticamente honesta en RL multiagente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política compartida (actor) con crítico centralizado durante el entrenamiento, entrenada con MA-POCA y self-play; observaciones con raycasts apilados y salida discreta |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto principal es ONNX sin cuantización documentada |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (archivo `SoccerTwos.onnx`); registros auxiliares en JSON |
| Tamano del repo | 0,0 GB (según metadatos de Hugging Face) |
| Libreria | ml-agents |
| Pipeline | reinforcement-learning |
| Presupuesto de entrenamiento | 5.000.000 transiciones del aprendiz (exportación final usada: 4.799.958 pasos) |
| Semilla | 42 |

## Arquitectura y entrenamiento

El entrenamiento parte de cero con la configuración del curso (`SoccerTwos.yaml`) y semilla 42. Cada jugador recibe raycasts hacia delante y hacia atrás apilados, con 264 y 72 valores respectivamente, y la política compartida muestrea tres decisiones discretas para movimiento y rotación. Durante el entrenamiento, un crítico centralizado aprende de la experiencia conjunta del equipo; en inferencia cada agente actúa únicamente con sus propias observaciones. No se emplearon sobrescrituras de acciones ni modificaciones de parámetros posteriores al entrenamiento.

El entrenador contó 5.000.000 transiciones del aprendiz repartidas en ocho campos paralelos (las decisiones del oponente de self-play no cuentan en ese presupuesto). El lanzador recorta el exceso en el último límite de observación y conserva exportaciones intermedias cada 100.000 pasos. La selección del modelo final se hizo en cuatro fases: cribado de 50 exportaciones distintas de 51 instantáneas frente a tres políticas en 96 partidas cada una; evaluación de los diez mejores en 640 partidas frente a cinco oponentes; nueva evaluación de los tres finalistas con 1.280 partidas adicionales con semillas nuevas (1.920 partidas combinadas por finalista); y congelación del ganador con evaluación sobre seis oponentes nuevos. Las 15.040 partidas de selección quedan excluidas de las estadísticas de test.

## Capacidades

- Control multiagente cooperativo en el entorno simulado SoccerTwos de Unity ML-Agents (equipos de dos jugadores).
- Política compartida: ambos jugadores usan los mismos pesos, lo que permite generalizar entre las posiciones azul y púrpura del campo.
- Decisiones discre tas de desplazamiento y rotación derivadas de observaciones de raycasts.
- Inferencia independiente por agente en partido (sin crítico), con comportamiento entrenado mediante self-play.
- Exportación a ONNX compatible con el entorno de inferencia de ML-Agents para Unity.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Evaluación comparativa de políticas de RL: sirve como referencia reproducible para confrontar checkpoints propios de la Unidad 7 del curso Deep RL contra una política con protocolo documentado (revisiones fijadas, hashes y rangos de semillas en `protocol.json`).
- Investigación en self-play y cooperación: el entorno SoccerTwos y este agente permiten estudiar cómo la cooperación emergente se traduce en puntos frente a políticas de la misma familia y frente al modelo oficial `unity/MLAgents-SoccerTwos`.
- Selección de checkpoints en proyectos docentes: el procedimiento de cribado en tres fases (50 exportaciones, luego 640 y luego 1.920 partidas) puede reutilizarse como plantilla metodológica para evitar sobreajuste al conjunto de test.
- Despliegue en Unity para demos interactivas: el archivo ONNX se carga en el entorno de ML-Agents para partidos locales sin necesidad de reentrenar, lo que facilita pruebas de humo y demostraciones en clase.
- Validación estadística de métricas en RL: el cálculo de intervalos bootstrap por lanzamiento y el control con el checkpoint de 5.000.000 pasos constituyen un caso práctico para enseñar evaluación con incertidumbre.
- Análisis de robustez frente a oponentes: las 3.072 partidas de test contra seis políticas con revisiones congeladas permiten estudiar la varianza de rendimiento entre oponentes y entre lanzamientos de simulación.
- Integración en pipelines de ML-Agents: la exportación ONNX puede incorporarse a flujos automatizados de entrenamiento-evaluación locales en CPU o GPU para comprobar regresiones de política entre iteraciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | ML-Agents-SoccerTwos | mean_reward | -0,110458 +/- 0,973142 |

Resultados detallados de las partidas de test locales reportados en la model card (una victoria = 1 punto, un empate = 0,5 puntos; 512 partidas por oponente, 256 en cada lado):

| Oponente (revision fijada) | Victorias | Empates | Derrotas | Puntos obtenidos | Recompensa media de equipo |
|---|---:|---:|---:|---:|---:|
| dp15/poca-SoccerTwosv2 | 504 | 0 | 8 | 98,44 % | 0,9320 |
| Shridipta-06/poca-SoccerTwos | 242 | 0 | 270 | 47,27 % | -0,0797 |
| kucharskipj/poca-SoccerTwos | 239 | 0 | 273 | 46,68 % | -0,0909 |
| antooooine/poca-SoccerTwos | 168 | 0 | 344 | 32,81 % | -0,3601 |
| unity/MLAgents-SoccerTwos | 159 | 0 | 353 | 31,05 % | -0,3973 |
| Agog/Impatient | 87 | 0 | 425 | 16,99 % | -0,6667 |
| **Total** | **1399** | **0** | **1673** | **45,54 %** | **-0,1105** |

Datos adicionales de la evaluación:

- Puntos por lado: 46,74 % en azul y 44,34 % en púrpura.
- Intervalo del 95 % para el porcentaje global de puntos: 44,14 % a 47,01 % (bootstrap con remuestreo de ocho lanzamientos de simulación por oponente).
- Control con el checkpoint final de 5.000.000 pasos: 44,63 % de puntos; diferencia del modelo seleccionado +0,91 puntos porcentuales (intervalo emparejado del 95 %: -1,46 a +3,29), que incluye cero y por tanto no establece cuál es más fuerte.
- La métrica del curso (`Check-my-progress-Deep-RL-Course`) resta la desviación típica poblacional a la media publicada, dando -1,083600.
- Finalistas en las 1.920 partidas de selección: paso 4.799.958 con 48,44 % (930/990), paso 5.000.000 con 47,92 % (920/1000) y paso 4.899.978 con 47,71 % (916/1004).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,0 GB y el peso es un ONNX de una política de control con observaciones de raycasts; el tamaño exacto del archivo no se detalla.
- GPU recomendadas: no disponible. Al tratarse de una política pequeña de ML-Agents, cualquier GPU consumer moderna o incluso CPU debería ser suficiente, pero no hay mediciones publicadas.
- Cabe en GPU consumer: previsiblemente sí (política de RA con observaciones de 264 y 72 valores), aunque no se aportan cifras de memoria.
- Opciones de despliegue: ejecución local en el simulador de Unity con Unity ML-Agents cargando `SoccerTwos.onnx`; el autor describe partidas ejecutadas en local en el simulador original del curso. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput estimados: no disponibles.
- Requisito de reentrenamiento: 5.000.000 de transiciones en ocho campos paralelos; el coste de entrenamiento no se cifra.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento frente a este modelo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| poca-SoccerTwos (este) | MA-POCA + self-play, ONNX | no disponible | no aplica | 45,54 % de puntos en 3.072 partidas de test | no disponible | Hugging Face, revisiones y hashes documentados |
| dp15/poca-SoccerTwosv2 | MA-POCA, mismo entorno | no disponible | no aplica | Este modelo gana 504 de 512 partidas (98,44 % de puntos) | no disponible | Hugging Face, revisión fijada |
| Shridipta-06/poca-SoccerTwos | MA-POCA, mismo entorno | no disponible | no aplica | Derrota 242-270 (47,27 % de puntos para este modelo) | no disponible | Hugging Face, revisión fijada |
| kucharskipj/poca-SoccerTwos | MA-POCA, mismo entorno | no disponible | no aplica | Derrota 239-273 (46,68 % de puntos para este modelo) | no disponible | Hugging Face, revisión fijada |
| unity/MLAgents-SoccerTwos | Política oficial del entorno | no disponible | no aplica | Este modelo gana 159-353 (31,05 % de puntos para este modelo) | no disponible | Hugging Face, revisión fijada |
| Agog/Impatient | Política en el mismo entorno | no disponible | no aplica | Este modelo gana 87-425 (16,99 % de puntos para este modelo) | no disponible | Hugging Face, revisión fijada |

## Limitaciones y advertencias

- El rendimiento declarado (mean_reward -0,110458) está marcado como no verificado en el model-index; las partidas de test son mediciones locales del autor y no de un evaluador independiente.
- El intervalo del 95 % describe la variación entre lanzamientos con el panel fijado de seis oponentes; no cuantifica el rendimiento frente a oponentes arbitrarios ni entre ejecuciones de entrenamiento independientes.
- La selección del modelo está condicionada por las partidas muestreadas: en las primeras 640 partidas el paso 4.799.958 ganó 322 frente a 304 del final, y en las 1.280 adicionales el orden se invirtió (608 frente a 616); la regla usa las 1.920 combinadas.
- La comparación con el checkpoint final de 5.000.000 pasos no es concluyente (el intervalo incluye cero), así que la superioridad del modelo elegido no queda establecida por las partidas de test.
- El antiguo leaderboard AI vs AI del curso está cerrado, por lo que no hay clasificación pública oficial para contextualizar el resultado.
- Licencia no disponible: no se puede confirmar la legalidad del uso comercial ni de la redistribución del ONNX sin consultar al autor.
- Sesgos y riesgo de alucinación no aplican en el sentido habitual (no es un modelo generativo de texto); el riesgo real es de sobreajuste a los oponentes del panel y de fragilidad ante políticas no vistas.
- El modelo solo funciona en el entorno SoccerTwos de ML-Agents con las mismas observaciones y espacio de acciones; no es transferible a otras tareas sin reentrenamiento.
- No se documentan idiomas ni capacidades de texto: cualquier uso fuera del simulador requiere reentrenar o adaptar la política.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/poca-SoccerTwos
- Unidad 7 del curso Deep RL de Hugging Face (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit7/hands-on
- Introducción a la Unidad 7: https://huggingface.co/learn/deep-rl-course/en/unit7/introduction
- Checker del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Oponente dp15/poca-SoccerTwosv2: https://huggingface.co/dp15/poca-SoccerTwosv2
- Oponente Shridipta-06/poca-SoccerTwos: https://huggingface.co/Shridipta-06/poca-SoccerTwos
- Oponente kucharskipj/poca-SoccerTwos: https://huggingface.co/kucharskipj/poca-SoccerTwos
- Oponente antooooine/poca-SoccerTwos: https://huggingface.co/antoooooine/poca-SoccerTwos
- Oponente unity/MLAgents-SoccerTwos: https://huggingface.co/unity/MLAgents-SoccerTwos
- Oponente Agog/Impatient: https://huggingface.co/Agog/Impatient
- Artefactos citados en la model card (rutas relativas al repo): `SoccerTwos.onnx`, `results.json`, `selection.json`, `training.json`, `SoccerTwos.yaml`, `train.py`, `seal.json`, `protocol.json`
