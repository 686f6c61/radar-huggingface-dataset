# ethanCSL/robotwin_handover_block_lerobot_source_10_p04_smolvla_b32

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada SmolVLA, afinada por el usuario ethanCSL a partir del modelo base `lerobot/smolvla_base` mediante la librería LeRobot. Se trata de un modelo compacto orientado a robótica que, dado un estado de articulaciones y tres cámaras RGB, genera un vector de acción de 14 dimensiones para un robot bimanual de tipo ALOHA. El modelo está especializado en una única tarea: transferir un bloque rojo del brazo izquierdo al derecho y depositarlo sobre una almohadilla azul.

La relevancia de esta ficha radica en que ejemplifica el flujo de trabajo de imitación extremo a extremo con LeRobot: un modelo base preentrenado que se ajusta con un dataset pequeño (10 episodios, 2.795 fotogramas a 30 FPS) y se publica en el Hub listo para ejecutarse en hardware de consumo. Con 450 millones de parámetros y un repositorio de 0,9 GB, SmolVLA está diseñado explícitamente para reducir costes computacionales frente a políticas VLA de mayor tamaño.

Conviene señalar que los metadatos del Hub no declaran idiomas soportados y que el modelo no es un modelo de lenguaje generalista, sino una política de control robótico: no genera texto libre ni mantiene conversaciones. Su licencia es Apache 2.0, lo que permite uso comercial con las obligaciones habituales de atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 450.046.176 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA se presenta en el paper asociado (arXiv:2506.01844) como un modelo de visión-lenguaje-acción compacto y eficiente, con rendimiento competitivo a coste computacional reducido y capacidad de despliegue en hardware de consumo. En esta ficha concreta no se detallan la composición interna del modelo (codificador visual, módulo de lenguaje, cabeza de acciones), el número de tokens de entrenamiento del preentrenamiento ni si se emplearon técnicas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

Lo que sí está documentado es el ajuste fino de esta política concreta: 20.000 pasos de entrenamiento, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 0,0001, semilla 1000 y versión de LeRobot 0.6.2. El dataset de ajuste es `ethanCSL/robotwin_handover_block_lerobot_source_10_p04`, con 10 episodios, 2.795 fotogramas a 30 FPS y diez variantes de instrucción en inglés para la misma tarea de transferencia del bloque. El tipo de robot declarado es `aloha`, con tres cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`).

Las entradas de la política son `observation.state` con forma `(6,)` y tres imágenes RGB de `(3, 256, 256)`; la salida es un vector `action` de forma `(14,)`. No se documentan innovaciones técnicas adicionales específicas de esta política afinada en la información proporcionada.

## Capacidades

- Control robótico bimanual: genera comandos de acción de 14 dimensiones para un robot ALOHA a partir de estado articular y tres vistas de cámara.
- Condicionamiento por instrucción en lenguaje natural: acepta una instrucción textual de tarea (diez formulaciones distintas en inglés durante el entrenamiento) para seleccionar el comportamiento.
- Percepción visual multi-cámara: procesa tres flujos RGB simultáneos a 256x256, incluyendo vistas de muñeca izquierda y derecha.
- Ejecución de una tarea concreta de manipulación: recoger el bloque rojo con el brazo izquierdo, transferirlo al derecho y colocarlo sobre la almohadilla azul.
- Integración con LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable mediante `lerobot-train`.
- Soporte de tool calling / function calling: no disponible (no aplica a una política robótica).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de agente conversacional; la secuencia de acciones se produce paso a paso como política de imitación.
- Capacidades multilingües: no disponible; las instrucciones del dataset están en inglés.
- Modo de pensamiento, visión generativa, audio: no disponibles.

## Casos de uso

- Automatización de laboratorio de manipulación: ejecutar la tarea de transferencia de bloque en un banco ALOHA para validar flujos de recogida y entrega entre brazos, aprovechando que la política ya está ajustada a esa secuencia concreta.
- Prototipado rápido de políticas de imitación: servir como punto de partida para equipos que quieran reproducir el pipeline de LeRobot con un dataset pequeño (10 episodios) y comparar curvas de entrenamiento frente a su propio ajuste.
- Investigación en aprendizaje por imitación con datos reducidos: estudiar cuánto rendimiento se obtiene con 2.795 fotogramas y 20.000 pasos, y usar esta política como línea base en experimentos de aumento de datos o cambio de instrucciones.
- Evaluación de hardware de consumo para robótica: desplegar la política en una GPU de gama media o en un equipo de escritorio para medir latencia de inferencia y viabilidad de control a 30 FPS, dado el diseño explícito de SmolVLA para hardware asequible.
- Banco de pruebas de integración LeRobot: validar instalación, calibración de cámaras y comandos `lerobot-rollout` con una política conocida antes de pasar a robots o tareas propias.
- Generación de datos sintéticos o aumentados en simulación: usar la política como generador de trayectorias de referencia en RoboTwin u otros entornos simulados para la tarea de handover, siempre que la interfaz de observación coincida.
- Demostración educativa de VLA: ilustrar en cursos o talleres cómo un modelo de visión-lenguaje-acción traduce instrucciones textuales e imágenes en acciones articulares concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación sin contenido cumplimentado y no se proporcionan métricas de éxito en robot real, tasas de acierto ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 450 millones de parámetros en safetensors (0,9 GB de repositorio), la inferencia en precisión nativa requiere del orden de 1 a 2 GB de VRAM para los pesos, más el coste de procesar tres imágenes de 256x256; esta estimación es orientativa y no está confirmada en la documentación.
- GPU recomendadas: no disponibles en la información proporcionada. El paper describe el modelo como desplegable en hardware de consumo, sin listar modelos concretos.
- Cabe en GPU de consumo: sí, según la afirmación del paper sobre despliegue en hardware de consumo; no se especifican modelos concretos (RTX 4090, RTX 3090, etc.).
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path`), con soporte de dispositivo CUDA en entrenamiento (`--policy.device=cuda`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La captura de datos se realizó a 30 FPS, pero no se publica la latencia de inferencia de la política.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta política (SmolVLA afinada, handover_block) | 450.046.176 | no disponible | no disponible | apache-2.0 | Hugging Face (ethanCSL) |
| lerobot/smolvla_base | no disponible en la información proporcionada | no disponible | no disponible | no disponible en la información proporcionada | Hugging Face (lerobot) |
| Otras políticas VLA de gran tamaño (p. ej. familias tipo OpenVLA) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada. El único punto de referencia documentado es el modelo base `lerobot/smolvla_base`, del que esta política es un ajuste fino; no se aportan métricas comparativas entre ambos.

## Limitaciones y advertencias

- Especialización extrema: la política está ajustada a una única tarea (transferencia de bloque rojo entre brazos y colocación en almohadilla azul) y a un tipo de robot concreto (`aloha`); fuera de ese dominio no hay garantía de comportamiento útil.
- Dataset muy pequeño: 10 episodios y 2.795 fotogramas implican una cobertura limitada de posiciones, iluminación y variaciones de la escena, con riesgo alto de sobreajuste y de fallo ante condiciones no vistas.
- Dependencia de la configuración de cámaras: las claves de observación (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y las resoluciones de entrenamiento deben respetarse; un montaje de cámaras distinto degrada el rendimiento.
- Instrucciones solo en inglés: las diez formulaciones del dataset están en inglés; no hay evidencia de soporte multilingüe.
- Sin métricas de evaluación publicadas: no se documenta tasa de éxito en robot real ni en simulación, por lo que no puede afirmarse su fiabilidad en producción.
- Riesgo de alucinación en el sentido de acciones incorrectas: como política de imitación, puede generar trayectorias plausibles pero erróneas (colisiones, agarres fallidos) sin mecanismo de verificación interno.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero exige conservar avisos de copyright y licencia, y no concede garantías; conviene revisar también las condiciones del modelo base y del dataset de origen.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin señales de validación por parte de la comunidad; debe tratarse como un artefacto experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_10_p04_smolvla_b32
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_10_p04
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_10_p04
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv:2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
