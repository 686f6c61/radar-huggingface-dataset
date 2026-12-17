# Juro2008/act_jenga_parallel_25

## Resumen

`act_jenga_parallel_25` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705 y desarrollado dentro del ecosistema LeRobot de Hugging Face. El autor del repositorio es el usuario Juro2008, y el modelo se ha entrenado sobre el dataset `Juro2008/so101_jenga_parallel`, orientado a una tarea de manipulación tipo Jenga con un brazo robótico SO-101 en configuración paralela.

ACT no es un modelo de lenguaje: es una política visuomotora que predice "chunks" de acciones (varias acciones consecutivas por paso de inferencia) en lugar de una única acción, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación fina. El modelo combina un backbone transformer con un encoder de observaciones (imágenes y estado del robot) y un decoder que genera la secuencia de acciones.

Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors, es un modelo compacto pensado para ejecutarse en tiempo real sobre hardware de consumo o GPUs de gama media, integrado en el pipeline de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking with Transformers (ACT): transformer con encoder de observaciones y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política visuomotora) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | Juro2008/so101_jenga_parallel |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice un chunk de acciones futuras en cada paso de inferencia, en lugar de una sola acción. La arquitectura emplea un backbone transformer con un encoder que procesa las observaciones (imágenes de cámara y estado propioceptivo del robot) y un decoder que genera la secuencia de acciones. Una innovación clave del método original es el uso de una consulta latente (latent query) que permite al decoder generar el chunk de acciones de forma coherente y con ensamblado temporal (temporal ensembling) para suavizar la ejecución.

El entrenamiento se realiza a partir de datos de teleoperación, en este caso del dataset `Juro2008/so101_jenga_parallel`, que contiene episodios de demostración para una tarea de Jenga con el brazo SO-101. El modelo se ha entrenado y subido al Hub mediante la herramienta `lerobot-train` del proyecto LeRobot. No se dispone de información sobre el número de tokens, composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Generación de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones multimodales: imágenes de cámara y estado del robot.
- Ejecución en tiempo real con ensamblado temporal para suavizar la trayectoria.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación e inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de pensamiento (thinking), visión generativa, audio ni otras capacidades de LLM.

## Casos de uso

- Manipulación de piezas de Jenga con el brazo SO-101: el modelo ejecuta la política entrenada para apilar o retirar piezas, usando las observaciones de cámara y el estado del robot para predecir chunks de acciones estables.
- Investigación en aprendizaje por imitación: sirve como punto de partida para reproducir experimentos de ACT sobre tareas de manipulación fina y comparar con otras políticas de LeRobot.
- Automatización de tareas de ensamblaje en laboratorio: el modelo puede adaptarse a tareas de precisión similares reentrenando con nuevos datasets de teleoperación.
- Evaluación de políticas robóticas en simulación o en banco de pruebas: se puede usar `lerobot-record` para medir tasas de éxito en episodios controlados.
- Desarrollo de pipelines de robótica con LeRobot: el checkpoint se integra directamente en los scripts de entrenamiento e inferencia de la librería, facilitando la experimentación.
- Benchmarking de políticas visuomotoras: al ser un modelo compacto (51,7 M de parámetros), es adecuado para comparar latencia y precisión frente a otras arquitecturas en hardware de consumo.
- Educación y prototipado en robótica: su tamaño reducido y licencia Apache-2.0 permiten usarlo en entornos académicos y de formación sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros y pesos safetensors, el modelo ocupa aproximadamente 0,2 GB en disco y una fracción similar en memoria, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; se recomienda NVIDIA RTX 3060 o superior para inferencia en tiempo real con cámaras.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 3060, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: LeRobot (`lerobot-record` para evaluación e inferencia), con soporte para dispositivos CUDA o CPU según la configuración del pipeline.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_jenga_parallel_25 | 51,7 M | no aplica | no disponible | Apache-2.0 | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no aplica | alta tasa de éxito en tareas de manipulación (según paper) | no disponible | paper y repositorio de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | variable | no aplica | no disponible | variable | Hugging Face (LeRobot) |

No se dispone de datos comparativos detallados en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser una política entrenada con un dataset específico, su comportamiento está limitado a la distribución de las demostraciones de teleoperación.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero la política puede generalizar mal fuera de las condiciones de entrenamiento (iluminación, posiciones de objetos, variaciones de la tarea).
- Limitaciones de contexto o idioma: no aplica; no es un modelo de lenguaje.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el dataset de entrenamiento puede tener sus propias condiciones que conviene revisar.
- Caveats para producción: el modelo está entrenado para una tarea concreta (Jenga con SO-101) y no se garantiza su robustez en entornos reales sin validación adicional; se recomienda evaluar con `lerobot-record` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Juro2008/act_jenga_parallel_25
- Dataset: https://huggingface.co/datasets/Juro2008/so101_jenga_parallel
- Paper ACT: https://huggingface.co/papers/2304.13705
- LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
