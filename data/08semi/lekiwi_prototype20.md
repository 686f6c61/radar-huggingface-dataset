# 08semi/lekiwi_prototype20

## Resumen

`08semi/lekiwi_prototype20` es una política de robótica entrenada mediante aprendizaje por imitación con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705. No es un modelo de lenguaje: es un controlador visuomotor que, a partir de dos cámaras (frontal y de muñeca) y el estado articular del robot, predice secuencias cortas de acciones (chunks) para un brazo robótico de tipo LeKiwi. Lo desarrolla el usuario 08semi y se distribuye a través del ecosistema LeRobot de Hugging Face.

El modelo tiene 51.674.761 parámetros (unos 51,7 millones) y consume observaciones de estado de 9 dimensiones junto con dos imágenes RGB (3×480×640 y 3×640×480), produciendo acciones de 9 dimensiones. Se entrenó sobre el dataset `08semi/dataset_neo_arm`, con 93 episodios y 69.732 fotogramas a 30 FPS, durante 112.500 pasos con batch de 8 y learning rate de 1e-5.

Su relevancia es práctica: sirve como referencia reproducible de un pipeline completo de imitación en robot real (grabación de datos, entrenamiento y despliegue con `lerobot-rollout`). Es un prototipo de investigación con muy poca adopción (67 descargas, 0 likes) y sin evaluación publicada, por lo que debe tratarse como material de partida, no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.674.761 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política por pasos con historial de observaciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones cuantizadas publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica como texto en inglés en el CLI) |
| Licencia | no disponible (la model card indica "[More Information Needed]") |
| Formato de pesos | safetensors (repo de 4,3 GB, librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varias acciones futuras de golpe) en lugar de un único paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un backbone visual (encoder de imágenes) con un transformer que fusiona las observaciones de estado y las representaciones visuales para generar la secuencia de acciones. En esta política concreta, las entradas son `observation.state` de forma (9,), `observation.images.front` de forma (3, 480, 640) y `observation.images.wrist` de forma (3, 640, 480); la salida es `action` de forma (9,).

El entrenamiento se realizó con LeRobot 0.7.1 sobre 93 episodios y 69.732 fotogramas a 30 FPS del dataset `08semi/dataset_neo_arm`, con 112.500 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de refinamiento posteriores; es imitación supervisada pura sobre demostraciones teleoperadas. Tampoco se especifica la composición exacta del dataset ni la descripción de la tarea (la model card deja el campo como "My task description").

## Capacidades

- Control visuomotor de un brazo robótico LeKiwi a partir de dos cámaras y el estado articular de 9 dimensiones.
- Predicción de chunks de acciones para manipulación de objetos mediante imitación.
- Ejecución en bucle cerrado a 30 FPS con `lerobot-rollout` sobre hardware real.
- Entrenamiento reproducible con `lerobot-train` a partir de nuevos datasets de demostraciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Replicación de experimentos de imitación: usar la política como línea base para comparar variantes de ACT (distintos backbones visuales, tamaños de chunk, aumentos de datos) sobre el mismo robot LeKiwi.
- Recolección y validación de pipelines de datos: el repo sirve para verificar el flujo completo de LeRobot (grabación, visualización del dataset, entrenamiento y rollout) antes de escalar a tareas propias.
- Manipulación de objetos en laboratorio: ejecutar la política sobre el brazo para tareas de pick-and-place con las dos cámaras configuradas, ajustando la descripción de tarea en el CLI.
- Docencia y formación en robótica: ejemplo tangible de aprendizaje por imitación con hardware de bajo coste (LeKiwi) y código abierto, útil en cursos de robótica o visión por computador.
- Punto de partida para fine-tuning: reentrenar sobre un dataset propio con `lerobot-train --policy.type=act` y comparar curvas de pérdida y tasas de éxito frente a este prototipo.
- Evaluación de robustez visual: probar la política bajo cambios de iluminación, posiciones de objeto o distracciones para medir su degradación, dado que no hay evaluación oficial publicada.
- Integración en bancos de pruebas de políticas: cargar los pesos safetensors en un entorno simulado o real para pruebas automatizadas de latencia e inferencia a 30 FPS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía con la nota "No evaluation results have been provided for this policy yet", por lo que no existen tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parámetros en fp32 los pesos ocupan aproximadamente 0,2 GB, por lo que la carga en memoria es muy reducida y el cuello de botella real es el procesamiento de las dos cámaras a 30 FPS.
- GPU recomendadas: cualquier GPU con CUDA capaz de ejecutar el encoder visual a 30 FPS; una RTX 3060 o superior es suficiente en la práctica, y A100/H100 no aportan ventaja significativa para este tamaño.
- Cabe en GPU de consumo: sí, con margen amplio (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: `lerobot-rollout` (CLI oficial de LeRobot) sobre el robot LeKiwi; el resto de runtimes (vLLM, llama.cpp, Ollama, TGI) no aplican porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el diseño apunta a inferencia en tiempo real a 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entradas | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 08semi/lekiwi_prototype20 | 51,7 M | 2 cámaras + estado (9,) | sin evaluación publicada | no disponible | Hugging Face (67 descargas) |
| Políticas ACT de referencia en LeRobot | variable | 1-2 cámaras + estado | varía según dataset | normalmente Apache-2.0 en LeRobot | Hugging Face / GitHub |
| Políticas Diffusion Policy | variable (mayor) | imágenes + estado | requiere más cómputo de inferencia | según implementación | Hugging Face / GitHub |

No se dispone de datos cuantitativos para comparar el rendimiento de esta política con alternativas; la comparación anterior es cualitativa y se basa en la categoría del método (aprendizaje por imitación visuomotor), no en mediciones.

## Limitaciones y advertencias

- Sin evaluación: no hay tasas de éxito ni validación en robot real, por lo que se desconoce su fiabilidad fuera del dataset de entrenamiento.
- Dataset pequeño y de una sola tarea: 93 episodios y una descripción de tarea genérica ("My task description") limitan la generalización a posiciones, objetos e iluminaciones nuevas.
- Sesgos de datos: al ser imitación de demostraciones teleoperadas, hereda los sesgos del operador (trayectorias, velocidades, posiciones preferidas) y puede fallar ante distribuciones distintas.
- Riesgo de sobreajuste: 112.500 pasos con batch 8 sobre 93 episodios puede producir sobreajuste; no se documenta validación ni split de test.
- Licencia no especificada: la model card indica "[More Information Needed]", lo que impide confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dependencia de hardware concreto: entradas y salidas están fijadas a la configuración LeKiwi (9 dimensiones de estado y acción, cámaras front y wrist), por lo que no es portable a otros robots sin reentrenar.
- Idiomas: no aplica como modelo de lenguaje, pero la tarea se pasa como texto en el CLI y no se documenta soporte multilingüe.
- Advertencia de producción: al ser un prototipo con 0 likes y 67 descargas, no hay evidencia de uso en entornos reales; úsese solo en laboratorio con supervisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/08semi/lekiwi_prototype20
- Dataset de entrenamiento: https://huggingface.co/datasets/08semi/dataset_neo_arm
- Artículo ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de datasets de LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=08semi/dataset_neo_arm
