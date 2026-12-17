# alexhegit/microduck-roller-sprint

## Resumen

`alexhegit/microduck-roller-sprint` es una política de control para el robot caminante Microduck, presentada por el autor `alexhegit` como participación en el evento `roller-sprint-2m` de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es un controlador neuronal que recibe 61 observaciones del entorno y emite 14 objetivos de posición articular a 50 Hz, entrenado con PPO sobre MuJoCo mediante el framework `microduck_rl_unilab`.

El modelo se distribuye en formato ONNX bajo licencia Apache 2.0 y está orientado a robótica de locomoción. Su relevancia es acotada: se trata de una resubmission de una política `roller_v4` entrenada en una GPU AMD con ROCm, con un tiempo local reportado de 1,985 s y una tasa de éxito de 5/5 en el evento. El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

Al no ser un modelo fundacional, no dispone de arquitectura de transformer, ventana de contexto, capacidades multilingües ni benchmarks estándar de NLP. La ficha refleja esa naturaleza y marca como "no disponible" todo dato no publicado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (detalles de red no disponibles); entrenada con PPO |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 61 observaciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política es un controlador entrenado mediante aprendizaje por refuerzo con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, usando el framework `microduck_rl_unilab` del proyecto rocPAI-Forge. La interfaz es fija: 61 observaciones de entrada y 14 objetivos de posición articular de salida, ejecutados a 50 Hz. El entrenamiento se realizó en una GPU AMD con ROCm, según indica la model card.

La model card no detalla el número de capas, el tamaño de las capas ocultas, el número de parámetros, la composición del dataset de entrenamiento ni el número de pasos de optimización. Tampoco se especifica si hubo técnicas adicionales como domain randomization, currículo de tareas o recompensas auxiliares. La etiqueta `microduck-policy` y el evento `roller-sprint-2m` sugieren una tarea de locomoción tipo sprint sobre ruedas o rodillos, pero no se aportan más detalles técnicos.

## Capacidades

- Control de locomoción para el robot caminante Microduck en la tarea `roller-sprint-2m`.
- Generación de 14 objetivos de posición articular a 50 Hz a partir de 61 observaciones.
- Ejecución en formato ONNX, apto para inferencia en entornos de simulación y, potencialmente, en hardware embebido.
- Tasa de éxito reportada de 5/5 en el evento, con tiempo local de 1,985 s.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Simulación de locomoción en MuJoCo: la política puede cargarse en el simulador para reproducir la tarea `roller-sprint-2m` y evaluar el comportamiento del robot antes de transferirlo a hardware real.
- Participación en la Microduck Arena: el modelo está pensado para ser enviado al espacio de Pollen Robotics y competir en el evento, sirviendo como referencia de resubmission con resultados verificables.
- Investigación en aprendizaje por refuerzo para robótica: sirve como ejemplo reproducible de entrenamiento PPO con ROCm y ONNX, útil para comparar pipelines de entrenamiento en GPU AMD frente a CUDA.
- Control en tiempo real de robots de bajo coste: al ser una política ONNX ligera (repo de 0,0 GB), puede integrarse en pipelines de inferencia embebida a 50 Hz.
- Desarrollo de controladores de locomoción con ruedas: la tarea `roller-sprint` sugiere un escenario de desplazamiento rápido que puede reutilizarse como base para otras políticas de la misma familia.
- Evaluación de robustez y transferencia sim-to-real: el modelo puede usarse como punto de partida para estudiar la brecha entre simulación y hardware en robots caminantes pequeños.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo local en el evento | 1,985 s |
| Tasa de éxito | 5/5 |
| Evento | roller-sprint-2m (Microduck Arena) |
| Frecuencia de control | 50 Hz |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo de tamaño reducido, pero no se especifica.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU AMD con ROCm, sin modelo concreto indicado.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el único dato temporal es el tiempo local de 1,985 s en el evento.

## Comparativa con modelos similares

No se dispone de información sobre otras políticas de la misma familia `microduck-policy` ni sobre resultados de modelos competidores en el evento `roller-sprint-2m`. La comparativa no está disponible.

## Limitaciones y advertencias

- Modelo de robótica, no de lenguaje: no debe evaluarse con benchmarks de NLP ni usarse para tareas de texto.
- No se documentan sesgos, pero al ser una política entrenada en simulación, puede presentar brecha sim-to-real no cuantificada.
- Riesgo de alucinación no aplica; el riesgo relevante es de fallo de control o inestabilidad fuera de la distribución de entrenamiento.
- No se especifican limitaciones de contexto ni de idioma porque no aplican.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantía; conviene revisar las condiciones del evento y del robot Microduck.
- La model card es mínima y no aporta detalles de arquitectura, dataset ni parámetros, lo que dificulta la reproducibilidad.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de uso o validación independiente.
- La fecha de creación (2026-12-03) y actualización (2026-12-09) son posteriores a la fecha habitual de consulta; conviene verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-roller-sprint
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab
