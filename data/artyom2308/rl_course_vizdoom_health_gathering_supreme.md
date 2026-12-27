# Artyom2308/rl_course_vizdoom_health_gathering_supreme

## Resumen

`Artyom2308/rl_course_vizdoom_health_gathering_supreme` es una política de aprendizaje por refuerzo profundo entrenada con el algoritmo APPO (Asynchronous Proximal Policy Optimization) sobre el entorno `doom_health_gathering_supreme` de ViZDoom, un escenario 3D en primera persona donde el agente debe recoger botellas de salud y sobrevivir. Lo publica el usuario Artyom2308 como artefacto de un curso de RL, utilizando Sample-Factory 2.0 como librería de entrenamiento e inferencia.

No es un modelo de lenguaje ni un transformer generativo: es un checkpoint de pesos de una red neuronal de política y valor (actor-crítico) cuya única finalidad es controlar un agente en ese entorno concreto de ViZDoom. El repositorio ocupa 0,1 GB y se distribuye en formato de checkpoint de Sample-Factory, con instrucciones para descargarlo desde el Hub y reanudar el entrenamiento o ejecutar la política con los scripts `enjoy` y `train`.

Su relevancia es acotada: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento, publicación en el Hub, reanudación y evaluación) y como referencia de rendimiento para el entorno `doom_health_gathering_supreme` con APPO (recompensa media declarada de 12,21 sobre una escala habitual de 0 a 100 en este escenario).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de política y valor (actor-crítico) para RL profundo, entrenada con APPO en Sample-Factory; arquitectura interna exacta (capas CNN/MLP) no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada basada en observaciones del entorno ViZDoom; no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (checkpoint de Sample-Factory, no cuantizado) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | Checkpoint de Sample-Factory (pesos PyTorch gestionados por la librería); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue el paradigma de aprendizaje por refuerzo profundo con un algoritmo actor-crítico on-policy variante de PPO, APPO, implementado en Sample-Factory 2.0. APPO desacopla la recolección de experiencia y el cálculo de gradientes mediante workers asíncronos, lo que permite entrenar con alto rendimiento en entornos con observación visual como ViZDoom. La red procesa observaciones del entorno (imágenes de la escena 3D de Doom y/o estado del juego según la configuración del entorno) y produce una distribución de acciones y una estimación de valor.

No se dispone de información sobre el número de tokens o pasos de entorno utilizados, la composición del dataset (en RL no hay dataset en el sentido supervisado), ni sobre técnicas de ajuste como RLHF o DPO, que no aplican a este tipo de modelo. La model card únicamente documenta el algoritmo (APPO), el entorno (`doom_health_gathering_supreme`), la librería (Sample-Factory 2.0) y los comandos para descargar, ejecutar y reanudar el entrenamiento.

## Capacidades

- Control de un agente en el entorno ViZDoom `doom_health_gathering_supreme`: navegación y recogida de botellas de salud para maximizar la recompensa del episodio.
- Política de decisión entrenada con APPO, apta para inferencia determinista o estocástica según la configuración de despliegue.
- Reanudación de entrenamiento desde el checkpoint publicado mediante el script `train` de Sample-Factory con `--restart_behavior=resume`.
- Evaluación del rendimiento mediante el script `enjoy` del entorno correspondiente.
- Publicación de nuevos checkpoints al Hub mediante `--push_to_hub`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes multi-paso, capacidades multilingües ni modo thinking: es una política específica de un único entorno.

## Casos de uso

- Reproducción de resultados de RL: descargar el checkpoint con `python -m sample_factory.huggingface.load_from_hub` y evaluarlo con `enjoy` para verificar la recompensa media declarada (12,21 ± 6,03) en `doom_health_gathering_supreme`.
- Docencia y cursos de RL: usar el modelo como punto de partida o línea base en un curso para comparar curvas de recompensa con TensorBoard frente a entrenamientos propios.
- Fine-tuning o continuación de entrenamiento: reanudar el entrenamiento con `--restart_behavior=resume` para experimentar con hiperparámetros de APPO (learning rate, número de workers, tamaño de batch) partiendo de una política ya entrenada.
- Investigación en algoritmos on-policy: servir como referencia experimental de APPO en un entorno visual 3D con recompensa dispersa y dependiente de la supervivencia.
- Validación de pipelines de Sample-Factory: probar la integración completa Hub → descarga → inferencia → subida de checkpoints en un entorno de CI o de laboratorio.
- Benchmarking interno de entornos ViZDoom: comparar el rendimiento de distintas arquitecturas o configuraciones de APPO frente a este checkpoint como baseline.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (métrica `mean_reward`, no verificada):

| Algoritmo | Entorno / dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| APPO | doom_health_gathering_supreme | mean_reward | 12,21 ± 6,03 | No |

No se han publicado en la información disponible resultados adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) ni comparaciones con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el checkpoint es pequeño y cabe holgadamente en cualquier GPU consumer, pero no se especifica el consumo exacto.
- GPU recomendadas: no disponible; para inferencia de una política de RL de este tamaño basta una GPU consumer (por ejemplo GTX 1660, RTX 3060 o superiores) o incluso CPU, aunque no se documenta.
- Cabe en GPU consumer: sí, por el tamaño del repositorio (0,1 GB), aunque no hay datos oficiales de VRAM.
- Opciones de despliegue: Sample-Factory 2.0 (scripts `enjoy` y `train`), carga desde el Hub con `sample_factory.huggingface.load_from_hub`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre otros checkpoints comparables publicados para el mismo entorno o algoritmo en la información proporcionada; se indica "no disponible".

| Modelo | Algoritmo | Entorno | Recompensa media | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Artyom2308/rl_course_vizdoom_health_gathering_supreme | APPO | doom_health_gathering_supreme | 12,21 ± 6,03 (no verificado) | no disponible | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una política específica de un único entorno (`doom_health_gathering_supreme`); no generaliza a otras tareas ni a otros juegos o escenarios sin reentrenamiento.
- La recompensa media declarada (12,21 ± 6,03) no está verificada por el Hub y presenta una desviación estándar elevada, lo que sugiere variabilidad considerable entre episodios.
- No se especifica la licencia, por lo que no se puede confirmar su uso comercial ni la redistribución de los pesos.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; esos conceptos no aplican.
- No se indica el número de pasos de entrenamiento ni la configuración exacta de hiperparámetros, lo que dificulta reproducir el resultado.
- Para reanudar el entrenamiento puede ser necesario ajustar `--train_for_env_steps` a un valor suficientemente alto, tal como advierte la propia model card.
- No hay garantía de que el checkpoint funcione con versiones de Sample-Factory distintas de la 2.0 indicada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Artyom2308/rl_course_vizdoom_health_gathering_supreme
- Repositorio de Sample-Factory: https://github.com/alex-petrenko/sample-factory
- Documentación de Sample-Factory: https://www.samplefactory.dev/
- Documentación de integración con Hugging Face: https://www.samplefactory.dev/10-huggingface/huggingface/
