# loic-mmt/poca-SoccerTwos

## Resumen

poca-SoccerTwos es una política entrenada con MA-POCA (Multi-Agent POsthumous Credit Assignment) mediante aprendizaje por refuerzo profundo y self-play en el entorno SoccerTwos de Unity ML-Agents. Lo publica el usuario de Hugging Face loic-mmt como resultado de un ejercicio del curso de deep reinforcement learning de Hugging Face, en el que dos equipos de dos agentes aprenden a jugar al fútbol de forma competitiva.

El repositorio contiene un único fichero de política exportado a ONNX (`SoccerTwos.onnx`) junto con eventos de TensorBoard que registran la recompensa de equipo y el Elo durante el entrenamiento. No es un modelo de lenguaje ni un sistema multimodal: es un artefacto de inferencia para un entorno de simulación Unity concreto, con observaciones y acciones específicas de SoccerTwos.

Su interés es fundamentalmente didáctico y de investigación en sistemas multiagente: ilustra cómo MA-POCA reparte la recompensa de equipo entre agentes individuales sin necesidad de recompensas locales, un problema clásico del aprendizaje cooperativo. El entrenamiento se detuvo tras 3.531.258 pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronales de ML-Agents (red de actores y críticos de PPO con asignación de crédito MA-POCA); arquitectura interna no detallada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (agente de refuerzo basado en observaciones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SoccerTwos.onnx`); eventos en TensorBoard |

## Arquitectura y entrenamiento

El modelo implementa una política para los agentes de SoccerTwos, entrenada con el algoritmo MA-POCA disponible en Unity ML-Agents. MA-POCA extiende PPO añadiendo una función de asignación de crédito que estima la contribución de cada agente a la recompensa compartida del equipo; esto permite entrenar agentes cooperativos cuando la señal de recompensa es global y no individual. El entrenamiento se realizó en modo self-play: los dos equipos se enfrentan entre sí mientras evolucionan sus políticas, lo que da lugar a un currículo competitivo implícito.

El autor indica un total de 3.531.258 pasos de entrenamiento y adjunta los eventos de TensorBoard con la recompensa de equipo y la puntuación Elo, que sirven para monitorizar la mejora y la estabilidad del self-play. No se publican detalles sobre tamaños de capa, hiperparámetros, composición de datos ni técnicas adicionales como decodificación especulativa o atención lineal. No hay información sobre procesos de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Control de agentes en el entorno Unity SoccerTwos mediante inferencia de la política ONNX.
- Juego cooperativo 2 contra 2 con asignación de crédito compartida aprendida por MA-POCA.
- Ejecución de inferencia en Unity ML-Agents y en runtime ONNX.
- Compatible con el flujo de entrada y salida de observaciones y acciones definido por el entorno SoccerTwos.
- Registro del entrenamiento mediante eventos de TensorBoard (recompensa de equipo y Elo).
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling, agentes conversacionales ni capacidades multilingües.

## Casos de uso

- Reproducción didáctica del ejercicio de la unidad 7 del curso de deep RL de Hugging Face: cargar `SoccerTwos.onnx` en el entorno SoccerTwos y observar el comportamiento de los agentes durante episodios de 2 contra 2.
- Experimentos de self-play y aprendizaje multiagente: usar la política como línea base frente a nuevas variantes de MA-POCA o PPO en entornos Unity.
- Evaluación de asignación de crédito: comparar el reparto de responsabilidad entre agentes frente a enfoques que solo usan recompensas individuales.
- Análisis de curvas de aprendizaje: los eventos de TensorBoard permiten estudiar la evolución de la recompensa de equipo y del Elo a lo largo de los 3,5 millones de pasos.
- Docencia en cursos de refuerzo: ejemplo de exportación a ONNX de una política ML-Agents y despliegue en un espacio de Unity.
- Demostración en entornos de simulación: integrar la política en una demo interactiva de fútbol 2 contra 2 mediante el flujo de ML-Agents.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente el número de pasos de entrenamiento (3.531.258) y los eventos de TensorBoard con recompensa de equipo y Elo, sin valores numéricos concretos ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser una política pequeña de ML-Agents, la inferencia en CPU suele ser suficiente, aunque no se han publicado cifras.
- GPU recomendadas: no disponible; no se especifica ningún requisito de GPU.
- GPU de consumo: no confrontada por el autor; el tamaño del repositorio (0,0 GB) indica un artefacto ligero, pero no se confirma compatibilidad con modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: inferencia ONNX en Unity ML-Agents o en un runtime ONNX compatible; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos (loic-mmt) | Política MA-POCA | SoccerTwos (Unity) | ONNX | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ML-Agents del curso | Política PPO/MA-POCA | SoccerTwos (Unity) | ONNX | no disponible | Repositorios de participantes y espacios de Unity |
| Políticas PPO estándar en ML-Agents | Política PPO | Varios entornos Unity | ONNX / NN de Unity | según Unity ML-Agents | Documentación y ejemplos de ML-Agents |

No hay datos públicos de rendimiento comparativo entre estas políticas en la información disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni conversación, y no soporta capacidades multilingües.
- La licencia no está indicada; para uso comercial debe consultarse con el autor antes de reutilizar el artefacto.
- Está acoplado al entorno SoccerTwos: las observaciones y acciones de la política no son transferibles a otros entornos sin reentrenamiento.
- No se han publicado métricas de rendimiento independientes; el único indicador es el número de pasos de entrenamiento y los eventos de TensorBoard.
- El comportamiento puede ser inestable por la naturaleza del self-play; no se documenta la variabilidad entre semillas ni la robustez de la política final.
- Sesgos y riesgos de alucinación no aplican de forma directa, pero sí existe el riesgo típico de políticas sobreajustadas al oponente de self-play y con poca generalización frente a políticas externas.
- El repositorio no incluye scripts de entrenamiento, configuración ni documentación sobre hiperparámetros, lo que dificulta la reproducción exacta.
- El aviso de la model card está redactado en francés y no aporta detalles técnicos adicionales sobre la arquitectura ni las métricas.

## Enlaces

- Hugging Face: https://huggingface.co/loic-mmt/poca-SoccerTwos
- Ejercicio del curso: https://huggingface.co/learn/deep-rl-course/en/unit7/hands-on
- Demo Unity: https://huggingface.co/spaces/unity/ML-Agents-SoccerTwos
