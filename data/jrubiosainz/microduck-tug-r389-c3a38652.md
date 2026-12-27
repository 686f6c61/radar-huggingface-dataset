# jrubiosainz/microduck-tug-r389-c3a38652

## Resumen

`microduck-tug-r389-c3a38652` es una policy de control para robots simulados publicada por el usuario `jrubiosainz` en Hugging Face, dentro del ecosistema Microduck y destinada al modo "Tug of War" de la Microduck Arena (Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: es una red neuronal pequeña exportada a ONNX que genera acciones de control en un entorno de simulación MuJoCo, y su único propósito declarado es competir en la Arena.

El repositorio es un "search remix": parte de las mejores políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, GinDuck, alexhegit) y aplica una búsqueda local propia que ajusta unas pocas acciones al final de cada combate, conservando el cambio solo si mejora la puntuación en el código de la Arena. El resultado son cinco "rating bouts" con una media de 169,018637 cm, frente a las 169,13251 cm de la mejor base citada (seed 2).

Su relevancia es muy acotada: sirve como ejemplo de iteración distribuida y benchmarking abierto en robótica simulada, y como referencia reproducible (hash SHA-256 de la política y recibo de replay en Linux x86_64) para quienes experimentan con la Arena. El repositorio ocupa 0,0 GB, lo que confirma que se trata de una red de tamaño mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica / no disponibles |
| Licencia | no disponible de forma explícita; los fuentes de terceros declaran en su mayoría ausencia de licencia, salvo el trabajo de alexhegit, que es Apache-2.0 e incluye su texto en `NOTICE` |
| Formato de pesos | ONNX (SHA-256 de la policy: `c3a386527e852e44a027cc12d364f4ddffcd68c8579ac2452fa2d911e2d5705e`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de la red (capas, dimensiones, número de parámetros ni función de activación). Se sabe que es una política de control entrenada para el entorno Microduck y exportada en formato ONNX, ejecutada con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 y numpy 2.4.1 en el runner 5 de la Arena.

El entrenamiento no es convencional: el modelo es un merge de hasta veinte modelos base publicados por otros autores (con `base_model_relation: merge`), y sobre esa base se aplica una búsqueda propia. Según la model card, esa búsqueda modifica unas pocas acciones cerca del final de cada combate, las reproduce con el código de la Arena y conserva el cambio únicamente si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan. Las cinco mejoras registradas sobre los bouts de partida son de 0,001335 cm (seed 1), 0,035882 cm (seed 2), 0,000119 cm (seed 3), 0,000668 cm (seed 4) y 0 cm con 25 valores de acción ajustados (seed 5). El resto de combates, incluidos todos los de copa, los juega la red de `microduck-tug-cup8-a66-g66-centre`.

## Capacidades

- Generación de acciones de control en el simulador Microduck Arena (modo Tug of War).
- Política de competición para combates "rating" con cinco seeds documentados.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes obtuvieron los mismos cinco resultados y la misma traza (recibo en `x86-replay-receipt.json`).
- Integración con el flujo de la Arena (pipeline `robotics`, librería `microduck`, runtime ONNX).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el modelo puede enviarse directamente como entrada del modo Tug of War gracias a su formato ONNX y a la librería `microduck`, permitiendo comparar su puntuación media (169,018637 cm) con otras entradas.
- Reproducción de resultados de búsqueda: el hash SHA-256 y el recibo `x86-replay-receipt.json` permiten a un investigador verificar en su propia máquina que los cinco combates dan la misma traza, algo útil para auditar métodos de búsqueda local sobre políticas.
- Estudio de merges de políticas: al partir de veinte modelos base de cinco autores distintos, el repositorio sirve como caso práctico de cómo combinar políticas publicadas y medir la ganancia marginal de un ajuste posterior.
- Benchmark de infraestructura de simulación: al fijar versiones concretas (MuJoCo 3.10.0, ONNX Runtime 1.24.4, numpy 2.4.1), puede usarse para comprobar la consistencia numérica de un runner antes de lanzar experimentos más costosos.
- Docencia en robótica simulada: es un ejemplo compacto (repo de 0,0 GB) para explicar el ciclo política-entorno-evaluación y el concepto de "bout" como unidad de medida.
- Punto de partida para búsquedas adicionales: cualquier autor puede clonar esta entrada y aplicar su propio search sobre los cinco bouts, ya que la model card documenta explícitamente qué añadió cada iteración y qué acciones quedan intactas.

## Benchmarks y rendimiento

Los únicos resultados publicados son las puntuaciones de los cinco combates de rating en la Arena:

| Rating bout | Resultado (cm) | Punto de partida | Ganancia de la búsqueda propia (cm) |
|---|---|---|---|
| Seed 1 | 169,07277 | DenRakEiw `git-pull-force-v17zs-169009` (169,07144 cm) | 0,001335 |
| Seed 2 | 169,16839 | alinalabaz `tug-rating-v66` (169,13251 cm) | 0,035882 |
| Seed 3 | 168,82396 | alinalabaz `tug-rating-v69` (168,82384 cm) | 0,000119 |
| Seed 4 | 169,47002 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935 cm) | 0,000668 |
| Seed 5 | 168,55804 | DenRakEiw `git-pull-force-v17zt-169011` (168,55804 cm) | 0 (25 acciones ajustadas) |
| Media | 169,018637 | — | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no serían aplicables a una política de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamaño del repositorio es de 0,0 GB, lo que indica un modelo de muy pocos parámetros que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; el entorno de referencia utilizado es CPU sobre Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Cabe en GPU consumer: sí, por el tamaño del artefacto, aunque no hay cifras oficiales de VRAM.
- Opciones de despliegue: ONNX Runtime (runtime usado en la verificación) y el entorno de la Microduck Arena; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Resultado en Arena (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r389-c3a38652` | no disponible | no aplica | 169,018637 (media de 5 seeds) | no disponible explícita; fuentes de terceros sin licencia y Apache-2.0 para alexhegit | pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | no disponible | no aplica | 169,13251 (seed 2 de partida) | no disponible | pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | no disponible | no aplica | 169,46935 (seed 4 de partida) | no disponible | pública en Hugging Face |
| `alinalabaz/microduck-tug-cup8` / `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | no disponible | no aplica | no disponible (juegan todos los bouts de copa) | no disponible | pública en Hugging Face |

La comparación se limita a las puntuaciones por combate documentadas en la model card; no hay datos de arquitectura ni de parámetros para ninguno de los modelos.

## Limitaciones y advertencias

- Es exclusivamente un modelo de simulación: la propia model card advierte de que no es un controlador para un robot real.
- La ganancia frente a las bases es marginal en la mayoría de los seeds (entre 0,000119 cm y 0,035882 cm, y 0 en el seed 5), por lo que parte del resultado se hereda de terceros y no de la búsqueda propia.
- Las primeras 26 acciones de cada combate no se modifican; la intervención se concentra en los pasos finales, lo que limita la generalización del ajuste.
- El trabajo de terceros no se relicensa: los fuentes de alinalabaz, DenRakEiw, rumezhak y GinDuck no declaran licencia, y el autor reconoce que no pidió permiso antes de publicar. Solo se incluye el texto Apache-2.0 de alexhegit en `NOTICE`.
- Si algún autor de las políticas base presenta una objeción, el autor pide abrir una discusión en el repositorio; el uso comercial de un artefacto sin licencia explícita es dudoso.
- No hay información sobre sesgos (no aplicable al ser una política) ni sobre riesgos de alucinación; la limitación real es la validez restringida al entorno y a la versión del simulador empleados.
- La reproducibilidad documentada depende de versiones concretas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y de Linux x86_64; cambios de versión pueden alterar los resultados.
- El repositorio no registra descargas ni likes y no declara idiomas ni licencia en sus metadatos.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r389-c3a38652
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Modelos base citados (ejemplos): https://huggingface.co/alinalabaz/microduck-tug-rating-v66, https://huggingface.co/alinalabaz/microduck-tug-rating-v69, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zt-169011
- Otros modelos base citados: https://huggingface.co/alinalabaz/microduck-tug-cup8, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/alexhegit/microduck-tug-rocm
