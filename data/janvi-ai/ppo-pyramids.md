# janvi-ai/ppo-Pyramids

## Resumen

Pyramids PPO Agent es un agente de aprendizaje por refuerzo entrenado con el algoritmo PPO (Proximal Policy Optimization) sobre el entorno ML-Agents-Pyramids, desarrollado por el usuario janvi-ai en el contexto del curso Deep RL de Hugging Face (Unidad 5). No es un modelo de lenguaje ni una red neuronal generativa: es una política entrenada para resolver una tarea de control en un entorno de simulación 3D gestionado por Unity ML-Agents.

El artefacto publicado es un fichero ONNX exportado tras 3.000.068 pasos de entrenamiento (checkpoint `Pyramids-3000068.onnx`), empaquetado en un repositorio de 0,1 GB con la librería `ml-agents`. Su relevancia es formativa y experimental: sirve como ejemplo reproducible de un pipeline completo de RL (entrenamiento con ML-Agents, seguimiento con TensorBoard y exportación a ONNX para inferencia), no como componente listo para producción.

No se dispone de información sobre licencia, idiomas ni parámetros del modelo en la model card; la única métrica declarada es la recompensa media del checkpoint de entrenamiento (1,806), que el propio autor advierte que no constituye una evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) entrenada con Unity ML-Agents; topología de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`Pyramids-3000068.onnx`) |
| Libreria | ml-agents |
| Entorno | ML-Agents-Pyramids |
| Pasos de entrenamiento | 3.000.068 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El agente se ha entrenado con PPO, un algoritmo de policy gradient con recorte de la ratio de probabilidades (clipping) que estabiliza las actualizaciones de la política. El entrenamiento se ha realizado sobre el entorno ML-Agents-Pyramids de Unity, una tarea de control en un escenario 3D con pirámides, gestionada mediante la librería `ml-agents`. La topología concreta de la red (número de capas, unidades, si usa observaciones vectoriales o visuales) no está documentada en la información disponible.

La ejecución de entrenamiento se identifica como `Pyramids1` y alcanzó 3.000.068 pasos, con seguimiento mediante TensorBoard (etiqueta `tensorboard`). El resultado publicado es el checkpoint final exportado a ONNX. No se documenta el uso de RLHF, DPO ni técnicas adicionales; se trata de un entrenamiento estándar de RL por refuerzo con recompensa del entorno. La única innovación reseñable es la exportación a ONNX para permitir inferencia portable fuera del entrenador.

## Capacidades

- Control de un agente dentro del entorno Unity ML-Agents-Pyramids mediante política PPO.
- Inferencia portable en formato ONNX, ejecutable con ONNX Runtime.
- Exportación desde el entrenador de ML-Agents para despliegue en Unity o en otros runtimes compatibles con ONNX.
- Seguimiento del entrenamiento con TensorBoard (curvas de recompensa y métricas de PPO).
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los LLM.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Reproducción didáctica del curso Deep RL de Hugging Face: el repositorio permite cargar el checkpoint ONNX y comparar la curva de recompensa con la de otros agentes entrenados en la misma unidad, útil como material de estudio.
- Evaluación de pipelines de ML-Agents: sirve para validar que el flujo entrenamiento → exportación ONNX → inferencia en Unity funciona de extremo a extremo antes de escalar a entornos propios.
- Benchmark interno de PPO: la recompensa media de checkpoint (1,806) puede usarse como línea base para comparar hiperparámetros (learning rate, batch size, número de pasos) en el mismo entorno.
- Integración en demos interactivas de Unity: el fichero ONNX puede embeberse en un build de Unity con el paquete ML-Agents para mostrar un agente entrenado controlando el escenario de pirámides.
- Docencia y talleres de RL: como ejemplo mínimo y reproducible de un agente PPO con más de 3 millones de pasos, adecuado para ilustrar el coste computacional del entrenamiento por refuerzo.
- Pruebas de inferencia con ONNX Runtime: permite medir latencia y throughput del fichero ONNX en CPU o GPU sin necesidad de reinstalar el entorno de entrenamiento.
- Verificación de portabilidad de checkpoints: útil para comprobar que un modelo exportado desde ML-Agents mantiene el comportamiento tras el cambio de runtime.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor | Nombre |
|---|---|---|---|---|
| reinforcement-learning | ML-Agents-Pyramids | mean_reward | 1,806454521688548 +/- 0 | Training checkpoint reward |

El autor advierte explícitamente de que esta recompensa procede del checkpoint de entrenamiento y no de una evaluación independiente. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el fichero ONNX es pequeño y cabe holgadamente en cualquier GPU consumer, pero no se documenta la arquitectura para estimar memoria exacta.
- GPU recomendadas: no disponible; al ser un agente de RL de pequeño tamaño, cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) es suficiente en la práctica.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM, aunque el dato no está confirmado.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Unity ML-Agents con el fichero ONNX embebido, y el propio entrenador `ml-agents` para reanudar entrenamiento.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otros agentes PPO entrenados con ML-Agents en entornos de Unity (por ejemplo, los publicados por otros usuarios del curso Deep RL) comparten el mismo formato ONNX y una metodología equivalente, pero no se han encontrado datos concretos de parámetros, contexto ni rendimiento para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pyramids PPO Agent | no disponible | no aplica | mean_reward 1,806 (checkpoint) | no disponible | Hugging Face |
| Alternativas ML-Agents PPO | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La recompensa reportada (1,806) procede del checkpoint de entrenamiento y no de una evaluación independiente; no debe interpretarse como rendimiento en producción.
- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No hay información sobre sesgos, pero al tratarse de un agente de RL en un entorno sintético, su comportamiento está acoplado a las observaciones y acciones de ML-Agents-Pyramids y no generaliza fuera de ese entorno.
- La arquitectura de la red no está documentada, lo que dificulta estimar memoria, latencia y capacidad de generalización.
- El modelo no es un LLM: no procesa lenguaje natural, no tiene ventana de contexto y no admite prompts de texto.
- El repositorio tiene 0 descargas relevantes (167 descargas) y 0 likes, lo que sugiere un uso limitado y poca validación comunitaria.
- El fichero ONNX está vinculado a la versión de ML-Agents y de Unity utilizadas en el entrenamiento; cambios de versión pueden romper la compatibilidad de inferencia.
- No se documenta el número de episodios de evaluación ni la varianza entre ejecuciones, por lo que la métrica única no permite valorar la estabilidad del agente.

## Enlaces

- Hugging Face: https://huggingface.co/janvi-ai/ppo-Pyramids
- Curso Deep RL de Hugging Face (Unidad 5, contexto del entrenamiento): no disponible en la información proporcionada
- Documentación de Unity ML-Agents: no disponible en la información proporcionada
- Repositorio del entorno ML-Agents-Pyramids: no disponible en la información proporcionada
