# doeu/act_cup_stacking_r2

## Resumen

`doeu/act_cup_stacking_r2` es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot para la tarea robótica de apilar vasos. El modelo predice bloques cortos de acciones (chunks) en lugar de pasos individuales, lo que mejora la consistencia de las trayectorias en manipulación con brazos robóticos teleoperados. Lo publica el usuario `doeu` en el Hub de Hugging Face, con 51.673.736 parámetros en pesos y un repositorio de 0,2 GB en formato safetensors.

La relevancia de esta ficha es acotada pero práctica: sirve como ejemplo reproducible de un pipeline completo de imitación visual-motora en LeRobot, entrenado sobre el dataset `doeu/cup_stacking_r2` y compatible con robots SO100 (el ejemplo de evaluación usa `so100_follower`). No es un modelo de lenguaje general, no tiene capacidad de texto ni de tool calling, y su alcance se limita al control de un manipulador en la tarea entrenada. Su licencia Apache 2.0 permite reutilización comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer de imitación visual-motora con codificador visual y cabeza de predicción de chunks de acción |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por ventana de observación; no usa contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, no procesa lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | doeu/cup_stacking_r2 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers), descrito en el paper arXiv:2304.13705, es un método de aprendizaje por imitación que entrena una política condicionada por observaciones visuales y de estado del robot. El modelo codifica las imágenes de cámara mediante un backbone visual y genera simultáneamente un chunk de varias acciones futuras de las articulaciones, en lugar de una sola acción por paso. Esta predicción en bloque reduce el error de acumulación de la política y suaviza las trayectorias, algo especialmente útil en tareas de manipulación de contacto.

El entrenamiento se ha realizado con LeRobot a partir del dataset `doeu/cup_stacking_r2`, que contiene demostraciones teleoperadas de la tarea de apilar vasos. No se dispone en la información proporcionada del número de episodios, del número de pasos de entrenamiento, de la composición del dataset, ni de si se aplicó RLHF/DPO o alguna técnica de ajuste posterior. Tampoco se documentan innovaciones adicionales sobre la implementación estándar de ACT, como decodificación especulativa o atención lineal.

## Capacidades

- Generación de chunks de acción para control de un brazo robótico en la tarea de apilar vasos.
- Imitación visual-motora condicionada por observaciones de cámara y estado del robot.
- Ejecución autónoma de la tarea aprendida tras la evaluación con `lerobot-record` sobre el robot `so100_follower`.
- Soporte de integración nativa con el ecosistema LeRobot (entrenamiento, registro y evaluación).
- No soporta tool calling, function calling, generación de texto, código ni matemáticas.
- No dispone de capacidades multilingües, visión-lenguaje ni audio.

## Casos de uso

- Replicación de la tarea de apilar vasos en un robot SO100: el modelo actúa como política de control entrenada sobre `doeu/cup_stacking_r2` y se evalúa con `lerobot-record` durante episodios grabados.
- Punto de partida para fine-tuning en tareas de manipulación similares: al ser una política ACT con pesos safetensors en LeRobot, se puede reentrenar con `lerobot-train` sobre otros datasets de demostraciones teleoperadas.
- Evaluación de pipelines de imitación visual-motora: sirve como referencia para medir tasas de éxito de ACT en tareas de contacto antes de escalar a otros conjuntos de datos.
- Demostración educativa de entrenamiento de políticas con LeRobot: el repositorio incluye comandos de entrenamiento y evaluación que permiten reproducir el flujo completo en un entorno académico.
- Comparación de algoritmos de imitación: se puede usar como baseline ACT frente a otros métodos de chunking o de políticas de difusión implementados en LeRobot.
- Prototipado de automatización de tareas de recogida y apilado en celdas de laboratorio: el modelo ofrece un control entrenado y ligero (51,7 M de parámetros) que cabe en equipos de desarrollo modestos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El modelo cuenta con 51.673.736 parámetros y pesos safetensors de un repositorio de 0,2 GB, por lo que el uso de memoria en inferencia es muy reducido en relación con modelos de lenguaje.
- No se dispone de VRAM estimada oficial; para una política visual el consumo vendrá dominado por el backbone de percepción y la resolución de imagen, no por los parámetros.
- No se especifican GPU recomendadas en la información disponible.
- Es previsible que quepa en GPUs de consumo (por ejemplo, series RTX 30/40) dado el tamaño del repositorio, aunque este dato no está documentado en la model card.
- Opciones de despliegue soportadas: LeRobot (librería oficial, con `lerobot-record` para inferencia/evaluación); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `doeu/act_cup_stacking_r2` | 51.673.736 | no aplica | no disponible | apache-2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | no disponible | no aplica | no disponible | generalmente apache-2.0 | Hub de LeRobot |
| Políticas de difusión (diffusion policy) en LeRobot | no disponible | no aplica | no disponible | varía | Hub de LeRobot |
| Modelos de visión-lenguaje generales | miles de millones | miles de tokens | no comparable | varia | Hugging Face |

En esta categoría (políticas de control robótico entrenadas por imitación), la comparación cuantitativa con alternativas no está disponible en la información proporcionada, dado que no se incluyen benchmarks ni un conjunto estandarizado de evaluación asociado a este modelo.

## Limitaciones y advertencias

- Modelo especializado: solo ejecuta la tarea de apilar vasos para la que fue entrenado con el dataset `doeu/cup_stacking_r2`; no generaliza fuera de ese dominio sin reentrenamiento.
- No procesa lenguaje natural ni texto; no es adecuado para escenarios de conversación, generación o tool calling.
- La política puede fallar en condiciones de percepción distintas a las del dataset de entrenamiento (iluminación, fondo, posición de los vasos, cambios de cámara).
- No se documenta el número de episodios de entrenamiento ni la tasa de éxito; los requisitos de seguridad en un entorno físico deben validarse con pruebas propias.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial, siempre que se mantengan las atribuciones y avisos de la licencia.
- La fecha de creación y actualización del repositorio (2026-12-31) y sus cero descargas o likes indican un modelo recién publicado y sin validación externa documentada.
- La documentación es escasa: la model card no incluye benchmarks, número de episodios, ni detalles de configuración, por lo que cualquier uso en producción debe partir de una validación experimental propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/doeu/act_cup_stacking_r2
- Dataset de entrenamiento: https://huggingface.co/datasets/doeu/cup_stacking_r2
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
