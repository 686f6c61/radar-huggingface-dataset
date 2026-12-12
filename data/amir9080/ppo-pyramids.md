# AMIR9080/ppo-Pyramids

## Resumen

ppo-Pyramids es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno Pyramids de Unity ML-Agents, en su version 0.30.0. Lo publica el usuario AMIR9080 en Hugging Face como parte de un ejercicio del curso de deep reinforcement learning, y el artefacto principal es un fichero ONNX exportado directamente por el entrenador de ML-Agents. No se trata de un modelo de lenguaje ni de un modelo fundacional: es una politica neuronal que mapea observaciones del entorno a acciones discretas dentro del simulador de Unity.

El modelo resuelve una tarea concreta y acotada: controlar un agente dentro del escenario Pyramids, donde el objetivo tipico es recoger la piramide dorada mientras se evitan piramides de otros colores. Por su naturaleza, sus capacidades quedan restringidas al entorno para el que fue entrenado y no generaliza a otras tareas sin reentrenamiento.

Su relevancia es fundamentalmente didactica: sirve como ejemplo reproducible de un pipeline completo de ML-Agents (entrenamiento con PPO, exportacion a ONNX y publicacion del artefacto). No hay informacion disponible sobre arquitectura de red, numero de parametros, longitud de contexto ni idiomas soportados, ya que estos conceptos no aplican a un agente de refuerzo de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica entrenada con PPO sobre Unity ML-Agents (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (agente de refuerzo sobre observaciones del entorno) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (exportado por el entrenador de ML-Agents) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de politica con recorte de la relacion de probabilidades para limitar la magnitud de las actualizaciones. La politica se implementa como una red neuronal cuya topologia exacta no se detalla en la informacion disponible; en ML-Agents es habitual una red densa con capas ocultas configurables, pero no se confirma en este caso. El entrenamiento se realizo con Unity ML-Agents 0.30.0 y el fichero ONNX adjunto es el exportado directamente por el entrenador al finalizar.

Segun la model card, la metrica reportada corresponde al ultimo resumen de recompensa acumulada registrado en TensorBoard (Environment/Cumulative Reward) en el paso 440000 del entrenador. El autor aclara explicitamente que no se trata de una evaluacion independiente ni de un benchmark verificado, y que el ejercicio no exige una recompensa minima. No se dispone de informacion sobre el numero total de pasos de entrenamiento, la composicion del dataset (generado por interaccion con el simulador), el uso de recompensas shaping ni hiperparametros como la tasa de aprendizaje o el tamano de lote.

## Capacidades

- Control de un agente dentro del entorno Pyramids de Unity ML-Agents.
- Toma de decisiones a partir de observaciones del simulador (posiciones y estado del escenario).
- Exportacion a ONNX para inferencia en tiempo real dentro de Unity mediante el modulo Barracuda o el runtime de ML-Agents.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas ni vision fuera del entorno simulado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico mas alla de la politica entrenada.
- No tiene capacidades multilingues.
- No dispone de modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Docencia y aprendizaje de RL: el artefacto sirve como referencia reproducible de un pipeline completo de ML-Agents, desde el entrenamiento con PPO hasta la exportacion ONNX, util para alumnos que siguen el mismo curso.
- Inferencia dentro de Unity: el fichero ONNX puede cargarse en el simulador para ejecutar la politica entrenada en tiempo real y observar el comportamiento del agente en el escenario Pyramids.
- Punto de partida para reentrenamiento: un desarrollador puede tomar la configuracion como base y ajustar hiperparametros de PPO para mejorar la recompensa acumulada.
- Comparacion de algoritmos: sirve como linea base para contrastar PPO con otros algoritmos de ML-Agents (SAC, POCA) sobre el mismo entorno.
- Pruebas de integracion de ML-Agents: permite validar el flujo de exportacion ONNX y la carga del modelo en Unity sin necesidad de reentrenar.
- Experimentos de evaluacion de politicas: util para medir la varianza de la recompensa entre episodios y estudiar la estabilidad del entrenamiento.

## Benchmarks y rendimiento

Los unicos datos disponibles son los declarados por el autor en el model-index, correspondientes al ultimo resumen de entrenamiento en TensorBoard (paso 440000). No se trata de una evaluacion independiente.

| Metrica | Dataset | Valor | Verificado |
|---|---|---|---|
| Recompensa media de entrenamiento (ultimo resumen) | ML-Agents-Pyramids | -0,1889 | No |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un agente de refuerzo con una red de politica de tamano reducido, es previsible que quepa en cualquier GPU consumer, pero no se confirma el numero de parametros.
- GPU recomendadas: no disponibles; para entrenamiento con ML-Agents se suele usar una GPU dedicada, aunque el entorno Pyramids es ligero.
- Compatibilidad con GPU consumer: probable, sin datos confirmados.
- Opciones de despliegue: runtime de Unity ML-Agents con soporte ONNX (Barracuda o el backend de inferencia de ML-Agents); no aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entorno | Licencia | Disponibilidad |
|---|---|---|---|---|
| ppo-Pyramids (AMIR9080) | PPO + ONNX | ML-Agents Pyramids | no disponible | Hugging Face |
| Agentes PPO de referencia de ML-Agents | PPO | Multiples entornos de ejemplo | Licencia de Unity ML-Agents | Repositorio oficial de Unity |
| Agentes SAC de ML-Agents | SAC | Multiples entornos de ejemplo | Licencia de Unity ML-Agents | Repositorio oficial de Unity |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a tipo de algoritmo, entorno y disponibilidad.

## Limitaciones y advertencias

- La recompensa media reportada es negativa (-0,1889) y corresponde al ultimo resumen de entrenamiento, no a una evaluacion independiente; el rendimiento real de la politica puede variar.
- El autor indica explicitamente que la metrica no es un benchmark verificado y que el ejercicio no exige una recompensa minima.
- La politica esta especializada en el entorno Pyramids y no generaliza a otras tareas sin reentrenamiento.
- No hay informacion sobre sesgos, ya que no es un modelo de lenguaje; el comportamiento depende del diseno del entorno y de la recompensa.
- No se especifica licencia, por lo que el uso comercial queda sin autorizacion clara y requiere contactar con el autor.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que el artefacto puede ser muy pequeno o no estar completamente subido.
- No se dispone de informacion sobre la topologia de red, hiperparametros ni proceso de evaluacion, lo que dificulta la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AMIR9080/ppo-Pyramids
- Documentacion de Unity ML-Agents: https://github.com/Unity-Technologies/ml-agents
- Curso de deep reinforcement learning (referenciado en las tags): no disponible
