# luigicapp/ppo-Huggy

## Resumen

`luigicapp/ppo-Huggy` es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) mediante la librería Unity ML-Agents. El agente resuelve el entorno de juego "Huggy", un escenario de control motriz en el que un perro virtual debe perseguir y atrapar un palo, tarea clásica de los tutoriales de ML-Agents. Lo publica el usuario `luigicapp` en Hugging Face con fecha de creación en diciembre de 2026 y un tamaño de repositorio de 0,2 GB.

No es un modelo de lenguaje ni una red neuronal de propósito general: es una política entrenada para un entorno concreto de simulación física en Unity. Su relevancia es didáctica y de demostración: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con PPO en ML-Agents, exportado a ONNX para poder visualizar al agente jugando directamente en el navegador a través de la integración de Hugging Face con los entornos oficiales de Unity.

La información disponible es escasa: la model card no documenta hiperparámetros de entrenamiento, número de pasos, arquitectura de la red ni resultados de recompensa, y el repositorio no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo entrenada con PPO en Unity ML-Agents (arquitectura de red no especificada en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No aplica (agente de RL sobre observaciones del entorno, no un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | No disponible |
| Formato de pesos | Modelo de ML-Agents (`.nn`) y exportación ONNX (`.onnx`), según la model card |
| Libreria | ml-agents |
| Tamano del repositorio | 0,2 GB |
| Pipeline | reinforcement-learning |

## Arquitectura y entrenamiento

El agente se ha entrenado con el algoritmo PPO (Proximal Policy Optimization) usando Unity ML-Agents, el framework de Unity para entrenar agentes de RL en entornos simulados. PPO es un método on-policy de gradiente de política con recorte de la ratio de probabilidades para limitar la magnitud de cada actualización, lo que lo hace estable en entornos de control continuo y discreto como los de ML-Agents. La política consume observaciones del entorno Huggy (estado del agente y del palo) y produce acciones de movimiento.

La model card no proporciona detalles sobre la arquitectura de la red (número de capas, unidades, si hay red separada de valor), el número de pasos de entrenamiento, la composición de episodios, la recompensa media alcanzada ni si se aplicaron técnicas adicionales como recompensas por curiosidad o entrenamiento con múltiples agentes. Tampoco se documenta el proceso de exportación a ONNX ni la versión concreta de ML-Agents utilizada. La única indicación operativa es el comando para reanudar el entrenamiento: `mlagents-learn <config>.yaml --run-id=<run_id> --resume`.

## Capacidades

- Control de un agente en el entorno Huggy de Unity ML-Agents: el agente aprende a moverse para perseguir y atrapar un palo.
- Ejecución de la política entrenada en el entorno de simulación correspondiente, tanto en Unity como mediante el archivo ONNX exportado.
- Visualización en el navegador a través de la integración de Hugging Face con los entornos oficiales de Unity (seleccionando el archivo `.nn` o `.onnx` del repositorio).
- Reanudación del entrenamiento con ML-Agents para continuar el aprendizaje o ajustar hiperparámetros.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes multi-paso ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Aprendizaje y docencia de RL: el agente sirve como ejemplo funcional para enseñar el flujo completo de entrenamiento con PPO y ML-Agents, desde la configuración del entorno hasta la exportación y publicación en Hugging Face.
- Demostración interactiva en navegador: gracias a la exportación ONNX y a la integración de Hugging Face con los entornos de Unity, se puede cargar el agente y verlo jugar sin instalar Unity, lo que facilita compartir resultados con estudiantes o revisores.
- Punto de partida para experimentos propios: el repositorio permite reanudar el entrenamiento con `mlagents-learn --resume` y modificar hiperparámetros de PPO para comparar curvas de recompensa en el mismo entorno Huggy.
- Integración en pipelines de simulación: el archivo ONNX puede cargarse con ONNX Runtime en un bucle de inferencia propio para probar el agente fuera de Unity o integrarlo en un entorno de evaluación automatizado.
- Referencia para comparar algoritmos: al ser un agente PPO sobre un entorno estándar de ML-Agents, puede usarse como línea base frente a otros algoritmos (SAC, DDPG) entrenados en el mismo escenario.
- Pruebas de infraestructura de RL: el tamaño reducido del repositorio (0,2 GB) lo hace adecuado para validar pipelines de carga de modelos de ML-Agents, exportación a ONNX y despliegue en entornos de demostración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye recompensa media, tasa de éxito en la tarea de atrapar el palo, número de pasos de entrenamiento ni comparaciones con otros agentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de una política de RL de tamaño reducido (repositorio de 0,2 GB que incluye pesos `.nn` y `.onnx`), la inferencia es viable en CPU y en cualquier GPU consumer; no se dispone de cifras exactas de memoria.
- GPU recomendadas: no se especifican. Por la naturaleza del modelo, cualquier GPU con soporte de ONNX Runtime o de Unity es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: Unity ML-Agents (carga del archivo `.nn` en el entorno Huggy), ONNX Runtime para el archivo `.onnx`, y la visualización en navegador de Hugging Face para entornos oficiales de Unity.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre otros agentes PPO entrenados en el entorno Huggy publicados en el repositorio del autor ni de métricas que permitan una comparación rigurosa. La comparativa se limita a características estructurales:

| Modelo | Entorno | Algoritmo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luigicapp/ppo-Huggy | Huggy (ML-Agents) | PPO | `.nn`, `.onnx` | No disponible | Hugging Face (0 descargas, 0 likes) |
| Agentes oficiales de Unity en Hugging Face | Entornos oficiales ML-Agents | Variable | `.nn`, `.onnx` | Según el repositorio de Unity | Hugging Face (organización `unity`) |
| Otros agentes PPO de la comunidad | Huggy y otros entornos | PPO | `.nn`, `.onnx` | Variable | Hugging Face |

No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser un agente de RL en un entorno simulado, los sesgos relevantes serían los del propio entorno de entrenamiento, no sesgos de datos textuales.
- Riesgo de alucinación: no aplica en el sentido habitual; el agente no genera texto. Su comportamiento puede degradarse fuera de la distribución de observaciones vista durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica. El agente está especializado exclusivamente en el entorno Huggy y no generaliza a otras tareas sin reentrenamiento.
- Restricciones de licencia para uso comercial: la licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido. Conviene consultar el repositorio antes de reutilizarlo.
- Caveats para producción: la model card no documenta hiperparámetros, recompensa alcanzada ni versión de ML-Agents, lo que dificulta reproducir el entrenamiento. El repositorio no tiene descargas ni "likes", por lo que no hay evidencia de validación por parte de la comunidad. El uso previsto es demostrativo y educativo, no como componente de un sistema en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luigicapp/ppo-Huggy
- Repositorio de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Tutorial corto (Huggy en el navegador): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Entornos oficiales de Unity en Hugging Face: https://huggingface.co/unity
