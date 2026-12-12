# ise-e/dual_so102_nest_yellow_act_policy

## Resumen

`ise-e/dual_so102_nest_yellow_act_policy` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado por Zhao et al. en 2023 (arXiv:2304.13705). La política ha sido entrenada y empaquetada con LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real, y está asociada al dataset `ise-e/dual_so102_nest_yellow`. El autor del repositorio es el usuario `ise-e`.

El modelo resuelve una tarea concreta de manipulación bimanual: introducir una cesta amarilla pequeña dentro de una cesta amarilla grande. Para ello consume el estado articular de 14 dimensiones (dos brazos SO-102) y tres cámaras RGB de 480x640 (superior y una por muñeca), y produce un vector de acción de 14 dimensiones. No es un modelo de lenguaje: es una política visomotora de tamaño reducido (51,7 millones de parámetros) pensada para ejecutarse en tiempo real sobre hardware robótico.

Su relevancia es acotada pero clara: sirve como referencia reproducible de un pipeline completo de imitación con LeRobot 0.6.0, con hiperparámetros documentados (90.000 pasos, batch 8, AdamW, lr 1e-5, semilla 1000) y un dataset de 57 episodios y 44.710 fotogramas a 30 FPS. No incluye resultados de evaluación en robot real, por lo que su utilidad práctica como política lista para producción es limitada sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.685.006 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de la política, no documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | `dual_so102_client` (dos brazos SO-102) |
| Entradas | `observation.state` (14,), `observation.images.cam_top` (3, 480, 640), `observation.images.cam_wrist_left` (3, 480, 640), `observation.images.cam_wrist_right` (3, 480, 640) |
| Salidas | `action` (14,) |
| Tarea | "Put the small yellow basket into the large yellow basket." |
| Dataset de entrenamiento | `ise-e/dual_so102_nest_yellow` (57 episodios, 44.710 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 90.000 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suaviza la ejecución. La arquitectura combina un encoder visual (procesa las tres cámaras de 480x640) con un transformer que, condicionado por el estado articular y las observaciones visuales, genera una secuencia de acciones futuras. El modelo se entrena de forma supervisada sobre demostraciones teleoperadas, sin RLHF ni DPO, ya que no es un modelo generativo de lenguaje.

Los detalles de entrenamiento documentados son: 90.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-5, semilla 1000 y LeRobot 0.6.0. El dataset contiene 57 episodios y 44.710 fotogramas a 30 FPS de una única tarea. No se especifica el número de tokens ni la composición del dataset más allá de la tarea, ni innovaciones adicionales como decodificación especulativa o atención lineal; ACT se basa en atención estándar sobre el chunk de acciones.

## Capacidades

- Control visomotor bimanual: genera acciones de 14 dimensiones para dos brazos SO-102 a partir de estado articular y tres vistas RGB.
- Predicción de chunks de acción: emite secuencias de acciones en lugar de pasos sueltos, lo que mejora la estabilidad de la ejecución.
- Percepción multi-cámara: integra una vista superior y dos vistas de muñeca para localizar objetos y guiar la manipulación.
- Ejecución de una tarea específica de pick-and-place: introducir una cesta pequeña en una grande.
- Inferencia en tiempo real vía `lerobot-rollout` sobre el robot `dual_so102_client`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: es una política robótica, no un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en línea de montaje: la política ejecuta la tarea de anidar cestas con tres cámaras y 14 dimensiones de acción, adecuada para células de trabajo con objetos similares a los del dataset.
- Base para fine-tuning en tareas de anidamiento: al estar entrenada con LeRobot 0.6.0 y pesos en safetensors, sirve como punto de partida para reentrenar con nuevos objetos o posiciones usando `lerobot-train`.
- Referencia reproducible de pipeline de imitación: útil para validar la instalación de LeRobot, la calibración del robot `dual_so102_client` y el flujo de grabación de datos antes de abordar tareas más complejas.
- Pruebas de integración hardware-software: permite verificar la latencia de inferencia y la sincronización de las tres cámaras a 30 FPS en un entorno controlado.
- Docencia e investigación en aprendizaje por imitación: ejemplo completo con hiperparámetros documentados para estudiar el efecto del número de episodios y pasos en ACT.
- Evaluación comparativa de políticas bimanuales: sirve como línea base para comparar con otras políticas entrenadas sobre el mismo dataset o con variantes de ACT.
- Prototipado de manipulación con dos brazos SO-102: permite estimar el esfuerzo de integración antes de invertir en datasets mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 millones de parámetros y pesos safetensors, el modelo es muy ligero y cabe holgadamente en GPUs de consumo, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponible; por tamaño, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería suficiente, pero no hay confirmación del autor.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo y del repo (0,2 GB), aunque no está verificado en la documentación.
- Opciones de despliegue: `lerobot-rollout` (estrategia base) y `lerobot-train` para reentrenamiento, según la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La ejecución está pensada para 30 FPS (frecuencia del dataset), pero no se documenta la latencia real de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ise-e/dual_so102_nest_yellow_act_policy` | 51,7 M | no aplica | Anidar cestas con dos SO-102 | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot Hub | no disponible | no aplica | Tareas de manipulación diversas | variable | Hugging Face |
| Políticas Diffusion Policy (referencia) | no disponible | no aplica | Manipulación visomotora | variable | Hugging Face / repos académicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sin resultados de evaluación: no hay tasa de éxito medida en robot real, por lo que no se puede garantizar su funcionamiento fuera del dataset de entrenamiento.
- Sesgo de dominio: entrenada con 57 episodios de una única tarea y un único tipo de objeto (cestas amarillas); probablemente falle ante cambios de color, forma, iluminación o posiciones no vistas.
- Dependencia de hardware específico: requiere el robot `dual_so102_client` y tres cámaras con los nombres `cam_top`, `cam_wrist_left` y `cam_wrist_right`; no es portable a otras configuraciones sin reentrenamiento.
- Riesgo de sobreajuste: 90.000 pasos con batch 8 sobre 57 episodios puede provocar sobreajuste al dataset; no se documenta regularización ni validación.
- Sin soporte de lenguaje ni razonamiento: no admite instrucciones en lenguaje natural más allá de la tarea fija, ni tool calling, ni agentes.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; la responsabilidad de validación recae en el integrador.
- Sin cuantizaciones documentadas: no se indican formatos alternativos a safetensors para despliegue en hardware limitado.
- Fecha de creación futura (2026-12-12): conviene verificar la procedencia y vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ise-e/dual_so102_nest_yellow_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/ise-e/dual_so102_nest_yellow
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ise-e/dual_so102_nest_yellow
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
