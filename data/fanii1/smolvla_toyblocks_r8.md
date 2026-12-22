# fanii1/smolvla_toyblocks_r8

## Resumen

SmolVLA Toy Blocks r8 es una política de visión-lenguaje-acción (VLA) de 450 millones de parámetros, desarrollada por el Grupo 8 del curso NYCU Physical AI y publicada por el usuario fanii1. Se trata de un ajuste fino de lerobot/smolvla_base orientado a una tarea robótica concreta: introducir tres bloques de juguete (puente verde, cilindro azul y triángulo rojo) en una caja de almacenamiento mediante un brazo Franka simulado en Isaac Sim.

El modelo resuelve el problema de control robótico guiado por lenguaje dentro de un entorno simulado, combinando observaciones visuales (cámara frontal y de muñeca), el estado articular del brazo y una instrucción textual. Es relevante porque demuestra que un VLA de tamaño moderado puede alcanzar una fiabilidad muy alta (99,5 % en pruebas locales y 100 % en la clasificación pública del curso) en una tarea de manipulación con condiciones aleatorizadas de posición y luz.

Arquitectura SmolVLA con un modelo de visión-lenguaje congelado y un experto de acción entrenado, con 450.046.176 parámetros totales, licencia Apache 2.0 y pesos en formato safetensors dentro de la librería LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), modelo de vision-lenguaje congelado + experto de accion entrenado |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en ingles segun los ejemplos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot, tamano del repo 0,9 GB) |

## Arquitectura y entrenamiento

SmolVLA es una política de visión-lenguaje-acción que combina un modelo de visión-lenguaje congelado con un experto de acción entrenado. En este ajuste fino solo se entrenaron el experto de acción y las proyecciones de estado y acción; el modelo de visión-lenguaje permaneció congelado. La política recibe dos imágenes de 3×480×640 (cámara frontal y de muñeca), un vector de estado de 9 dimensiones (7 articulaciones del brazo y 2 de los dedos) y una instrucción textual, y produce 8 valores de acción: 7 objetivos absolutos de articulación en radianes y una orden de pinza (menor que 0 cierra, mayor o igual que 0 abre).

El entrenamiento se realizó sobre el conjunto fanii1/toyblocks_r8 (827 episodios, 866.239 fotogramas) durante 30.000 pasos con tamaño de lote 32, optimizador AdamW con tasa de aprendizaje 1e-4, calentamiento y decaimiento coseno hasta 2,5e-6, en una única RTX 5070 Ti durante aproximadamente 4 horas. El autor documenta una corrección de relleno (padding): en LeRobot 0.4.4 la política busca una máscara llamada `actions_id_pad`, pero el conjunto de datos proporciona `action_is_pad`, y sin la corrección las acciones de relleno repetidas al final de cada episodio se aprenden como acciones reales de "mantener quieto". La política se ejecuta a 60 Hz y predice 50 acciones de una vez, ejecutándolas todas antes de volver a predecir; el autor recomienda mantener `n_action_steps = 50`.

## Capacidades

- Control robótico de manipulación guiado por lenguaje: coloca tres bloques de juguete en una caja con un brazo Franka simulado.
- Comprensión de instrucciones textuales que nombran los bloques por forma o por color.
- Percepción visual multimodal con dos cámaras simultáneas (frontal y de muñeca) a resolución 3×480×640.
- Fusión de estado propioceptivo (9 dimensiones) con observaciones visuales y texto.
- Predicción de acciones en bloque (50 acciones por planificación) a 60 Hz.
- Robustez a aleatorización de posición de bloques (±3 cm en entrenamiento, probado hasta ±6 cm) e iluminación (intensidad 2500–8000, 3000–6500 K).
- No dispone de tool calling, modo de razonamiento ni capacidades de audio.

## Casos de uso

- Evaluación académica de políticas VLA: el modelo se integra en el script de evaluación oficial del curso mediante `scripts/rollout.py` con `--policy_type=lerobot-smolvla`, permitiendo reproducir los resultados con semillas fijas (205–212) y 50 ejecuciones por semilla.
- Investigación en manipulación robótica simulada: sirve como punto de partida para estudiar el efecto de la frecuencia de replanificación (el autor observó que replanificar más a menudo reduce la tasa de éxito en versiones tempranas) y de la aleatorización de dominio.
- Aprendizaje por imitación en entornos Isaac Sim: el modelo demuestra un flujo completo de ajuste fino desde lerobot/smolvla_base con 827 episodios, útil como referencia metodológica para proyectos similares.
- Pruebas de estrés de robustez: el modelo ha sido evaluado bajo condiciones fuera de distribución (posiciones ±4,5 cm y ±6 cm, luz tenue y cálida, luz brillante y fría), lo que permite usarlo como banco de pruebas de generalización.
- Integración con LeRobot 0.4.4: la carga mediante `SmolVLAPolicy.from_pretrained` y `make_pre_post_processors` facilita su incorporación en pipelines existentes de la librería, incluyendo ejecución en CPU con `preprocessor_overrides`.
- Docencia y prototipado de robótica: al ser un modelo de 450 M de parámetros con licencia Apache 2.0 y un repositorio de 0,9 GB, es adecuado para prácticas de laboratorio y demostraciones de VLA sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Modelo | Prueba local | Clasificacion publica |
|---|---|---|
| r7 (version anterior) | 394/400 (98,5 %) | 98 % |
| r8 (este modelo) | 398/400 (99,5 %) | 100 % |

Semillas 205–212, 50 ejecuciones por semilla con el script oficial de evaluación del curso. El autor señala que la diferencia local entre r8 y r7 es pequeña (4 de 400 ejecuciones).

Prueba de estrés, 50 ejecuciones por condición:

| Condicion | Exito |
|---|---|
| Rangos oficiales | 49/50 |
| Posiciones de bloques ±4,5 cm | 48/50 |
| Posiciones de bloques ±6 cm | 47/50 |
| Luz tenue y calida | 50/50 |
| Luz brillante y fria | 50/50 |

El modelo tuvo éxito en 562 de 567 ejecuciones iniciadas dentro de la cobertura de entrenamiento y en 31 de 33 fuera de ella.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,9 GB en safetensors y el modelo tiene 450 M de parámetros, por lo que la inferencia en precisión nativa requiere del orden de 1–2 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: el autor entrenó en una RTX 5070 Ti; los procesadores guardados esperan una GPU CUDA.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; en CPU es posible pasando `preprocessor_overrides={"device_processor": {"device": "cpu"}}`.
- Opciones de despliegue: LeRobot 0.4.4 (`SmolVLAPolicy.from_pretrained`), script de evaluación del curso con `--device=cuda --enable_cameras --headless`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la política se ejecuta a 60 Hz y predice 50 acciones por planificación; no se publican cifras de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA Toy Blocks r8 | 450.046.176 | no disponible | 398/400 local, 100 % leaderboard | apache-2.0 | Hugging Face (fanii1/smolvla_toyblocks_r8) |
| SmolVLA Toy Blocks r7 | no disponible | no disponible | 394/400 local, 98 % leaderboard | no disponible | version anterior del mismo autor |
| lerobot/smolvla_base | no disponible | no disponible | no disponible (modelo base) | no disponible | Hugging Face (lerobot/smolvla_base) |

No se dispone de datos de otros modelos VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Todos los fallos observados (2 oficiales y 6 de estrés) ocurren en el puente verde: es empujado y girado, o vuelca, y la política no se recupera.
- El modelo se entrenó y evaluó únicamente en simulación y en esta única tarea; no ha sido probado en un robot real.
- La cobertura de entrenamiento limita la generalización: fuera de los rangos de posición, iluminación y redacción cubiertos, la tasa de éxito cae (31 de 33 en las pruebas realizadas).
- Los procesadores guardados esperan una GPU CUDA; en CPU es necesario aplicar la anulación del procesador de dispositivo.
- Requiere mantener `n_action_steps = 50`; replanificar con más frecuencia redujo la tasa de éxito en pruebas de una versión temprana.
- La corrección de padding (`actions_id_pad` frente a `action_is_pad`) es necesaria para reentrenar, aunque no para ejecutar el modelo.
- No se especifican sesgos, riesgos de alucinación ni limitaciones de idioma más allá de que las instrucciones de ejemplo están en inglés.
- La licencia Apache 2.0 permite uso comercial, pero el modelo solo es válido para la tarea simulada descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fanii1/smolvla_toyblocks_r8
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Conjunto de datos: https://huggingface.co/datasets/fanii1/toyblocks_r8
- Articulo SmolVLA: https://arxiv.org/abs/2506.01844
- Codigo del proyecto: https://github.com/fani8j/physical-ai26-course-project
- Repositorio del curso: https://github.com/HCIS-lab/physical-ai26-course-project
