# asdl-unist/smolvla_carrot1130_merged

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por el equipo de LeRobot de Hugging Face, presentado en el artículo arXiv 2506.01844. Este repositorio concreto, `asdl-unist/smolvla_carrot1130_merged`, es un ajuste fino de `lerobot/smolvla_base` realizado por el laboratorio ASDL de UNIST para una tarea robótica específica de manipulación de zanahorias ("carrot") sobre un robot de tipo `so_follower`.

El modelo resuelve el problema de generar acciones motoras de 6 grados de libertad a partir de observaciones visuales (dos cámaras: `top` y `wrist`) y un estado proprioceptivo de 6 dimensiones. Su relevancia radica en que demuestra que un VLA de tan solo 450 millones de parámetros puede ejecutarse en hardware de consumo, algo inusual en el espacio de los modelos VLA, tradicionalmente dominados por arquitecturas mucho más pesadas.

La ficha documenta un ajuste fino concreto sobre 49 episodios y 16 333 fotogramas a 30 FPS, con 8000 pasos de entrenamiento. Se trata, por tanto, de una política de imitación especializada, no de un modelo generalista.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 450 046 176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Entradas | `observation.state` (6), `observation.images.top` (3×480×640), `observation.images.wrist` (3×480×640) |
| Salidas | `action` (6) |
| Tipo de robot | `so_follower` |
| Tamaño del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción que combina un codificador visual (procesa dos flujos de imagen RGB de 480×640) con un estado proprioceptivo de 6 dimensiones para producir un vector de acción de 6 dimensiones. El modelo base `lerobot/smolvla_base` se preentrena y después se ajusta por imitación supervisada sobre demostraciones de robot real. No se dispone en la información proporcionada de detalles sobre el número de tokens de preentrenamiento ni sobre el uso de RLHF o DPO.

El ajuste fino de este repositorio se realizó con la librería LeRobot 0.5.2, durante 8000 pasos, con batch size 16, optimizador AdamW y tasa de aprendizaje 1e-4, semilla 1000. El conjunto de datos `asdl-unist/carrot1130_merged` contiene 49 episodios y 16 333 fotogramas a 30 FPS para la tarea "carrot". No se documentan innovaciones técnicas adicionales específicas de este ajuste.

## Capacidades

- Generación de acciones motoras de 6 dimensiones para un robot `so_follower` a partir de observaciones visuales y de estado.
- Percepción visual mediante dos cámaras simultáneas (`top` y `wrist`) a resolución 480×640.
- Ejecución de una tarea de manipulación concreta ("carrot") aprendida por imitación.
- Control en bucle cerrado a 30 FPS, adecuado para políticas reactivas en tiempo real.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni planificación de agentes.
- No dispone de capacidades multilingües ni de generación de texto.
- No dispone de modo de razonamiento explícito ni de procesamiento de audio.

## Casos de uso

- Manipulación robótica de zanahorias: la política se ejecuta con `lerobot-rollout` sobre un robot `so_follower` para recoger y manipular el objeto "carrot" en un entorno controlado, usando las dos cámaras como entrada.
- Investigación en imitación visual-motora: sirve como punto de partida para estudiar cómo un VLA de 450 M de parámetros generaliza en tareas de agarre con un único objeto.
- Despliegue en hardware de consumo: al tratarse de un modelo compacto, puede ejecutarse en estaciones de trabajo con GPU de gama media para experimentación en laboratorio.
- Reentrenamiento con nuevos datasets: el flujo documentado permite ajustar `lerobot/smolvla_base` sobre nuevos conjuntos de demostraciones con `lerobot-train`, usando este repositorio como referencia de configuración.
- Evaluación comparativa de políticas VLA: útil para medir la brecha entre un modelo base y un ajuste fino especializado en una tarea concreta.
- Docencia y prototipado en robótica: ejemplo reproducible de pipeline completo de grabación de datos, entrenamiento y despliegue con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros en safetensors, el peso ronda los 0,9 GB, por lo que la inferencia en precisión completa cabría en GPUs con 4-8 GB de VRAM, aunque este dato no está confirmado en la información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero no confirmado en la documentación.
- Opciones de despliegue: `lerobot-rollout` (CLI de LeRobot) para ejecución en robot; `lerobot-train` para reentrenamiento. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponible; el control opera a 30 FPS según la tasa del dataset.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_carrot1130_merged | 450 M | no disponible | Manipulación "carrot" (so_follower) | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA generalista preentrenado | no disponible en la información | Hugging Face |
| Otros VLA de gran escala (p. ej. familias tipo OpenVLA) | no disponible | no disponible | Manipulación generalista | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Política especializada en una única tarea ("carrot") y un único tipo de robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito.
- Entrenada con solo 49 episodios y 16 333 fotogramas, lo que limita la robustez ante variaciones de iluminación, posiciones de objetos o distracciones.
- Requiere que los nombres y la configuración de las cámaras coincidan exactamente con las claves de observación del entrenamiento (`top`, `wrist`).
- Riesgo de sobreajuste al entorno de grabación; no se documentan sesgos específicos.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación hace recomendable validar en el entorno de destino antes de producción.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento simbólico ni capacidades conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asdl-unist/smolvla_carrot1130_merged
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/asdl-unist/carrot1130_merged
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía SmolVLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=asdl-unist/carrot1130_merged
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
