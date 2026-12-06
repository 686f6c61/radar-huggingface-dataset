# Frenchwizz/FNAF-Night1-PPO

## Resumen

FNAF-Night1-PPO es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Stable-Baselines3. Lo desarrolla el usuario Frenchwizz y su objetivo es jugar de forma autónoma a un entorno personalizado de Five Nights at Freddy's, un videojuego de terror y gestión de recursos, implementado como entorno Gymnasium sobre una base web construida con Playwright y OpenCV. No se trata de un modelo de lenguaje, sino de una política neuronal convolucional que aprende a partir de fotogramas RGB.

El agente resuelve un problema concreto: tomar decisiones secuenciales bajo incertidumbre y con recursos limitados (energía) durante la primera noche del juego. A partir de observaciones visuales de 84x84x3 píxeles, selecciona entre 9 acciones discretas (esperar, puertas, luces, cambio de cámara y cámaras concretas). Según la model card, logra sobrevivir la Noche 1 hasta las 6:00 AM con una recompensa total de 174,0 en 741 pasos.

Es relevante como ejemplo práctico de entrenamiento de RL visual sobre entornos personalizados no estándar, un caso poco frecuente en el ecosistema de Hugging Face, donde predominan los modelos de lenguaje. El repositorio ocupa 0,1 GB, cuenta con 77 descargas y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política CNN (`CnnPolicy`) sobre PPO (Stable-Baselines3) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: fotograma RGB de 84x84x3) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | no disponible (artefacto de Stable-Baselines3, típicamente `.zip`) |

## Arquitectura y entrenamiento

El agente emplea PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidades para limitar actualizaciones destructivas, implementado en Stable-Baselines3. La política es una `CnnPolicy`, es decir, una red convolucional que procesa directamente los fotogramas RGB de 84x84x3 generados por el entorno y produce una distribución sobre 9 acciones discretas. El espacio de acciones incluye esperar/conservar energía, puerta y luz izquierda, puerta y luz derecha, cambio de cámara y las cámaras CAM 2B, CAM 4B y CAM 1A.

El entorno es personalizado: se construye sobre una versión web del juego mediante Playwright para la interacción y OpenCV para el procesamiento de la imagen. No se especifican en la información disponible el número de pasos de entrenamiento, la composición del dataset (generado por interacción), ni si se aplicaron técnicas adicionales como recompensas conformadas o currículo. Tampoco se detalla la configuración de hiperparámetros de PPO.

## Capacidades

- Control visual end-to-end: decide acciones directamente a partir de píxeles, sin extractores de características manuales.
- Gestión de recursos: aprende a equilibrar el uso de puertas, luces y cámaras con el consumo de energía.
- Navegación por cámaras: selecciona entre varias vistas de cámara (CAM 2B, CAM 4B, CAM 1A) y el cambio de cámara.
- Supervivencia secuencial: mantiene una política estable durante episodios de cientos de pasos (741 pasos en la evaluación reportada).
- No soporta tool calling, function calling, agentes multi-paso genéricos, capacidades multilingües ni modos de razonamiento tipo thinking; es un agente específico de una tarea.
- No dispone de visión general ni audio: solo procesa fotogramas del entorno concreto.

## Casos de uso

- Investigación en RL visual: servir como referencia reproducible de entrenamiento PPO con `CnnPolicy` sobre entornos no estándar, útil para comparar estabilidad y curvas de aprendizaje.
- Docencia y divulgación: ejemplo didáctico de cómo envolver un juego web con Playwright y OpenCV para convertirlo en un entorno Gymnasium y entrenar un agente.
- Pruebas de robustez de PPO: analizar el comportamiento del algoritmo ante observaciones visuales ruidosas y recompensas escasas en episodios largos.
- Benchmarking de entornos personalizados: usar el agente como línea base para medir mejoras de nuevas variantes del entorno o de algoritmos alternativos (A2C, DQN, SAC discreto).
- Automatización de pruebas de juego: el agente puede emplearse para generar trayectorias de juego y detectar fallos de implementación en la versión web del entorno.
- Estudio de gestión de recursos bajo incertidumbre: el equilibrio energía-riesgo del juego es un banco de pruebas para políticas con restricciones de recursos.

## Benchmarks y rendimiento

La información disponible solo reporta el resultado de evaluación del propio agente:

| Metrica | Valor |
|---|---|
| Noche completada | Noche 1 hasta las 6:00 AM |
| Recompensa total | 174,0 |
| Pasos del episodio | 741 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros agentes sobre el mismo entorno.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; una política CNN sobre 84x84x3 requiere típicamente menos de 1 GB, aunque no se dispone de una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no se requieren A100 ni H100.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060 o superiores; también puede ejecutarse en CPU para inferencia.
- Opciones de despliegue: carga mediante Stable-Baselines3 (`PPO.load`) en Python; no aplica vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del coste de renderizado del entorno web con Playwright, que probablemente domina el tiempo por paso.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se identifican otros agentes PPO entrenados sobre entornos de Five Nights at Freddy's ni alternativas directamente comparables en parámetros, contexto o licencia.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la Noche 1 del entorno concreto; no generaliza a otras noches, variantes del juego ni tareas distintas.
- Dependencia del entorno: requiere la implementación web concreta con Playwright y OpenCV; cambios en la interfaz o en el renderizado pueden invalidar la política.
- Licencia no disponible: no se declara licencia, lo que impide asumir permisos de uso comercial o redistribución.
- Sin datos de entrenamiento: se desconocen hiperparámetros, número de pasos y semillas, lo que dificulta la reproducibilidad.
- Riesgo de sobreajuste al entorno: el resultado de 174,0 de recompensa en 741 pasos corresponde a una única evaluación reportada; no hay evidencia de robustez estadística.
- Sin soporte multilingüe ni de texto: no es adecuado para tareas de generación de lenguaje, razonamiento simbólico o visión general.
- Posibles sesgos: al ser un agente de RL, puede explotar particularidades del entorno (reward hacking) en lugar de aprender la estrategia prevista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Frenchwizz/FNAF-Night1-PPO
- Stable-Baselines3: https://github.com/DLR-RM/stable-baselines3
- Gymnasium: https://gymnasium.farama.org/
- Playwright: https://playwright.dev/
- OpenCV: https://opencv.org/
