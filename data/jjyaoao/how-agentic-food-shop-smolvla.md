# jjyaoao/how-agentic-food-shop-smolvla

## Resumen

El modelo `how-agentic-food-shop-smolvla` es un ajuste fino (finetune) de `lerobot/smolvla_base`, un modelo de visión-lenguaje-acción (VLA) orientado a robótica. Lo publica el usuario jjyaoao dentro del material educativo del capítulo 9 de su proyecto "How Agentic", y su propósito es servir como ejemplo didáctico de cómo se conecta una política robótica a un bucle agéntico cerrado, no como un sistema de cocina de propósito general.

El modelo está especializado en una tarea concreta de manipulación bimanual: colocar una hamburguesa y patatas fritas en un plato dentro del simulador RoboTwin. Recibe tres flujos de cámara RGB a 640×480, un vector de estado del robot de 14 dimensiones y una instrucción en lenguaje natural, y devuelve bloques de acción de 50×14. El checkpoint publicado corresponde al paso 8.000 de entrenamiento, seleccionado según cinco escenarios de desarrollo.

Su relevancia es fundamentalmente pedagógica y de investigación: ilustra la interfaz entre percepción visual, instrucción lingüística y acción motora, además de mecanismos de verificación en bucle cerrado. No se han publicado resultados de benchmarks estándar y no existe validación en robot físico; todas las pruebas se han realizado en simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en SmolVLA (SmolVLM2 como backbone visión-lenguaje); no se detalla la configuración interna exacta |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint base `lerobot/smolvla_base` (commit fijo `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`), que implementa una política de visión-lenguaje-acción sobre el backbone SmolVLM2. La entrada combina tres cámaras RGB (vista superior y dos muñecas), un estado del robot de 14 dimensiones y una instrucción de tarea; la salida es un bloque de 50 pasos de acción de 14 dimensiones, de los cuales el bucle de control ejecuta los 10 primeros antes de capturar una nueva observación.

El entrenamiento se realizó con demostraciones del entorno RoboTwin en la tarea `place_burger_fries`. No se especifican el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO; el autor indica únicamente que el paso 8.000 se eligió evaluando cinco escenarios de desarrollo. El paquete de publicación incluye los pesos, la configuración del procesador (SmolVLM2 fijo) y `train-stats.json`, con parámetros de normalización calculados exclusivamente a partir de las demostraciones de entrenamiento, que deben usarse junto con los pesos. No se incluyen demostraciones, materiales de escena ni estado del optimizador.

## Capacidades

- Generación de acciones robóticas bimanuales a partir de observaciones visuales multicámara e instrucción en lenguaje natural.
- Percepción visual con tres cámaras simultáneas (superior y dos muñecas) a 640×480.
- Comprensión de instrucciones de tarea en chino e inglés.
- Producción de bloques de acción de horizonte 50 (ejecución de los 10 primeros pasos por ciclo).
- Operación en bucle cerrado: recaptura de imagen tras cada bloque de acciones ejecutado.
- Integración con un servidor de política (`policy_server.py`) que expone una interfaz de acciones por red.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM conversacional; no debe usarse como API de chat.

## Casos de uso

- Docencia de interfaces visión-lenguaje-acción: el modelo sirve para que estudiantes observen cómo se transforma una instrucción y tres imágenes en un vector de acciones, usando el servidor de política incluido y el entorno de simulación del capítulo 9.
- Investigación en políticas VLA: como punto de partida para experimentar con ajuste fino sobre `lerobot/smolvla_base` en tareas de manipulación bimanual dentro de RoboTwin.
- Estudio de bucle cerrado y verificación: permite analizar cómo la recaptura de imágenes cada 10 pasos afecta a la corrección de errores en tareas de ensamblaje simple.
- Evaluación de robustez ante cambios de escena: útil para medir la caída de éxito al variar cámaras, controladores o disposición de objetos, tal como advierte el autor.
- Reproducción de experimentos educativos: el repositorio incluye `release.json` con sumas de verificación de pesos y configuración, lo que facilita la reproducibilidad en laboratorio.
- Prototipado de pipelines de robótica simulada: integración del servidor de política con registros de peticiones (`policy-requests.jsonl`) para depurar latencias y secuencias de acción.

## Benchmarks y rendimiento

El autor reporta una evaluación cualitativa en 20 escenarios de simulación no usados para la selección del modelo:

| Evaluación | Base (`smolvla_base`) | Este modelo |
|---|---|---|
| Tareas completadas en 20 escenarios de simulación | 0/20 | 6/20 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 1,2 GB en safetensors, lo que sugiere que la inferencia en precisión completa puede caber en GPUs de consumo, pero no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada; por tamaño de pesos es plausible en tarjetas con 8 GB o más, pero no hay dato oficial.
- Despliegue: servidor de política propio (`shared/policy_server.py`) con argumentos `--checkpoint`, `--processor`, `--stats`, `--port` y `--log`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jjyaoao/how-agentic-food-shop-smolvla` | no disponible | no disponible | 6/20 en escenarios de simulación | Apache 2.0 | Hugging Face |
| `lerobot/smolvla_base` (base) | no disponible | no disponible | 0/20 en los mismos escenarios | no disponible en la información | Hugging Face |
| Otras políticas VLA (p. ej. OpenVLA, π0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ámbito muy restringido: entrenado solo para la tarea `place_burger_fries` en RoboTwin; no es un robot de cocina general.
- Sin validación en hardware real: el autor indica que solo se ha comprobado en simulación física.
- Sensibilidad a cambios de cámara, controlador o disposición de objetos, que pueden reducir drásticamente la tasa de éxito.
- Requiere usar `train-stats.json` junto con los pesos; omitirlo invalida las predicciones.
- No debe exponerse como API de chat: el servidor devuelve acciones, no texto conversacional.
- Riesgo de sobreajuste a las demostraciones de entrenamiento y de fallo en escenarios fuera de distribución.
- No se documentan sesgos, pero al ser un modelo pequeño y especializado su cobertura lingüística se limita a instrucciones simples en chino e inglés.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validación física desaconseja su despliegue en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jjyaoao/how-agentic-food-shop-smolvla
- Código del capítulo 9: https://github.com/jjyaoao/how-agentic/tree/main/code/chapter09
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Repositorio del proyecto How Agentic: https://github.com/jjyaoao/how-agentic
