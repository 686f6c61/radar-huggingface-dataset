# Ivandragon03/poca-SoccerTwos

## Resumen

poca-SoccerTwos es un modelo de aprendizaje por refuerzo profundo (deep reinforcement learning) entrenado con MA-POCA (Multi-Agent POsthumous Credit Assignment) dentro del entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario Ivandragon03 en Hugging Face y corresponde al ejercicio de la unidad 7 del curso Deep RL Course de Hugging Face. Se distribuye como política entrenada en formato ONNX y se carga con la librería ml-agents.

El modelo resuelve un problema de control multiagente cooperativo-competitivo: dos equipos de dos agentes cada uno aprenden a jugar al fútbol mediante self-play, es decir, enfrentándose a versiones anteriores de sí mismos. Es relevante como caso de estudio reproducible de entrenamiento multiagente con asignación de crédito retardada y de generación de políticas exportables para inferencia en Unity.

La información pública es mínima: el repositorio ocupa 0.0 GB (probablemente por redondeo), no declara licencia ni idiomas, y el autor indica un entrenamiento de 2,5 millones de pasos con un ELO de 1392 partiendo de 1200, medido exclusivamente contra versiones previas del propio modelo. No hay arquitectura detallada ni datos de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de ML-Agents; sin detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (observaciones por paso, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado con ml-agents) |

## Arquitectura y entrenamiento

El modelo se entrena con MA-POCA, una extensión de PPO para escenarios multiagente que asigna crédito posteriormente a las recompensas colectivas, lo que permite aprender comportamientos cooperativos en equipos. El entorno es SoccerTwos de Unity ML-Agents, con dos equipos de dos agentes en un campo compartido, y el régimen de entrenamiento es self-play: los agentes se enfrentan a instantáneas de políticas anteriores para mejorar de forma progresiva sin un oponente fijo.

El autor reporta 2,5 millones de pasos de entrenamiento y un ELO final de 1392, con valor inicial de 1200. Ese ELO se calcula frente a versiones anteriores del mismo modelo, por lo que el propio autor advierte que no es comparable con el de otros modelos. No se proporcionan datos sobre composición del dataset (no aplica), hiperparámetros, número de redes, o técnicas auxiliares como decodificación especulativa o atención lineal. El artefacto publicado es la política en ONNX para su carga con ml-agents.

## Capacidades

- Control de dos agentes en el entorno SoccerTwos de Unity ML-Agents.
- Aprendizaje de comportamiento emergente cooperativo-competitivo (ataque, defensa, portería) mediante self-play.
- Ejecución de inferencia por pasos con memoria temporal si la configuración de ML-Agents la incluía (no confirmado en la model card).
- Exportación a ONNX para integración en Unity Barracuda / Unity ML-Agents.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta razonamiento multicíclico en el sentido de agentes LLM.
- No tiene capacidades multilingües ni visión/audio.

## Casos de uso

- Reproducción del laboratorio de la unidad 7 del Deep RL Course de Hugging Face: permite verificar el flujo completo de entrenamiento con MA-POCA y self-play en un entorno estándar.
- Investigación en asignación de crédito multiagente: sirve de referencia para comparar MA-POCA frente a alternativas como PPO con recompensas individuales o QMIX en entornos de cooperación reducidos.
- Desarrollo de agentes para videojuegos en Unity: la política ONNX se integra en un runtime de ML-Agents para un modo de juego 2v2 con oponentes controlados.
- Docencia en reinforcement learning multiagente: entorno acotado, con recompensa conocida y métrica ELO interna, útil para prácticas de laboratorio.
- Benchmarking de pipelines de exportación ONNX: permite validar el flujo de conversión, carga e inferencia en Unity Barracuda con un artefacto pequeño.
- Evaluación de estrategias de self-play: se puede reutilizar el esquema para entrenar políticas más largas (más allá de 2,5 M de pasos) y observar la curva ELO frente a versiones previas.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Pasos de entrenamiento | 2.500.000 | Reportado por el autor |
| ELO inicial | 1200 | Base |
| ELO final | 1392 | Medido contra versiones previas; no comparable con otros modelos |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni métricas estándar de RL como win-rate frente a políticas externas). El único dato numérico de rendimiento es el ELO de self-play reportado por el autor, que no es comparable entre modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; al tratarse de una política de ML-Agents exportada a ONNX, el tamaño es previsiblemente pequeño y cabe en CPU.
- GPU recomendadas: no disponibles en la información proporcionada; por tipo de tarea, cualquier GPU consumer (GTX/RTX) es suficiente.
- Cabe en GPU consumer: sí, con toda probabilidad; no confirmado en la información.
- Opciones de despliegue: Unity ML-Agents (runtime de inferencia), Unity Barracuda (ONNX), carga de ONNX en Python con onnxruntime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Pasos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos | Política MA-POCA (ONNX) | SoccerTwos (ML-Agents) | 2,5 M | no disponible | HF Ivandragon03/poca-SoccerTwos |
| Modelos de referencia de ML-Agents | Políticas ML-Agents | SoccerTwos / otros entornos | no disponible | MIT (repositorio ML-Agents) | Repositorio oficial Unity ml-agents |
| Políticas del Deep RL Course | Políticas PPO/MA-POCA | SoccerTwos | no disponible | no disponible | Ejercicios del curso HF |

No hay datos públicos suficientes para comparar rendimiento entre estos modelos: el ELO reportado solo es válido frente a versiones del propio modelo, y no se han publicado win-rates frente a políticas externas. En licencia y disponibilidad, la ficha no declara licencia, lo que impide confirmar la reutilización comercial.

## Limitaciones y advertencias

- La model card no declara licencia: no se puede asumir uso comercial ni redistribución sin contacto previo con el autor.
- El ELO de 1392 no es comparable con otros modelos: se mide contra versiones previas del mismo entrenamiento, no frente a un benchmark común.
- Entrenamiento corto: 2,5 millones de pasos es un presupuesto reducido para SoccerTwos, por lo que la política puede ser subóptima frente a entrenamientos más largos.
- Sesgos de entrenamiento: al ser self-play, la política está sobreajustada al estilo de sus propias versiones anteriores y puede comportarse de forma anómala frente a oponentes externos.
- Especialización total: no sirve para fuera del entorno SoccerTwos ni para tareas de generación, razonamiento o visión.
- Riesgo de estocasticidad: los modelos de RL pueden mostrar comportamientos variables entre ejecuciones, sin garantía de consistencia en producción.
- No hay información pública sobre arquitectura, tamaño del artefacto real ni requisitos de runtime, lo que dificulta la estimación de costes de inferencia.
- Uso en producción: no se recomienda como componente crítico sin pruebas frente a políticas externas y sin una licencia clara.

## Enlaces

- Hugging Face: https://huggingface.co/Ivandragon03/poca-SoccerTwos
- Unity ML-Agents (repositorio): https://github.com/Unity-Technologies/ml-agents
- Deep RL Course de Hugging Face: https://huggingface.co/learn/deep-rl-course
