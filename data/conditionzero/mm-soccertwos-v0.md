# conditionzero/mm-SoccerTwos-v0

## Resumen

`conditionzero/mm-SoccerTwos-v0` es un modelo de aprendizaje por refuerzo profundo entrenado con Unity ML-Agents para el entorno `SoccerTwos`, una tarea cooperativa multipagente en la que dos equipos de dos agentes compiten por marcar goles con una pelota. Lo publica el usuario de Hugging Face `conditionzero` con la librería `ml-agents` y el pipeline `reinforcement-learning`, y su artefacto utilizable son pesos en formato de red neuronal de ML-Agents (`.nn` o `.onnx`), no un modelo de lenguaje.

A diferencia de un LLM, no tiene parametros en el sentido habitual, ni ventana de contexto, ni capacidad de generar texto: es una politica entrenada que recibe observaciones del entorno Unity y emite acciones discretas de movimiento y patada. Su relevancia es practica: permite reproducir o inspeccionar una politica de SoccerTwos en el navegador mediante el visor de Hugging Face Unity.

El repositorio ocupa aproximadamente 0,2 GB, tiene 0 descargas y 2 likes en la fecha de consulta (27/12/2026), y no incluye información sobre licencia ni idiomas. La model card documenta el uso con ML-Agents y el proceso de reanudación del entrenamiento mediante `mlagents-learn`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal entrenada con ML-Agents (Unity); arquitectura concreta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; se distribuyen artefactos `.nn` / `.onnx` |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | `.nn` / `.onnx` (ML-Agents, exportacion ONNX) |

## Arquitectura y entrenamiento

El modelo se ha entrenado con Unity ML-Agents, framework de aprendizaje por refuerzo para entornos 3D de Unity. El entorno `SoccerTwos` es un escenario multipagente cooperativo-competitivo de 2 contra 2 con observaciones vectoriales y acciones discretas por agente. La model card indica que el agente es de tipo `poca` (tipo de agente o run identificado en el entrenamiento), pero no detalla la arquitectura exacta de la red (capas, neuronas, uso de observaciones visuales, etc.).

No se dispone de datos sobre número de pasos de entorno, hiperparámetros de entrenamiento, algoritmo concreto (PPO es el habitual en ML-Agents, pero no se confirma en la ficha), configuración de recompensas ni métricas de convergencia. La model card incluye instrucciones para reanudar el entrenamiento (`mlagents-learn <config>.yaml --run-id=<run_id> --resume`) y para visualizar el agente en el navegador a través de Hugging Face Unity.

## Capacidades

- Control de agentes en el entorno `SoccerTwos` de Unity ML-Agents: movimiento y patada del balón en partidas 2v2.
- Aprendizaje por refuerzo profundo: la política se ha obtenido mediante interacción con el entorno, no mediante supervisión.
- Compatibilidad con el visor web de Hugging Face Unity para visualizar la política en el navegador.
- Reanudación del entrenamiento con `mlagents-learn` y exportación a ONNX.
- Etiquetas de tensorboard y seguimiento de métricas durante el entrenamiento.
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües, visión ni modo de pensamiento.

## Casos de uso

- Reproducción y demostración de una política de SoccerTwos: cargar el archivo `.nn` o `.onnx` en el visor de Hugging Face Unity y observar al agente jugando en el navegador, sin instalar Unity.
- Investigación en aprendizaje por refuerzo multipagente: usar la política como baseline o punto de partida para comparar algoritmos (PPO, SAC, etc.) en el mismo entorno.
- Reanudación de entrenamiento con ML-Agents: retomar desde los pesos publicados con `mlagents-learn --resume` para afinar la política con nuevas configuraciones de recompensas o hiperparámetros.
- Integración en pipelines de simulación en Unity: sustituir agentes heurísticos por esta política en escenarios de fútbol 2v2 dentro de proyectos de Unity con ML-Agents instalado.
- Docencia y tutoriales de RL: ejemplo práctico para ilustrar el flujo completo de entrenamiento y publicación en Hugging Face, siguiendo los cursos oficiales de deep RL del Hub.
- Evaluación de transferencia y robustez: emplear la política como referencia para medir comportamientos emergentes (cooperación, posicionamiento) en estudios comparativos de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al tratarse de un artefacto de aproximadamente 0,2 GB en el repositorio, el modelo es muy ligero y puede ejecutarse en CPU sin GPU dedicada.
- GPU recomendadas: no aplica; no se especifican GPU concretas. Cualquier GPU consumer (por ejemplo, GTX 1660, RTX 3060, RTX 4090) es suficiente sobrada para inferencia.
- Cabe en consumer GPU: si, en cualquier GPU consumer y también en CPU.
- Opciones de despliegue: ML-Agents en runtime de Unity (`.nn`), ONNX Runtime (`.onnx`) y visor de Hugging Face Unity para reproducción en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| conditionzero/mm-SoccerTwos-v0 | Politica RL (ML-Agents) | no disponible | no aplica | no disponible | Hugging Face (0 descargas) |
| Otros agentes SoccerTwos publicados en el Hub | Politica RL (ML-Agents) | no disponible | no aplica | variable segun autor | Hugging Face Unity |
| Algoritmos referencia ML-Agents (PPO, SAC, MA-POCA) | Metodos de entrenamiento | no aplica | no aplica | Apache 2.0 (ML-Agents) | GitHub Unity |

La comparativa concreta con otras políticas SoccerTwos del Hub no está disponible en la información proporcionada; no se han publicado métricas comparativas de recompensa, tasa de victoria ni comportamiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generación de texto, tool calling ni razonamiento simbólico; cualquier uso fuera del entorno SoccerTwos de ML-Agents no está soportado.
- Sesgos y comportamientos: no documentados. La política puede mostrar comportamientos no deseados propios de RL multipagente (como colisión, bloqueo o comportamientos degenerados) si el entorno cambia.
- Riesgo de alucinacion: no aplicable en el sentido de LLM; sí puede producir acciones subóptimas ante distribuciones de observaciones fuera del entrenamiento.
- Limitaciones de licencia: la licencia no está indicada en el repositorio, por lo que el uso comercial no está autorizado explícitamente hasta que el autor la concrete.
- Caveat de producción: la model card no documenta la arquitectura, hiperparámetros ni configuración del entorno empleada, lo que dificulta reproducir exactamente el entrenamiento.
- Vigencia: el repositorio tiene 0 descargas y 2 likes; no hay señal de mantenimiento ni de actualizaciones tras la fecha de creación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/conditionzero/mm-SoccerTwos-v0
- Documentación de Unity ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto de RL en Hugging Face: https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Organización de Unity en Hugging Face (visor de agentes): https://huggingface.co/unity
