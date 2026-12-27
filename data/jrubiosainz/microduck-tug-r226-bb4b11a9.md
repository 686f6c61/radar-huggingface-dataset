# jrubiosainz/microduck-tug-r226-bb4b11a9

## Resumen

`jrubiosainz/microduck-tug-r226-bb4b11a9` es una política de control para robótica simulada publicada por el usuario jrubiosainz dentro del ecosistema Microduck, orientado a la competición Microduck Arena (prueba de "Tug of War", o tirar de la cuerda). El repositorio contiene un artefacto en formato ONNX (etiqueta `onnx`, librería `microduck`) destinado exclusivamente a simulación; la propia model card advierte de que no es un controlador para un robot real.

El modelo es el resultado de un "remix" o fusión (`base_model_relation: merge`) que combina veinte políticas base publicadas por distintos autores (DenRakEiw, alinalabaz, rumezhak, alexhegit y el propio jrubiosainz), a las que se añade una búsqueda propia limitada a las últimas acciones de cada episodio. En la model card se reportan resultados de cinco "rating bouts" con una media de 169,009931 cm, lo que sitúa este artefacto como una entrada de competición con métrica verificable y trazabilidad de fuentes.

Su relevancia es acotada: no es un modelo de lenguaje ni de propósito general, sino una política de agente entrenada para una tarea física concreta en el simulador de la Arena. Resulta interesante como ejemplo de ingeniería de políticas mediante búsqueda y fusión, pero no es utilizable fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política de control para robótica; se distribuye como red ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de control robótico, no lingüístico) |
| Licencia | No disponible (los autores de las fuentes no declaran licencia; el trabajo de alexhegit es Apache-2.0 y se incluye su texto) |
| Formato de pesos | ONNX (prefijo de política `bb4b11a9`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: la model card únicamente identifica el artefacto como una política ONNX ejecutada en el entorno de la Microduck Arena sobre MuJoCo 3.10.0 con ONNX Runtime 1.24.4 y numpy 2.4.1. No se especifican capas, tamaño de entrada/salida, número de parámetros ni función de observación.

El proceso de construcción es una fusión (`base_model_relation: merge`) de veinte modelos base, seguida de una búsqueda propia sobre las últimas acciones de cada episodio. La card indica que los primeros 26 acciones de cada combate no se modifican y que los cambios se aceptan solo si mejoran la puntuación al reproducir el episodio con el código de la propia Arena. Los cinco rating bouts parten de los mejores resultados publicados para cada semilla: cuatro provienen de DenRakEiw (`git-pull-force-v17zs`, `v17zp`, `v17zm` y `169009`) y uno de alinalabaz (`tug-rating-v49`), con incrementos propios de 0,000095 cm, 0,000495 cm y 0,000006 cm en las semillas 3, 4 y 5. El resto de bouts (incluidos los de copa) se juega con la red de `microduck-tug-cup8-a66-g66-centre`. Se aporta un `x86-replay-receipt.json` como evidencia de reproducibilidad en dos procesos Linux x86_64 independientes.

## Capacidades

- Generación de acciones de control para la tarea Tug of War del simulador Microduck Arena.
- Ejecución de políticas episódicas con horizonte de acción largo (combates de rating con centímetros como métrica principal).
- Reproducibilidad determinista verificada en dos procesos x86_64 independientes (mismos resultados y misma traza).
- Fusión de políticas heterogéneas mediante `base_model_relation: merge`.
- Búsqueda local sobre las últimas acciones del episodio con validación contra el código de la Arena.
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, visión, tool calling, agentes multi-paso ni multilingüismo.
- No es controlador para robot real (advertencia explícita de la model card).

## Casos de uso

- Investigación en políticas robóticas simuladas: el modelo se carga como política ONNX en la Microduck Arena para evaluar el rendimiento de una estrategia de fusión y búsqueda local frente a políticas de referencia.
- Competición en Microduck Arena (Tug of War): el artefacto incluye cinco rating bouts con media de 169,009931 cm, listos para su reproducción y comparación con otras entradas publicadas.
- Reproducción y auditoría de resultados: el `x86-replay-receipt.json` y el SHA-256 de la política (`bb4b11a943148af32da26d32a2fe88bbd44dd8c29372b778f9599d14df994a6b`) permiten verificar que un tercero obtiene los mismos resultados en el mismo entorno.
- Estudio de ingeniería de modelos por fusión: sirve como caso práctico de cómo combinar veinte políticas base y aplicar una búsqueda posterior sobre las acciones finales del episodio sin tocar las primeras 26 acciones.
- Benchmarking interno de políticas: la métrica en centímetros y las semillas de rating ofrecen una señal numérica comparable para decidir si conviene sustituir una política candidata.
- Línea base para experimentos de búsqueda local: el incremento documentado por semilla (hasta 0,000495 cm) permite medir el retorno marginal de aplicar búsqueda sobre el tramo final del episodio.
- Docencia sobre reproducibilidad en entornos simulados: el artefacto y su recibo de ejecución ilustran cómo documentar revisiones exactas de las fuentes y condiciones de software (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4).

## Benchmarks y rendimiento

Resultados de rating reportados en la model card (métrica en centímetros):

| Rating bout | Resultado (cm) | Fuente de partida |
|---|---|---|
| Seed 1 | 169,07144 | DenRakEiw `git-pull-force-v17zs-169009` (sin cambios) |
| Seed 2 | 169,12695 | DenRakEiw `git-pull-force-v17zp-169009` (sin cambios) |
| Seed 3 | 168,82381 | alinalabaz `tug-rating-v23` (+0,000495 cm) |
| Seed 4 | 169,46945 | DenRakEiw `git-pull-force-v17zm-169009` (+0,000095 cm) |
| Seed 5 | 168,55801 | alinalabaz `tug-rating-v49` (+0,000006 cm) |
| Media | 169,009931 | — |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de rating de la Arena (no hay MMLU, HumanEval, GSM8K ni equivalentes, que no aplican a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio reporta un tamaño de 0,0 GB y no se publican pesos en formato distinto de ONNX; el consumo de memoria no se cuantifica en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No disponible; por el tipo de política ONNX y el tamaño reportado (0,0 GB) es plausible que la inferencia sea muy ligera, pero no hay dato que lo confirme.
- Opciones de despliegue: ONNX Runtime (versión usada en la evidencia: 1.24.4) dentro del entorno de la Microduck Arena con MuJoCo 3.10.0 y numpy 2.4.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponible.
- Plataforma de referencia en la evidencia: dos procesos Linux x86_64 independientes en el runner 5 de la Arena.

## Comparativa con modelos similares

| Modelo | Tipo | Métrica reportada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r226-bb4b11a9` | Política ONNX (merge de 20 bases) | Media 169,009931 cm en 5 rating bouts | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política ONNX (base de este artefacto) | No disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v49` | Política ONNX (fuente de la seed 5) | 168,55801 cm en la seed 5 | No disponible | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX (fuente de la seed 4) | 169,46935 cm en la seed 4 | No disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Ámbito muy reducido: la política está entrenada para Tug of War en Microduck Arena y no se reporta generalización a otras tareas, morfologías o condiciones.
- Licencias heterogéneas: las fuentes de los autores (salvo alexhegit, Apache-2.0) no declaran licencia, y el autor indica que no se relicencia material ajeno; se recomienda revisar el `NOTICE` y las condiciones de Hugging Face antes de un uso comercial o de redistribución.
- Incremento de rendimiento marginal sobre las bases: la búsqueda propia aporta mejoras de 0,000006 a 0,000495 cm en tres de las cinco semillas y ninguna en las otras dos.
- Verificación dependiente de la plataforma: la evidencia de reproducibilidad se ha obtenido en un entorno concreto (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y en el runner 5; no se garantiza la igualdad de resultados fuera de ese entorno.
- Sin información sobre sesgos, alucinación, idiomas ni contexto (no aplican al ser un modelo de control).
- Tamaño del repositorio reportado como 0,0 GB: conviene comprobar los ficheros reales del repositorio antes de desplegar.
- Advertencia de cantidad: 0 descargas y 0likes en el momento de la consulta; el artefacto es reciente (creado el 2026-12-27) y no cuenta con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r226-bb4b11a9
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Base citada en la card: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuentes citadas en la card (selección): https://huggingface.co/alinalabaz/microduck-tug-rating-v49, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009, https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14, https://huggingface.co/alexhegit/microduck-tug-rocm
