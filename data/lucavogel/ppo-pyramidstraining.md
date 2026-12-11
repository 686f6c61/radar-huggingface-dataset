# LucaVogel/ppo-pyramidstraining

## Resumen

Este repositorio contiene un agente entrenado con el algoritmo PPO (Proximal Policy Optimization) para el entorno Pyramids del ecosistema Unity ML-Agents. Lo desarrolla el usuario LucaVogel y lo publica en Hugging Face como artefacto de un entrenamiento de refuerzo profundo, no como un modelo de lenguaje. El resultado es un fichero de pesos de red neuronal (en formato .nn y/o .onnx) que se carga dentro del runtime de ML-Agents para controlar un agente dentro de un escenario de simulación Unity.

El modelo no es un transformer ni un LLM: se trata de una política neuronal entrenada por refuerzo, con observaciones y acciones definidas por el entorno Pyramids. Por tanto, no tiene parámetros lingüísticos, contexto de tokens ni capacidades de generación de texto. Su relevancia es acotada: sirve como ejemplo reproducible de un entrenamiento PPO en ML-Agents y como artefacto jugable en el visor web de Hugging Face.

No se dispone de información sobre arquitectura interna, número de parámetros, hiperparámetros de entrenamiento ni resultados de evaluación en la información proporcionada. El tamaño del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política PPO para ML-Agents (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | .nn y/o .onnx (ML-Agents / ONNX) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidad para limitar actualizaciones destructivas, implementado en la librería Unity ML-Agents. La política consume las observaciones del entorno Pyramids (definidas por el propio entorno Unity) y produce acciones discretas o continuas según la configuración del entorno. El repositorio incluye los artefactos necesarios para reanudar el entrenamiento mediante `mlagents-learn --resume` y para exportar el agente a ONNX.

No se especifican en la información disponible el número de pasos de entrenamiento, la composición de episodios, los hiperparámetros de PPO (learning rate, clipping, epochs, batch size), la arquitectura exacta de la red (capas, unidades, si usa LSTM o atención) ni si hubo recompensas de imitación o curriculo. Tampoco se documenta el rendimiento alcanzado en el entorno.

## Capacidades

- Control de agente en el entorno Pyramids de Unity ML-Agents mediante política PPO entrenada.
- Ejecución dentro del runtime de ML-Agents y exportación a ONNX para inferencia en otros motores.
- Reanudación del entrenamiento a partir del checkpoint publicado.
- Visualización del agente jugando en el visor web de Hugging Face (fichero .nn/.onnx).
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües, de visión, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de RL: cargar el checkpoint con `mlagents-learn --resume` para continuar el entrenamiento y comparar curvas en TensorBoard frente a otras ejecuciones.
- Demostración didáctica de PPO en ML-Agents: usar el agente como ejemplo en un curso o taller sobre refuerzo profundo, mostrando el flujo completo desde entrenamiento hasta publicación en el Hub.
- Evaluación de políticas en el visor web: cargar el fichero .nn/.onnx en el visor de Hugging Face para observar el comportamiento del agente sin instalar Unity.
- Integración en pipelines de exportación a ONNX: usar el artefacto como caso de prueba para validar el flujo de exportación de ML-Agents a ONNX y su carga en motores de inferencia.
- Base para comparativas de algoritmos: servir como línea base PPO frente a otros algoritmos de ML-Agents (SAC, POCA) en el mismo entorno Pyramids.
- Pruebas de infraestructura de RL: validar entornos de ejecución, versiones de ML-Agents y compatibilidad de TensorBoard usando este checkpoint como entrada conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una política de RL de tamaño reducido, la inferencia suele caber en GPU consumer, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible; ML-Agents puede ejecutarse en CPU y en GPU consumer.
- Compatibilidad con GPU consumer: probable por el tamaño del repositorio (0,1 GB), sin confirmación oficial.
- Opciones de despliegue: runtime de Unity ML-Agents, exportación a ONNX, visor web de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| LucaVogel/ppo-pyramidstraining | PPO (ML-Agents) | Pyramids | no disponible | Hugging Face |
| Otros agentes PPO de ML-Agents en el Hub | PPO (ML-Agents) | varios entornos Unity | variable | Hugging Face |
| Agentes SAC de ML-Agents | SAC (ML-Agents) | varios entornos Unity | variable | Hugging Face |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no admite prompts.
- La política está especializada en el entorno Pyramids; no se generaliza a otras tareas sin reentrenamiento.
- No se documentan sesgos, pero al ser un agente de RL puede explotar recompensas de forma no deseada dentro del entorno.
- Licencia no disponible: no se puede asumir uso comercial sin confirmación del autor.
- No se publican métricas de rendimiento ni curvas de entrenamiento, por lo que la calidad del agente no está verificada.
- El repositorio tiene pocas descargas y likes, lo que sugiere ausencia de validación por parte de la comunidad.
- La fecha de creación indicada (2026-12-11) es futura respecto a la información habitual del Hub; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LucaVogel/ppo-pyramidstraining
- Documentación de ML-Agents: https://unity-technologies.github.io/ml-agents/ML-Agents-Toolkit-Documentation/
- Repositorio ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Tutorial corto (Huggy the Dog): https://huggingface.co/learn/deep-rl-course/unitbonus1/introduction
- Tutorial largo de ML-Agents: https://huggingface.co/learn/deep-rl-course/unit5/introduction
- Visor de agentes de Unity en Hugging Face: https://huggingface.co/unity
