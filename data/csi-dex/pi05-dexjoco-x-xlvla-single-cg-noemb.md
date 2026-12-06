# CSI-Dex/pi05-dexjoco-x-xlvla-single-cg-noemb

## Resumen

pi05-dexjoco-x-xlvla-single-cg-noemb es un ajuste fino (fine-tune) completo del modelo base lerobot/pi05_base, desarrollado por CSI-Dex para manipulación diestra robótica. El modelo parte de pi0.5, una política visio-lenguaje-acción (VLA) de tipo transformer, y se especializa en generalización de composición sobre el conjunto de datos DexJoCo-X, que cubre tres tareas de manipulación con siete manos robóticas distintas. Con 3.616.769.814 parámetros (aproximadamente 3,6 mil millones), se distribuye en formato safetensors dentro de un repositorio de 14,5 GB.

La innovación principal del checkpoint es el uso de un espacio de acciones XL-VLA de 38 dimensiones (6 para el brazo más 32 latentes) y la eliminación del nombre de la mano en el prompt de instrucción. Esto permite al modelo generalizar entre distintas morfologías de mano sin que el identificador de la mano aparezca en la entrada. El entrenamiento se realizó durante 30.000 pasos con semilla 42 y batch global de 128, con ajuste fino completo incluyendo el modelo de lenguaje.

Es relevante porque aborda uno de los problemas abiertos en robótica con modelos VLA: la generalización de composición, es decir, combinar tareas y morfologías no vistas conjuntamente durante el entrenamiento. El modelo reserva tres celdas para evaluación (hammer_nail con xhand, pick_bucket con allegro y single_hand_hanoi con wuji), lo que lo convierte en una referencia útil para investigadores que trabajan en políticas de manipulación multi-mano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en pi0.5, transformer |
| Parametros totales | 3.616.769.814 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de pi0.5 (lerobot/pi05_base), una política visio-lenguaje-acción que combina un modelo de lenguaje con entradas visuales y produce acciones motoras. El ajuste fino es completo, incluyendo el modelo de lenguaje (variable DXJX_FREEZE_LANGUAGE=0), lo que implica que se actualizaron todos los parámetros del modelo base y no solo las cabezas de acción. El espacio de acciones empleado es XL-VLA, con 6 dimensiones para el brazo y 32 dimensiones latentes, sumando 38 dimensiones (denominado single_right38).

Los datos de entrenamiento provienen de DexJoCo-X training_v1, con 50 demostraciones por celda. Se entrenaron tres tareas (hammer_nail, pick_bucket y single_hand_hanoi) sobre siete manos (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji y xhand), cubriendo 18 celdas en total. La innovación clave es la eliminación del prefijo "Embodiment: <hand>." de las instrucciones públicas de DexJoCo-X mediante la función clean() del script training/dexjoco_prompt.py, tanto en entrenamiento como en evaluación. El checkpoint incluye latent_stats.json y prompt.json con la marca strip_embodiment. El entrenamiento se ejecutó durante 30.000 pasos con semilla 42 y batch global de 128 (32 por cada una de 4 GPU B200).

## Capacidades

- Manipulación robótica diestra: genera acciones de 38 dimensiones para brazos y manos robóticas a partir de instrucciones en lenguaje natural e imágenes.
- Generalización de composición: entrenado para combinar tareas y morfologías de mano, con celdas reservadas para evaluar combinaciones no vistas.
- Control multi-mano: soporta siete morfologías de mano distintas (allegro, inspire, leap, linkerhand_l20, sharpa_wave, wuji, xhand) sin que el nombre de la mano aparezca en el prompt.
- Ejecución de tareas específicas: martilleo con clavo (hammer_nail), recogida de cubos (pick_bucket) y torre de Hanoi a una mano (single_hand_hanoi).
- Política visio-lenguaje-acción: integra percepción visual, comprensión del lenguaje y generación de acciones en un único modelo.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general, código ni matemáticas.

## Casos de uso

- Investigación en generalización de composición: el modelo sirve como referencia para estudiar cómo una política VLA transfiere tareas entre morfologías de mano, gracias a las tres celdas reservadas (hammer_nail:xhand, pick_bucket:allegro, single_hand_hanoi:wuji) que permiten medir la capacidad de generalización sin fuga de datos.
- Manipulación con múltiples efectores finales: permite desplegar una misma política sobre siete manos robóticas distintas sin reentrenar, lo que simplifica la integración en laboratorios con hardware heterogéneo.
- Automatización de tareas de ensamblaje simples: el modelo puede ejecutar martilleo con clavo en entornos controlados, útil para prototipos de líneas de montaje que requieren inserción de elementos.
- Recogida y clasificación de objetos: la tarea pick_bucket lo hace adecuado para escenarios de picking en almacenes o laboratorios donde se manipulan recipientes.
- Manipulación fina de una sola mano: la tarea single_hand_hanoi sirve para evaluar destreza en tareas de precisión con objetos pequeños, aplicable a prototipos de manipulación de precisión.
- Base para fine-tuning en robótica: al ser un ajuste fino completo de pi05_base con código de entrenamiento publicado, sirve como punto de partida para adaptar políticas VLA a nuevos conjuntos de datos y morfologías.
- Evaluación comparativa de políticas VLA: útil como baseline en estudios que comparan estrategias de prompt (con y sin nombre de mano) o espacios de acción (XL-VLA frente a alternativas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 3.616.769.814 parámetros en safetensors, los pesos en precisión de 16 bits ocupan aproximadamente 7,2 GB; el repositorio de 14,5 GB sugiere pesos en fp32 o múltiples ficheros. La inferencia requiere además memoria para activaciones y entradas visuales.
- GPU recomendadas: el entrenamiento se realizó en 4 GPU B200 con batch de 32 por GPU. Para inferencia, se recomienda al menos una GPU con 16-24 GB de VRAM (A100, H100, L40S o RTX 4090) para evitar cuantización.
- GPU de consumo: probablemente cabe en una RTX 4090 (24 GB) en fp16 para inferencia, aunque no se han publicado mediciones oficiales.
- Opciones de despliegue: no se documentan explícitamente; al ser un modelo de robótica basado en LeRobot, se espera integración con el ecosistema LeRobot. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-dexjoco-x-xlvla-single-cg-noemb | 3,6 mil millones | no disponible | Manipulación diestra multi-mano | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Política VLA general | no disponible | Hugging Face |
| Modelos VLA alternativos (p. ej. OpenVLA, RT-2) | no disponible en la información | no disponible | Manipulación robótica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tres tareas concretas (hammer_nail, pick_bucket, single_hand_hanoi) y siete manos; su uso fuera de ese dominio no está validado.
- El prompt debe limpiarse eliminando el prefijo "Embodiment: <hand>." antes de la inferencia, tal como se hizo en entrenamiento; de lo contrario, el comportamiento puede degradarse.
- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita hasta confirmación del autor.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas; al ser un modelo de acción y no de texto general, estos riesgos se manifiestan como fallos de política (acciones incorrectas) más que como texto inventado.
- El modelo se entrenó con solo 50 demostraciones por celda, lo que puede limitar la robustez ante variaciones de entorno no representadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- No se han publicado benchmarks ni métricas de éxito en las tareas reservadas, por lo que el rendimiento real es desconocido.
- La fecha de creación indicada (2026-12-06) es futura respecto a la información habitual; conviene verificar la integridad y procedencia del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/CSI-Dex/pi05-dexjoco-x-xlvla-single-cg-noemb
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Código de entrenamiento: https://github.com/HyeonseokE/cross_dex
