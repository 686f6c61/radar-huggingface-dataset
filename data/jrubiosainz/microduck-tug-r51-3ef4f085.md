# jrubiosainz/microduck-tug-r51-3ef4f085

## Resumen

`microduck-tug-r51-3ef4f085` es una política neuronal en formato ONNX creada por el usuario de Hugging Face `jrubiosainz` como entrada para la competición Tug of War de la Microduck Arena, un espacio de simulación alojado por Pollen Robotics. No es un modelo de lenguaje: es un controlador entrenado mediante búsqueda sobre trayectorias de partidos simulados en MuJoCo, etiquetado con el pipeline `robotics`. El repositorio declara explícitamente que el modelo es de simulación y que no sirve como controlador para un robot real.

El modelo es un "remix" construido por fusión (`base_model_relation: merge`) de diecinueve políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck y el propio `jrubiosainz`). Cada una de las cinco rondas de rating parte de la mejor trayectoria publicada para esa semilla y la búsqueda propia del autor ajusta unos pocos valores de acción cerca del final del episodio, conservando la modificación solo si la puntuación en el código de la Arena mejora.

Su relevancia es acotada: se trata de una contribución de leaderboard de bajo coste computacional (0,0 GB en el repositorio, un único fichero de política ONNX con SHA-256 `3ef4f085…`), ilustrativa de las técnicas de búsqueda y fusión de políticas aplicadas a tareas de control continuo en simulación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal en ONNX para control continuo (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no aplica) |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia y no se relicencia nada; alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No hay información publicada sobre el número de capas, dimensión de la red, tokenización o composición del dataset de entrenamiento. Lo que sí consta es el procedimiento de construcción: el modelo es un merge de diecinueve políticas base (entre ellas `DenRakEiw/microduck-git-pull-force-v17m-169006`, `alinalabaz/microduck-tug-rating-v23`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `rumezhak/microduck-tug-cup7-tug14-search-own` y `alexhegit/microduck-tug-rocm`), según las relaciones `base_model` y `base_model:merge` declaradas en los metadatos.

El proceso de optimización es una búsqueda local sobre la trayectoria determinista de cada ronda: se parte de la mejor trayectoria publicada para esa semilla, se modifican unas pocas acciones en la parte final del episodio, se reproduce la trayectoria con el propio código de la Arena y se mantiene el cambio solo si la métrica de distancia (cm) mejora. Las primeras 26 acciones de cada ronda no se tocan. Para el resto de rondas (incluidas todas las de copa) se utiliza la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, con un pequeño ajuste propio.

No se indica si hubo reinforcement learning, RLHF, DPO ni ningún bucle de entrenamiento por gradiente. La verificación de reproducibilidad se realizó en dos procesos Linux x86_64 independientes del runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), con resultados y traza idénticos (`x86-replay-receipt.json`).

## Capacidades

- Control de política para la tarea Tug of War de la Microduck Arena en simulación MuJoCo.
- Inferencia determinista y reproducible en ONNX Runtime.
- Selección de acciones en episodios de longitud fija con ajuste de las últimas acciones de la trayectoria.
- Resultados por ronda de rating: Seed 1 169,05825 cm; Seed 2 169,12675 cm; Seed 3 168,82380 cm; Seed 4 169,46831 cm; Seed 5 168,55785 cm; media 169,006994 cm.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, al no ser un modelo de lenguaje.
- No está destinado a control de robots reales.

## Casos de uso

- Participación en la Microduck Arena Tug of War: subir la política como entrada al espacio de competición y evaluar su métrica de distancia frente a otras políticas publicadas.
- Reproducción de experimentos de búsqueda de política: usar `x86-replay-receipt.json`, la versión de numpy, MuJoCo y ONNX Runtime indicadas para replicar las cinco trayectorias en un entorno Linux x86_64.
- Línea base para búsqueda local de acciones: partir de este modelo y aplicar el mismo esquema de modificación de las últimas acciones para tratar de mejorar cada ronda.
- Estudio de técnicas de merge de políticas en el dominio Tug of War, comparando las contribuciones de cada antecesor (`git-pull-force-v17*`, `tug-rating-v19` a `v23`, `songkran-duck-tug14`).
- Integración en pipelines de evaluación por lotes con ONNX Runtime cuando la tarea objetivo sea similar (control continuo en simulación), aunque requiere adaptación de la interfaz de observación y acción.
- Auditoría de trazabilidad de fuentes: el fichero `NOTICE` lista cada fuente con su revisión exacta, útil para trabajos académicos que necesiten documentar la procedencia de cada componente de un merge.

## Benchmarks y rendimiento

Resultados declarados por el autor para las rondas de rating (métrica en centímetros en la Arena):

| Ronda | Resultado (cm) | Origen y contribución de la búsqueda |
|---|---|---|
| Seed 1 | 169,05825 | DenRakEiw `git-pull-force-v17m-169006`; sin cambios |
| Seed 2 | 169,12675 | DenRakEiw `git-pull-force-v17b-169006`; misma puntuación con 146 valores de acción ajustados |
| Seed 3 | 168,82380 | `tug-rating-v23` de alinalabaz (168,82331 cm); la búsqueda añade 0,000489 cm |
| Seed 4 | 169,46831 | DenRakEiw `git-pull-force-v17i-169006` (169,46826 cm); la búsqueda añade 0,000054 cm |
| Seed 5 | 168,55785 | DenRakEiw `git-pull-force-v17m-169006`; sin cambios |
| Media | 169,006994 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, porque no aplican a este tipo de política.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio ocupa 0,0 GB y la política es un único fichero ONNX, aunque no se detalla su tamaño exacto ni el número de parámetros.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime (CUDA, ROCm) o incluso ejecución en CPU de tipo x86_64 debería ser suficiente dado el tamaño declarado.
- Ejecución en GPU de consumo: plausible por el tamaño del artefacto, pero el autor no lo confirma.
- Opciones de despliegue: ONNX Runtime 1.24.4 como runtime de referencia; el entorno de verificación usa MuJoCo 3.10.0 y numpy 2.4.1 sobre Linux x86_64. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Métrica Tug of War | Licencia |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r51-3ef4f085` | Política ONNX (merge) | no disponible | no aplica | Media 169,006994 cm | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17m-169006` | Política base | no disponible | no aplica | 169,05825 cm (seed 1) / 168,55785 cm (seed 5) | no disponible |
| `alinalabaz/microduck-tug-rating-v23` | Política base | no disponible | no aplica | 168,82331 cm (seed 3) | no disponible |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base para rondas de copa | no disponible | no aplica | no disponible | no disponible |
| `alexhegit/microduck-tug-rocm` | Política base | no disponible | no aplica | no disponible | Apache-2.0 |

No hay datos públicos de parámetros ni de contexto en ninguna de las fichas consultadas. Las comparaciones de rendimiento solo son posibles en la ronda de rating indicada.

## Limitaciones y advertencias

- El propio autor advierte de que el modelo es únicamente de simulación y no es un controlador para un robot real.
- El beneficio de la búsqueda sobre varias rondas es marginal (por ejemplo, 0,000054 cm en la Seed 4 y 0,000489 cm en la Seed 3); en las Seeds 1 y 5 no hay mejora.
- La licencia no está declarada; las fuentes de terceros tampoco declaran licencia y el autor indica que no se relicencia nada y que no pidió permiso a los autores originales. Riesgo de uso comercial incierto.
- Depende de un entorno de ejecución concreto (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1, Linux x86_64) y de la implementación específica de la Microduck Arena; cambios en el simulador pueden alterar los resultados.
- No dispone de documentación sobre sesgos, alucinación, idiomas o cuantización porque no aplican a una política de control.
- El procedimiento de búsqueda explícitamente deja intactas las primeras 26 acciones de cada ronda, lo que limita el margen de optimización a la fase final del episodio.
- Repositorio sin descargas ni likes en el momento de la consulta y sin README ampliado sobre arquitectura interna.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r51-3ef4f085
- Microduck Arena (space de competición): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17m-169006
- Base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Base: https://huggingface.co/alinalabaz/microduck-tug-rating-v23
- Base: https://huggingface.co/alexhegit/microduck-tug-rocm
