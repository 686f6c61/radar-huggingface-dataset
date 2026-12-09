# mongster7/smolvla_dice_50k

## Resumen

SmolVLA dice 50k es una política visión-lenguaje-acción (VLA) para robótica obtenida mediante ajuste fino de `lerobot/smolvla_base` sobre demostraciones de manipulación con el robot móvil LeKiwi (XLeRobot). La tarea concreta es "Put the red dice in the basket" (introducir el dado rojo en la cesta), ejecutada por un manipulador de 9 grados de libertad: brazo de 6 DoF más base móvil de 3 DoF. El modelo lo publica el usuario mongster7 en Hugging Face bajo licencia Apache 2.0 y está pensado para ejecutarse con el stack LeRobot.

El modelo tiene 450.046.176 parámetros (unos 450 M), de los cuales solo 99,9 M (el 22 %) se entrenaron durante el ajuste fino; el codificador visual y el backbone VLM permanecieron congelados (`train_expert_only=True`). Se entrenó durante 50.000 pasos (aproximadamente 15,3 épocas sobre 21 episodios y 26.178 fotogramas a 30 fps) con un único GPU RTX 5070 Laptop de 8 GB en 2 h 45 min, lo que lo convierte en un ejemplo de ajuste fino de bajo coste sobre hardware de consumo.

Su relevancia es práctica más que de estado del arte: demuestra el flujo completo de LeRobot para llevar una política VLA preentrenada a un robot móvil real con datos piloto escasos, y publica los diez checkpoints intermedios (cada 5.000 pasos) para permitir comparaciones y reanudación del entrenamiento. No es un modelo de propósito general ni un LLM: es una política de control robótico de un solo task.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA): codificador visual + backbone VLM congelados + experto de acción entrenable |
| Parametros totales | 450.046.176 (≈450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se entrenó con AMP; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | no disponible (la tarea se especifica en inglés: "Put the red dice in the basket") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La arquitectura subyacente es SmolVLA, una política VLA que combina un codificador visual y un backbone de modelo visión-lenguaje con un módulo experto que produce acciones. En este ajuste fino se congelaron el codificador visual y el backbone VLM, y solo se entrenó el experto (99,9 M de parámetros, el 22 % del total). La entrada es una imagen frontal de 640×480 más el estado del robot de 9 dimensiones (brazo 6 DoF + base 3 DoF), y la salida son acciones de la misma dimensionalidad.

El entrenamiento usó el dataset `kms0429/xle_pilot_onearm_dice_front_21ep`: 21 episodios, 26.178 fotogramas a 30 fps, una sola cámara frontal. Se realizaron 50.000 pasos con batch size 8, precisión AMP y un único RTX 5070 Laptop de 8 GB, en 2 h 45 min. La curva de pérdida bajó de 1,973 en el paso 100 a 0,042 en el paso 50.000, con convergencia aproximada a partir del paso 25.000 (0,044). El autor recomienda reproducir con 25.000 pasos si se repite el experimento a la misma escala.

## Capacidades

- Control robótico de manipulación: genera acciones de brazo (6 DoF) y base móvil (3 DoF) a partir de una imagen frontal y del estado del robot.
- Ejecución de una tarea concreta de pick-and-place: "Put the red dice in the basket".
- Condicionamiento por lenguaje de la tarea: la instrucción se pasa como `single_task` en el comando de LeRobot.
- Integración nativa con LeRobot: compatible con `lerobot-record` y el tipo de robot `lekiwi_client`.
- Checkpoints intermedios reanudables: incluye `training_state` (optimizador, scheduler, RNG) cada 5.000 pasos.
- No dispone de tool calling, function calling, razonamiento multi-paso, visión general, audio ni modo thinking; no es un modelo conversacional.

## Casos de uso

- Reproducción del experimento de pick-and-place: ejecutar la política sobre un LeKiwi real con `lerobot-record` y la instrucción "Put the red dice in the basket", usando el rename de cámara documentado (`observation.images.front` → `observation.images.camera1`).
- Base para ajuste fino en nuevas tareas de un solo brazo: partir de este checkpoint (o del base) y reentrenar el experto con un dataset propio de pocos episodios, como se hizo aquí con 21 episodios.
- Evaluación comparativa de checkpoints: descargar checkpoints concretos (por ejemplo `checkpoints/025000/pretrained_model`) y comparar su comportamiento en banco frente al de 50.000 pasos para detectar sobreajuste.
- Docencia y prototipado en robótica de bajo coste: el entrenamiento completo cabe en una GPU de portátil de 8 GB en menos de 3 horas, lo que lo hace adecuado para laboratorios con recursos limitados.
- Reanudación de entrenamientos: usar los `training_state` publicados para continuar el ajuste fino desde cualquier checkpoint sin reiniciar desde cero.
- Referencia de pipeline LeRobot para robots móviles: sirve como ejemplo de integración de base móvil de 3 DoF con brazo de 6 DoF en el formato de datos y comandos de LeRobot.
- Pruebas de robustez de políticas VLA con datos piloto: medir la degradación de la parte móvil cuando el dominio de preentrenamiento no cubre esa distribución (brazo fijo de 6 DoF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la curva de pérdida de entrenamiento:

| Paso | Pérdida |
|---:|---:|
| 100 | 1,973 |
| 5.000 | 0,138 |
| 15.000 | 0,067 |
| 25.000 | 0,044 |
| 50.000 | 0,042 |

El autor indica que la tasa de éxito en robot real no se ha medido.

## Requisitos de hardware

- Entrenamiento documentado: 1× RTX 5070 Laptop con 8 GB de VRAM, batch size 8, precisión AMP, 2 h 45 min para 50.000 pasos.
- Inferencia: no se documenta la VRAM necesaria; con 450 M de parámetros en safetensors y precisión AMP, la huella de pesos es de aproximadamente 0,9 GB en fp16, a lo que hay que sumar el codificador visual y el backbone VLM congelados y los buffers de inferencia (estimación, no dato publicado).
- GPU recomendadas: no disponibles; el propio entrenamiento se hizo en una GPU de consumo de 8 GB, por lo que es plausible ejecutarlo en GPUs consumer similares (estimación).
- Cabe en GPU consumer: sí, según el hardware de entrenamiento reportado (RTX 5070 Laptop 8 GB).
- Opciones de despliegue: stack LeRobot (`lerobot-record` con `--policy.path`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla_dice_50k (este) | 450 M (99,9 M entrenables) | no disponible | Pick-and-place con LeKiwi (9 DoF) | Apache 2.0 | Hugging Face, 35 descargas |
| lerobot/smolvla_base | no disponible en la información | no disponible | Política VLA base preentrenada | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas VLA comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa.

## Limitaciones y advertencias

- La base móvil de 3 DoF no está cubierta por la distribución de preentrenamiento de `smolvla_base` (brazo fijo de 6 DoF); con solo 21 episodios, el rendimiento de la parte móvil puede ser inferior al del brazo.
- Datos piloto de una sola tarea, una sola cámara y un solo entorno; la tasa de éxito en robot real no se ha medido.
- Entrenamiento de aproximadamente 15 épocas, con riesgo de sobreajuste; el autor recomienda comparar con el checkpoint de 25.000 pasos.
- Requiere coincidencia exacta de claves de cámara: el dataset usó `observation.images.front`, por lo que en inferencia hay que aplicar el `rename_map` a `observation.images.camera1`.
- Es una política de control, no un modelo de lenguaje: no admite conversación, tool calling ni razonamiento general.
- No se documentan sesgos, comportamiento multilingüe ni cuantizaciones; no hay datos sobre robustez ante cambios de iluminación, posición de cámara u objetos distintos al dado rojo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo depende del checkpoint base `lerobot/smolvla_base`, cuyas condiciones deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mongster7/smolvla_dice_50k
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/kms0429/xle_pilot_onearm_dice_front_21ep
- Copia del dataset del autor: https://huggingface.co/datasets/mongster7/xle_pilot_onearm_dice_front_21ep
- Visualización del dataset (episodio 0): https://huggingface.co/spaces/lerobot/visualize_dataset?path=%2Fmongster7%2Fxle_pilot_onearm_dice_front_21ep%2Fepisode_0
