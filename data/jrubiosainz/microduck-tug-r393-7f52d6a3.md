# jrubiosainz/microduck-tug-r393-7f52d6a3

## Resumen
`microduck-tug-r393-7f52d6a3` es una política neuronal publicada por el usuario `jrubiosainz` para el concurso Tug of War de la Microduck Arena, una competición de simulación de robótica alojada en Hugging Face Spaces y desarrollada sobre el entorno MuJoCo de Pollen Robotics. El modelo no es un asistente conversacional ni un modelo de lenguaje: es un controlador entrenado que genera secuencias de acciones para un robot simulado que compite en una prueba de tira y afloja ("tug of war"). Pertenece a la tarea `robotics`, se distribuye en formato ONNX y se carga mediante la librería `microduck`.

El modelo es el resultado de un "remix" o fusión de veinte modelos base distintos publicados por otros autores (DenRakEiw, alinalabaz, rumezhak, jrubiosainz y alexhegit), a los que se les aplica una búsqueda local sobre los últimos pasos de cada combate de evaluación. Su valía para el lector radica en que ilustra un patrón habitual en competiciones de robótica simulada: combinación de checkpoints de terceros y refinamiento de acciones concretas para maximizar una métrica física. El repositorio ocupa 0,0 GB en disco y no tiene descargas ni "likes" en el momento de redactar esta ficha.

La puntuación media declarada en los cinco combates de la clasificación ("rating bouts") es de 169,018642 cm, una mejora marginal frente a los modelos de partida. El autor advierte explícitamente que se trata de una simulación y que no sirve como controlador para un robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal empaquetada en ONNX; no se detalla estructura de red) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; el autor indica que las primeras 26 acciones de cada combate permanecen sin modificar) |
| Tipos de cuantización | no disponible (el artefacto principal es ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible declarada para este repositorio; el autor indica que uno de los modelos fuente (de alexhegit) es Apache-2.0 y que el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna de la red, el número de parámetros ni el procedimiento de entrenamiento original. Lo que sí documenta es la genealogía de la política: es una fusión (`base_model_relation: merge`) de veinte repositorios entre los que se incluyen `DenRakEiw/microduck-git-pull-force-v17zs-169009`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v69`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alinalabaz/microduck-songkran-duck-tug14`, entre otros.

El método de refinamiento es una búsqueda sobre acciones concretas: cada combate de clasificación parte del mejor resultado publicado para esa semilla y la búsqueda del autor modifica unas pocas acciones cerca del final del combate, replicándolo con el código propio de la Arena y conservando el cambio solo si mejora la puntuación. Las mejoras declaradas son pequeñas: 0,001335 cm en la semilla 1, 0,035882 cm en la semilla 2, 0,000137 cm en la semilla 3 y 0,000674 cm en la semilla 4; en la semilla 5 la puntuación es idéntica y solo se ajustan 25 valores de acción. Para el resto de combates (incluidos todos los de la "cup") se emplea la red de `microduck-tug-cup8-a66-g66-centre`, también de jrubiosainz, construida a partir del fine-tuning de alinalabaz sobre la política de rumezhak.

El autor no detalla función de pérdida, número de pasos de entrenamiento, datos de entrenamiento ni uso de técnicas como RLHF o DPO; dado que no es un modelo generativo de texto, estos apartados no aplican.

## Capacidades
- Generación de secuencias de acciones de control para un robot simulado en tareas de tira y afloja dentro de MuJoCo.
- Ejecución determinista: el autor certifica que dos procesos independientes en Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 produjeron los mismos cinco resultados y la misma traza.
- Replay de combates: las trazas se pueden reproducir con el código propio de la Arena (evidencia en `x86-replay-receipt.json`).
- No soporta generación de texto, razonamiento, código, matemáticas ni visión: no es un modelo de lenguaje.
- No hay soporte de tool calling, function calling ni agentes multi-paso.
- No se declaran capacidades multilingües (no aplican).
- La política SHA-256 del artefacto es `7f52d6a33091aab6a7161144eab2e45760378243aa9b352cd6aafba7ccbb5f95`, lo que permite verificar integridad.

## Casos de uso
- Participación en la Microduck Arena (Tug of War): el modelo sirve como entrada competitiva para la clasificación, con una media declarada de 169,018642 cm en cinco combates calificados. Es utilizable directamente como policy ONNX en el runner de la Arena.
- Investigación sobre búsqueda local en políticas de control: el autor documenta un método reproducible (modificar las últimas acciones y revalidar con el código de la Arena) que otros equipos pueden replicar para estudiar mejoras marginales sobre políticas existentes.
- Evaluación de reproducibilidad de pipelines de simulación: la existencia de un recibo de replay con versiones fijadas de numpy, MuJoCo y ONNX Runtime permite usar este modelo como caso de prueba de reproducibilidad bit a bit.
- Benchmarking de ensamblado de modelos ("merges") en robótica: sirve como ejemplo para comparar fusiones de checkpoints heterogéneos frente a políticas entrenadas individualmente.
- Docencia sobre competiciones de robótica simulada: el repositorio documenta créditos, revisiones exactas de cada fuente (en `NOTICE`) y trazabilidad de cada modificación, lo que lo convierte en un caso práctico de atribución en proyectos open source.
- Auditoría de licencias en proyectos derivados: la model card declara explícitamente que uno de los modelos fuente es Apache-2.0 y que el resto no declara licencia, lo que puede usarse como ejemplo de gestión de licencias en composiciones de modelos.

## Benchmarks y rendimiento
Los únicos resultados disponibles son las puntuaciones de evaluaciones de la Arena (unidades en centímetros, mayor es mejor):

| Combate (semilla) | Puntuación (cm) | Fuente de partida | Mejora declarada (cm) |
|---|---|---|---|
| Seed 1 | 169,07277 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144) | +0,001335 |
| Seed 2 | 169,16839 | alinalabaz `tug-rating-v66` (169,13251) | +0,035882 |
| Seed 3 | 168,82398 | alinalabaz `tug-rating-v69` (168,82384) | +0,000137 |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,000674 |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804) | 0 (25 valores de acción ajustados) |
| Media | 169,018642 | — | — |

No se han publicado resultados de benchmarks en la información disponible (no hay MMLU, HumanEval, GSM8K ni equivalentes, dado que el modelo no es de lenguaje).

## Requisitos de hardware
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB, lo que indica un artefacto muy pequeño, pero no se documenta el tamaño exacto de la red.
- GPU recomendadas: no disponibles; no se especifica hardware de referencia. El autor sí documenta ejecución en CPU/entorno Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- ¿Cabe en GPU de consumo? Sí, previsiblemente: el tamaño del repositorio (0,0 GB) y el uso de ONNX Runtime sugieren requisitos muy bajos, aunque el autor no lo declara formalmente.
- Opciones de despliegue: ONNX Runtime en el runner de la Microduck Arena; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles; no se publican mediciones por paso ni por combate.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica (cm) | Base | Licencia |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r393-7f52d6a3` (este) | Política ONNX, merge | Media 169,018642 en 5 combates | 20 modelos base | No disponible |
| `DenRakEiw/microduck-git-pull-force-v17zs-169009` | Política base | 169,07144 (semilla 1) | — | No disponible |
| `alinalabaz/microduck-tug-rating-v66` | Política base | 169,13251 (semilla 2) | — | No disponible |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política base | 169,46935 (semilla 4) | — | No disponible |
| `DenRakEiw/microduck-git-pull-force-v17zt-169011` | Política base | 168,55804 (semilla 5) | — | No disponible |

La comparación directa con cada fuente muestra mejoras marginales o nulas en los mismos combates, lo que sugiere que la política reproduce aproximadamente el mejor resultado ya publicado por semilla en lugar de superarlo de forma sustancial.

## Limitaciones y advertencias
- Solo para simulación: el autor advierte explícitamente que no es un controlador válido para un robot real.
- La mejora sobre los modelos base es muy pequeña (inferior a 0,04 cm en el mejor caso) y nula en la semilla 5.
- No se declara licencia en el repositorio; el autor reconoce que los modelos fuente distintos del de alexhegit no tienen licencia explícita y que no pidió permiso antes de publicar el merge. Cualquier uso comercial o redifusión debe evaluarse con cuidado.
- Riesgo de alucinación: no aplica en sentido lingüístico, pero sí existe riesgo de sobreajuste al código exacto de la Arena y a las versiones fijadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); cambios de versión pueden invalidar los resultados.
- No hay documentación de arquitectura interna ni de parámetros, lo que dificulta la auditoría técnica de la red.
- El repositorio no tiene descargas ni "likes" registrados en el momento de escribir esta ficha; su adopción comunitaria es baja.
- Al ser una fusión de veinte fuentes con posibles diferencias de motivación y método, la trazabilidad completa depende de las model cards de origen (enlazadas por el autor), no de este repositorio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r393-7f52d6a3
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos fuente citados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v69
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/alinalabaz/microduck-songkran-duck-tug14
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Artefactos mencionados en la model card: `x86-replay-receipt.json` y `NOTICE` (incluidos en el repositorio, no disponibles como enlace directo en la información proporcionada).
- Paper, blog y repositorio externo: no disponibles.
