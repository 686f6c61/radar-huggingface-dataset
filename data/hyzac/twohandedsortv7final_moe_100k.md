# hyzac/twohandedsortv7final_moe_100k

## Resumen

`twohandedsortv7final_moe_100k` es un checkpoint de política robótica desarrollado por el usuario hyzac, orientado a la tarea de clasificación de piezas de LEGO con dos manos en un entorno simulado (`twohandedsortv7`). No es un modelo de lenguaje: se trata de un checkpoint de una arquitectura Top1-MoE-ACT (Mixture of Experts sobre Action Chunking Transformer) entrenado hasta el paso 100k, que constituye el checkpoint final de la línea `twohandedsortv7_final`.

El modelo resuelve el problema de control robótico bimanual para la tarea `sort_to_random`, con pinzas flotantes, ambas manos activas, límite de 45 segundos por episodio y control a 30 fps. Su relevancia radica en que publica resultados de evaluación reproducibles bajo un protocolo explícito (conjunto de semillas fijas y parámetros de ensemble temporal), lo que permite comparar políticas especializadas de manipulación diestra.

El repositorio ocupa aproximadamente 1,0 GB y se distribuye como checkpoint personalizado (`model.pt` + `config.json`), no como pesos en formato estándar de transformers. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Top1-MoE-ACT (Action Chunking Transformer con Mixture of Experts top-1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` + `config.json` (checkpoint personalizado, librería `other`) |

## Arquitectura y entrenamiento

La arquitectura es un Top1-MoE-ACT: un Action Chunking Transformer con una capa de mezcla de expertos donde solo se activa el experto de mayor puntuación (top-1) en cada paso. El entrenamiento se realizó sobre el dataset `twohandedsortv7` hasta el paso 100k, siendo este el checkpoint final de la serie `twohandedsortv7_final`. No se dispone de información sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de refuerzo o preferencia (RLHF/DPO); en robótica simulada estos términos no aplican del mismo modo.

Los detalles técnicos destacables que sí aparecen en la model card son los parámetros de evaluación: ensemble temporal con coeficiente 0,01 y `switch_after` de 5 con vaciado al cambiar de experto, lo que sugiere que la política combina predicciones de varios pasos consecutivos para estabilizar la acción. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Control robótico bimanual para la tarea `sort_to_random` (clasificación de piezas de LEGO en posiciones aleatorias).
- Manipulación con dos pinzas flotantes simultáneas en entorno simulado.
- Generación de acciones a 30 fps con horizonte de 45 segundos por episodio.
- Ensemble temporal configurable (coeficiente 0,01) y cambio de experto tras 5 pasos con vaciado.
- No soporta generación de texto, código, matemáticas, visión ni tool calling: es exclusivamente una política de acción.
- No hay capacidades multilingües ni modo de razonamiento.

## Casos de uso

- Evaluación reproducible de políticas bimanuales: el modelo se carga con `snapshot_download` y se evalúa con el comando `top1_moe_act.eval` sobre las semillas 0-19 y el conjunto `random20`, permitiendo comparar resultados bajo un protocolo fijo (26/40 combinado).
- Investigación en mezclas de expertos para robótica: sirve como referencia para estudiar cómo un top-1 MoE sobre ACT se comporta en tareas de manipulación diestra frente a un ACT denso.
- Benchmark de clasificación de piezas: la tarea `sort_to_random` con piezas de LEGO es un escenario controlado para medir precisión de agarre y colocación con dos manos.
- Punto de partida para fine-tuning: al ser el checkpoint final de una línea, puede usarse como inicialización para variantes con distintas tasas de acierto o límites de tiempo.
- Validación de protocolos de ensemble temporal: el coeficiente 0,01 y `switch_after` 5 son hiperparámetros documentados que permiten reproducir el efecto del ensemble en la métrica final.
- Integración en pipelines de simulación con LeRobot: el comando de evaluación usa `PYTHONPATH=.` y un entorno `.venv-lerobot`, lo que facilita su incorporación a flujos de entrenamiento y evaluación existentes.

## Benchmarks y rendimiento

| Conjunto | Resultado |
|---|---|
| Semillas 0-19 | 12/20 (60 %) |
| `random20` (20 semillas) | 14/20 (70 %) |
| Combinado | 26/40 (65 %) |

Protocolo: tarea `sort_to_random`, pinzas flotantes, ambas manos, límite de 45 s, 30 fps, ensemble temporal 0,01, `switch_after` 5 con vaciado al cambiar. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, pero no se especifica el consumo en GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: evaluación local mediante el paquete `top1_moe_act` y el entorno `.venv-lerobot`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un checkpoint de política robótica).
- Latencia y throughput: no disponibles; el protocolo fija 30 fps y 45 s por episodio, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card solo referencia la propia línea `twohandedsortv7_final` y el dataset `twohandedsortv7`, sin listar alternativas de otros autores ni variantes densas de ACT con las que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo especializado en una única tarea (`sort_to_random`) y un único dataset (`twohandedsortv7`); no generaliza a otras tareas de manipulación sin reentrenamiento.
- Entrenado en simulación con pinzas flotantes; el rendimiento en robot físico no está documentado.
- Tasa de éxito del 65 % combinada (26/40), con variabilidad entre conjuntos (60 % en semillas 0-19 frente a 70 % en `random20`).
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- La licencia Apache 2.0 permite uso comercial, pero el checkpoint depende de código externo (`top1_moe_act`) cuyo licenciamiento no se detalla en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del checkpoint.
- Los resultados de evaluación provienen de un único informe (`overall.md`, 2026-12-21) sin réplicas independientes.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv7final_moe_100k
