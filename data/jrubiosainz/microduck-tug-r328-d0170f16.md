# jrubiosainz/microduck-tug-r328-d0170f16

## Resumen

microduck-tug-r328-d0170f16 es una política de control entrenada para la competición "Tug of War" de la Microduck Arena, un entorno de robótica simulada en MuJoCo gestionado por el proyecto Microduck de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal pequeña exportada en ONNX que genera acciones de control para un robot simulado en cinco "bouts" de evaluación (semillas 1 a 5), con el objetivo de maximizar la distancia de arrastre en centímetros. Lo publica el usuario de Hugging Face jrubiosainz el 27 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

Técnicamente es un "remix" (merge) de políticas previas publicadas por otros participantes de la Arena. Su rasgo distintivo es que aplica una búsqueda local propia sobre los últimos pasos de cada bout, partiendo de las mejores políticas públicas para cada semilla, y conserva únicamente los ajustes que mejoran la puntuación al ser reproducidos con el código oficial de la Arena. La media declarada es de 169,011475 cm en los cinco bouts de rating.

Su relevancia es acotada pero clara para quien siga la Microduck Arena: documenta con trazabilidad (SHA-256 de la política, recibo de reproducción en dos procesos independientes) cómo un ajuste mínimo en la secuencia de acciones puede mejorar puntuaciones de búsquedas previas, y muestra el estado del arte agregado de varias políticas comunitarias en un único artefacto. El repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para robótica simulada, exportada en ONNX; arquitectura interna no detallada (no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de secuencia); cada bout tiene 26 acciones iniciales no modificadas y una secuencia posterior no cuantificada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robótico) |
| Licencia | no disponible; el autor declara que las fuentes no especifican licencia salvo el trabajo de alexhegit (Apache-2.0) y que no relicencia nada |
| Formato de pesos | ONNX (SHA-256 de la política: d0170f165f63b2a456b212be49f8c5b5aa2d4fecd3bad4e7fa154bdc79d7d638) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, dimensión de las observaciones o de las acciones). Se sabe que es una política de control entrenada mediante el procedimiento estándar de la Microduck Arena, que se ejecuta en MuJoCo 3.10.0 con ONNX Runtime 1.24.4 sobre numpy 2.4.1 en un runner Linux x86_64. La librería declarada es `microduck` y el pipeline es `robotics`.

El proceso de construcción combina dos fuentes. Los cinco bouts de rating parten cada uno de la mejor política pública para esa semilla (DenRakEiw en las semillas 1, 4 y 5; alinalabaz en las semillas 2 y 3) y aplican una búsqueda local del autor que modifica unas pocas acciones cerca del final del bout, reproduciendo el resultado con el código de la Arena y conservando el cambio solo si la puntuación mejora. Los 26 primeros pasos de cada bout no se tocan. El resto de bouts (incluidos los de copa) los ejecuta la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `tug-cup7-tug14-search-own` de rumezhak, a su vez construido sobre `songkran-duck-tug14` de DenRakEiw, con un ajuste propio del autor. No hay información sobre datasets, número de pasos de entrenamiento, recompensas intermedias ni uso de RLHF/DPO.

## Capacidades

- Generación de acciones de control para el robot simulado Microduck en la tarea Tug of War de la Microduck Arena.
- Optimización de distancia de arrastre por bout en cinco semillas concretas, con búsqueda local de acciones.
- Ejecución en ONNX Runtime sobre CPU x86_64, sin necesidad de GPU.
- Reproducibilidad verificada: dos procesos independientes en el runner 5 de la Arena obtuvieron los mismos cinco resultados y la misma traza.
- Empaquetado de múltiples políticas base como merge, con trazabilidad de las fuentes en el fichero `NOTICE`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Investigación sobre búsqueda de políticas en la Microduck Arena: sirve como punto de partida y referencia de puntuación (media 169,011475 cm) para nuevas búsquedas locales sobre las mismas cinco semillas, reutilizando la metodología de modificar solo los pasos finales.
- Reproducción de resultados de la Arena: el recibo `x86-replay-receipt.json` permite validar en un entorno Linux x86_64 con las versiones exactas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) que las cifras de cada bout se reproducen bit a bit.
- Benchmarking de políticas comunitarias: al combinar las mejores políticas de DenRakEiw y alinalabaz en una sola entrada, permite comparar contribuciones por semilla y cuantificar cuánto añade cada búsqueda (por ejemplo, 0,001192 cm en la semilla 1 o 0,000668 cm en la semilla 4).
- Pruebas de integración en entornos de simulación: el artefacto es un fichero ONNX pequeño ejecutable en CPU, adecuado para añadirlo a pipelines de evaluación continua de la Arena en runners sin GPU.
- Estudio de robustez frente a semillas: la política ejecuta bouts distintos según la semilla (165,887? no documentado; los cinco valores publicados son 168,55804 a 169,47002), lo que permite analizar la variabilidad de resultados entre semillas con el mismo controlador.
- Documentación y auditoría de artefactos derivados: el fichero `NOTICE` con revisiones exactas y el SHA-256 de la política hacen de este repositorio un ejemplo práctico de trazabilidad de merges en modelos de control, útil en discusiones sobre licencias de modelos comunitarios.

## Benchmarks y rendimiento

Resultados declarados por el autor en los cinco bouts de rating de la Microduck Arena:

| Bout | Resultado (cm) | Política de partida | Contribución del autor |
|---|---|---|---|
| Seed 1 | 169,07263 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | +0,001192 cm |
| Seed 2 | 169,13284 | alinalabaz `tug-rating-v66` (169,13251 cm) | +0,000334 cm |
| Seed 3 | 168,82384 | alinalabaz `tug-rating-v69` (168,82384 cm) | sin cambios |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | +0,000668 cm |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | misma puntuación, 25 valores de acción ajustados |
| Media | 169,011475 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada: no disponible, pero no requiere GPU; el autor documenta ejecución en CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente para la inferencia.
- Cabe en consumer GPU: sí, en cualquier GPU y también sin GPU (CPU).
- Opciones de despliegue: ONNX Runtime (versión probada 1.24.4) y el ecosistema `microduck` / Microduck Arena; no se documentan soportes para vLLM, llama.cpp, Ollama o TGI (no aplican).
- Latencia y throughput: no disponibles. Se documenta únicamente la reproducibilidad de resultados en dos procesos independientes del runner 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Resultado en la misma semilla | Fuente | Licencia |
|---|---|---|---|
| jrubiosainz/microduck-tug-r328-d0170f16 | 169,07263 (seed 1) / 169,13284 (seed 2) / 168,82384 (seed 3) / 169,47002 (seed 4) / 168,55804 (seed 5) | este repo | no disponible |
| alinalabaz/microduck-tug-rating-v66 | 169,13251 (seed 2) | model card del autor | no disponible |
| alinalabaz/microduck-tug-rating-v69 | 168,82384 (seed 3) | model card del autor | no disponible |
| DenRakEiw/microduck-git-pull-force-v17zs-169009 | 169,07144 (seed 1) | model card del autor | no disponible |
| DenRakEiw/microduck-git-pull-force-v17zm-169009 | 169,46935 (seed 4) | model card del autor | no disponible |
| DenRakEiw/microduck-git-pull-force-v17zt-169011 | 168,55804 (seed 5) | model card del autor | no disponible |

La comparativa es directa por semilla porque este modelo parte de esas políticas; las mejoras son del orden de milésimas de centímetro. No hay datos de parámetros, contexto ni licencia para ninguna de las alternativas.

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes declaran mayoritariamente ninguna licencia, salvo alexhegit cuyo trabajo es Apache-2.0 (su texto se incluye). El autor no relicencia nada y no pidió permiso previo a los otros autores antes de publicar; pide abrir una discusión si algún autor se opone.
- Es un merge de políticas muy pequeñas cuyas mejoras son marginales (0,000334 a 0,001192 cm en las semillas con mejora); no conviene sobreestimar el impacto de la búsqueda propia.
- No hay información sobre sesgos, alucinación, idiomas o contexto: no aplican a una política de control, pero tampoco hay datos de robustez fuera de las cinco semillas publicadas ni de generalización a otros entornos.
- Los resultados dependen de las versiones de software del runner (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); versiones distintas pueden no reproducir las mismas cifras.
- El repositorio tiene 0 descargas y 0 likes a fecha de la consulta y no se ha verificado de forma independiente más allá del recibo del propio autor.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r328-d0170f16
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Políticas base citadas: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011, https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v69
- Ficheros citados en el repositorio: `x86-replay-receipt.json`, `NOTICE`
