# alinalabaz/microduck-tug-rating-v75

## Resumen
`alinalabaz/microduck-tug-rating-v75` es una política de control para robótica simulada, publicada en Hugging Face bajo el ecosistema Microduck y orientada a la competición Tug of War de la Microduck Arena. El autor, alinalabaz, lo describe explícitamente como un modelo "solo simulación" y advierte de que no es un controlador válido para un robot real.

El artefacto principal es un único archivo ONNX con 61 observaciones de entrada y 14 acciones de salida. El modelo combina dos mecanismos: cinco "tapes" de acciones en lazo abierto que se reproducen cuando la política reconoce la pose inicial de los cinco "rating bouts", y una red neuronal afinada por refuerzo que actúa desde el primer paso en cualquier otro combate, incluidos los de copa.

Es relevante ahora porque documenta un flujo de trabajo de competición colaborativa: el modelo es un merge de decenas de políticas previas de distintos autores (DenRakEiw, jrubiosainz, rumezhak) y el autor declara una puntuación de rating de 169,018643 cm, apenas unas micras por encima de sus predecesoras inmediatas. No hay información sobre arquitectura de red, número de parámetros ni datos de entrenamiento más allá de lo descrito.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal en un archivo ONNX (61 observaciones de entrada, 14 acciones de salida), combinada con cinco "tapes" de acciones en lazo abierto; el autor indica que la red tiene cuatro capas |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: política de control encadenada paso a paso) |
| Tipos de cuantización | no disponible (el artefacto publicado es ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La política se distribuye como un único archivo ONNX que mapea 61 observaciones a 14 acciones. El autor describe dos modos de funcionamiento: en los cinco "rating bouts" el modelo reconoce una pose inicial concreta a partir de los ángulos de las articulaciones y reproduce la tape de acciones correspondiente, encadenando el paso siguiente en función de la acción emitida previamente; en el resto de combates (todos los de copa) actúa la red neuronal afinada desde el primer paso. El autor indica que la red tiene cuatro capas y que la parte de red es idéntica, "respuesta por respuesta", a la de `tug-rating-v74`.

El entrenamiento de la red se describe como ajuste fino por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`), que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada. Según el autor, las siete ejecuciones movieron ligeramente las cuatro capas (ningún peso más de 0,09) y el normalizador de observaciones quedó intacto. Las cinco tapes de rating proceden de combates publicados por `jrubiosainz/microduck-tug-r389-c3a38652@fd64c37b` (run `01MAW2GXWS41Z32M44GRDF`, publicado el 2026-12-27T15:39:49Z) y se mejoraron marginalmente con búsqueda local del propio alinalabaz (incrementos entre 0,00000 y 0,00005 cm según el autor). No se documentan datos de entrenamiento adicionales, número de tokens, composición de dataset ni uso de RLHF/DPO (no aplicable).

## Capacidades
- Control de política en robótica simulada dentro de la Microduck Arena (Tug of War).
- Reconocimiento de poses iniciales de "rating bout" mediante ángulos articulares y reproducción de tapes de acciones en lazo abierto.
- Política neuronal reactiva paso a paso para combates de copa con semilla aleatoria secreta (donde ninguna tape se activa).
- Salida de 14 acciones a partir de 61 observaciones.
- Exportación directa a ONNX para inferencia en runtime compatible con el ecosistema Microduck (librería `microduck`).
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No tiene capacidades multilingües ni modo thinking.

## Casos de uso
- Participación en la Microduck Arena (Tug of War): el modelo está pensado específicamente para presentarse como entrada en los combates de rating y de copa de dicho espacio de Hugging Face, por lo que su uso principal es automático dentro de la competición.
- Investigación en políticas de control para robots simulados: sirve como referencia reproducible de una política afinada por refuerzo sobre un entorno físico simulado, con pesos ONNX públicos y trazabilidad de fuentes en la model card.
- Análisis de combinación de políticas (merges): al ser un merge de decenas de políticas previas de varios autores, es útil para estudiar cómo se propagan mejoras locales cuando se mezclan pesos de políticas entrenadas por RL sobre el mismo entorno.
- Evaluación de robustez en lazo abierto frente a lazo cerrado: comparar el comportamiento de las cinco tapes (lazo abierto) con la red reactiva en combates de copa ayuda a caracterizar cuándo una política memorizada deja de funcionar.
- Benchmarking interno de pipelines de simulación robótica: la puntuación de rating (169,018643 cm) permite comparar runs propios contra un punto de referencia publicado con fecha y autor explícitos.
- Educación y divulgación: es un ejemplo compacto de un pipeline completo de RL + merge + export a ONNX con trazabilidad de commits y revisiones, útil en materiales didácticos sobre flujos de trabajo colaborativos en Hugging Face.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La única métrica publicada es la puntuación de rating de la competición, que el autor reporta como 169,018643 cm en la model card, ligeramente superior a los valores citados para `tug-rating-v74` (169,018638) y para `jrubiosainz/microduck-tug-r393 search remix` (169,018642). No se ofrecen resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros), ni tampoco métricas específicas de robótica más allá de la puntuación de rating.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 0,0 GB y el artefacto es un único archivo ONNX con 61 entradas y 14 salidas, por lo que cabe previsiblemente en cualquier GPU consumer, aunque el autor no documenta el tamaño exacto del fichero ni el consumo de memoria.
- GPU recomendadas: no disponible. El autor menciona runs previos en entornos con ROCm (etiquetas de modelos base `rocm`), lo que sugiere compatibilidad con GPUs AMD además de NVIDIA, pero no se detalla el hardware exacto empleado.
- Cabida en GPU consumer: previsiblemente sí dado el tamaño declarado (peso del repo de 0,0 GB), pero no confirmado por el autor.
- Opciones de despliegue: inferencia vía runtime ONNX en la librería `microduck`; el autor no documenta opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a una política de control robótico).
- Latencia y throughput: no disponibles. El contexto es un bucle de control físico simulado paso a paso, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Puntuación de rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v75` | Política ONNX (merge) | 61 / 14 | 169,018643 | no disponible | Pública en HF |
| `alinalabaz/microduck-tug-rating-v74` | Política ONNX | no disponible | 169,018638 (según v75) | no disponible | Pública en HF |
| `jrubiosainz/microduck-tug-r393 search remix` | Política ONNX | no disponible | 169,018642 (según v75) | no disponible | Pública en HF |
| `jrubiosainz/microduck-tug-r389-c3a38652` | Política ONNX | no disponible | no disponible en la info | no disponible | Pública en HF |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (semilla de la red) | no disponible | no disponible en la info | no disponible | Pública en HF |

Las diferencias de rendimiento entre las tres políticas con rating numérico son inferiores a 0,00001 cm, por lo que la comparativa se reduce a una mejora marginal documentada por el propio autor. No se dispone de comparaciones con políticas fuera del ecosistema Microduck.

## Limitaciones y advertencias
- Solo simulación: el autor indica explícitamente que el modelo no es un controlador válido para un robot real y que su uso está restringido a la simulación.
- Política dependiente de la competición: las cinco tapes de rating se activan solo cuando la política reconoce la pose inicial exacta de cada rating bout; fuera de ese escenario actúa únicamente la red afinada. En combates de copa con semilla aleatoria secreta, las tapes nunca se activan.
- Trazabilidad dependiente de la model card: el autor delega parte de las fuentes a las model cards de los modelos base, por lo que el origen real de algunas mejoras solo es verificable a través de repositorios de terceros.
- Licencia no declarada: no se indica licencia en los metadatos, lo que impide asumir permisos de uso comercial o redistribución sin consultar al autor.
- Sin idiomas ni benchmarks: no aplica a modelos de lenguaje, y no hay benchmarks estándar publicados.
- Efecto de combinación de pesos: la red proviene de un merge de decenas de modelos base de distintos autores; el propio autor indica que el ajuste por refuerzo movió poco los pesos (máximo 0,09 por peso), por lo que la contribución real del merge al rendimiento es de escala micrométrica en la puntuación de rating.
- Idoneidad para producción fuera de la arena: no documentada. No hay pruebas de robustez frente a variaciones de entorno o condiciones que no coincidan con los escenarios de la Microduck Arena.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v75
- Microduck Arena (Space de referencia en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado (semilla de la red): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Modelo base del que proceden las cinco tapes de rating: https://huggingface.co/jrubiosainz/microduck-tug-r389-c3a38652 (run `01MAW2GXWS41Z32M44GRDF`)
- Otros modelos base citados en la model card: `DenRakEiw/microduck-songkran-duck-tug14`, `DenRakEiw/microduck-git-pull-force-rating-v2-169002` y sucesores v3, v4, v16, v17, v17b, v17c, v17e, v17f, v17g, v17i, v17j, v17k, v17o, v17q, v17u, v17zf, v17zh, v17zs; `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `jrubiosainz/microduck-tug-rating-h-27147739`, `jrubiosainz/microduck-tug-rating-r25-2066e92b` y los modelos `jrubiosainz/microduck-tug-r*` enumerados en las etiquetas `base_model`.
- No se han encontrado en la información disponible papers, blogs, repos adicionales ni demos fuera de los enlaces mencionados.
