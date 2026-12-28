# jrubiosainz/microduck-tug-r1002-331ce57f

## Resumen

`jrubiosainz/microduck-tug-r1002-331ce57f` es una política de control para el entorno de simulación Microduck Arena, concretamente para la prueba de Tug of War (tirar de la cuerda). Lo publica el usuario jrubiosainz como entrada ("entry") para dicha arena y se distribuye en formato ONNX con la librería `microduck`. No es un modelo de lenguaje ni un controlador para un robot físico: la propia model card indica "Simulation only" y "Not a controller for a real robot".

El modelo es un remix construido por fusión (`base_model_relation: merge`) de al menos veinte políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz), partiendo de los mejores resultados publicados por semilla. Sobre esas bases aplica una búsqueda propia que modifica unas pocas acciones al final de cada combate y conserva el cambio solo si mejora la puntuación tras reproducir la trayectoria en el código de la arena.

La relevancia es acotada: se trata de un artefacto de competición con resultados verificables (media de 169,720057 cm en cinco combates de rating, con hash SHA-256 de la política publicado), útil para quienes investigan optimización de políticas en entornos de control continuo de bajo coste, no como componente de producto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX; la model card no describe capas ni topología) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; salida de acciones de control) |
| Licencia | no disponible (los orígenes declaran que no tienen licencia; el trabajo de alexhegit es Apache-2.0 y su texto se incluye) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB (según la ficha de Hugging Face) |
| SHA-256 de la política | `331ce57f2a5432df0015af66e9644b7f5bd856e2f4cc4f2d124a19bb701eba6b` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de la red: la model card no detalla número de capas, dimensiones de entrada o salida, ni función de activación. Lo que sí se documenta es el procedimiento de construcción: el modelo es una fusión (`merge`) de veinte políticas base, entre ellas `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `alinalabaz/microduck-tug-rating-v123`, `alinalabaz/microduck-tug-rating-v66`, `alinalabaz/microduck-tug-rating-v152`, `alinalabaz/microduck-tug-rating-v116`, `alinalabaz/microduck-tug-rating-v150`, `DenRakEiw/microduck-git-pull-force-v17-169005`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` y `alexhegit/microduck-tug-rocm`, entre otras.

El entrenamiento combina dos fases. Primero, cada combate de rating parte del mejor combate publicado para esa semilla. Segundo, se ejecuta una búsqueda propia que altera unas pocas acciones cerca del final del combate, se reproduce la trayectoria en el código de la arena y se acepta el cambio si la puntuación mejora. Las primeras 26 acciones de cada combate quedan intactas. Los restantes combates (todos los de copa) se juegan con la red de `microduck-tug-cup8-a66-g66-centre`, un ajuste fino de alinalabaz sobre la política de rumezhak, a su vez derivada de la de DenRakEiw, con un pequeño ajuste del autor.

La verificación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4), obteniendo los mismos cinco resultados y la misma traza; el recibo está en `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para la tarea Tug of War en el simulador Microduck Arena.
- Ejecución de políticas en formato ONNX mediante ONNX Runtime.
- Participación en combates de rating (resultados por semilla documentados) y en combates de copa mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Reproducibilidad determinista verificada: dos procesos independientes producen idénticos resultados y traza.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling ni capacidades multilingües.
- No es un controlador para robot real; su validez está restringida a simulación.

## Casos de uso

- Investigación en optimización de políticas en control continuo: sirve como referencia reproducible de cómo una búsqueda local sobre acciones finales de un episodio mejora la métrica en un entorno MuJoCo, con trayectoria y recibo de verificación publicados.
- Evaluación de técnicas de fusión de modelos (`merge`) en políticas pequeñas: el repositorio documenta veinte modelos base y la relación de fusión, lo que permite estudiar el efecto de combinar políticas entrenadas por autores distintos.
- Reproducción de resultados en entornos de CI: el formato ONNX y la fijación de versiones (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) permiten montar un pipeline de regresión que compruebe que la política mantiene la métrica tras cambios en el entorno.
- Competición en Microduck Arena: entrada lista para participar en la prueba Tug of War del space `pollen-robotics/microduck-arena`, con cinco resultados de rating por semilla.
- Docencia y divulgación sobre evaluación en simulación: un ejemplo compacto de cómo se mide una política por semilla y se reporta la media (169,720057 cm) en lugar de un único número agregado.
- Auditoría de licencias y atribución en modelos derivados: el `NOTICE` enumera cada fuente con su revisión exacta y el texto Apache-2.0 de alexhegit, lo que sirve como caso práctico de trazabilidad en fusiones de modelos de terceros.

## Benchmarks y rendimiento

Resultados de los cinco combates de rating publicados en la model card:

| Combate | Distancia (cm) | Origen y aportación de la búsqueda |
|---|---|---|
| Seed 1 | 169,71931 | Parte de `alinalabaz/tug-rating-v123` (169,71912 cm); añade 0,000197 cm |
| Seed 2 | 169,23400 | Parte de `alinalabaz/tug-rating-v66` (169,13251 cm); añade 0,101489 cm |
| Seed 3 | 170,01632 | Parte de `alinalabaz/tug-rating-v152` (170,01632 cm); sin cambios |
| Seed 4 | 170,30889 | Parte de `alinalabaz/tug-rating-v116` (169,47455 cm); añade 0,834340 cm |
| Seed 5 | 169,32176 | Parte de `alinalabaz/tug-rating-v150` (169,32176 cm); sin cambios |
| Media | 169,720057 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según Hugging Face y el modelo se sirve como ONNX, por lo que el consumo previsible es mínimo, pero no hay cifra publicada.
- GPU recomendadas: no disponible. El autor verificó los resultados en CPU (Linux x86_64, ONNX Runtime 1.24.4) y menciona políticas base entrenadas en ROCm, sin especificar modelos de GPU.
- Compatibilidad con GPU de consumo: no confirmada; el soporte está demostrado en CPU x86_64 mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1 en el runner de la arena; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a una política de control).
- Latencia y throughput: no disponibles. La model card no publica tiempos por episodio ni pasos por segundo.

## Comparativa con modelos similares

| Política | Métrica de rating | Relación con este modelo | Licencia |
|---|---|---|---|
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | Modelo base del remix; juega los combates de copa | no disponible |
| `alinalabaz/microduck-tug-rating-v123` | 169,71912 cm (seed 1) | Fuente del combate de seed 1 | no disponible |
| `alinalabaz/microduck-tug-rating-v116` | 169,47455 cm (seed 4) | Fuente del combate de seed 4 | no disponible |
| `alinalabaz/microduck-tug-rating-v152` | 170,01632 cm (seed 3) | Fuente del combate de seed 3, sin mejora | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Base de la línea de la que deriva `cup8-a66-g66-centre` | no disponible |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | Base de la línea de rumezhak | no disponible |
| `alexhegit/microduck-tug-rocm` | no disponible | Uno de los modelos base de la fusión | Apache-2.0 |

No hay parámetros, longitud de contexto ni benchmarks comparables publicados para el resto de políticas, por lo que la comparación se limita a las métricas de rating disponibles y a la relación de derivación.

## Limitaciones y advertencias

- Restricción de uso: solo simulación. La model card advierte explícitamente de que no es un controlador para robot real.
- Licencias: la mayoría de las fuentes declara que no tiene licencia; el trabajo de alexhegit es Apache-2.0 y su texto se incluye, pero el resto no se relicencia aquí. El autor no pidió permiso a los autores originales antes de publicar la entrada y ofrece abrir una discusión si alguno se opone.
- Atribución obligada: el `NOTICE` enumera cada fuente con su revisión exacta; hay que conservarlo al redistribuir.
- Dependencia de versiones: los resultados se validaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; cambios de versión pueden alterar la métrica.
- Alcance de la búsqueda: solo se modifican acciones cerca del final del combate; las primeras 26 acciones son idénticas a las fuentes. En dos de las cinco semillas (3 y 5) no hubo mejora alguna.
- Métrica: la diferencia frente a las fuentes es de centésimas o milésimas de centímetro en varias semillas, un margen pequeño para considerarlo una mejora sustancial.
- Riesgo de alucinación: no aplica, al no ser un modelo generativo de texto.
- Idiomas: no aplica.
- Sin datos de parámetros ni de arquitectura, no es posible estimar coste de inferencia ni comportamiento fuera del entorno de la arena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1002-331ce57f
- Microduck Arena (space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal del remix: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente del combate de seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Fuente del combate de seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v116
- Fuente del combate de seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v152
- Política base de la línea de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Política base original de la línea: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
