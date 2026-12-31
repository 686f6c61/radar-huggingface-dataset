# doeu/act_cup_stacking_r1

## Resumen

`doeu/act_cup_stacking_r1` es un checkpoint de politica robótica basado en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario doeu en el Hub de Hugging Face, empaquetado con la librería LeRobot y entrenado sobre el dataset propio `doeu/cup_stacking_r1`, orientado a una tarea de apilado de vasos.

El modelo resuelve el problema de control robótico manipulativo a partir de demostraciones teleoperadas: en lugar de requerir especificación manual de recompensas, aprende una politica que imita trayectorias expertas y genera chunks de acciones que suavizan la ejecución. Es relevante para desarrolladores que quieran desplegar rapidamente una politica de imitación sobre brazos de bajo coste como el SO100 follower, que es el que aparece en los comandos de evaluación de la model card.

Técnicamente es un transformer con 51.673.736 parámetros almacenados en safetensors (repo de 0,2 GB), licencia Apache 2.0 y pipeline de robótica. El contexto, los idiomas soportados y la composición exacta del entrenamiento no están detallados en la información disponible. El modelo no está orientado a texto: no es un LLM y no debe evaluarse con benchmarks de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), politica de imitacion basada en transformer |
| Parametros totales | 51.673.736 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; procesa observaciones y predicen chunks de accion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el modelo no genera texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Dataset de entrenamiento | doeu/cup_stacking_r1 |
| Tamano del repositorio | 0,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es ACT, descrita en el paper arXiv:2304.13705. ACT predice chunks de acciones de longitud fija en lugar de una única acción por paso, lo que reduce el error acumulado y mejora la consistencia de trayectorias continuas en tareas de manipulación. El modelo emplea un transformer con mecanismos de atención sobre las observaciones visuales (imágenes de cámara) y el estado del robot, más una salida con un estimador de posición del extremo (CVAE condicional en el paper original) para modelar la variabilidad multimodal de las demostraciones.

El entrenamiento se realiza por imitación supervisada sobre demostraciones teleoperadas recogidas en el dataset `doeu/cup_stacking_r1`, que depositado en el Hub junto al modelo. La model card no documenta el número de episodios, la composición exacta del dataset, el número de tokens/gradientes, ni si se aplicó RLHF o DPO (no aplicable típicamente a políticas de imitación). El flujo de reproducción es el estándar de LeRobot: `lerobot-train` con `--policy.type=act` y posterior evaluación con `lerobot-record`, por ejemplo sobre un `so100_follower` durante 10 episodios.

## Capacidades

- Generación de chunks de acción para control robótico a partir de observaciones visuales y estado propioceptivo.
- Aprendizaje por imitación a partir de demostraciones teleoperadas (no requiere recompensas explícitas).
- Ejecución de una tarea concreta de manipulación: apilado de vasos, según el dataset de entrenamiento.
- Integración nativa con LeRobot: carga de checkpoints y evaluación contra brazos SO100 mediante `lerobot-record`.
- Soporte de inferencia en CUDA durante entrenamiento (`--policy.device=cuda`) y reproducción sobre hardware del brazo.
- No es un LLM: no tiene capacidades de generación de texto, razonamiento simbólico, tool calling, agentes, multilingüismo ni visión general fuera del contexto robótico.

## Casos de uso

- Automatización de apilado (pick-and-place) en laboratorio: el modelo puede ejecutar la tarea `cup_stacking` directamente sobre un brazo SO100, reduciendo el trabajo de programación de trayectorias a partir de las demostraciones del dataset.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para comparar ACT frente a otras políticas (difusión, BC-RNN) con LeRobot como framework común.
- Evaluación de datasets propios: permite medir qué calidad de datos se obtiene con un pipeline de teleoperación, siguiendo el procedimiento de `lerobot-record --episodes=10`.
- Prototipos de robótica de bajo coste: al estar entrenado para brazos SO100 y estar en safetensors de ~0,2 GB, es viable en estaciones con una GPU consumer o incluso en entornos con recursos limitados.
- Fine-tuning sobre nuevas tareas: la receta `lerobot-train --policy.type=act` permite reentrenar con otros datasets manteniendo la misma arquitectura, útil como plantilla organizativa.
- Demostraciones educativas: el flujo de entrenamiento y evaluación está documentado en el blog y guías de LeRobot, lo que facilita usarlo en talleres y cursos de robótica con IA.
- Integración en pipelines de pruebas de políticas: puede usarse como baseline de "éxito" esperado en un banco de pruebas local antes de sustituir por políticas más recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Nota: la model card menciona que ACT "often achieves high success rates" en el paper original, pero no aporta cifras concretas para este checkpoint ni comparativas numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,2 GB y tiene 51,7 M de parámetros, por lo que el peso de los pesos es pequeño (por debajo de 1 GB en fp32) y el consumo dominante proviene de las imágenes de observación y del entorno de simulación/robot.
- GPU recomendadas: no especificadas en la información disponible; los comandos de la model card usan `--policy.device=cuda` para entrenamiento, lo que implica cualquier GPU CUDA con memoria suficiente.
- GPU consumer: por el tamaño de los pesos (51,7 M de parámetros) es razonable esperar que quepa en GPUs consumer, incluidas RTX de gama media; no se documenta un mínimo oficial.
- Despliegue: LeRobot (librería oficial del modelo), con `lerobot-record` para inferencia y evaluación; vLLM, llama.cpp, Ollama o TGI no son aplicables porque no es un modelo de lenguaje.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| doeu/act_cup_stacking_r1 | ACT (política de imitación, manipulación) | 51,7 M | No disponible | No publicado | Apache 2.0 | Hub (0 descargas) |
| Políticas ACT de LeRobot (referencia general) | ACT | No disponible | No disponible | No disponible | Apache 2.0 (según repo) | Hub / GitHub |
| Políticas de difusión (Diffusion Policy, LeRobot) | Imitation learning basado en difusión | No disponible | No disponible | No disponible | No disponible | Hub / código abierto |
| BC-RNN (baseline en LeRobot) | Imitation learning recurrente | No disponible | No disponible | No disponible | No disponible | Hub / código abierto |

No hay datos numéricos publicados que permitan una comparativa cuantitativa fiable con modelos alternativos. La tabla anterior es funcional: todas las alternativas pertenecen a la misma categoría (políticas de imitación para manipulación), pero carecen de métricas comparativas en la información disponible.

## Limitaciones y advertencias

- Sesgo y sobreajuste al dataset: entrenado únicamente con el dataset `doeu/cup_stacking_r1`; se espera un rendimiento pobre fuera de las condiciones (objetos, posiciones, iluminación, cámara) cubiertas por ese dataset.
- Riesgo de alucinación no aplicable en el sentido textual, pero sí existe riesgo de acciones erráticas o inseguras fuera de la distribución de entrenamiento.
- No es un modelo de lenguaje: no soporta instrucciones en lenguaje natural, tool calling, razonamiento ni multilingüismo; no debe desplegarse en tareas de texto o diálogo.
- Contexto/idiomas: no disponibles en la información; la model card no documenta configuración de ventana, resolución de cámara ni tipos de acción aceptados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor del modelo no aporta garantías ni documentación sobre seguridad física en robots reales.
- Caveat de producción: no hay benchmarks publicados, 0 descargas y 0 likes; es un checkpoint recién creado (2026-12-31) sin validación externa conocida. Se recomienda evaluar localmente con `lerobot-record --episodes=10` antes de usarlo en entornos reales.
- Al ser una política de imitación, requiere que el hardware y las cámaras coincidan con la configuración usada en la recogida de datos (se cita `so100_follower`); discrepancias pueden provocar fallos de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/doeu/act_cup_stacking_r1
- Dataset: doeu/cup_stacking_r1 (referenciado en la model card: https://huggingface.co/datasets/doeu/cup_stacking_r1)
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas (il_robots): https://huggingface.co/docs/lerobot/il_robots#train-a-policy
