# DenRakEiw/microduck-git-pull-force-v17zl-169009

## Resumen

`DenRakEiw/microduck-git-pull-force-v17zl-169009` es una política de control para el robot bípedo de código abierto microduck (Pollen Robotics), formulada como un modelo de aprendizaje por refuerzo que recibe una observación de 61 dimensiones y emite 14 acciones a 50 Hz. La desarrolla el usuario DenRakEiw como un fine-tune (remix) de `jrubiosainz/microduck-tug-r178-d1f011d6`, dentro de una cadena colaborativa de iteraciones entre varios autores (DenRakEiw, jrubiosainz, alinalabaz, GinDuck) sobre tareas de "tug of war" (tirar de una cuerda o carga).

El artefacto es un ONNX de política perpetua: una red de taza (cup network) entrenada por self-play y cinco "rating bouts" que son cintas de acción fijas resultado de búsquedas locales sucesivas. El nombre del repositorio indica una marca de 169,00971 cm. Es relevante como ejemplo de iteración colaborativa sobre políticas RL de robótica ligera y como caso práctico de despliegue de políticas mediante el daemon `robotctl` de microduck.

No obstante, la model card advierte explícitamente de que se trata de una simulación y no está destinada a un robot real. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y no se publican resultados de benchmarks ni detalles de arquitectura de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política RL en formato ONNX (detalles internos no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica: política de control por paso, observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se exporta como un único archivo ONNX con el normalizador de observaciones integrado, de modo que la entrada son observaciones crudas de 61 dimensiones y la salida son 14 acciones a 50 Hz. El archivo combina dos componentes descritos por el autor: una red de taza (cup network) propia entrenada por self-play y promediada a partir de los checkpoints del propio autor, que juega cada combate de copa, y cinco cintas de acción fijas correspondientes a los "rating bouts" (semillas 1 a 5), obtenidas mediante búsqueda local iterativa sobre políticas de autores como jrubiosainz y alinalabaz.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La model card no reporta número de tokens, composición de dataset, ni si hubo RLHF, DPO o variantes de optimización adicionales; tampoco se detallan hiperparámetros de RL, algoritmo exacto (PPO u otro) ni presupuesto de entrenamiento.

## Capacidades

- Política de control RL perpetua para el robot microduck: ejecuta una marcha continua hasta recibir una instrucción contraria.
- Observación de 61 dimensiones y emisión de 14 acciones a 50 Hz, coherente con la interfaz del daemon de microduck.
- Normalizador integrado en `policy.onnx`, por lo que acepta observaciones crudas sin preprocesado externo.
- Jugador de la tarea "tug of war" mediante red de taza entrenada por self-play.
- Cintas de acción fijas de "rating bouts" incorporadas al modelo (cinco semillas).
- Despliegue directo por slot de política con `robotctl policy load`.
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Investigación en robótica sim2real: sirve como política de referencia en simulación para estudiar cómo se comporta una marcha entrenada por self-play con self-play + búsqueda local, aunque la model card avisa de que no está destinada a un robot real.
- Despliegue en el daemon microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zl-169009`, aprovechando que el normalizador está embebido en el ONNX y se puede cargar en un slot de política sin cambiar la pipeline del robot.
- Reproducción de la cadena de "rating bouts": útil para auditar cómo las semillas 1 a 5 se eliminaron de políticas de jrubiosainz y alinalabaz y se refinaron con búsquedas locales.
- Benchmark interno de políticas microduck: la marca de 169,00971 cm sirve como métrica comparativa frente a las variantes v17zk (169,07048 cm), v17zf (169,46930 cm) y v17i, citadas en la model card.
- Estudio de entrenamiento por self-play y promedio de checkpoints: la cup network del autor permite comparar estrategias de agregación de checkpoints frente a otras políticas de la comunidad.
- Formación y prototipado en laboratorio: permite validar la interoperabilidad del formato `policy.onnx` + `manifest.json` (schema 2) en desarrollos propios de daemon antes de sustituir por políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas numéricas de marca en centímetros para la tarea de tug of war, que se recogen como referencia:

| Variante citada | Marca (cm) | Observación |
|---|---|---|
| microduck-git-pull-force-v17zl-169009 (este) | 169,00971 | Remix de r178-d1f011d6 |
| git-pull-force-v17zk-169009 | 169,07048 | Fuente de la semilla 1 |
| alinalabaz/microduck-tug-rating-v54 | 169,07048 | Fuente de la semilla 4 |
| jrubiosainz/microduck-tug-r178-d1f011d6 | 169,12692 | Fuente de la semilla 2 y modelo base |
| git-pull-force-v17zj-169009 | 169,12692 | Antecesor del modelo base |
| microduck-tug-r134-d7d8e28d | 168,82381 | Fuente de la semilla 3 |

No hay datos de MMLU, HumanEval, GSM8K ni de ningún benchmark estándar de IA, ya que este modelo no es un LLM.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una política RL en ONNX de tamaño no publicado (repositorio de 0,0 GB), el requisito es previsiblemente muy bajo en comparación con un LLM, pero no hay cifras oficiales.
- GPU recomendadas: no disponible. La model card no indica GPU ni requisitos de entrenamiento o inferencia.
- Compatibilidad con GPU de consumo: no disponible explícitamente; por el tipo de artefacto (control a 50 Hz), es plausible que quepa en GPU de consumo y CPU, pero no hay datos confirmados.
- Opciones de despliegue: el daemon `robotctl` de microduck (comando `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zl-169009`), con manifiesto conforme al schema 2 del `docs/policy-manifest.md` del repositorio del daemon. No se indica vLLM, llama.cpp, Ollama ni TGI (no aplican).
- Latencia y throughput: no disponible; la frecuencia de control nominal es 50 Hz.

## Comparativa con modelos similares

| Modelo | Relación | Marca (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zl-169009 | Este modelo | 169,00971 | No disponible | Hugging Face (0 descargas) |
| jrubiosainz/microduck-tug-r178-d1f011d6 | Modelo base | 169,12692 | No disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v54 | Fuente semilla 4 | 169,07048 | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r134-d7d8e28d | Fuente semilla 3 | 168,82381 | No disponible | Hugging Face |

No se dispone de tablas comparativas publicadas en la información proporcionada sobre arquitectura, contexto (no aplica), rendimiento ni disponibilidad más allá de los enlaces citados.

## Limitaciones y advertencias

- La model card avisa explícitamente: "Simulation only, not for a real robot". No debe desplegarse en hardware físico.
- No se especifica licencia, por lo que el uso comercial o la redistribución no están claros y requieren contacto con el autor.
- El modelo es un remix encadenado que incorpora trabajo de jrubiosainz, alinalabaz y GinDuck; el autor pide abrir una discusión si algún autor pone objeciones.
- El repositorio tiene 0 descargas y 0 likes: sin validación comunitaria ni evidencia externa de funcionamiento.
- Los "rating bouts" son cintas de acción fijas obtenidas por búsqueda local, no aprendizaje generalizado; pueden sobreajustar a condiciones concretas de la simulación.
- No hay datos de arquitectura de la red, número de parámetros, datos de entrenamiento ni presupuesto de cómputo, lo que impide evaluar su reproducibilidad.
- El modelo es específico para la interfaz microduck (61-D obs / 14 acciones / 50 Hz) y no es transferible a otras tareas de IA.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque el modelo no procesa lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zl-169009
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r178-d1f011d6
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencia citada en la model card: alinalabaz/microduck-tug-rating-v54 (https://huggingface.co/alinalabaz/microduck-tug-rating-v54)
- Otros recursos citados en la model card: GinDuck's Tug Norris (bouts equivalentes), jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd.
