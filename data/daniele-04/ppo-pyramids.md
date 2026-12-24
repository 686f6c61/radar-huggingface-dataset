# Daniele-04/ppo-Pyramids

## Resumen

ppo-Pyramids es un agente de aprendizaje por refuerzo entrenado desde cero con Unity ML-Agents para el entorno Pyramids, correspondiente a la unidad 5 del curso de Deep Reinforcement Learning de Hugging Face. Lo publica el usuario Daniele-04 en el repositorio Daniele-04/ppo-Pyramids y se distribuye como política exportada a ONNX junto con los ficheros de resultados, validación e historial de entrenamiento.

El agente resuelve una tarea de navegación con objetivo: pulsar un interruptor, alcanzar la pirámide y recoger el bloque dorado. Para ello combina PPO con Random Network Distillation (RND) como mecanismo de exploración. La política final, evaluada sobre 1.024 episodios de test nuevos, obtiene una recompensa media de 1,7793 (con desviación poblacional de 0,2076) y alcanza el bloque dorado en 1.020 de 1.024 episodios (99,61 %).

El modelo es relevante como ejemplo reproducible de entrenamiento de refuerzo en Unity con técnicas de exploración por curiosidad, y su interés práctico es limitado fuera de ese entorno: es una política específica de Pyramids, no un modelo de lenguaje, y no tiene licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal entrenada con PPO + RND en Unity ML-Agents; tamaño de capa oculta 384 unidades (según el historial de entrenamiento) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observaciones compuestas por sensores de rayos y vectoriales con tamaños [56, 56, 56, 4] |
| Tipos de cuantizacion | No disponible; el fichero Pyramids.onnx se ejecuta en ONNX Runtime en CPU |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (política exportada); librería declarada: ml-agents |

## Arquitectura y entrenamiento

El agente es una política neuronal entrenada con Proximal Policy Optimization (PPO) en Unity ML-Agents, con capa oculta de 384 unidades y recogida de observaciones basada en sensores de rayos (tamaños [56, 56, 56, 4]). Las acciones se muestrean directamente de la política aprendida sin correcciones programadas, y el modelo exportado expone la salida nativa `discrete_actions` en ONNX.

El endowment del entrenamiento se estructura en fases (pyramid02, pyramid04, pyramid07 y pyramid08), cada una con semilla, pasos e hiperparámetros propios: entre 384 unidades ocultas, learning rates iniciales de 0,00015 a 0,00035 y descuento extrínseco de 0,995 a 0,997. El checkpoint final acumula 3.500.343 pasos de entrenamiento en su linaje. En pyramid05 se probó una señal auxiliar con forma de potencial (incremento γΦ(siguiente) − Φ(actual)) aplicada solo durante el entrenamiento; en pyramid07 se añadió un bonus de hasta un punto por episodio por progreso nuevo observado, también solo en entrenamiento. La selección del checkpoint final se hizo sobre 576 episodios de validación, maximizando la media menos la desviación poblacional, y se reservaron cuatro lanzamientos de test independientes.

## Capacidades

- Navegación y resolución de la tarea Pyramids en Unity: pulsar el interruptor, llegar a la pirámide y recoger el bloque dorado.
- Política de acciones discretas muestreada directamente, sin heurísticas de script.
- Evaluación determinista o estocástica según temperatura configurada en el muestreo.
- Integración con Unity ML-Agents y con el curso de Deep RL de Hugging Face.
- Ejecución en ONNX Runtime en CPU, sin necesidad de GPU.
- No es un modelo de lenguaje ni tiene capacidades de generación de texto, código, visión, tool calling, agentes multilingües ni pensamiento extendido.

## Casos de uso

- Investigación en aprendizaje por refuerzo: el checkpoint permite reproducir y comparar el rendimiento de PPO con y sin RND en Pyramids, con los ficheros de resultados y validación disponibles.
- Docencia en cursos de RL: se puede usar como referencia de solución en la unidad 5 del curso de Deep RL de Hugging Face y comparar con la demo web de Unity.
- Validación de pipelines de exportación ONNX: el fichero `Pyramids.onnx` sirve para probar la conversión de políticas ML-Agents a ONNX y su ejecución en CPU.
- Benchmarking de tuning de hiperparámetros: el historial de entrenamiento permite analizar el efecto de la temperatura, el learning rate y el descuento en la recompensa media.
- Pruebas de protocolos de evaluación: el modelo documenta un protocolo reproducible con semillas de lanzamiento, 256 inicios de episodio por semilla y métricas poblacionales de media y desviación.
- Demostración en Unity: la política puede cargarse en un entorno Unity ML-Agents local para visualizar el comportamiento del agente.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card son:

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | ML-Agents-Pyramids | mean_reward | 1,7793 ± 0,2076 | false |

El desglose por semilla de lanzamiento (256 episodios por semilla, 1.024 en total) es:

| Semilla | Episodios | Recompensa media | Desviacion poblacional | Minimo | Maximo |
|---|---:|---:|---:|---:|---:|
| 56197 | 256 | 1,7793 | 0,2040 | -1,000 | 1,984 |
| 63443 | 256 | 1,7822 | 0,2054 | -1,000 | 1,991 |
| 78607 | 256 | 1,7714 | 0,2128 | -1,000 | 1,942 |
| 91771 | 256 | 1,7843 | 0,2077 | -1,000 | 1,981 |
| Agregado | 1024 | 1,7793 | 0,2076 | -1,000 | 1,991 |

El agente alcanzó el bloque dorado en 1.020 de 1.024 episodios (99,61 %); los 4 restantes terminaron por timeout. El objetivo sugerido por el notebook del curso es 1,75 de recompensa media. La mediana de tiempo hasta la recompensa terminal en episodios exitosos fue de 190 decisiones.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime, sin necesidad de GPU (la evaluación se ejecutó en CPU).
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y no se especifica el número exacto de parámetros.
- GPU recomendadas: no aplica para inferencia; no se documentan requisitos de entrenamiento.
- Compatibilidad con GPU de consumo: irrelevante para la inferencia ONNX tal como se probó.
- Opciones de despliegue: ONNX Runtime (puerta de entrada documentada) y Unity ML-Agents para carga de la política en el entorno.
- Latencia y throughput: no disponibles; no se reportan tiempos de inferencia ni de episodio.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ppo-Pyramids (este) | Pyramids | No disponible | No aplica | mean_reward 1,7793 ± 0,2076 en 1.024 episodios | No disponible | ONNX y ML-Agents |
| Otros agentes del curso Deep RL de Hugging Face | Otros entornos (LunarLander, etc.) | No disponible | No aplica | No disponible | No disponible | Repositorios de la comunidad |
| Agentes ML-Agents de referencia de Unity | Diversos entornos | No disponible | No aplica | No disponible | No disponible | Repositorios de ML-Agents |

No hay modelos comparables con especificaciones publicadas en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial, atribución ni redistribución.
- Específico a un único entorno: la política está entrenada para Pyramids y no generaliza a otras tareas.
- Métrica no verificada: el resultado del model-index está marcado como `verified: false`; la propia model card indica que la resta de media menos desviación mostrada (1,5717) resulta de un cálculo manual, no de una comprobación independiente.
- Sesgos y reproducibilidad: nuevas ejecuciones pueden producir trayectorias y recompensas distintas aun con semillas nominales iguales, pues los episodios paralelos comparten proceso de Unity y la demo web tiene su propio flujo aleatorio.
- Detalles del protocolo: 789 observaciones de reinicio contenían recompensa no nula antes de cualquier acción; esos valores se registran aparte conforme a la convención del entrenador ML-Agents, lo que puede afectar comparaciones con otros entrenamientos.
- Señales de entrenamiento solo añadidas en fase de entrenamiento: el bonus de progreso de pyramid07 y la señal de potencial de pyramid05 no forman parte de las recompensas reportadas, pero pueden haber cambiado la estrategia aprendida.
- El repositorio figura con 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que la validación por parte de la comunidad es nula.
- No es un modelo de lenguaje: no se le pueden aplicar expectativas de generación de texto, multilingüismo ni tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Daniele-04/ppo-Pyramids
- Unidad 5 del curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
- Demo de Unity del entorno Pyramids: https://huggingface.co/spaces/unity/ML-Agents-Pyramids
- Comprobador de progreso del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py
- Política exportada ONNX: ./Pyramids.onnx
- Datos de test: ./results.json
- Validación: ./validation.json
- Historial de entrenamiento: ./training.json
- Script de señal de potencial: ./train_potential.py
- Script de bonus de progreso: ./train_progress.py
