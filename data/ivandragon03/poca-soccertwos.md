# Ivandragon03/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un modelo de refuerzo profundo multijugador entrenado con MA-POCA en Unity ML-Agents para el entorno SoccerTwos, donde dos equipos de dos jugadores aprenden a jugar al futbol mediante self-play. El autor es Ivandragon03 y el artefacto se publica como política de ML-Agents en formato ONNX dentro de la librería ml-agents.

El modelo se entrenó durante 5,0 millones de pasos y alcanzó un ELO de 1608 partiendo de 1200; esa puntuación se calcula contra versiones previas de sí mismo y no es comparable con la de otros modelos. En partidas contra seis políticas públicas, ganó 739 de 1536 enfrentamientos (48,1 %). Se trata de un ejercicio de la unidad 7 del Deep RL Course de Hugging Face, con 35 descargas y 0 likes desde su subida el 24 de diciembre de 2026.

No es un modelo de lenguaje, sino una política de control: no procesa texto ni genera respuestas, y su interés reside en servir como referencia reproducible de entrenamiento cooperativo-competitivo con agentes basados en el entorno SoccerTwos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment) sobre Unity ML-Agents; un modelo ONNX como artefacto |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control sin contexto textual) |
| Tipos de cuantizacion | no disponible (artefacto ONNX; sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (política de control, sin interfaz lingüística) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`ml-agents` / `onnx`); repo de 0.0 GB |

## Arquitectura y entrenamiento

El agente se entrena con MA-POCA, un algoritmo de crédito multijugador de Unity ML-Agents pensado para escenarios cooperativos y competitivos: reparte la recompensa entre agentes activos y agentes que ya han desaparecido del episodio, lo que encaja con el entorno SoccerTwos, donde dos agentes por equipo deben aprender a cooperar para marcar gol. El entrenamiento se apoya en self-play: dos equipos compiten contra versiones anteriores de su propia política, lo que genera un currículo creciente de dificultad y un ELO medido respecto a sí mismo (1608 desde 1200).

El presupuesto de entrenamiento indicado es de 5,0 millones de pasos. No se publican detalles del tamaño de la red (capas ocultas), hiperparámetros de PPO/MA-POCA, composición exacta de los checkpoints de self-play ni proceso de evaluación durante el entrenamiento; el repo ocupa 0,0 GB y únicamente se distribuye el archivo ONNX junto con `results.json` y `parties.py` (programa de partidas contra otros modelos). La recompensa media de evaluación registrada en el model-index es de -0,06 ± 0,97.

## Capacidades

- Control de agentes en el entorno Unity ML-Agents SoccerTwos: dos agentes por equipo que compiten en un campo 2 contra 2.
- Aprendizaje cooperativo y competitivo simultáneo mediante MA-POCA y self-play.
- Exportación en ONNX, consumible por el runtime de ML-Agents para inferencia dentro de Unity.
- Evaluación reproducible frente a otras políticas publicadas de SoccerTwos, incluida una script `parties.py` y resultados en `results.json`.
- No soporta texto, código, matemáticas, visión genérica ni llamada a herramientas; no tiene modo de razonamiento ni capacidades multilingües.
- No es un agente conversacional ni tiene memoria de contexto entre episodios fuera del estado que le pasa el entorno.

## Casos de uso

- Entrenar o evaluar un agente competitivo en SoccerTwos: servir como checkpoint de referencia para medir ELO auto-jugado frente a versiones propias y comprobar si una política nueva supera la barrera de 1608.
- Investigación en aprendizaje cooperativo: reproducir un caso de dos agentes por equipo que deben coordinarse para marcar gol, útil para estudiar la atribución de crédito de MA-POCA con 5 millones de pasos como presupuesto.
- Benchmark entre políticas de la comunidad: su redistribución junto con `parties.py` permite comparar contra dp15/poca-SoccerTwosv2, Shridipta-06, kucharskipj, antoooooine, unity/MLAgents-SoccerTwos y Agog/Impatient en el mismo protocolo de 1536 partidas.
- Docencia en refuerzo profundo: ejemplo completo del ejercicio de la unidad 7 del Deep RL Course de Hugging Face, con métricas comparables y ranking de rivales.
- Depuración de exportaciones ONNX para ML-Agents: verificar que el pipeline de Unity carga un modelo entrenado y produce inferencia coherente en un entorno con dos equipos.
- Base para self-play posterior: inicializar un entrenamiento nuevo a partir de esta política o de sus rivales para estudiar la curva de ELO a partir de 1608.
- Generación de datos sintéticos de partidas: automatizar confrontaciones contra las seis políticas públicas y registrar resultados de wins y puntuaciones para construcción de rankings.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados) y en la model card:

| Metrica | Valor |
|---|---|
| task | reinforcement-learning |
| dataset | ML-Agents-SoccerTwos |
| mean_reward | -0,06 ± 0,97 (verified: false) |
| Entrenamiento | 5,0 millones de pasos |
| ELO | 1608, partiendo de 1200 (no comparable con otros modelos) |
| Partidas totales | 739 de 1536 ganadas (48,1 %) frente a seis rivales públicos, mitad en cada lado del campo |

Desglose frente a rivales (protocolo del autor, 256 partidas por rival):

| Rival | Partidas ganadas | Puntuación media |
|---|---|---|
| dp15/poca-SoccerTwosv2 | 252 de 256 | 0,93 |
| Shridipta-06/poca-SoccerTwos | 133 de 256 | 0,00 |
| kucharskipj/poca-SoccerTwos | 124 de 256 | -0,06 |
| antoooooine/poca-SoccerTwos | 94 de 256 | -0,29 |
| unity/MLAgents-SoccerTwos | 93 de 256 | -0,30 |
| Agog/Impatient | 43 de 256 | -0,67 |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del modelo ONNX no se publica y la red de una política de ML-Agents SoccerTwos suele ser un MLP pequeño, por lo que la inferencia sería trivial en GPU consumer, pero no hay datos confirmados.
- GPU recomendadas: no disponible; al ser un artefacto ONNX para el runtime de ML-Agents, no requiere GPU de centro de datos.
- GPU consumer: cabe con toda probabilidad en cualquier GPU actual y también en CPU, dado el repo de 0,0 GB, aunque el dato no está publicado.
- Despliegue: runtime de Unity ML-Agents con soporte ONNX (Unity Inference Engine/Barracuda según versión); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; depende de la ejecución del entorno Unity y del número de agentes simulados.

## Comparativa con modelos similares

| Modelo | Contexto/entorno | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ivandragon03/poca-SoccerTwos | SoccerTwos, 2v2 | ELO 1608; 739/1536 (48,1 %); mean_reward -0,06 ± 0,97 | no disponible | Hugging Face, ONNX |
| dp15/poca-SoccerTwosv2 | SoccerTwos, 2v2 | derrotado 252/256 por este modelo (puntuación media 0,93 a favor de poca-SoccerTwos) | no disponible | Hugging Face |
| unity/MLAgents-SoccerTwos | SoccerTwos, 2v2 | 93/256 frente a este modelo; puntuación media -0,30 para poca-SoccerTwos | no disponible | Hugging Face |
| Agog/Impatient | SoccerTwos, 2v2 | 43/256 frente a este modelo; puntuación media -0,67 para poca-SoccerTwos | no disponible | Hugging Face |

El ranking relativo se apoya en el protocolo del propio autor, que emplea los mismos seis rivals que Daniele-04/poca-SoccerTwos; no se dispone de comparativas externas verificadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin confirmación del autor.
- El resultado de mean_reward está marcado como no verificado (`verified: false`) y procede del propio autor.
- Los resultados de las partidas se generan con el protocolo del autor (`parties.py`), en un reparto concreto de lados del campo y contra seis rivales fijos; no es un benchmark independiente.
- El ELO de 1608 se calcula contra versiones anteriores del propio modelo, por lo que no es transferible a otros entornos ni comparable con el de otras políticas entrenadas con distinta línea de self-play.
- El modelo solo opera en el entorno SoccerTwos; no generaliza a otros juegos de ML-Agents ni a tareas de texto, código o visión.
- No se publican detalles de arquitectura de la red, hiperparámetros ni composición del dataset de entrenamiento, lo que dificulta la reproducibilidad exacta.
- El rendimiento frente a rivales fuertes no es equilibrado: solo gana 43 de 256 frente a Agog/Impatient y 93 de 256 frente a unity/MLAgents-SoccerTwos; los resultados por debajo del 50 % sugieren debilidad en esos enfrentamientos.
- Repo de 0,0 GB sin pesos adicionales: no hay variantes cuantizadas ni checkpoints intermedios para fine-tuning.
- No hay información sobre sesgos: en un modelo de control no aplica el sesgo lingüístico, pero sí el sesgo inducido por el diseño de recompensa del entorno SoccerTwos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ivandragon03/poca-SoccerTwos
- Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Deep RL Course de Hugging Face: https://huggingface.co/learn/deep-rl-course
- Rival dp15/poca-SoccerTwosv2: https://huggingface.co/dp15/poca-SoccerTwosv2
- Rival Shridipta-06/poca-SoccerTwos: https://huggingface.co/Shridipta-06/poca-SoccerTwos
- Rival kucharskipj/poca-SoccerTwos: https://huggingface.co/kucharskipj/poca-SoccerTwos
- Rival antoooooine/poca-SoccerTwos: https://huggingface.co/antoooooine/poca-SoccerTwos
- Rival unity/MLAgents-SoccerTwos: https://huggingface.co/unity/MLAgents-SoccerTwos
- Rival Agog/Impatient: https://huggingface.co/Agog/Impatient
- Referencia Daniele-04/poca-SoccerTwos: https://huggingface.co/Daniele-04/poca-SoccerTwos
