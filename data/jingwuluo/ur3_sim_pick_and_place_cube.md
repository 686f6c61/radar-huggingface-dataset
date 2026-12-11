# JingwuLuo/ur3_sim_pick_and_place_cube

## Resumen

El modelo `JingwuLuo/ur3_sim_pick_and_place_cube` es una colección de checkpoints de políticas robóticas basadas en la arquitectura π0.5 (pi0.5) del proyecto openpi de Physical Intelligence. Lo desarrolla JingwuLuo como trabajo de investigación aplicada sobre una célula de trabajo de doble brazo UR3, donde un brazo recoge uno de tres cubos y lo coloca sobre la mesa, un plato, una caja blanca u otro cubo. El repositorio agrupa doce familias de checkpoints que cubren desde el preentrenamiento en simulación MuJoCo hasta el ajuste fino con grabaciones reales teleoperadas, pasando por mezclas de datos simulados y reales y adaptadores LoRA con refuerzo por chunks.

El modelo resuelve el problema de transferir habilidades de manipulación aprendidas en simulación a un robot físico, un reto central en robótica de aprendizaje por imitación. La relevancia actual radica en que documenta de forma transparente un pipeline completo y sus fracasos: el autor indica explícitamente que los adaptadores LoRA de la etapa 2 sobre grabaciones reales no lograron ejecutar la tarea en el robot. Esto convierte el repositorio en un recurso valioso para investigadores que quieran entender qué configuraciones funcionan y cuáles no en transferencia sim-a-real.

El repositorio ocupa 240,5 GB, lo que refleja la acumulación de múltiples checkpoints de un modelo de acción de gran tamaño. No se dispone de información sobre el número de parámetros del modelo base ni de la longitud de contexto, aunque por la naturaleza de π0.5 se trata de un modelo visión-lenguaje-acción que procesa observaciones de cámara e instrucciones en lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (pi0.5) de openpi: modelo vision-lenguaje-accion con experto de accion |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural, idioma no especificado) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints de openpi, presumiblemente safetensors/JAX) |

## Arquitectura y entrenamiento

El modelo se basa en π0.5, la arquitectura de openpi de Physical Intelligence para políticas visión-lenguaje-acción. El componente entrenado en la mayoría de los grupos es el "experto de acción" (action expert), que genera chunks de 10 puntos de acción a partir de observaciones visuales e instrucciones. El repositorio distingue tres esquemas de etiquetado del chunk de acción de 10 puntos: per-frame (los siguientes 10 fotogramas de control, 0,33 s), two-phase (puntos repartidos en 48 fotogramas con densidad en agarre, elevación y liberación) y curvature (remuestreo por curvatura del camino articular sobre 48 fotogramas, 1,6 s, con mayor densidad en giros como inversiones en agarre o liberación).

El entrenamiento se organiza en etapas. La etapa 1 entrena el experto de acción únicamente con episodios scriptados en MuJoCo (500 o 1000 episodios según el grupo). La etapa 2 parte de esos checkpoints y ajusta con 223 episodios teleoperados reales, bien mediante adaptadores LoRA o bien mezclando filas simuladas en cada batch con una proporción decreciente de datos simulados. Los grupos 5 a 12 parten directamente de `pi05_base` y exploran configuraciones con el estado del robot como entrada, mezclas one-stage de datos reales y simulados, y ajuste por refuerzo por chunks (chunk-RL) con adaptadores LoRA de rango 32 y objetivos de gradiente de modelo del mundo. Los grupos 11 y 12 aplican bootstrap sobre las propias ejecuciones exitosas del robot, con selección de episodios por operador o por un modelo visión-lenguaje (Qwen3.8-27B).

## Capacidades

- Manipulación robótica de pick-and-place: recoger uno de tres cubos y colocarlo sobre mesa, plato, caja blanca u otro cubo.
- Control de brazo robótico UR3 en célula de doble brazo con relays entre ambos brazos.
- Generación de chunks de acción de 10 puntos con distintos horizontes temporales (0,33 s a 1,6 s).
- Procesamiento de observaciones visuales de cámara e instrucciones en lenguaje natural.
- Toma del estado del robot como entrada en varios de los grupos de checkpoints.
- Ajuste por refuerzo por chunks (chunk-RL) con adaptadores LoRA de rango 32.
- Cambio de tarea de un solo paso (single-step task-switching): limpiar un cubo a la mesa, colocarlo junto a otro cubo, sobre un cubo o sobre una torre de dos cubos.
- Ejecución guiada por un planificador de lenguaje que da una instrucción cada vez.
- No se documentan capacidades de tool calling, agentes multi-paso ni procesamiento de audio.

## Casos de uso

- Investigación en transferencia sim-a-real: el repositorio permite comparar directamente políticas entrenadas solo en simulación (grupos 1 y 2) con políticas ajustadas con datos reales (grupos 3 y 4), usando los mismos datos, modelo y receta, lo que aísla el efecto del etiquetado del chunk de acción.
- Estudio del etiquetado de chunks de acción: los tres esquemas (per-frame, two-phase, curvature) con idéntico resto de configuración permiten evaluar empíricamente qué representación del chunk funciona mejor en tareas de agarre y liberación con inversiones articulares.
- Benchmark de mezcla de datos simulados y reales: los grupos 4, 6, 8 y 9 documentan mezclas one-stage y two-stage con proporciones decrecientes de datos simulados, útiles para diseñar estrategias de entrenamiento con datos limitados de robot real.
- Ajuste por refuerzo en robótica: el grupo 9 (chunk-RL LoRA) sirve como referencia para aplicar RL con objetivos de modelo del mundo sobre políticas de imitación preentrenadas.
- Bootstrap sobre ejecuciones propias: los grupos 11 y 12 ilustran cómo reentrenar una política con sus propias ejecuciones exitosas, incluyendo la selección automática de episodios mediante un modelo visión-lenguaje, un patrón reutilizable en pipelines de mejora iterativa.
- Reproducción de una célula de trabajo UR3 en MuJoCo: los datasets de simulación asociados permiten recrear el entorno y validar políticas antes de desplegarlas en hardware.
- Estudio de robustez ante cambios físicos: los grupos 5 a 8 cubren grabaciones tras mover la célula de trabajo y tras ajustar la cámara superior, lo que permite analizar la sensibilidad de la política a cambios de calibración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta un resultado cualitativo: los adaptadores LoRA de la etapa 2 sobre grabaciones reales (`stage2_lora_real/`) no lograron ejecutar la tarea en el robot.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (240,5 GB) corresponde a la suma de múltiples checkpoints, no al peso de un único modelo en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio está vinculado a openpi (https://github.com/Physical-Intelligence/openpi); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JingwuLuo/ur3_sim_pick_and_place_cube | no disponible | no disponible | Pick-and-place UR3 con π0.5 | no disponible | Hugging Face |
| π0.5 base (openpi, Physical Intelligence) | no disponible | no disponible | Política visión-lenguaje-acción general | no disponible | openpi |
| Alternativas de políticas robóticas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Los adaptadores LoRA de la etapa 2 entrenados sobre grabaciones reales no ejecutaron la tarea en el robot, según el propio autor.
- Los grupos 1 a 4 se entrenaron para una colocación anterior de la célula de trabajo; no son directamente transferibles a la configuración movida.
- El modelo está especializado en una única tarea y una única célula de doble brazo UR3; no es un modelo de propósito general.
- Varios grupos requieren el estado del robot como entrada, lo que limita su uso a entornos con acceso a la cinemática del robot.
- La licencia no está declarada, por lo que el uso comercial queda sin autorización explícita.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática; al ser un modelo de acción, el riesgo principal es de ejecución física incorrecta.
- El tamaño del repositorio (240,5 GB) y la multiplicidad de checkpoints dificultan su descarga y despliegue en entornos con recursos limitados.
- Los resultados de bootstrap dependen de la selección de episodios exitosos, que en el grupo 12 se delega a un modelo visión-lenguaje externo (Qwen3.8-27B).

## Enlaces

- Hugging Face: https://huggingface.co/JingwuLuo/ur3_sim_pick_and_place_cube
- Dataset de simulación: https://huggingface.co/datasets/JingwuLuo/ur3_sim_pick_and_place_cube
- Dataset de grabaciones reales: https://huggingface.co/datasets/JingwuLuo/pick_and_place_quick_new
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
