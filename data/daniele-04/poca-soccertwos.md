# Daniele-04/poca-SoccerTwos

## Resumen

poca-SoccerTwos es una política de aprendizaje por refuerzo entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment) y self-play para el entorno SoccerTwos de Unity ML-Agents, en el que dos agentes cooperan en un partido de fútbol 2 contra 2. Lo desarrolla Daniele-04 como trabajo práctico de la unidad 7 del curso Deep RL de Hugging Face, y se publica como un fichero ONNX consumible por el motor Unity ML-Agents.

El modelo resuelve un problema de control multiagente cooperativo con observaciones parciales: cada jugador recibe rayos hacia delante y hacia atrás (264 y 72 valores respectivamente) y emite tres decisiones discretas de movimiento y rotación. Durante el entrenamiento se emplea un crítico centralizado que aprende de la experiencia del equipo, mientras que en inferencia cada agente actúa solo con sus propias observaciones, sin modificaciones posteriores de parámetros ni anulaciones de acciones.

Su relevancia es acotada pero útil: es un ejemplo reproducible y verificado localmente de una política multiagente competitiva (45,54 % de los puntos disponibles en 3.072 partidos contra seis políticas) con artefactos de selección, curvas de entrenamiento y resultados de test publicados junto al checkpoint. No es un modelo de lenguaje ni un modelo fundacional: no tiene parámetros en el sentido de un LLM ni ventana de contexto textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning multiagente con MA-POCA y self-play (ML-Agents); red neuronal de política compartida con crítico centralizado solo en entrenamiento, exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (observaciones por paso: rayos de 264 y 72 valores; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (exportación ONNX sin cuantización documentada) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`); librería declarada `ml-agents` |

## Arquitectura y entrenamiento

La política se entrena desde cero con la configuración del curso (`SoccerTwos.yaml`) y semilla 42. Cada jugador observa rayos apilados en sentido forward y reverse con 264 y 72 valores, y la política compartida muestrea tres decisiones discretas de desplazamiento y rotación por paso. El crítico centralizado consume la experiencia del equipo durante el entrenamiento, mientras que en partido cada agente decide de forma independiente a partir de su observación local. La innovación metodológica principal es el uso de MA-POCA para asignar crédito entre agentes cooperantes, combinado con self-play como generador de oponentes.

El presupuesto declarado es de 5.000.000 transiciones del aprendiz repartidas en ocho campos paralelos; las decisiones del oponente de self-play no cuentan en ese cómputo. El ONNX publicado corresponde a 4.799.958 pasos. La selección se hizo en cuatro fases: cribado de 50 exportaciones distintas de 51 snapshots contra tres políticas en 96 partidos cada una; evaluación de los diez mejores (más el checkpoint final si faltaba) en 640 partidos contra cinco oponentes; segunda ronda de los tres finalistas con 1.280 partidos adicionales con semillas nuevas, clasificando por puntos en los 1.920 partidos combinados; y congelado del ganador para evaluarlo contra seis oponentes nuevos. Los 15.040 partidos de selección quedan excluidos de las estadísticas de test.

## Capacidades

- Control cooperativo multiagente en SoccerTwos: dos agentes comparten política y coordinan movimiento y rotación para marcar y defender.
- Toma de decisiones discretas por paso a partir de observaciones de rayos (264 + 72 valores), sin estado textual ni memoria de largo plazo más allá del apilado de observaciones.
- Ejecución en inferencia independiente por agente: cada jugador actúa con su propia observación, sin crítico centralizado ni oráculo de equipo.
- Exportación a ONNX para su carga en Unity ML-Agents (`SoccerTwos.onnx`).
- No soporta tool calling, function calling, agentes basados en lenguaje, razonamiento textual, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.
- Artefactos de evaluación incluidos: resultados de test (`results.json`), selección (`selection.json`), curvas de entrenamiento (`training.json`), sellado del ganador (`seal.json`) y vídeo de demostración (`replay.mp4`).

## Casos de uso

- Investigación educativa en RL multiagente: reproducir la unidad 7 del curso Deep RL de Hugging Face cargando el ONNX en el simulador original y comparando el resultado con la política de referencia de Unity.
- Banco de pruebas para políticas de self-play: usar los 3.072 partidos y el panel fijo de seis oponentes como referencia para medir nuevas políticas bajo el mismo protocolo.
- Estudio de asignación de crédito con MA-POCA: analizar cómo el crítico centralizado afecta a la coordinación en un entorno cooperativo con recompensa compartida por equipo.
- Prototipado de agentes en Unity: integrar el ONNX como política de jugador controlado por ordenador en entornos de simulación 2v2 para generar demostraciones y datos de juego.
- Evaluación de robustez de políticas: emplear los resultados frente a oponentes como `unity/MLAgents-SoccerTwos`, `dp15/poca-SoccerTwosv2` o `Agog/Impatient` para caracterizar el rendimiento relativo de una política candidata.
- Referencia docente para pipelines de selección de checkpoints: replicar el esquema de cribado, ronda intermedia y final con exclusión de los partidos de selección en las estadísticas de test.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card:

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | ML-Agents-SoccerTwos | mean_reward | -0.110458 +/- 0.973142 (no verificado) |

Resultados de partidos independientes contra oponentes fijados por revisión (512 partidos por oponente, 256 en cada lado):

| Oponente | Victorias | Empates | Derrotas | Puntos obtenidos | Mean team reward |
|---|---:|---:|---:|---:|---:|
| dp15/poca-SoccerTwosv2 | 504 | 0 | 8 | 98,44 % | 0,9320 |
| Shridipta-06/poca-SoccerTwos | 242 | 0 | 270 | 47,27 % | -0,0797 |
| kucharskipj/poca-SoccerTwos | 239 | 0 | 273 | 46,68 % | -0,0909 |
| antoooooine/poca-SoccerTwos | 168 | 0 | 344 | 32,81 % | -0,3601 |
| unity/MLAgents-SoccerTwos | 159 | 0 | 353 | 31,05 % | -0,3973 |
| Agog/Impatient | 87 | 0 | 425 | 16,99 % | -0,6667 |
| Total | 1399 | 0 | 1673 | 45,54 % | -0,1105 |

Otros datos reportados: 46,74 % de puntos con el equipo azul y 44,34 % con el morado; intervalo del 95 % para el total de puntos, 44,14 % a 47,01 %; el checkpoint final de 5.000.000 pasos obtuvo 44,63 % en el mismo calendario, con una diferencia de +0,91 puntos porcentuales respecto al modelo seleccionado (intervalo apareado del 95 %: -1,46 a +3,29). El verificador del curso resta la desviación típica poblacional a la media, dando -1,083600.

## Requisitos de hardware

- No se documentan requisitos de GPU ni VRAM en la información disponible; el artefacto es un ONNX de una política de ML-Agents de tamaño reducido (el repositorio ocupa 0,0 GB), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponible; al ser una política de ML-Agents, el cuello de botella realista es la simulación física de Unity, no el cómputo neuronal.
- Encaje en GPU de consumo: no hay datos publicados de VRAM; por el tamaño del artefacto, la inferencia no debería ser limitante en hardware de consumo.
- Opciones de despliegue: carga del ONNX mediante el paquete `ml-agents` / Unity ML-Agents dentro del simulador SoccerTwos; no se documentan servidores de inferencia tipo vLLM, TGI, llama.cpp u Ollama (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponible. El autor indica que los partidos se ejecutaron en local en el simulador original del curso, pero no publica cifras de latencia ni de pasos por segundo.

## Comparativa con modelos similares

| Modelo | Tipo | Puntos obtenidos por poca-SoccerTwos | Mean team reward (desde la perspectiva de poca-SoccerTwos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos (este) | MA-POCA + self-play, ONNX | — | -0,1105 | no disponible | Hugging Face, 23 descargas |
| dp15/poca-SoccerTwosv2 | MA-POCA SoccerTwos | 98,44 % | 0,9320 | no disponible | Hugging Face |
| Shridipta-06/poca-SoccerTwos | MA-POCA SoccerTwos | 47,27 % | -0,0797 | no disponible | Hugging Face |
| kucharskipj/poca-SoccerTwos | MA-POCA SoccerTwos | 46,68 % | -0,0909 | no disponible | Hugging Face |
| unity/MLAgents-SoccerTwos | Política de referencia de Unity | 31,05 % | -0,3973 | no disponible | Hugging Face |

La comparativa se limita a las políticas del mismo entorno y protocolo; no hay datos de parámetros, contexto ni licencia para ninguno de los modelos. El único resultado claramente favorable a la alternativa es el de dp15/poca-SoccerTwosv2, que supera a poca-SoccerTwos en 504 de 512 partidos.

## Limitaciones y advertencias

- Alcance muy restringido: la política solo es aplicable al entorno SoccerTwos de ML-Agents; no generaliza a otras tareas, dominios ni a texto.
- Rendimiento modesto: 1399 victorias frente a 1673 derrotas en el panel de test, y derrota abrumadora (8 victorias en 512 partidos) contra dp15/poca-SoccerTwosv2.
- La diferencia frente al checkpoint final de 5.000.000 pasos (+0,91 puntos porcentuales) no es estadísticamente significativa: el intervalo apareado del 95 % incluye cero, por lo que estos partidos no establecen qué política es superior.
- La métrica principal del `model-index` está marcada como no verificada y su valor negativo (-0,110458) se debe a la convención de recompensa del entorno (penalización por tiempo y por gol concedido), no a un fallo de entrenamiento.
- Los resultados describen variación entre lanzamientos de simulación sobre un panel fijado de seis oponentes; no cuantifican el rendimiento frente a todos los oponentes posibles ni entre ejecuciones de entrenamiento independientes.
- Licencia no disponible: no puede asumirse permiso de uso comercial sin consultar al autor.
- Sin información sobre sesgos, robustez frente a oponentes no vistos ni comportamiento fuera de distribución más allá de lo indicado en el panel de test.
- El modelo no tiene idiomas, contexto textual ni capacidades de razonamiento simbólico; cualquier expectativa propia de un LLM es inaplicable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daniele-04/poca-SoccerTwos
- Unidad 7 del curso Deep RL de Hugging Face (hands-on): https://huggingface.co/learn/deep-rl-course/en/unit7/hands-on
- Introducción a la unidad 7 del curso: https://huggingface.co/learn/deep-rl-course/en/unit7/introduction
- Política de referencia de Unity: https://huggingface.co/unity/MLAgents-SoccerTwos
- Verificador de progreso del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Oponente dp15/poca-SoccerTwosv2: https://huggingface.co/dp15/poca-SoccerTwosv2
- Oponente Shridipta-06/poca-SoccerTwos: https://huggingface.co/Shridipta-06/poca-SoccerTwos
- Oponente kucharskipj/poca-SoccerTwos: https://huggingface.co/kucharskipj/poca-SoccerTwos
- Oponente antoooooine/poca-SoccerTwos: https://huggingface.co/antoooooine/poca-SoccerTwos
- Oponente Agog/Impatient: https://huggingface.co/Agog/Impatient
- Vídeo de demostración: https://huggingface.co/Daniele-04/poca-SoccerTwos/resolve/main/replay.mp4
