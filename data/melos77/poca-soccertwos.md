# melos77/poca-SoccerTwos

## Resumen

POCA es un agente de aprendizaje por refuerzo profundo entrenado con Unity ML-Agents para el entorno SoccerTwos, una tarea de fútbol 2 contra 2 en la que cada gol puede valer hasta 1 punto (más cuanto más rápido se marque) y encajar un gol penaliza con 1 punto. Lo publica el usuario melos77 en Hugging Face como parte de la Unidad 7 del curso Deep RL de Hugging Face, con el identificador melos77/poca-SoccerTwos.

El repositorio contiene los pesos en formato ONNX y está etiquetado con la librería ml-agents, con la etiqueta adicional SoccerTwos. El modelo se entrenó con configuraciones de PPO/self-play (ventana de self-play de 10, ratio de jugar contra la última versión de 0,5) y 512 unidades ocultas, acumulando 1.808.558 pasos de entrenamiento.

Su interés es principalmente didáctico y de investigación: sirve como referencia reproducible de un agente multiagente cooperativo/adversario en un entorno estándar de ML-Agents. Las métricas publicadas por el autor son modestas pero explícitas: en 100 partidas contra un equipo que juega al azar, 12 victorias, 12 derrotas y 76 empates sin gol, con una recompensa media de -0,08 ± 0,42.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política/valor de ML-Agents (política fully-connected con 512 unidades ocultas); no disponible el detalle exacto de capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entorno de RL, observaciones por paso del entorno SoccerTwos) |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (agente de control en entorno de simulación) |
| Licencia | no disponible |
| Formato de pesos | ONNX (SoccerTwos.onnx) |

## Arquitectura y entrenamiento

Se trata de un agente de deep reinforcement learning entrenado con Unity ML-Agents en el entorno SoccerTwos (fútbol 2 contra 2). La política utiliza una red con 512 unidades ocultas, con parámetros de entrenamiento documentados: tasa de aprendizaje 0,0003, gamma 0,99, epsilon 0,2, beta 0,005, ventana de self-play de 10 y ratio de enfrentamiento contra la última versión de 0,5. El entrenamiento alcanzó 1.808.558 pasos máximos (max_steps).

La innovación metodológica destacable es el uso de self-play con ventana deslizante para generar oponentes progresivamente más difíciles, lo que permite que el agente aprenda a coordinarse con su compañero y a competir contra políticas coevolutivas. No se documenta en la información disponible el número de tokens ni composición de dataset (no aplica, al ser un entorno de simulación), ni el uso de RLHF/DPO.

## Capacidades

- Control de política en el entorno SoccerTwos: selección de acciones (movimiento y disparo/despeje) por paso de simulación.
- Juego cooperativo 2 contra 2 con un compañero de equipo.
- Comportamiento multiagente aprendido mediante self-play (ventana de 10).
- Inferencia exportada a ONNX, ejecutable en el navegador dentro del Space de Unity ML-Agents-SoccerTwos.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües: es un agente de control, no un modelo de lenguaje.

## Casos de uso

- Docencia de deep RL: usar el agente como referencia reproducible en la Unidad 7 del curso Deep RL de Hugging Face para ilustrar self-play y entrenamiento con ML-Agents.
- Evaluación de políticas en SoccerTwos: emplearlo como baseline de comparación frente a nuevos agentes entrenados por estudiantes o investigadores.
- Demostración interactiva en navegador: cargar SoccerTwos.onnx en el Space unity/ML-Agents-SoccerTwos para visualizar el comportamiento del agente sin infraestructura local.
- Investigación sobre self-play: replicar los hiperparámetros (ventana 10, ratio 0,5) y analizar el efecto en la coordinación 2v2.
- Generación de oponentes sintéticos: usar el agente como rival fijo para entrenar o evaluar otras políticas en el mismo entorno.
- Pruebas de integración de ONNX en Unity: validar el pipeline de exportación ONNX de ML-Agents y la carga de modelos personalizados en el Space de demostración.
- Benchmarking de robustez: medir la varianza de recompensa frente a oponentes aleatorios usando la métrica declarada (-0,08 ± 0,42 en 100 partidas).

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados):

| Metrica | Valor | Entorno | Verificado |
|---|---|---|---|
| mean_reward | -0.08 +/- 0.42 | SoccerTwos (100 partidas contra equipo aleatorio) | No |
| Victorias / derrotas / empates sin gol | 12 / 12 / 76 | SoccerTwos (100 partidas contra equipo aleatorio) | No |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de la red (512 unidades ocultas) es previsible que sea muy reducida, pero no hay cifra confirmada.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en CPU o en el navegador vía ONNX.
- Cabe en GPU de consumo: previsiblemente sí, aunque no se documenta qué modelos concretos.
- Opciones de despliegue: Unity ML-Agents (carga de .onnx), ejecución en navegador mediante el Space unity/ML-Agents-SoccerTwos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables publicados con las mismas características (agentes ML-Agents SoccerTwos). La comparativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Rendimiento limitado: frente a un oponente aleatorio, el agente empató sin gol en 76 de 100 partidas y perdió 12, con recompensa media ligeramente negativa (-0,08).
- Métrica no verificada: el valor declarado en model-index tiene verified: false; conviene reproducir la evaluación antes de usarlo como referencia.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial queda sin garantías y requiere contactar con el autor.
- Ámbito restringido: solo válido para el entorno SoccerTwos; no es un modelo generalista ni transferible a otras tareas sin reentrenamiento.
- Sesgos conocidos: no disponibles (no aplica en el sentido habitual de sesgos de modelos de lenguaje, pero el comportamiento del agente depende de la distribución de oponentes vista en self-play).
- Riesgo de sobreajuste al entorno: los hiperparámetros documentados (ventana de self-play 10, ratio 0,5) condicionan la generalización frente a oponentes no vistos durante el entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/melos77/poca-SoccerTwos
- Space de demostración: https://huggingface.co/spaces/unity/ML-Agents-SoccerTwos
- Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
