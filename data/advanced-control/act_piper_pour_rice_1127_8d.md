# advanced-control/act_piper_pour_rice_1127_8d

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Este repositorio concreto, `advanced-control/act_piper_pour_rice_1127_8d`, es una política entrenada con LeRobot sobre un brazo robótico Piper para la tarea de verter arroz, y se distribuye como un checkpoint de 51,67 millones de parámetros en formato safetensors.

El modelo resuelve el problema de control robótico de manipulación a partir de demostraciones teleoperadas: consume el estado articular de 8 dimensiones y tres cámaras RGB de 360x640 píxeles, y produce un vector de acción de 7 dimensiones. Es relevante para quien necesite un punto de partida reproducible de imitación visual-motora en robótica de bajo coste, aunque su alcance es muy específico: una única tarea, un único robot y un dataset de solo 30 episodios.

La ficha describe una política de robótica, no un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no soporta tool calling. Toda la información procede de la model card y de los metadatos del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.671.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana temporal definida por la configuracion de ACT) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice un chunk de acciones futuras en lugar de una sola acción por paso, lo que reduce el error de acumulacion y mejora la estabilidad del control. La política recibe como entrada `observation.state` con forma `(8,)` y tres flujos visuales (`camera_hand`, `camera_chest`, `camera_top`) de `(3, 360, 640)`, y emite `action` de forma `(7,)`. El checkpoint tiene 51.671.687 parámetros y ocupa 0,2 GB en el repositorio.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `advanced-control/piper_pour_rice_1127`, compuesto por 30 episodios y 39.884 frames a 15 FPS, con la tarea etiquetada como "task". La configuración reportada es de 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan datos sobre RLHF, DPO ni aumento de datos, y la model card no incluye resultados de evaluación en robot real.

## Capacidades

- Control robótico de manipulación por imitación: genera trayectorias de acción de 7 dimensiones a partir de observaciones visuales y de estado articular.
- Fusión multimodal de tres cámaras (mano, pecho y vista superior) con el estado del robot.
- Predicción de chunks de acción, lo que aporta suavidad y consistencia temporal en la ejecución.
- Ejecución autónoma de una tarea concreta de vertido de arroz sobre un robot Piper.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Automatización de una celda de vertido de arroz: la política ejecuta la tarea completa sobre un brazo Piper equipado con las tres cámaras documentadas, sin necesidad de programar trayectorias manuales.
- Base para fine-tuning en tareas de vertido similares: al estar entrenada con LeRobot, se puede reentrenar con `lerobot-train` sobre un dataset propio de otro material granular y reutilizar la arquitectura y los hiperparámetros.
- Prototipado rápido de imitación visual-motora: sirve como referencia de pipeline completo (grabación, entrenamiento, rollout) para equipos que se inician en robótica de manipulación.
- Evaluación de hardware Piper: permite validar calibración de cámaras y cinemática del brazo comparando la ejecución de la política con las demostraciones originales.
- Docencia y reproducción de experimentos: el checkpoint y el dataset son públicos y de pequeño tamaño, lo que facilita reproducir el flujo de ACT en un laboratorio.
- Benchmark interno de políticas: se puede usar como línea base de éxito en vertido para comparar con políticas entrenadas con más episodios o con otras arquitecturas de LeRobot.
- Integración en pipelines de investigación: el formato safetensors y la librería lerobot permiten cargar la política desde scripts de Python para experimentos de evaluación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política, por lo que no existen tasas de éxito en robot real ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en precisión nativa, dado el tamaño de 51,67 millones de parámetros y el repo de 0,2 GB; no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior cubre la inferencia con holgura. Para reentrenamiento se recomienda una RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna; también es viable en CPU para inferencia a baja frecuencia, aunque no se documenta latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de PyTorch y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La frecuencia de captura del dataset es de 15 FPS, lo que da una referencia del ritmo de control esperado, pero no se publica latencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_1127_8d (este) | 51,67 M | 3 camaras 360x640 + estado (8,) | Vertido de arroz en Piper | apache-2.0 | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no disponible | Tareas de manipulacion diversas | variable | Hugging Face |
| Políticas Diffusion Policy en LeRobot | no disponible | no disponible | Manipulacion por imitacion | variable | Hugging Face |

No se dispone de datos públicos de rendimiento de este checkpoint frente a alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad. Cualquier comparación de tasa de éxito requeriría evaluaciones en robot real que no se han publicado.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 30 episodios de un único operador, la política hereda los sesgos de esas demostraciones (posiciones, velocidades y estilo de ejecución).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de generalización deficiente fuera de la distribución de entrenamiento, con acciones erráticas ante objetos o iluminación distintos.
- Limitaciones de contexto e idioma: no aplica idioma; la política solo funciona con la configuración exacta de cámaras (`camera_hand`, `camera_chest`, `camera_top`) y con un estado de 8 dimensiones.
- Restricciones de licencia: apache-2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte.
- Caveat para producción: no hay resultados de evaluación publicados, el dataset es muy reducido (30 episodios, 39.884 frames) y la tarea está etiquetada de forma genérica como "task"; se recomienda validar con múltiples ensayos antes de cualquier despliegue.
- El repositorio tiene 22 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_1127_8d
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_1127
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guia de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guia de grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_1127
