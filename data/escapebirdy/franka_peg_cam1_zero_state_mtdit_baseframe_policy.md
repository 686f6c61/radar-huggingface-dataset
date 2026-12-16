# escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy

## Resumen

`escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy` es una política robótica entrenada con LeRobot y publicada en Hugging Face por el usuario `escapebirdy`. No es un modelo de lenguaje: es un modelo de control visuomotor para una tarea concreta de manipulación (inserción de una clavija o *peg* con un brazo Franka), condicionado por una cámara (`cam1`) y por el estado del robot en posición cero (*zero state*). La arquitectura declarada es `multi_task_dit`, un transformer de difusión con condicionamiento multimodal, empaquetado en formato `safetensors` y consumible mediante la librería `lerobot`.

El modelo tiene 220.732.170 parámetros según los metadatos del Hub y un repositorio de 1,8 GB. Se entrenó sobre el dataset `escapebirdy/franka_peg_cam012_baseframe`, del mismo autor, y se distribuye bajo licencia Apache 2.0. Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un *policy checkpoint* de imitación para robótica con LeRobot, evaluable directamente en un robot `so100_follower` o en un entorno Franka equivalente.

La información pública es escasa: la model card es la plantilla por defecto de LeRobot sin rellenar, con la nota literal "Model type not recognized — please update this template". No hay descripción de la tarea, métricas de éxito ni detalles del dataset más allá del identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `multi_task_dit` (transformer de difusión con condicionamiento multimodal, según el campo `model_name` de la model card) |
| Parametros totales | 220.732.170 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido habitual; es una política de control, no un LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas declaradas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Tamaño del repositorio | 1,8 GB |
| Pipeline | robotics |
| Dataset de entrenamiento | `escapebirdy/franka_peg_cam012_baseframe` |
| Descargas / likes | 52 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura se identifica únicamente por el nombre `multi_task_dit`, que corresponde a un transformer de difusión (*diffusion transformer*, DiT) con condicionamiento multi-tarea. En el contexto de LeRobot, este tipo de política toma observaciones (imágenes de cámara y estado propioceptivo del robot) y genera secuencias de acciones mediante un proceso de difusión, en lugar de predecir acciones de forma determinista como haría una política tipo ACT. El nombre del checkpoint indica que la entrada incluye la cámara `cam1` y el estado en posición cero (*zero state*), y que el marco de referencia de las acciones es el de la base del robot (*baseframe*).

No hay información pública sobre el número de tokens o episodios de entrenamiento, la composición del dataset, el esquema de ruido de la difusión, la presencia de *fine-tuning* por refuerzo o preferencias, ni innovaciones técnicas concretas. La model card no documenta hiperparámetros, semillas, número de pasos de difusión en inferencia ni el procedimiento de evaluación. Todo lo que se sabe del entrenamiento es que se realizó con LeRobot y que el dataset asociado contiene tres cámaras (`cam012` en el nombre del dataset, aunque este checkpoint concreto usa `cam1`).

## Capacidades

- Control visuomotor para una tarea de manipulación concreta: inserción de una clavija (*peg*) con un brazo Franka, a partir de una única cámara (`cam1`) y del estado del robot.
- Generación de acciones en el marco de referencia de la base del robot (*baseframe*), lo que facilita transferir la política a distintas configuraciones de montaje del brazo.
- Condicionamiento por estado en posición cero (*zero state*), es decir, la política está entrenada para arrancar desde una configuración inicial homogénea.
- Ejecución mediante el ecosistema LeRobot: carga con `--policy.path` y grabación/evaluación con `lerobot-record`.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes, multilingüismo ni modos de razonamiento extendido.

## Casos de uso

- Evaluación de políticas de imitación en robótica de laboratorio: cargar el checkpoint con `lerobot-record --policy.path=escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy` sobre un robot `so100_follower` o un Franka equivalente y grabar 10 episodios para medir la tasa de éxito en la inserción de la clavija.
- Punto de partida para *fine-tuning* de una tarea de inserción: el checkpoint sirve como inicialización para reentrenar con `lerobot-train --policy.type=...` sobre un dataset propio de la misma tarea, aprovechando que ya está condicionado por cámara y estado.
- Referencia reproducible para comparar arquitecturas de política: al ser un `multi_task_dit` con 220,7 M de parámetros y licencia Apache 2.0, permite comparar frente a políticas ACT o diffusion policy clásicas en el mismo entorno y dataset.
- Estudio de robustez al cambio de cámara: el nombre del checkpoint indica que usa solo `cam1` mientras el dataset de entrenamiento se llama `cam012`, lo que lo convierte en un caso útil para analizar cuánto degrada la política al eliminar dos vistas.
- Integración en un pipeline de investigación con LeRobot: usar el checkpoint como entrada de scripts de evaluación automatizada que registren episodios y calculen métricas de éxito sin intervención manual.
- Docencia y demostración de flujos de trabajo de robótica open source: el repositorio ilustra el ciclo completo dataset → entrenamiento → publicación en el Hub → evaluación con `lerobot-record`, con un modelo pequeño (1,8 GB) que cabe en una GPU de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, curvas de entrenamiento, número de episodios de evaluación ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 220,7 M de parámetros en precisión de 32 bits, el peso ocupa aproximadamente 0,9 GB; en 16 bits, unos 0,45 GB. A ello hay que sumar las activaciones del transformer de difusión, que dependen del número de pasos y de la longitud de la secuencia de acciones, no documentados.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 4-8 GB de VRAM debería poder cargar el modelo; se desconoce si el autor lo validó en hardware concreto.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño de 1,8 GB del repositorio y los 220,7 M de parámetros, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), que es la vía documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica.
- Latencia y throughput: no disponible. En políticas de difusión, la latencia depende del número de pasos de denoising, que no se especifica.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo, por lo que la comparativa se limita a características estructurales frente a familias de políticas habituales en LeRobot. Los datos de las alternativas son genéricos de la literatura y no provienen de la información proporcionada.

| Modelo | Tipo | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy` | DiT de difusión multi-tarea | 220,7 M | no disponible | Apache 2.0 | Hub de Hugging Face, 52 descargas |
| Políticas ACT (LeRobot) | Transformer con decoder de acciones | del orden de decenas de millones, variable | no disponible | Apache 2.0 | Hub de Hugging Face |
| Diffusion Policy clásica | Red convolucional de difusión | variable, típicamente menor | no disponible | MIT / Apache 2.0 según implementación | Repositorios de investigación |
| Políticas basadas en VLA (p. ej. familias open source) | LLM/VLM adaptado a acciones | miles de millones | no disponible | variable | Hub de Hugging Face |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica métricas.

## Limitaciones y advertencias

- La model card es la plantilla por defecto de LeRobot y contiene la advertencia literal "Model type not recognized — please update this template", lo que indica que la documentación del modelo está sin completar.
- No hay métricas de éxito ni protocolo de evaluación publicados; no se puede afirmar que la política funcione de forma fiable en producción.
- El modelo está entrenado para una tarea muy específica (inserción de clavija con Franka, cámara `cam1`, estado inicial en posición cero). Fuera de esa configuración no hay garantía de comportamiento.
- El condicionamiento por *zero state* implica que la política asume una configuración inicial concreta; arrancar desde otra posición puede degradar el rendimiento.
- El dataset de entrenamiento se llama `cam012` pero el checkpoint usa solo `cam1`; no se documenta si el entrenamiento usó una o tres cámaras, lo que introduce incertidumbre sobre la configuración exacta de inferencia.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erráticas o inseguras en el robot si la política se ejecuta fuera de distribución.
- Sesgos conocidos: no disponible. No hay análisis de sesgo ni de robustez ante cambios de iluminación, fondo o posición de la pieza.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; no hay restricciones adicionales declaradas.
- No se especifican requisitos de seguridad para la ejecución en un robot real (límites de par, paradas de emergencia, supervisión humana), que deben implementarse externamente.
- El número de descargas (52) y de likes (0) sugiere un uso muy limitado y poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/escapebirdy/franka_peg_cam1_zero_state_mtdit_baseframe_policy
- Dataset asociado: https://huggingface.co/datasets/escapebirdy/franka_peg_cam012_baseframe
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
