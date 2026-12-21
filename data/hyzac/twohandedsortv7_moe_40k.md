# hyzac/twohandedsortv7_moe_40k

## Resumen

`hyzac/twohandedsortv7_moe_40k` es un checkpoint de politica robótica basado en una arquitectura MoE (mixture of experts) denominada Top1-MoE-ACT, desarrollado por el usuario `hyzac` para la tarea de clasificación de piezas de LEGO con dos manos (`sort_to_random`). Forma parte de la línea de trabajo `twohandedsort` y corresponde al paso final de entrenamiento 40k sobre el dataset `twohandedsortv7`.

El modelo resuelve el problema de control robótico bimanual en un entorno simulado (`specialist-sim`), con garras flotantes y un límite de 45 segundos por episodio a 30 fps. Su relevancia radica en que demuestra el uso de una política MoE especializada con evaluación sistemática sobre 40 semillas, alcanzando un 90% de éxito (36/40) en el protocolo `sort_to_random`.

El repositorio ocupa 1.0 GB y se distribuye en un formato personalizado (`model.pt` + `config.json`) que requiere el código de evaluación del autor (`top1_moe_act.eval`), no siendo compatible directamente con pipelines estándar de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (mixture of experts con enrutamiento top-1 sobre política ACT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (arquitectura MoE, pero sin cifra publicada) |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` + `config.json` (formato personalizado Top1-MoE-ACT) |

## Arquitectura y entrenamiento

La arquitectura es Top1-MoE-ACT, una variante de política ACT (Action Chunking Transformer) con una capa de mezcla de expertos y enrutamiento top-1. El checkpoint corresponde al paso 40k de entrenamiento sobre el dataset `twohandedsortv7`, orientado a la tarea `sort_to_random` con dos manos y garras flotantes.

El protocolo de evaluación emplea ensemble temporal con coeficiente 0.01 y `switch-after 5` con vaciado al cambiar, a 30 fps y con un límite de 45 segundos por episodio. No se dispone de información sobre el número total de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, dado que no es un modelo de lenguaje. La innovación técnica destacable es el uso de un MoE top-1 dentro de una política de acción, lo que permite especialización por experto sin activar toda la red en cada paso.

## Capacidades

- Control robótico bimanual para la tarea de clasificación de piezas de LEGO (`sort_to_random`).
- Política de acción con garras flotantes y horizonte temporal de 45 segundos a 30 fps.
- Ensemble temporal configurable (coeficiente 0.01, `switch-after 5` con vaciado).
- Enrutamiento top-1 sobre expertos MoE para selección de subpolítica por paso.
- Evaluación reproducible sobre semillas fijas (0-19 y random20).
- No soporta generación de texto, código, matemáticas, visión general, tool calling ni agentes multi-paso fuera del entorno simulado.

## Casos de uso

- Clasificación de piezas de LEGO en simulación: el modelo ejecuta la tarea `sort_to_random` con dos manos y garras flotantes, alcanzando un 90% de éxito en 40 episodios evaluados; es adecuado como política de referencia para comparar variantes del linaje `twohandedsort`.
- Investigación en políticas MoE para robótica: sirve como checkpoint base para estudiar el efecto del enrutamiento top-1 en tareas de manipulación bimanual, dado que el formato `model.pt` + `config.json` permite inspeccionar los expertos.
- Benchmark interno de manipulación: el protocolo de evaluación (semillas 0-19 y random20, 45 s, 30 fps, ensemble 0.01) permite reproducir resultados y comparar checkpoints del mismo linaje.
- Desarrollo de pipelines de evaluación robótica: el comando `top1_moe_act.eval` con `--task sort_to_random` se integra en scripts de evaluación locales para medir tasas de éxito de forma automatizada.
- Generación de datos de demostración en simulación: la política puede rodar episodios exitosos para construir datasets de imitación o para validar entornos simulados antes de transferir a hardware real.
- Estudio de ensemble temporal en políticas de acción: los parámetros `temporal-ensemble-coeff` y `switch-after` permiten analizar el compromiso entre suavidad de acción y tasa de éxito en tareas de clasificación.

## Benchmarks y rendimiento

| Protocolo | Semillas | Resultado |
|---|---|---|
| `sort_to_random`, 45 s, 30 fps, ensemble 0.01, switch-after 5 | 0-19 | 18/20 (90%) |
| `sort_to_random`, 45 s, 30 fps, ensemble 0.01, switch-after 5 | random20 | 18/20 (90%) |
| Combinado | 40 semillas | 36/40 (90%) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1.0 GB, lo que sugiere que la inferencia cabe en GPU consumer, pero no se publica la cifra exacta.
- GPU recomendadas: no disponible; al ser una política robótica de tamaño moderado, es probable que funcione en GPU consumer (RTX 3060 o superior), aunque no hay confirmación en la información proporcionada.
- Cabe en consumer GPU: no confirmado explícitamente; el tamaño del repo (1.0 GB) es compatible con GPUs de 8 GB o más.
- Opciones de despliegue: evaluación local mediante `top1_moe_act.eval` con Python y `huggingface_hub.snapshot_download`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; el protocolo evalúa a 30 fps con límite de 45 s por episodio, pero no se publican métricas de latencia por paso.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoría (políticas robóticas MoE bimanuales) en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (`sort_to_random`) y un único entorno simulado (`specialist-sim`); no generaliza a otras tareas de manipulación sin reentrenamiento.
- Formato de pesos personalizado (`model.pt` + `config.json`): requiere el código `top1_moe_act` del autor para cargar y evaluar; no es compatible con pipelines estándar de Hugging Face.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución; al ser una política robótica, el riesgo principal es el fallo de la tarea (10% de episodios fallidos en la evaluación publicada).
- Licencia Apache 2.0: permite uso comercial con atribución, pero el código de evaluación `top1_moe_act` no se distribuye en el repositorio y su licencia no está especificada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso comunitario ni mantenimiento continuado.
- No se especifican idiomas soportados ni capacidades de lenguaje; no debe usarse como modelo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv7_moe_40k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
