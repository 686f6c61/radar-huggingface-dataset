# HIT-Robotics/ur5e_molmoact2_pp_yellow

## Resumen

MolmoAct2-YellowCube-BlueBin es un modelo visión-lenguaje-acción (VLA) especializado, resultado del ajuste fino del modelo base allenai/MolmoAct2 sobre el robot UR5e. Lo desarrolla HIT-Robotics y está diseñado para una única tarea de manipulación: localizar un bloque amarillo entre tres bloques de colores fijos y depositarlo en un contenedor azul. El checkpoint contiene tanto los pesos del VLM como los del experto en acciones continuas, junto con los metadatos de normalización del conjunto de posentrenamiento.

Con 5.591.928.368 parámetros (unos 5,6 mil millones) y un repositorio de 11,5 GB en formato safetensors, el modelo se distribuye bajo licencia Apache 2.0 y es compatible con la librería transformers y con endpoints. Su relevancia es acotada pero clara: sirve como política lista para evaluar en un entorno concreto de pick-and-place y como punto de partida para nuevos ajustes sobre otras morfologías de robot.

No es un modelo de propósito general: la model card indica explícitamente que no incluye código de inferencia de política y que, para ejemplos ejecutables, deben usarse otros checkpoints ajustados de la familia (MolmoAct2-LIBERO, MolmoAct2-DROID, MolmoAct2-BimanualYAM o MolmoAct2-SO100_101).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en allenai/MolmoAct2; incluye VLM y experto en acciones continuas |
| Parametros totales | 5.591.928.368 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de allenai/MolmoAct2, un modelo visión-lenguaje-acción multi-embodiment que genera acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural. El checkpoint de HIT-Robotics conserva los pesos del VLM y del experto en acciones continuas, y añade el archivo `norm_stats.json` con los metadatos de normalización correspondientes a la mezcla de posentrenamiento.

El ajuste fino se ha realizado sobre un conjunto de datos propio de pick-and-place con un UR5e: tres bloques de colores distintos colocados en posiciones fijas en el espacio de trabajo del robot, con el objetivo de localizar el bloque amarillo y arrojarlo o depositarlo en un contenedor azul. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El dataset asociado está publicado como `HIT-Robotics/ur5e_pick_and_place_yellow_stone`.

Como innovación destacable, la model card menciona la existencia de una salida intermedia interpretable (mapa de profundidad adaptativo) que puede usarse para monitorizar las acciones antes de ejecutarlas en hardware.

## Capacidades

- Generación de acciones de robot a partir de observaciones visuales e instrucciones en lenguaje natural.
- Percepción visual para localizar objetos por color (bloque amarillo) entre distractores.
- Manipulación pick-and-place: agarre, transporte y depósito en un contenedor objetivo.
- Salida de mapa de profundidad adaptativo como representación intermedia interpretable.
- Entrada image-text-to-text (etiqueta `image-text-to-text` en el repositorio).
- Compatibilidad con endpoints y con la librería transformers.
- Punto de partida para nuevo ajuste fino sobre otras morfologías (contiene pesos del VLM y del experto en acciones más normalización).
- No se documentan capacidades de tool calling, agentes multi-paso, thinking mode, audio ni multilingüismo.

## Casos de uso

- Evaluación de políticas de manipulación en laboratorio: el checkpoint está pensado para ejecutarse y evaluarse en el entorno concreto de tres bloques y contenedor azul, lo que permite medir la tasa de éxito de la política sin reentrenar.
- Base para ajuste fino en una nueva morfología: al incluir pesos del VLM y del experto en acciones junto con `norm_stats.json`, sirve como inicialización para posentrenar sobre otro robot o tarea.
- Clasificación y selección de objetos por color: la tarea de localizar el bloque amarillo entre distractores es directamente reutilizable en escenarios de selección visual.
- Automatización de pick-and-place en líneas de montaje sencillas: el modelo traduce una instrucción en lenguaje natural y una imagen en una secuencia de acciones continuas para el UR5e.
- Monitorización con salidas interpretables: el mapa de profundidad adaptativo permite inspeccionar la percepción del modelo antes de ejecutar acciones en hardware real.
- Docencia e investigación en VLA: el tamaño contenido (5,6 mil millones de parámetros) y la licencia Apache 2.0 facilitan su uso en entornos académicos para estudiar políticas visión-lenguaje-acción.
- Referencia para pipelines de simulación a real: las comprobaciones de seguridad sugeridas (rollouts en simulación, límites de acción) encajan con flujos de validación previos al despliegue físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño (5,6 mil millones de parámetros), en FP16 se necesitarían del orden de 11-12 GB solo para pesos, más memoria para activaciones y el procesador visual; en cuantizaciones de 8 o 4 bits el requisito de pesos bajaría aproximadamente a la mitad o a un cuarto, respectivamente, aunque no se documentan cuantizaciones oficiales para este checkpoint.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar viabilidad en GPUs de 24 GB o más (por ejemplo, RTX 4090, A100, H100), pero no hay datos publicados que lo confirmen.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño del repositorio (11,5 GB) sugiere que los pesos en el formato publicado ocupan más de lo que admiten muchas GPUs de consumo de gama media.
- Opciones de despliegue: transformers y endpoints compatibles según las etiquetas del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HIT-Robotics/ur5e_molmoact2_pp_yellow | 5.591.928.368 | no disponible | Pick-and-place especializado (UR5e) | Apache 2.0 | Hugging Face |
| allenai/MolmoAct2 (base) | no disponible | no disponible | VLA multi-embodiment general | no disponible | Hugging Face |
| MolmoAct2-LIBERO | no disponible | no disponible | Política ajustada para LIBERO | no disponible | Hugging Face |
| MolmoAct2-DROID | no disponible | no disponible | Política ajustada para DROID | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos checkpoints en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una tarea y un entorno concretos (tres bloques en posiciones fijas, bloque amarillo, contenedor azul); no se espera generalización fuera de esa configuración.
- Sin código de inferencia incluido: la model card indica que no incluye código de política; para ejemplos ejecutables hay que recurrir a otros checkpoints de la familia.
- Riesgo en hardware físico: el comportamiento puede variar entre morfologías, entornos y configuraciones de hardware; es obligatorio validar las salidas antes de ejecutar en un robot real.
- Necesidad de comprobaciones de seguridad: se recomienda monitorizar mediante el mapa de profundidad adaptativo, rollouts en simulación y límites de acción (velocidad, espacio de trabajo, par, fuerza de contacto), además de usar parada de emergencia y supervisión humana.
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no evaluado en la información disponible; en un VLA, el equivalente sería generar acciones no válidas para la escena.
- Idiomas: no disponibles; no se especifica si las instrucciones en lenguaje natural funcionan en castellano.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad de validar la seguridad en producción recae en el usuario.
- Contexto y cuantizaciones: sin datos publicados, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HIT-Robotics/ur5e_molmoact2_pp_yellow
- Repositorio de archivos: https://huggingface.co/HIT-Robotics/ur5e_molmoact2_pp_yellow/tree/main
- Dataset asociado: https://huggingface.co/datasets/HIT-Robotics/ur5e_pick_and_place_yellow_stone/tree/main
- Modelo base: https://huggingface.co/allenai/MolmoAct2
