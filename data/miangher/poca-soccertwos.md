# miangher/poca-SoccerTwos

## Resumen

poca-SoccerTwos es una política de aprendizaje por refuerzo entrenada con el algoritmo MA-POCA (Multi-Agent POsthumous Credit Assignment) de Unity ML-Agents sobre el entorno SoccerTwos, un simulador de fútbol 2 contra 2 con agentes cooperativos y competitivos. Lo desarrolla Miguel Angel Hernandez Martinez (miangher) como práctica de la unidad 7 del curso de deep reinforcement learning de Hugging Face, con entrenamiento y evaluación automatizados localmente mediante asistencia de OpenAI Codex. Los pesos se entrenaron desde cero.

El modelo no es un modelo de lenguaje ni una red neuronal generativa: es un archivo ONNX de una política de control que mapea observaciones del simulador a acciones discretas de movimiento y patada. Su relevancia es educativa y de investigación en sistemas multiagente, ya que ilustra el uso de autojuego y de asignación de crédito post-mortem para entornos con recompensa colectiva compartida.

El entrenamiento se detuvo tras 361.722 pasos y la evaluación sobre 30 episodios arroja una recompensa media de -0,1465 con una desviación estándar poblacional de 0,5314, lo que indica una política todavía muy lejos de un comportamiento competitivo consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para RL multiagente (MA-POCA, Unity ML-Agents); topología de capas no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (política de control por episodio, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX sin cuantizar documentada |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | ONNX (exportado con Unity ML-Agents 1.1.0 y evaluado con ONNX Runtime) |

## Arquitectura y entrenamiento

La política se entrena con MA-POCA, un algoritmo de aprendizaje por refuerzo multiagente de Unity ML-Agents diseñado para entornos cooperativos donde varios agentes comparten recompensa. MA-POCA combina PPO con una red de asignación de crédito post-mortem (critic network con atención sobre las trayectorias de los agentes) que permite atribuir contribuciones individuales dentro de un equipo. El entrenamiento emplea autojuego: la misma política controla a los dos equipos, de modo que la señal de recompensa es la recompensa colectiva del equipo 0 registrada una vez por partido.

No se dispone de información sobre el número de tokens (no aplica), la composición del dataset (el entorno SoccerTwos actúa como generador de experiencias) ni sobre el uso de RLHF o DPO. La innovación técnica relevante es el propio MA-POCA con autojuego aplicado a un simulador de fútbol 2v2, junto con la exportación a ONNX para inferencia con ONNX Runtime en el simulador oficial del curso. La evaluación se realizó con acciones estocásticas sobre 30 episodios, y el archivo `eval.json` del repositorio contiene los retornos individuales y la suma SHA-256 de los pesos.

## Capacidades

- Control de agentes en el entorno SoccerTwos de Unity ML-Agents (fútbol 2 contra 2).
- Coordinación multiagente cooperativa mediante recompensa colectiva compartida.
- Política entrenada con autojuego, apta para enfrentarse a sí misma.
- Inferencia en ONNX Runtime con acciones estocásticas.
- Exportación compatible con Unity ML-Agents 1.1.0.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, function calling ni capacidades multilingües.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Docencia en aprendizaje por refuerzo multiagente: el modelo sirve como ejemplo reproducible de la unidad 7 del curso de deep RL de Hugging Face, permitiendo a estudiantes inspeccionar una política MA-POCA entrenada con autojuego y comparar su recompensa media con la de sus propias ejecuciones.
- Investigación sobre asignación de crédito multiagente: al ser un artefacto ONNX pequeño y de código abierto en su publicación, se puede cargar en scripts de evaluación para estudiar cómo MA-POCA reparte la contribución entre agentes en un entorno con recompensa compartida.
- Evaluación de políticas en simuladores Unity: el archivo ONNX se integra directamente en el simulador oficial del curso mediante ONNX Runtime, lo que permite reproducir los 30 episodios de evaluación y verificar la suma SHA-256 de los pesos.
- Línea base para experimentos de autojuego: su recompensa media de -0,1465 +/- 0,5314 tras 361.722 pasos sirve como referencia para medir si variantes con más pasos, otras semillas o ajustes de hiperparámetros mejoran el rendimiento en SoccerTwos.
- Pruebas de integración de pipelines ML-Agents: el flujo completo (entrenamiento local, exportación a ONNX con ML-Agents 1.1.0, evaluación con ONNX Runtime y registro de métricas en `eval.json`) puede reutilizarse como plantilla para automatizar otros entornos de ML-Agents.
- Estudio de estabilidad y varianza en RL: la desviación estándar poblacional de 0,5314 frente a una media de -0,1465 documenta un caso concreto de alta varianza entre episodios, útil para discutir técnicas de evaluación y número mínimo de episodios.

## Benchmarks y rendimiento

| Modelo | Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|---|
| poca-SoccerTwos | Reinforcement Learning | ML-Agents-SoccerTwos | Mean reward | -0,1465 +/- 0,5314 | No |

Los datos anteriores son los declarados por el autor en el model-index de la model card. La evaluación se realizó sobre 30 episodios tras 361.722 pasos de entrenamiento, con acciones estocásticas y midiendo la recompensa colectiva del equipo 0, una observación por partido, frente a la misma política. El autor indica que los resultados corresponden a esa ejecución y pueden variar con otras semillas. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el artefacto es un ONNX de una política de control, por lo que la huella de memoria es muy reducida en comparación con modelos de lenguaje.
- GPU recomendadas: no disponible; al evaluarse con ONNX Runtime, puede ejecutarse en CPU o en GPU genérica compatible con ONNX Runtime.
- Compatibilidad con GPU de consumo: no disponible de forma explícita, pero por la naturaleza del artefacto (política de RL exportada a ONNX) es esperable que quepa en cualquier GPU de consumo e incluso en CPU.
- Opciones de despliegue: ONNX Runtime (método documentado por el autor) y Unity ML-Agents 1.1.0 para el simulador. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia contextual, el propio entorno SoccerTwos de Unity ML-Agents se distribuye con políticas de ejemplo entrenadas con algoritmos como PPO y MA-POCA, pero no se han facilitado métricas de esos modelos para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poca-SoccerTwos | No disponible | No aplica | Mean reward -0,1465 +/- 0,5314 (30 episodios) | No disponible | Hugging Face (miangher/poca-SoccerTwos) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Rendimiento limitado: la recompensa media es negativa (-0,1465) y la desviación estándar (0,5314) es mayor que la media en valor absoluto, lo que indica una política inestable y no consolidada tras 361.722 pasos.
- Alta varianza entre semillas: el autor advierte explícitamente de que los resultados pueden variar con otras semillas; la evaluación se hizo con acciones estocásticas sobre solo 30 episodios.
- Métrica restringida: se mide únicamente la recompensa colectiva del equipo 0 frente a la misma política, no el rendimiento frente a oponentes externos ni la posición en una clasificación.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial y la redistribución no están autorizados de forma explícita.
- Alcance educativo: el modelo está pensado para el simulador SoccerTwos del curso; no se incluyen los recursos del entorno y no es transferible a otras tareas sin reentrenamiento.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de lenguaje.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Caveat para producción: no debe desplegarse en entornos reales de control sin un reentrenamiento y una evaluación exhaustiva; su uso previsto es docente y de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/poca-SoccerTwos
- Perfil de Hugging Face del autor: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de deep reinforcement learning de Hugging Face (unidad 7): https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
