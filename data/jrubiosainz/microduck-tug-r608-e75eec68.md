# jrubiosainz/microduck-tug-r608-e75eec68

## Resumen

`jrubiosainz/microduck-tug-r608-e75eec68` es una política de control para el simulador Microduck Arena, concretamente para la prueba de Tug of War (tirar de la cuerda). Lo publica el usuario jrubiosainz como entrada para la competición Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: es una red neuronal pequeña exportada en ONNX que genera acciones de control a partir de observaciones del entorno simulado, y el propio autor advierte explícitamente de que no sirve como controlador para un robot real.

El modelo es un "remix" construido por fusión de más de una veintena de políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio jrubiosainz). La mayor parte de los combates los juega la red de `microduck-tug-cup8-a66-g66-centre`, mientras que las cinco rondas de rating parten de la mejor política publicada para cada semilla y añaden una búsqueda local propia que modifica unas pocas acciones cerca del final del combate. El resultado agregado es una media de 169,179747 cm en las cinco rondas de rating.

Su relevancia es acotada: interesa a quienes participan en la Microduck Arena o investigan optimización de políticas en entornos de simulación física con MuJoCo, no a quienes buscan un modelo de propósito general. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico simulado; arquitectura interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Librería | microduck |
| Pipeline | robotics |
| Tamaño del repositorio | 0,0 GB |
| SHA-256 de la política | `e75eec68325b2762e79ff6f7754ded1e33c664d6bb7865302374f5401d634f4e` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, dimensiones, tipo de capas). Se sabe que es una política de control entrenada para el entorno Microduck Arena y exportada a ONNX Runtime. El modelo se obtiene por fusión (`base_model_relation: merge`) de 19 modelos base, entre ellos `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v94`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`.

El procedimiento de mejora descrito por el autor consiste en partir de la mejor política publicada para cada semilla, ejecutar una búsqueda local que altera unas pocas acciones cerca del final del combate, reproducir el combate con el código propio de la Arena y conservar el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se modifican. Las ganancias son muy desiguales: 0,522774 cm en la semilla 1, 0,085908 cm en la semilla 2, 0,000173 cm en la semilla 3, 0,001156 cm en la semilla 4 y 0,000012 cm en la semilla 5. No se menciona el número de tokens ni de episodios de entrenamiento, ni el uso de RLHF o DPO (no aplicables en este dominio).

## Capacidades

- Generación de acciones de control para el entorno simulado Tug of War de Microduck Arena.
- Ejecución de políticas de control en MuJoCo mediante ONNX Runtime.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes en el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.
- Resultados de rating por semilla: 169,71360 cm (semilla 1), 169,21842 cm (semilla 2), 168,93792 cm (semilla 3), 169,47051 cm (semilla 4) y 168,55830 cm (semilla 5), con media de 169,179747 cm.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Participación en la Microduck Arena: el modelo se sube como entrada a la competición Tug of War del Space de Pollen Robotics y compite contra otras políticas en el simulador.
- Reproducción de resultados de competición: los ficheros de evidencia (`x86-replay-receipt.json`) permiten verificar en dos procesos independientes que los cinco resultados y la traza son idénticos, lo que sirve para auditar entradas de la Arena.
- Investigación en optimización local de políticas: el método de búsqueda sobre las últimas acciones de un episodio, con validación en el simulador oficial, es un caso de estudio reproducible para experimentos de refinamiento post-entrenamiento en control.
- Punto de partida para fusiones posteriores: al ser un merge de 19 políticas, sirve como base para nuevos remixes que partan de una puntuación media de 169,179747 cm.
- Evaluación comparativa de políticas en MuJoCo: el modelo puede ejecutarse con ONNX Runtime 1.24.4 y MuJoCo 3.10.0 para comparar trazas frente a otras políticas publicadas en la Arena.
- Docencia y demostración de pipelines de simulación a robot: ilustra el flujo completo de entrenamiento, fusión, búsqueda local, exportación a ONNX y verificación determinista en un entorno físico simulado.

## Benchmarks y rendimiento

| Ronda de rating | Resultado (cm) | Política de partida | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Semilla 1 | 169,71360 | alinalabaz `tug-rating-v88` (169,19082 cm) | 0,522774 |
| Semilla 2 | 169,21842 | alinalabaz `tug-rating-v66` (169,13251 cm) | 0,085908 |
| Semilla 3 | 168,93792 | alinalabaz `tug-rating-v88` (168,93774 cm) | 0,000173 |
| Semilla 4 | 169,47051 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | 0,001156 |
| Semilla 5 | 168,55830 | alinalabaz `tug-rating-v94` (168,55829 cm) | 0,000012 |
| Media | 169,179747 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo muy pequeño que probablemente cabe en CPU.
- GPU recomendadas: no disponible. El autor menciona ejecuciones en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar GPU.
- Compatibilidad con GPU de consumo: no disponible, aunque por el tamaño del repositorio es previsible que funcione en CPU y en cualquier GPU de consumo.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1, según el entorno del runner 5 de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en rating | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r608-e75eec68` | Política ONNX (merge + búsqueda local) | Media 169,179747 cm en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v88` | Política de rating | 169,19082 cm (semilla 1) y 168,93774 cm (semilla 3) | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating | 169,13251 cm (semilla 2) | no disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de rating | 169,46935 cm (semilla 4) | no disponible | Hugging Face |

La comparación se limita a las políticas de las que el autor cita resultados en la model card; no hay datos de parámetros, contexto ni rendimiento fuera del simulador para ninguno de ellos.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Licencias: las fuentes declaran no tener licencia, salvo el trabajo de alexhegit (Apache-2.0, con su texto incluido). El autor señala que no ha relicenciado el trabajo de terceros y que no pidió permiso a los autores antes de publicar la entrada; si algún autor se opone, pide abrir una discusión en el repositorio. Esto supone un riesgo legal para uso comercial o redistribución.
- Sin licencia declarada para el propio modelo, lo que impide determinar condiciones de uso comercial.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica (no es un modelo generativo de texto).
- Limitaciones de contexto o idioma: no aplica.
- Las ganancias de la búsqueda local son marginales en varias semillas (0,000012 cm en la semilla 5 y 0,000173 cm en la semilla 3), por lo que la mejora real frente a las políticas base es muy pequeña en esos casos.
- El modelo depende de versiones concretas del entorno (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1); cambios de versión podrían alterar la reproducibilidad.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que reduce la evidencia externa de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r608-e75eec68
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base `jrubiosainz/microduck-tug-cup8-a66-g66-centre`: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base `alinalabaz/microduck-tug-rating-v88`: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política base `alinalabaz/microduck-tug-rating-v66`: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política base `alinalabaz/microduck-tug-rating-v94`: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Política base `DenRakEiw/microduck-git-pull-force-v17zm-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base `alexhegit/microduck-tug-rocm`: https://huggingface.co/alexhegit/microduck-tug-rocm
- Fichero de evidencia citado en la model card: `x86-replay-receipt.json` (en el repositorio del modelo)
- Fichero de créditos citado en la model card: `NOTICE` (en el repositorio del modelo)
