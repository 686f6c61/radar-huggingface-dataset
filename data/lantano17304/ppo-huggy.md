# lantano17304/ppo-Huggy

## Resumen

`lantano17304/ppo-Huggy` es un agente entrenado con el algoritmo PPO (Proximal Policy Optimization) dentro del entorno Huggy de Unity ML-Agents. No es un modelo de lenguaje: es una política de control entrenada por refuerzo para que un perro virtual (Huggy) aprenda a perseguir y atrapar un palo en un escenario 3D simulado. Lo publica el usuario lantano17304 en Hugging Face con la librería `ml-agents` y artefactos en formato ONNX y `.nn`, listos para ejecutarse en el visor web de Unity en Hugging Face.

El interés de esta ficha es acotado: se trata de un checkpoint educativo de refuerzo profundo, típico del curso de Deep RL de Hugging Face, no de un modelo fundacional. Su valor está en servir como ejemplo reproducible de un pipeline completo de entrenamiento con ML-Agents (configuración YAML, entrenamiento, exportación ONNX y despliegue en navegador).

La información disponible es muy limitada: no hay licencia declarada, no hay idiomas, no hay benchmarks publicados y el repositorio ocupa 0,2 GB. Cualquier dato no presente en la model card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política y valor para PPO (Unity ML-Agents); topología exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (agente de RL, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; artefactos en `.nn` y `.onnx` |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | No disponible |
| Formato de pesos | `.nn` (ML-Agents) y `.onnx` |
| Libreria | `ml-agents` |
| Algoritmo | PPO |
| Entorno | Huggy (Unity ML-Agents) |
| Tamano del repositorio | 0,2 GB |
| Tags | unity-ml-agents, deep-reinforcement-learning, reinforcement-learning, ML-Agents-Huggy |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad (clipped surrogate objective) que estabiliza las actualizaciones mediante múltiples épocas sobre los datos recolectados y una función de ventaja (advantage) típicamente calculada con GAE. En ML-Agents, la política y la función de valor suelen compartir un extractor de características y ramificarse en cabezas separadas; la configuración concreta (número de capas, unidades, hiperparámetros de PPO, recompensas) no se detalla en la model card.

El entorno Huggy es una tarea de control continuo/discreto en 3D donde el agente debe aprender a moverse hacia un objetivo (el palo) y atraparlo. El entrenamiento se realizó con `mlagents-learn` y puede reanudarse con `--resume` usando el fichero YAML de configuración correspondiente. No se especifican el número de pasos de entrenamiento, la composición de episodios ni si se aplicaron técnicas adicionales (curriculum, recompensas por imitación, etc.).

## Capacidades

- Control de un agente virtual en el entorno Huggy de Unity ML-Agents.
- Toma de decisiones por política entrenada (PPO) a partir de observaciones del entorno simulado.
- Exportación a ONNX para inferencia en el visor web de Hugging Face.
- Reanudación del entrenamiento con `mlagents-learn ... --resume`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso en el sentido de LLM ni agentes basados en lenguaje.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general ni audio; la percepción se limita a las observaciones del entorno Unity.

## Casos de uso

- Reproducción de tutoriales de ML-Agents: sirve como checkpoint de partida para seguir el curso de Deep RL de Hugging Face y ver al agente jugar en el navegador mediante el visor de Unity.
- Demostración educativa de PPO: permite inspeccionar un agente entrenado y comparar curvas de entrenamiento en TensorBoard frente a ejecuciones propias.
- Punto de partida para fine-tuning: se puede reanudar el entrenamiento (`--resume`) con un YAML modificado para experimentar con hiperparámetros de PPO en Huggy.
- Integración en pipelines de Unity: el `.onnx` puede cargarse en Unity Barracuda/Sentis para ejecutar la política dentro de una build del juego o simulación.
- Evaluación de robustez de políticas: útil para probar cómo se comporta un agente PPO ante variaciones del entorno (posición del palo, fricción, etc.) en pruebas controladas.
- Material docente: ejemplo mínimo de un flujo completo entrenamiento → exportación ONNX → despliegue web, reutilizable en asignaturas de aprendizaje por refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de éxito ni curvas de aprendizaje.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el repositorio completo ocupa 0,2 GB y la política es una red pequeña, por lo que cabe holgadamente en cualquier GPU consumer (incluso en CPU para inferencia en tiempo real).
- GPU recomendadas: no se especifican; para entrenamiento con ML-Agents se suele usar una GPU dedicada (por ejemplo, RTX 3060 o superior) y para inferencia basta CPU o una GPU integrada.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella es la simulación Unity, no la red.
- Opciones de despliegue: visor web de Hugging Face (Unity), Unity con Barracuda/Sentis cargando el `.onnx`, y `mlagents-learn` para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lantano17304/ppo-Huggy | Huggy | PPO | `.nn`, `.onnx` | No disponible | Hugging Face |
| unity/ML-Agents Huggy (referencia del curso) | Huggy | PPO | `.nn`, `.onnx` | Según repositorio de Unity ML-Agents | Hugging Face (org. unity) |
| Otros checkpoints PPO de Huggy publicados por la comunidad | Huggy | PPO | `.nn`, `.onnx` | Variable, a menudo no declarada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas ni procesa instrucciones.
- La política está especializada en el entorno Huggy; no generaliza a otras tareas sin reentrenamiento.
- Licencia no declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de reutilizarlo en producción.
- Sin información sobre hiperparámetros, número de pasos ni recompensa alcanzada, lo que dificulta evaluar la calidad del entrenamiento.
- Riesgo de sobreajuste al escenario exacto de entrenamiento; el comportamiento puede degradarse ante cambios en la física o en la disposición del entorno.
- Sin datos de sesgos ni de robustez; al ser un agente de RL en simulación, los riesgos éticos son limitados, pero la falta de documentación impide auditorías.
- El repositorio es pequeño (0,2 GB) y no incluye documentación adicional más allá de la model card estándar de ML-Agents.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lantano17304/ppo-Huggy
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
