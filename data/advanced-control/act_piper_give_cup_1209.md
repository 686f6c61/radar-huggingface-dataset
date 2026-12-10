# advanced-control/act_piper_give_cup_1209

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación robótica. Este repositorio concreto, `advanced-control/act_piper_give_cup_1209`, es una política entrenada con LeRobot sobre el robot Piper para la tarea de entregar una taza, a partir de 50 episodios de teleoperación.

El modelo pertenece a la categoría de políticas visomotoras: consume el estado articular (7 dimensiones) y tres cámaras RGB de 360x640 (mano, pecho y vista superior), y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros, es un modelo compacto diseñado para inferencia en tiempo real en el propio robot, no para despliegue en la nube.

Es relevante como ejemplo reproducible de un pipeline completo de imitación robótica con LeRobot: dataset público, configuración de entrenamiento documentada (100.000 pasos, batch 8, AdamW con learning rate 1e-5) y un comando de rollout listo para usar. No obstante, se trata de un modelo de nicho, sin métricas de evaluación publicadas y sin uso fuera del dominio robótico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Entradas | `observation.state` (7,), 3 imágenes RGB (3, 360, 640) |
| Salidas | `action` (7,) |
| Camaras | `camera_hand`, `camera_chest`, `camera_top` |
| Frecuencia de datos | 15 FPS |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT se basa en un transformer que combina un codificador visual (procesa las tres cámaras) con un codificador de estado y un decodificador que genera un chunk de acciones. La innovación principal del método es predecir varios pasos de acción de forma conjunta, lo que mitiga el problema de compounding error típico de las políticas que predicen un único paso, y permite un control más suave y robusto. El paper de referencia es arXiv:2304.13705 (Zhao et al., 2023).

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_give_cup_1209`: 50 episodios, 32.654 frames a 15 FPS, una única tarea etiquetada como "task". La configuración fue de 100.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5 y semilla 1000. No se documenta uso de RLHF, DPO ni aumentos de datos; es aprendizaje por imitación supervisado puro sobre demostraciones teleoperadas.

## Capacidades

- Control visomotor para manipulación robótica: genera comandos de acción de 7 dimensiones a partir de estado articular e imágenes.
- Predicción de chunks de acción, lo que proporciona movimientos más estables que políticas de paso único.
- Fusión de tres vistas de cámara (mano, pecho, superior) para percepción espacial del entorno.
- Ejecución en tiempo real sobre el robot Piper mediante `lerobot-rollout`.
- Tarea específica: entregar una taza (give cup).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Demostración de entrega de objetos en laboratorio: el modelo ejecuta la tarea de pasar una taza a una persona o posición objetivo, útil como base para experimentos de manipulación asistida.
- Replicación de pipelines de imitación con LeRobot: sirve como referencia para validar la instalación, el flujo de entrenamiento y el rollout antes de entrenar políticas propias.
- Punto de partida para fine-tuning: al estar entrenado sobre 50 episodios de una tarea concreta, puede adaptarse a variantes (otro objeto, otra posición) reentrenando con el comando `lerobot-train` documentado.
- Investigación en aprendizaje por imitación: permite comparar ACT frente a otras políticas (diffusion policy, VQ-BeT) sobre el mismo dataset y robot.
- Evaluación de robustez visomotora: con tres cámaras y 360x640 de resolución, es adecuado para estudiar sensibilidad a cambios de iluminación, oclusión o posición de cámara.
- Integración en entornos de investigación con robot Piper: despliegue local con `lerobot-rollout` para pruebas de repetibilidad y tasa de éxito en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,67 M de parámetros en FP32 el peso ocupa aproximadamente 0,2 GB, por lo que la VRAM vendrá dominada por los buffers de imagen (tres cámaras a 360x640) y el runtime.
- GPU recomendadas: cualquier GPU con CUDA de gama media o superior es suficiente por tamaño de modelo; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por el reducido número de parámetros; se recomienda al menos una GPU con soporte CUDA estable.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; la frecuencia de datos de entrenamiento es de 15 FPS, lo que da una referencia del ritmo de control esperado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_give_cup_1209 | 51,67 M | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face (LeRobot) |
| Diffusion Policy (referencia metodologica) | no disponible | no aplica | no disponible | no disponible | paper/repos publicos |
| VQ-BeT (referencia metodologica) | no disponible | no aplica | no disponible | no disponible | paper/repos publicos |

No se dispone de datos cuantitativos de benchmarks para establecer una comparación numérica con alternativas; la comparación anterior es únicamente cualitativa y metodológica.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasa de éxito publicada, por lo que no puede afirmarse su fiabilidad en producción.
- Entrenada sobre una única tarea ("task") y 50 episodios: la generalización a otros objetos, posiciones o entornos es muy limitada sin reentrenamiento.
- Dependencia de la configuración de cámaras: los nombres y la resolución (360x640) deben coincidir exactamente con los de entrenamiento; cambios de calibración o montaje degradan el rendimiento.
- Riesgo de sobreajuste al entorno de demostración: iluminación, fondo y posición inicial del objeto influyen directamente en el éxito.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural, tool calling ni razonamiento; la etiqueta de tarea es fija.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación y la especificidad de la tarea desaconsejan su uso directo en producción sin validación propia.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas, ya que no aplican al dominio robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_give_cup_1209
- Dataset: https://huggingface.co/datasets/advanced-control/piper_give_cup_1209
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_give_cup_1209
