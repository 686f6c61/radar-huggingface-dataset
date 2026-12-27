# nailab3051181/q-learning-Taxi-v3

## Resumen

`nailab3051181/q-learning-Taxi-v3` es un agente de aprendizaje por refuerzo tabular entrenado con el algoritmo Q-learning clásico sobre el entorno Taxi-v3 de Gymnasium. Lo publica el usuario `nailab3051181` como entregable de la Unidad 2 del curso de Deep Reinforcement Learning de Hugging Face. No es un modelo de lenguajes ni una red neuronal profunda: los "pesos" son una Q-table serializada en el archivo `q-learning.pkl` dentro del repositorio.

El problema que resuelve es el de control secuencial en un entorno discreto (recoger y dejar pasajeros en una cuadrícula de 5x5 con 500 estados y 6 acciones). Su relevancia es formativa y de referencia: sirve como implementación mínima verificable de Q-learning tabular, con métricas reproducibles declaradas por el autor, y como punto de partida para comparar contra variantes más avanzadas (DQN, Double DQN, políticas con redes neuronales) en el mismo entorno.

El repositorio ocupa 0.0 GB, no registra descargas ni likes y la evaluación declarada alcanza una recompensa media de 7.69 +/- 2.87 en 100 episodios, por encima del umbral de aprobación de 4.5 establecido por el curso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Q-learning tabular (Q-table sobre 500 estados discretos x 6 acciones); sin red neuronal |
| Parámetros totales | No disponible en términos de parámetros entrenables; la Q-table contiene 3000 entradas (500 estados x 6 acciones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el estado es una observación discreta de Taxi-v3, sin ventana de contexto |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Q-table serializada en Pickle (`q-learning.pkl`) |

## Arquitectura y entrenamiento

El modelo implementa Q-learning tabular, un método de control off-policy sin modelo. Mantiene una tabla Q(s, a) que estima el retorno esperado de cada acción en cada estado y la actualiza con la regla de Bellman usando la recompensa observada y el máximo valor de la siguiente observación. El entorno Taxi-v3 es totalmente observable y determinista, con 500 estados discretos y 6 acciones, de modo que la tabla Q es suficiente y no requiere aproximación funcional.

El entrenamiento se realizó en el marco del curso de Deep Reinforcement Learning de Hugging Face (Unidad 2). La model card no detalla el número de episodios de entrenamiento, la política de exploración (epsilon-greedy u otra), la tasa de aprendizaje, el factor de descuento ni la composición del dataset (en aprendizaje por refuerzo no hay dataset supervisado; el agente interactúa con el simulador). No se menciona RLHF, DPO ni ningún proceso de ajuste por preferencias, que no aplican a este tipo de modelo.

## Capacidades

- Control de políticas discretas en el entorno Taxi-v3: dada una observación discreta, devuelve la acción con mayor valor Q aprendido.
- Resolución del ciclo completo de recogida y entrega de pasajeros en la cuadrícula 5x5 de Taxi-v3.
- Despliegue reproducible mediante carga de la Q-table en Pickle y consulta directa.
- Inferencia sin GPU y con coste computacional despreciable.
- No soporta generación de texto, razonamiento lingüístico, código, matemáticas, visión, audio ni tool calling.
- No soporta agentes conversacionales, multi-step reasoning con cadenas de lenguaje ni capacidades multilingües.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Docencia de aprendizaje por refuerzo: asignatura o curso introductorio donde el alumnado carga la Q-table y ejecuta rollouts para visualizar la política aprendida y compararla con implementaciones propias.
- Verificación de pipelines de evaluación en entornos discretos: usar este agente como línea base funcional en tests de integración de infraestructuras de RL (por ejemplo, scripts que entrenan, guardan y recargan políticas) antes de escalar a modelos con redes neuronales.
- Desarrollo de tutoriales reproducibles: sirve como referencia mínima para explicar política epsilon-greedy, actualización de Bellman y métrica media-desviación estándar.
- Comparación de algoritmos en Taxi-v3: línea base para contrastar Q-learning frente a DQN o Double DQN mediante el mismo protocolo de 100 episodios y la recompensa media como métrica.
- Validación de entornos Gymnasium: agente cuya evaluación es rápida (100 episodios sin moderación de tiempos) y permite comprobar versiones de Taxi-v3 tras cambios de dependencias.
- Pruebas de reproducibilidad de artefactos en Hugging Face: comprobar el flujo de carga de un repositorio de tipo `reinforcement-learning` y su integración con las herramientas del ecosistema (huggingface_hub, evaluación con model-index).
- Prototipado educativo de planificación en entornos discretos: punto de partida para entornos propios con espacio de estados tabulable, tal como interfaces de menú o rejillas pequeñas.

## Benchmarks y rendimiento

| Métrica | Resultado (autor) | Verificado |
|---|---|---|
| Entorno | Taxi-v3 | - |
| Episodios de evaluación | 100 | - |
| Recompensa media | 7.69 | No |
| Desviación estándar | 2.87 | No |
| Media menos desviación estándar | 4.82 | - |
| Umbral exigido (media - std) | 4.5 | - |
| Estado | PASS | - |

No se han publicado otros resultados de benchmarks en la información disponible; los valores proceden de la model card y del bloque model-index declarado por el autor, sin verificación externa (`verified: false`).

## Requisitos de hardware

- VRAM estimada: 0 GB; el agente es una tabla Q en memoria CPU con 3000 entradas.
- GPU recomendadas: no aplica; es un método tabular y no requiere acelerador.
- Cabe en cualquier hardware, desde CPU monocore hasta Raspberry Pi; no hay restricción de GPU de consumo.
- Opciones de despliegue: carga directa del archivo `q-learning.pkl` con Python y Pickle. No soporta vLLM, llama.cpp, Ollama, TGI ni ningún framework de inferencia de modelos de lenguaje.
- Latencia y throughput: no disponibles; la consulta a la tabla es O(1) por paso. La model card no reporta tiempos de inferencia ni de entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `nailab3051181/q-learning-Taxi-v3` | Q-learning tabular | Taxi-v3 | 7.69 +/- 2.87 (100 episodios) | MIT | Hugging Face |
| Otros agentes de Q-learning de la misma unidad del curso | Q-learning tabular | Taxi-v3 | No disponible | Variable | Hugging Face |
| DQN / Double DQN en Taxi-v3 | Red neuronal profunda | Taxi-v3 | No disponible | Variable | Repositorios públicos de RL |

No se dispone de una comparativa numérica con alternativas concretas en la información facilitada; cualquier comparación exigiría reproducir la evaluación con el mismo protocolo de 100 episodios.

## Limitaciones y advertencias

- Sesgos y comportamiento frágil: la Q-table se ha entrenado solo sobre Taxi-v3 y no generaliza a ningún otro entorno ni a variantes con cambios en recompensas o transiciones.
- Riesgo de artefactos en Pickle: cargar `q-learning.pkl` implica ejecución de código en deserialización; solo debe hacerse desde fuentes confiables y con las precauciones habituales de seguridad.
- Limitaciones de idioma: no aplica por ser un modelo de refuerzo; no hay capacidades lingüísticas.
- Licencia MIT: permite uso comercial y modificación con atribución y aviso de licencia; no se aprecian restricciones adicionales.
- Métricas no verificadas: la recompensa media y su desviación provienen del autor y no han sido validadas por un revisor independiente.
- Ausencia de documentación de hiperparámetros: no se publican episodios de entrenamiento, tasa de aprendizaje ni factor de descuento, lo que limita la reproducibilidad exacta del entrenamiento.
- Uso en producción: no debe integrarse en sistemas que requieran visión general, lenguaje natural ni control continuo; su ámbito es estrictamente el tabular discreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nailab3051181/q-learning-Taxi-v3
- Curso de Deep Reinforcement Learning de Hugging Face: https://huggingface.co/deep-rl-course/unit0/introduction
- Documentación del entorno Taxi-v3 (Gymnasium): https://gymnasium.farama.org/environments/toy_text/taxi/
- Referencia de Q-learning (Watkins y Dayan, 1992): no disponible en la información proporcionada.
