# hyzac/twohandedsortv2_act_20k

## Resumen

`twohandedsortv2_act_20k` es un checkpoint de política robótica basado en la arquitectura ACT (Action Chunking with Transformers) publicado por el usuario `hyzac` en Hugging Face. Pertenece a la librería LeRobot y está entrenado sobre el conjunto de datos `kavin734/twohandedsortv2`, orientado a una tarea de clasificación de piezas LEGO con dos manos en un entorno de simulación especializado (`specialist-sim`).

El modelo corresponde al paso final de 20.000 actualizaciones de la rama v2 original, antes de una continuación posterior del entrenamiento. Su relevancia es acotada: se trata de un especialista de simulación con una tasa de éxito baja (6 de 40 episodios combinados en la evaluación publicada), útil como referencia reproducible dentro de la línea de trabajo `twohanded-sort` más que como política lista para producción.

Con 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, el checkpoint se distribuye en formato safetensors bajo licencia Apache 2.0, lo que permite su reutilización y modificación sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de acción, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `pretrained_model` de LeRobot) |

## Arquitectura y entrenamiento

El modelo emplea ACT, una arquitectura de imitación basada en transformers que predice fragmentos de acciones (action chunks) de forma nativa. En la evaluación se indica que el checkpoint genera chunks nativos de 50 acciones sin ensamblado (no ensemble). La política opera sobre un entorno de dos manos con pinzas flotantes (`floating grippers`) y está especializada en la tarea `sort_to_random`.

El entrenamiento se realizó sobre el dataset `kavin734/twohandedsortv2` hasta el paso 20.000, correspondiente al segmento v2 original. No se dispone de información sobre el número de tokens, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las propias de ACT. Los datos de evaluación publicados (archivo `overall.md`, fechado el 21 de diciembre de 2026) indican un protocolo de 45 segundos de límite por episodio a 30 fps.

## Capacidades

- Control robótico bimanual para la tarea `sort_to_random` en simulación.
- Generación de chunks de acción de 50 pasos sin ensamblado.
- Operación con pinzas flotantes en ambas manos.
- Ejecución bajo el protocolo de evaluación de `specialist_sim`.
- Carga directa mediante `PreTrainedPolicy.from_pretrained` de LeRobot.
- No dispone de capacidades de generación de texto, visión, código, matemáticas, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas ACT: el checkpoint sirve como punto de referencia fijo (paso 20k) para comparar variantes posteriores de la línea `twohanded-sort` bajo el mismo protocolo de 45 s y 30 fps.
- Investigación en imitación bimanual: permite estudiar el comportamiento de ACT con chunks de 50 acciones y sin ensemble en una tarea de clasificación de piezas LEGO.
- Línea base para experimentos de continuación de entrenamiento: al ser el segmento v2 original previo a la continuación, es útil para medir la ganancia marginal de pasos adicionales.
- Análisis de fallos en simulación: con una tasa de éxito del 20 % en semillas 0-19 y del 10 % en el conjunto random20, el modelo es adecuado para estudiar modos de fallo en tareas de ordenación.
- Integración en pipelines de LeRobot: se carga con `PreTrainedPolicy.from_pretrained("hyzac/twohandedsortv2_act_20k")` o mediante `specialist_sim.scripts.eval`.
- Reproducción de resultados publicados: los números de evaluación (6/40 combinados) permiten verificar la reproducibilidad de experimentos en `specialist-sim`.

## Benchmarks y rendimiento

Evaluación publicada en `overall.md` (21 de diciembre de 2026). Protocolo: tarea `sort_to_random`, pinzas flotantes, ambas manos, límite de 45 s, 30 fps, chunks nativos de 50 acciones, sin ensemble.

| Conjunto de evaluación | Éxitos | Tasa |
|---|---|---|
| Semillas 0-19 | 4/20 | 20 % |
| random20 (20 semillas listadas) | 2/20 | 10 % |
| Combinado | 6/40 | 15 % |

Las semillas del conjunto random20 son: 5344, 11077, 15066, 26906, 27258, 37777, 39266, 42594, 45762, 48857, 52669, 59246, 66264, 80317, 85887, 85927, 91198, 92729, 93070 y 94870. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, el checkpoint es pequeño y cabe holgadamente en GPU de consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente, aunque el entorno de simulación (`specialist-sim`) puede imponer requisitos propios no detallados.
- Cabe en GPU de consumo: sí, por el tamaño del modelo; los requisitos reales vendrán del simulador.
- Opciones de despliegue: LeRobot (`PreTrainedPolicy.from_pretrained`) y el script de evaluación `specialist_sim.scripts.eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia dentro de la misma línea, el propio autor menciona una continuación posterior del entrenamiento sobre el segmento v2, pero no se aportan métricas de ese checkpoint posterior.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hyzac/twohandedsortv2_act_20k` | 51.689.104 | no aplica | 6/40 (15 %) en `sort_to_random` | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tasa de éxito baja: 20 % en semillas 0-19 y 10 % en random20; el modelo no es fiable para uso en producción sin entrenamiento adicional.
- Especialización estrecha: solo cubre la tarea `sort_to_random` en el entorno `specialist-sim` con pinzas flotantes; no generaliza a otras tareas ni a robots físicos sin validación.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las métricas publicadas.
- Evaluación limitada a 40 episodios en total; la varianza estadística es alta y las tasas deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, tool calling ni multilingüismo; las filas correspondientes figuran como no disponibles.
- El checkpoint corresponde al segmento v2 original antes de la continuación del entrenamiento; no debe confundirse con versiones posteriores de la misma línea.

## Enlaces

- Hugging Face: https://huggingface.co/hyzac/twohandedsortv2_act_20k
- Dataset: `kavin734/twohandedsortv2` (referenciado en la model card; no se proporciona URL directa)
- Repositorio de evaluación: `specialist_sim` (referenciado en la model card; no se proporciona URL directa)
- Librería: LeRobot (referenciada en la model card; no se proporciona URL directa)
