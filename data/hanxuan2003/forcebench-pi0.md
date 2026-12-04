# hanxuan2003/ForceBench-Pi0

## Resumen

ForceBench-Pi0 es un repositorio de checkpoints de política robótica derivados de pi0 (la arquitectura vision-language-action de Physical Intelligence basada en PaliGemma), publicados por el usuario hanxuan2003 como parte del proyecto ForceBench. El repositorio contiene siete checkpoints con ajuste fino por tarea, entrenados para tareas de manipulación robótica que requieren control de fuerza: ordenar pesas, ordenar sonajeros, girar un grifo con fuerza, encender y pulsar-girar una cocina, ordenar un cajón de mesa y enroscar una tuerca. Cada checkpoint corresponde a una tarea concreta y se publica en el directorio `checkpoints/<tarea>/9999`.

El interés del lanzamiento es acotado pero técnico: se trata de un baseline reproducible de pi0 para un benchmark de manipulación con contacto físico, con evidencia histórica de éxito por tarea (sobre 200 intentos) y sumas de verificación SHA256 para los ficheros liberados. No es un modelo de propósito general ni un lanzamiento de pesos completos de pi0: son adaptadores/checkpoints de tarea sobre una base pi0/PaliGemma.

El repositorio ocupa 84,1 GB y se distribuye bajo licencia Gemma. El autor advierte explícitamente de que se trata de una liberación parcial (falta la tarea Faucet Turn por una disputa de recuento: 8/200 en línea frente a 7/200 bajo el recuento archivado de 2,1 grados) y de que no se reclama ningún rollout nuevo ni una restauración limpia del cargador público. La información disponible no incluye especificaciones de arquitectura, parámetros, contexto ni idiomas más allá de lo que implica la base pi0/PaliGemma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0 (vision-language-action derivada de PaliGemma); detalles no disponibles en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | shards en `params/` y ficheros en `assets/`, con `_CHECKPOINT_METADATA` y `SHA256SUMS`; formato concreto no disponible |

## Arquitectura y entrenamiento

El modelo se describe como un baseline pi0, es decir, una política vision-language-action construida sobre PaliGemma que combina percepción visual, instrucciones en lenguaje natural y acciones motoras. Los checkpoints publicados son ajustes finos por tarea sobre esa base, entrenados para siete tareas de ForceBench que implican control de fuerza y contacto físico con objetos (girar grifos, enroscar tuercas, pulsar y girar mandos de cocina, ordenar objetos).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. La model card indica que los datasets y tokenizadores están excluidos del repositorio y que el entrenamiento se realizó con una normalización de tareas original y un runtime congelado compatible; el código y la documentación del adaptador están en el repositorio de ForceBench en GitHub. El autor señala que la evidencia de evaluación histórica se verificó y vinculó a los hashes del payload completo actual, aunque para algunos checkpoints no están disponibles los hashes históricos de shards completos y parte de los resultados dependen de auditorías agregadas de índices retenidos.

## Capacidades

- Control robótico de manipulación por tarea: cada checkpoint ejecuta una tarea concreta (weight_sort, rattle_sort, faucet_force_turn, stove_turn_on, stove_press_turn, radmanso_drawer_sort_table, nut_thread).
- Percepción visual y seguimiento de instrucciones heredados de la base pi0/PaliGemma, según la arquitectura declarada.
- Control de fuerza en tareas de contacto (giro de grifo, enroscado de tuerca, pulsación de mandos), que es el eje del benchmark ForceBench.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes ni multilingüismo en la información disponible.
- No se documentan modos especiales (thinking, visión general, audio) más allá de la percepción visual implícita en pi0.

## Casos de uso

- Evaluación de baselines en investigación de robótica: usar los siete checkpoints como referencia reproducible de pi0 en las tareas de ForceBench, comparando nuevas políticas contra los recuentos históricos de éxito (por ejemplo, 123/200 en weight_sort o 78/200 en rattle_sort).
- Estudio de manipulación con control de fuerza: emplear faucet_force_turn o nut_thread para analizar cómo una política VLA gestiona el contacto físico y el esfuerzo aplicado, dado que son las tareas con mayor componente de fuerza del conjunto.
- Reproducción de experimentos: descargar el repositorio con `snapshot_download` fijando la revisión publicada para repetir evaluaciones con el runtime congelado y la normalización de tareas originales descritas en la documentación de ForceBench.
- Análisis de tareas de baja tasa de éxito: stove_turn_on (14/200) y stove_press_turn (10/200) sirven como casos de estudio de fallo en políticas VLA para tareas de pulsación y giro.
- Integración en pipelines de evaluación automatizada: cargar los checkpoints en el runtime compatible de ForceBench para medir éxito por tarea en entornos simulados o reales con el protocolo del benchmark.
- Comparación de estrategias de ajuste fino: usar los siete checkpoints como conjunto de referencia para estudiar la variabilidad de rendimiento entre tareas de una misma familia de políticas pi0.

## Benchmarks y rendimiento

Los únicos datos publicados son los recuentos históricos de éxito por tarea sobre 200 intentos, extraídos de la model card:

| Tarea | Directorio | Éxitos históricos (de 200) |
|---|---|---|
| weight_sort | `checkpoints/weight_sort/9999` | 123 |
| rattle_sort | `checkpoints/rattle_sort/9999` | 78 |
| faucet_force_turn | `checkpoints/faucet_force_turn/9999` | 54 |
| stove_turn_on | `checkpoints/stove_turn_on/9999` | 14 |
| stove_press_turn | `checkpoints/stove_press_turn/9999` | 10 |
| radmanso_drawer_sort_table | `checkpoints/radmanso_drawer_sort_table/9999` | 15 |
| nut_thread | `checkpoints/nut_thread/9999` | 72 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones numéricas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 84,1 GB, lo que da una cota inferior del almacenamiento necesario, pero no se especifica la VRAM requerida.
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio y la base pi0/PaliGemma, se requerirían GPUs de centro de datos, pero el autor no lo documenta.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el autor indica usar `huggingface_hub.snapshot_download` con revisión fijada y el runtime congelado compatible descrito en la documentación de ForceBench; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de otros modelos en la información proporcionada para establecer una comparativa numérica. Como referencia cualitativa, la base declarada es pi0/PaliGemma, y el repositorio se presenta como baseline de ForceBench frente a otras políticas del benchmark, pero no se incluyen parámetros, contexto, rendimiento ni licencia de esas alternativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ForceBench-Pi0 | no disponible | no disponible | 7 tareas con éxito histórico entre 10/200 y 123/200 | gemma | Hugging Face (repo de 84,1 GB) |
| Alternativas de ForceBench | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Liberación parcial: falta la tarea Faucet Turn porque el recuento de éxito en el paper sigue sin resolverse (8/200 en línea frente a 7/200 con el recuento archivado de 2,1 grados).
- Los checkpoints son específicos de tarea; no forman un modelo general y no deben usarse fuera de las tareas y el protocolo de ForceBench.
- Los datasets y tokenizadores están excluidos del repositorio, por lo que la reproducibilidad completa depende de fuentes externas.
- Para algunos checkpoints no están disponibles los hashes históricos de shards completos; parte de los resultados se apoya en auditorías agregadas de índices retenidos.
- El autor no reclama ningún rollout nuevo, instalación limpia ni restauración del cargador público; la evidencia es histórica.
- Licencia Gemma: los parámetros derivados de pi0/PaliGemma están sujetos a los términos de Gemma, LICENSES.md y NOTICE; las licencias de código no sustituyen los términos del modelo, y el uso comercial queda condicionado por dichos términos.
- No se documentan sesgos, tasas de alucinación ni limitaciones idiomáticas; en un modelo de robótica estos conceptos no aplican de la misma forma que en un LLM, pero la ausencia de información impide evaluarlos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validación comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanxuan2003/ForceBench-Pi0
- Documentación de código y runtime de ForceBench (baseline pi0): https://github.com/forcebench-platform/ForceBench/tree/31acf7353d2f723985e6576a5708f67a81707d61/baselines/pi0
