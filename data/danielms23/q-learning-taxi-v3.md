# Danielms23/q-learning-taxi-v3

## Resumen

`Danielms23/q-learning-taxi-v3` es una política entrenada mediante Q-Learning tabular para el entorno `Taxi-v4` de Gymnasium. No se trata de un modelo de lenguaje ni de una red neuronal profunda: es una tabla Q serializada (fichero `q-learning.pkl`) que asigna valores de acción a pares estado-acción del entorno Taxi, un problema clásico de reinforcement learning con 500 estados discretos y 6 acciones posibles. El autor es Danielms23 y el repositorio se publicó en noviembre de 2026.

El modelo resuelve la tarea de recoger y dejar pasajeros en una cuadrícula de 5x5 con cuatro ubicaciones de recogida y entrega. Su relevancia es fundamentalmente didáctica y de referencia: sirve como ejemplo reproducible de un agente Q-Learning entrenado y empaquetado en formato Hugging Face Hub, útil para comparar implementaciones, validar pipelines de RL o como baseline en experimentos docentes.

El tamaño del repositorio es de 0,0 GB (el artefacto principal es una tabla Q de dimensiones reducidas), no dispone de licencia declarada ni de idiomas especificados, y no se han publicado detalles sobre hiperparámetros de entrenamiento más allá del resultado declarado de recompensa media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Q-Learning tabular (tabla de valores estado-acción, sin red neuronal) |
| Parametros totales | no disponible (tabla Q de 500 estados x 6 acciones en Taxi-v4) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entorno de un solo paso con estado discreto) |
| Tipos de cuantizacion | no aplica (pesos discretos en tabla, sin cuantización) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | `q-learning.pkl` (pickle de Python cargado vía `load_from_hub`) |

## Arquitectura y entrenamiento

La arquitectura es Q-Learning clásico, un método de diferencia temporal off-policy que aprende una función de valor-acción Q(s, a) mediante actualizaciones de Bellman. En `Taxi-v4` el espacio de estados es discreto y finito (500 estados), por lo que la tabla Q es perfectamente representable sin aproximación funcional. El agente selecciona acciones según una política derivada de la tabla (típicamente epsilon-greedy durante el entrenamiento y greedy en evaluación).

La model card no documenta el número de episodios de entrenamiento, la tasa de aprendizaje, el factor de descuento, la política de exploración ni la composición del dataset (el propio entorno genera las transiciones). Tampoco se indica si se aplicó algún tipo de decaimiento de epsilon o reinicio. El artefacto se distribuye como pickle y se carga con la utilidad `load_from_hub` del ecosistema de Hugging Face, esperando un diccionario con al menos las claves `env_id` y la tabla Q.

## Capacidades

- Resolución del entorno `Taxi-v4` de Gymnasium: recogida y entrega de pasajeros en una cuadrícula 5x5.
- Política greedy derivada de la tabla Q para seleccionar acciones en cada estado discreto.
- Carga directa desde el Hub mediante `load_from_hub(repo_id=..., filename="q-learning.pkl")`.
- Compatible con el bucle estándar de Gymnasium (`env = gym.make(model["env_id"])`).
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento en lenguaje natural.
- No tiene capacidades multilingües, de visión, audio ni modo thinking.
- Sirve como baseline reproducible para comparar variantes de Q-Learning o de otros algoritmos tabulares.

## Casos de uso

- Docencia de reinforcement learning: usar el agente como ejemplo funcional de Q-Learning tabular en un entorno con espacio de estados finito, permitiendo a los estudiantes inspeccionar la tabla Q y entender la convergencia.
- Baseline en experimentos comparativos: servir de referencia de rendimiento (recompensa media 7,56) frente a variantes como SARSA, Double Q-Learning o aproximaciones con redes neuronales en `Taxi-v4`.
- Validación de pipelines de RL: comprobar que un sistema de entrenamiento, evaluación y serialización de agentes funciona de extremo a extremo con un artefacto pequeño y cargable desde el Hub.
- Pruebas de integración en bibliotecas: verificar la compatibilidad de utilidades como `load_from_hub` y el bucle de Gymnasium en distintas versiones del ecosistema.
- Demostraciones de entornos discretos: ilustrar en charlas o tutoriales cómo un agente aprende una política óptima en un MDP pequeño sin necesidad de GPU.
- Reproducibilidad de resultados: permitir a terceros cargar la política exacta y replicar la evaluación declarada sobre `Taxi-v4` para auditar el resultado.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| reinforcement-learning | Taxi-v4 | mean_reward | 7,56 +/- 2,71 |

No se han publicado otros resultados de benchmarks en la informacion disponible. No se dispone de comparación con políticas óptimas de referencia ni con otras implementaciones en el mismo entorno.

## Requisitos de hardware

- VRAM: no aplica; la tabla Q cabe holgadamente en memoria RAM (kilobytes).
- GPU recomendadas: ninguna; la inferencia es una búsqueda en tabla y se ejecuta en CPU.
- Cabe en cualquier equipo consumer, incluidos portátiles de gama baja y entornos embebidos.
- Despliegue: Python con `gymnasium` y `huggingface_hub`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: despreciable (lookup en diccionario o array); el throughput está limitado por el bucle del entorno, no por el modelo.

## Comparativa con modelos similares

| Modelo | Algoritmo | Entorno | Contexto / espacio de estados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Danielms23/q-learning-taxi-v3 | Q-Learning tabular | Taxi-v4 | 500 estados discretos | no disponible | Hugging Face Hub |
| Agente Q-Learning de referencia (deep-rl-class) | Q-Learning tabular | Taxi-v3 | 500 estados discretos | según repositorio | Hugging Face Hub |
| Política óptima Taxi-v4 | Programación dinámica / value iteration | Taxi-v4 | 500 estados discretos | no aplica | Implementación propia |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada para una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo funciona en `Taxi-v4`; no es transferible a otros entornos ni tareas.
- La recompensa media declarada (7,56 +/- 2,71) no está verificada y presenta una desviación típica alta, lo que sugiere variabilidad considerable entre episodios.
- No se documentan hiperparámetros ni semillas, lo que dificulta la reproducibilidad exacta del entrenamiento.
- La licencia no está declarada: no se puede asumir uso comercial sin consultar al autor.
- El formato pickle puede implicar riesgos de seguridad al cargar artefactos de origen no verificado; se recomienda inspeccionar el fichero antes de deserializarlo.
- No procesa lenguaje natural, por lo que no aplican sesgos lingüísticos, pero la política puede reflejar sesgos del proceso de exploración (por ejemplo, rutas subóptimas en estados poco visitados).
- No apto para producción en tareas reales de decisión más allá del entorno de juguete para el que fue entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Danielms23/q-learning-taxi-v3
- Entorno Taxi-v4 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Documentación de `load_from_hub`: https://huggingface.co/docs/huggingface_hub
- Repositorio de referencia deep-rl-class (agentes Q-Learning en el Hub): https://github.com/huggingface/deep-rl-class
