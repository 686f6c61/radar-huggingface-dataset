# miangher/ppo-rnd-Pyramids

## Resumen

`miangher/ppo-rnd-Pyramids` es una política de aprendizaje por refuerzo entrenada con PPO (Proximal Policy Optimization) y RND (Random Network Distillation) para el entorno ML-Agents-Pyramids, un escenario de Unity ML-Agents empleado en la unidad 5 del curso de deep reinforcement learning de Hugging Face. El autor, Miguel Angel Hernandez Martinez (miangher), lo publica como ejercicio académico: el entrenamiento y la evaluación se automatizaron localmente con asistencia de OpenAI Codex y los pesos se entrenaron desde cero.

El modelo no es un LLM ni una red neuronal de propósito general, sino un agente de RL exportado en formato ONNX mediante Unity ML-Agents 1.1.0 y evaluado con ONNX Runtime. Se distribuye a través de la librería `ml-agents` de Hugging Face, con pipeline `reinforcement-learning` y el tag `deep-rl-training`. Su relevancia es limitada fuera del ámbito docente: sirve como ejemplo reproducible de un flujo completo de entrenamiento, exportación y evaluación de un agente RL en Unity.

Tras 240.073 pasos de entrenamiento y 30 episodios de evaluación, la recompensa media registrada es de -1.0000 con desviación estándar 0.0000, lo que indica que el agente no resuelve el escenario de forma fiable. El autor lo declara explícitamente como modelo educativo para este simulador concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO con destilación de redes aleatorias, RND) sobre redes neuronales; topología exacta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; se distribuye en ONNX |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (exportado con Unity ML-Agents 1.1.0) |

## Arquitectura y entrenamiento

El agente se entrena con PPO, un algoritmo de gradiente de política con recorte de la ratio de probabilidades, combinado con RND (Random Network Distillation) como mecanismo de recompensa intrínseca para fomentar la exploración en entornos con recompensas dispersas. La topología concreta de las redes (capas, unidades, funciones de activación) no se detalla en la información disponible; el repositorio ocupa 0.0 GB, lo que sugiere pesos de tamaño reducido compatibles con el formato ONNX.

El entrenamiento cubrió 240.073 pasos y los pesos se inicializaron desde cero. La evaluación se realizó sobre 30 episodios en el simulador oficial del curso con acciones estocásticas, obteniendo una recompensa media de -1.0000 y desviación estándar poblacional de 0.0000. El archivo `eval.json` del repositorio contiene los retornos individuales y la suma SHA-256 de los pesos. El autor advierte que los resultados corresponden a esa ejecución concreta y pueden variar con otras semillas.

## Capacidades

- Control de un agente en el entorno ML-Agents-Pyramids mediante acciones estocásticas.
- Inferencia en formato ONNX ejecutable con ONNX Runtime, sin dependencia de PyTorch en producción.
- Exportación nativa desde Unity ML-Agents 1.1.0, lo que permite integrarlo en proyectos Unity.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio ni capacidades multilingües.
- No soporta tool calling, function calling, agentes multi-paso ni modo de razonamiento extendido.
- No es un modelo de propósito general: su única función es actuar como política dentro del simulador para el que fue entrenado.

## Casos de uso

- Docencia y práctica de RL: sirve como ejemplo reproducible de un flujo completo de entrenamiento con PPO y RND, exportación a ONNX y evaluación en Unity ML-Agents, adecuado para la unidad 5 del curso de deep RL de Hugging Face.
- Integración en proyectos Unity de laboratorio: el archivo ONNX puede cargarse con ML-Agents 1.1.0 para ejecutar el agente en el escenario Pyramids sin reentrenar.
- Comparación de algoritmos de exploración: al usar RND como recompensa intrínseca, permite contrastar su comportamiento frente a PPO sin RND en el mismo entorno.
- Validación de pipelines de automatización: el autor automatizó entrenamiento y evaluación con OpenAI Codex, por lo que el repositorio puede servir como referencia de un pipeline end-to-end reproducible.
- Base para experimentos de ajuste de hiperparámetros: permite partir de los 240.073 pasos y la configuración registrada para probar semillas, recompensas intrínsecas o presupuestos de entrenamiento distintos.
- Pruebas de integración con ONNX Runtime en Unity: útil para verificar que el pipeline de exportación e inferencia funciona antes de escalar a entornos más complejos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados por Hugging Face):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Reinforcement Learning | ML-Agents-Pyramids | Mean reward | -1.0000 +/- 0.0000 |

La evaluación se realizó sobre 30 episodios tras 240.073 pasos de entrenamiento. La recompensa media negativa y la desviación estándar nula indican que el agente no resuelve el escenario de forma fiable. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y los pesos ONNX son de tamaño reducido, por lo que caben en cualquier GPU consumer.
- GPU recomendadas: no disponible; al ser una política pequeña de RL, puede ejecutarse en CPU con ONNX Runtime o en GPUs consumer (RTX 3060, RTX 4090) sin limitaciones apreciables.
- Cabe en GPU consumer: sí, sin restricciones conocidas.
- Opciones de despliegue: ONNX Runtime, Unity ML-Agents 1.1.0. No se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos publicados para el mismo entorno (ML-Agents-Pyramids) ni agentes comparables de la misma categoría con los que contrastar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El agente no resuelve el escenario de forma fiable: la recompensa media de -1.0000 con desviación estándar 0.0000 tras 240.073 pasos indica un rendimiento muy bajo.
- Los resultados corresponden a una única ejecución y pueden variar con otras semillas, según el propio autor.
- No se incluyen los recursos del entorno: para ejecutar el modelo es necesario disponer del simulador ML-Agents-Pyramids del curso.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- Sesgos conocidos: no disponibles; al tratarse de un agente de RL en un simulador cerrado, el riesgo de sesgo se limita al comportamiento aprendido en ese entorno.
- Riesgo de alucinación: no aplica, ya que no es un modelo generativo de lenguaje.
- Limitaciones de contexto o idioma: no aplican; no procesa texto ni lenguaje natural.
- Caveat para producción: se trata de un modelo educativo sin objetivo mínimo de rendimiento exigido por la práctica; no está pensado para despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/miangher/ppo-rnd-Pyramids
- Perfil de Hugging Face del autor: https://huggingface.co/miangher
- GitHub del autor: https://github.com/miangher
- LinkedIn del autor: https://www.linkedin.com/in/miangher
- Curso de deep reinforcement learning de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit0/introduction
