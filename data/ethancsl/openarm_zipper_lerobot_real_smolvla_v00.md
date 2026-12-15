# ethanCSL/openarm_zipper_lerobot_real_smolvla_v00

## Resumen

`ethanCSL/openarm_zipper_lerobot_real_smolvla_v00` es una política de robótica de tipo vision-language-action (VLA) obtenida por ajuste fino de `lerobot/smolvla_base`, el modelo SmolVLA presentado en el artículo arXiv 2506.01844. El autor, ethanCSL, la ha entrenado con la librería LeRobot 0.6.2 sobre el conjunto de datos propio `ethanCSL/openarm_zipper_lerobot_real_v00`, compuesto por 30 episodios y 15.451 fotogramas a 30 FPS de una tarea concreta de manipulación: sujetar una bolsa con cremallera con la mano izquierda y cerrarla con la derecha.

El modelo no genera texto ni responde instrucciones libres: es una política de imitación que consume el estado articular (vector de 6 dimensiones) y tres cámaras RGB de 256x256 píxeles, y produce un vector de acción continuo de 16 dimensiones a 30 Hz. Su relevancia radica en que SmolVLA está diseñado para ser compacto y ejecutable en hardware de consumo, lo que permite desplegar políticas VLA en robots de bajo coste como la plataforma `openarm_umeow`.

Los pesos suman 450.046.176 parámetros (aproximadamente 450 M) en formato safetensors, con un repositorio de 1,8 GB, y se distribuyen bajo licencia Apache 2.0. Es un ejemplo representativo del flujo actual de LeRobot: grabar demostraciones con un robot real, ajustar una política preentrenada y publicarla en el Hub para reproducir la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; codificador visual y de lenguaje con cabeza de política de acciones (detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 450.046.176 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (no aplica en el sentido de ventana de texto; la política opera sobre observaciones por paso) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la tarea se especifica en inglés: "Hold the zipper bag with the left hand and zip it closed with the right hand.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | `lerobot/smolvla_base` |
| Tipo de robot | `openarm_umeow` |
| Cámaras | `body_cam`, `wrist_cam`, `right_wrist_cam` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entradas visuales | `observation.images.camera1`, `camera2`, `camera3`, forma `(3, 256, 256)` |
| Salida | `action`, forma `(16,)` |
| Frecuencia de datos | 30 FPS |
| Tamaño del repositorio | 1,8 GB |

## Arquitectura y entrenamiento

SmolVLA es un modelo vision-language-action compacto que combina percepción visual y comprensión del lenguaje con la generación de acciones motoras, y que según el artículo asociado (arXiv 2506.01844) logra rendimiento competitivo con un coste computacional reducido y puede desplegarse en hardware de consumo. En esta ficha concreta no se detallan la composición interna del codificador visual, el modelo de lenguaje ni el mecanismo de fusión, por lo que esos extremos quedan como no disponibles.

El ajuste fino se realizó con LeRobot 0.6.2 durante 20.000 pasos, con tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 0,0001 y semilla 1000. El conjunto de entrenamiento `ethanCSL/openarm_zipper_lerobot_real_v00` contiene 30 episodios y 15.451 fotogramas a 30 FPS de una única tarea de manipulación con una bolsa de cremallera. No se documenta en la información disponible si hubo aumento de datos, mezcla con otros datasets, ni fases de refuerzo o preferencias; al tratarse de aprendizaje por imitación supervisado, no se reporta RLHF ni DPO.

## Capacidades

- Generación de acciones motoras continuas de 16 dimensiones a partir de observaciones multimodales (estado articular de 6 dimensiones y tres vistas de cámara de 256x256).
- Percepción visual multi-cámara: cuerpo, muñeca y muñeca derecha, lo que permite condicionar la acción en función de la vista egocéntrica y de las vistas de las pinzas.
- Ejecución de una tarea de manipulación específica: sujetar una bolsa con cremallera con la mano izquierda y cerrarla con la derecha.
- Control reactivo a 30 Hz, adecuado para bucles de control de robots manipuladores.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` para ejecución y `lerobot-train` para reentrenamiento.
- No es un modelo de propósito general: no se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, tool calling, agentes multi-paso ni conversación multilingüe.

## Casos de uso

- Automatización de tareas de empaquetado con cremallera: la política ejecuta la secuencia de sujeción y cierre sobre una bolsa en un puesto de trabajo real, usando las tres cámaras para localizar la cremallera y coordinar ambas manos.
- Punto de partida para ajuste fino en tareas de manipulación bimanual: al estar construida sobre `lerobot/smolvla_base`, sirve como inicialización para nuevas tareas con el mismo robot `openarm_umeow` y el mismo esquema de observaciones.
- Banco de pruebas de despliegue en hardware de consumo: su tamaño de 450 M parámetros y su diseño orientado a hardware asequible permiten validar pipelines de inferencia VLA en GPUs de gama media.
- Investigación en aprendizaje por imitación con pocos datos: el conjunto de entrenamiento tiene solo 30 episodios, lo que lo convierte en un caso de estudio útil para analizar el rendimiento de SmolVLA en regímenes de datos reducidos.
- Replicación de experimentos de robótica: el repositorio incluye el comando `lerobot-rollout` con los nombres de cámara y la cadena de tarea, lo que facilita reproducir la evaluación en un robot equivalente.
- Generación de datos sintéticos o aumentados para entrenamiento: ejecutando la política en el robot se pueden grabar nuevos episodios que alimenten iteraciones posteriores del conjunto de datos.
- Docencia y demostraciones de VLA: sirve para ilustrar el ciclo completo grabación-datos-entrenamiento-despliegue con LeRobot en un caso concreto y acotado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación en robot real para esta política ("No evaluation results have been provided for this policy yet."), por lo que no hay tasas de éxito, ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (450 M parámetros en safetensors, repositorio de 1,8 GB), la inferencia en precisión completa requeriría del orden de 2 GB de VRAM solo para pesos, más el coste de procesar tres imágenes de 256x256 por paso; esta cifra es una estimación y no un dato publicado.
- GPU recomendadas: no disponibles. El artículo de SmolVLA indica que el modelo está pensado para hardware de consumo, pero la ficha no enumera modelos concretos.
- Compatibilidad con GPU de consumo: el diseño de SmolVLA está orientado a hardware asequible según el artículo, aunque no se especifica en esta ficha qué tarjetas concretas se han probado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=ethanCSL/openarm_zipper_lerobot_real_smolvla_v00`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles. La política está entrenada con datos a 30 FPS, lo que sugiere un objetivo de control a 30 Hz, pero no se reportan mediciones de latencia ni de frecuencia efectiva de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / observaciones | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ethanCSL/openarm_zipper_lerobot_real_smolvla_v00` | 450.046.176 | Estado (6,) + 3 cámaras 256x256; salida (16,) | Cierre de bolsa con cremallera en `openarm_umeow` | Apache 2.0 | Hugging Face Hub |
| `lerobot/smolvla_base` | No disponible en la información proporcionada | No disponible | Política VLA base para ajuste fino | No disponible en la información proporcionada | Hugging Face Hub |
| Otras políticas LeRobot ajustadas | No disponible | No disponible | Tareas diversas de manipulación | Variable | Hugging Face Hub |

La comparación cuantitativa con alternativas no está disponible: no se han encontrado en la información proporcionada datos de parámetros, contexto ni rendimiento de modelos comparables. La única referencia directa es el modelo base `lerobot/smolvla_base`, del que este modelo es un ajuste fino.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse con 30 episodios de una única tarea, la política hereda la distribución estrecha de ese conjunto (posiciones, iluminación, objetos y configuración de cámara concretos).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de generalización pobre: fuera de la distribución de entrenamiento la política puede producir acciones erráticas sin señal de confianza.
- Limitaciones de contexto o idioma: la tarea está definida en inglés y asociada a un robot y a un esquema de observaciones concretos (`openarm_umeow`, tres cámaras con nombres específicos). No hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: no hay evaluación publicada en robot real, por lo que no existe evidencia de tasa de éxito; el número de episodios es bajo (30) y la tarea es única; la política depende de la calibración del robot y de la coincidencia exacta de los nombres de cámara; el repositorio ocupa 1,8 GB y no se documentan cuantizaciones para reducir huella.
- Fecha de creación y actualización en el Hub: 2026-12-12 y 2026-12-14 respectivamente, con 49 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_zipper_lerobot_real_smolvla_v00
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Conjunto de datos: https://huggingface.co/datasets/ethanCSL/openarm_zipper_lerobot_real_v00
- Visualización del conjunto de datos: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_zipper_lerobot_real_v00
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844 (arXiv 2506.01844)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
