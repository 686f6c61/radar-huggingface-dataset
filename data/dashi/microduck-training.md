# dashi/microduck-training

## Resumen

`dashi/microduck-training` no es un modelo de lenguaje, sino un repositorio de checkpoints de entrenamiento (ficheros `.pt` de `rsl_rl`) para políticas de refuerzo del robot o agente `microduck`, desarrollado en el marco del proyecto `pollen-robotics/microduck_rl`. Cada checkpoint incluye pesos, normalizadores, estado del optimizador y contador de paso del curriculum, y su finalidad es reanudar o inicializar en caliente (warm-start) nuevos entrenamientos mediante el comando `uv run train <task> --init-checkpoint`.

El repositorio actúa como puente entre el entrenamiento y el despliegue: las políticas finales exportadas a ONNX viven en repositorios separados (`dashi/microduck-backroll` y `dashi/microduck-dance`), y cada bundle del repositorio registra a qué ONNX fue exportado y con qué commit de código (`5b46fc9f0` y `3d4da3dd8`). Está etiquetado con `reinforcement-learning`, `mjlab` y `rsl-rl`, lo que indica que el pipeline de entrenamiento se apoya en simulación física (MuJoCo/MJLab) y en la librería de aprendizaje por refuerzo `rsl_rl`.

Su relevancia es acotada pero concreta: no contiene una política desplegable ni documentación de arquitectura de red, y el repositorio ocupa 0.0 GB en el momento de la consulta. Resulta útil únicamente para investigadores que quieran reproducir o extender el entrenamiento de las tareas `Mjlab-BackRoll-Flat-MicroDuck` y `Mjlab-Dance-Flat-MicroDuck` desde un punto de convergencia intermedio en lugar de partir de cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (rsl_rl); arquitectura de red no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Checkpoint `.pt` de rsl_rl (pesos, normalizadores, optimizador y contador de curriculum); exportacion a ONNX en repositorios separados |

## Arquitectura y entrenamiento

La informacion disponible no describe la topologia de red, el numero de capas ni el espacio de observaciones o acciones de las politicas. Lo que si se documenta es el formato del artefacto: checkpoints completos de `rsl_rl` que conservan pesos, normalizadores, estado del optimizador y el contador de paso del curriculum. Esta combinacion permite reanudar un entrenamiento interrumpido o inicializar un experimento nuevo desde una politica ya parcialmente entrenada, algo que no es posible con una exportacion ONNX.

Se listan dos bundles, cada uno asociado a una tarea del entorno `Mjlab` en configuracion `Flat`:

- `microduck_backroll/local-0b4f9c9525_1999`, tarea `Mjlab-BackRoll-Flat-MicroDuck`, exportado a `dashi/microduck-backroll/policy.onnx`, codigo en el commit `5b46fc9f0`.
- `microduck_dance/local-7b74f29ebb_2199`, tarea `Mjlab-Dance-Flat-MicroDuck`, exportado a `dashi/microduck-dance/policy.onnx`, codigo en el commit `3d4da3dd8`.

Los bundles se generan con el comando `uv run share-training`, documentado en `docs/training_checkpoints.md` del repositorio de codigo. No hay informacion sobre volumen de pasos de entorno, recompensas, configuracion de PPO ni detalles del simulador.

## Capacidades

- Generacion de checkpoints reanudables para continuar entrenamiento de refuerzo desde un paso dado.
- Inicializacion en caliente (warm-start) de nuevas politicas de las tareas `Mjlab-BackRoll-Flat-MicroDuck` y `Mjlab-Dance-Flat-MicroDuck`.
- Trazabilidad entre checkpoint de entrenamiento y politica desplegable ONNX, mediante la tabla de bundles y los commits de codigo asociados.
- Compatibilidad con el flujo de trabajo basado en `uv` del proyecto `pollen-robotics/microduck_rl`.
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni capacidades multilingues.
- No se documenta un modo de ejecucion directa: el repositorio almacena artefactos de entrenamiento, no una politica lista para inferencia.

## Casos de uso

- Reanudar un entrenamiento interrumpido: usar `--init-checkpoint` apuntando a `bundles/microduck_backroll/local-0b4f9c9525_1999` permite continuar el curriculum sin perder estado del optimizador ni los normalizadores.
- Inicializacion en caliente para una tarea derivada: partir de la politica de `backroll` o `dance` como punto de partida reduce el tiempo hasta convergencia en variantes del mismo entorno.
- Reproduccion de experimentos: fijar un bundle concreto junto con el commit de codigo indicado (`5b46fc9f0` o `3d4da3dd8`) permite reproducir los resultados reportados en los repositorios de despliegue.
- Investigacion comparativa de curriculum: el contador de paso del curriculum incluido en el checkpoint permite analizar en que fase de aprendizaje se encontraba cada run (1999 y 2199 iteraciones identificadas en el nombre del bundle).
- Auditoria de trazabilidad entrenamiento-despliegue: verificar que la politica ONNX publicada en `dashi/microduck-backroll` o `dashi/microduck-dance` corresponde al checkpoint documentado.
- Base para ajuste fino con configuracion de entorno distinta: los normalizadores y el estado del optimizador sirven de referencia para calibrar nuevas variantes del `Flat` entorno en `Mjlab`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El proyecto no documenta recompensas finales, tasas de exito de las tareas ni metricas comparativas en la model card ni en los resultados de busqueda proporcionados.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de checkpoints de `rsl_rl` para un robot o agente `microduck`, el requisito de memoria es muy bajo en comparacion con modelos de lenguaje, pero no hay cifras publicadas.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible, aunque el tamano total del repositorio (0.0 GB) sugiere artefactos muy ligeros.
- Opciones de despliegue: el flujo documentado usa `uv run train` del repositorio `pollen-robotics/microduck_rl`; para inferencia, los repositorios de despliegue publican `policy.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| `dashi/microduck-training` | Checkpoints rsl_rl de RL | No disponible | No aplica | No disponible | Publicado, 0 descargas |
| `dashi/microduck-backroll` | Politica ONNX desplegable | No disponible | No aplica | No disponible | Referenciado en la model card |
| `dashi/microduck-dance` | Politica ONNX desplegable | No disponible | No aplica | No disponible | Referenciado en la model card |
| `pollen-robotics/microduck_rl` | Repositorio de codigo de entrenamiento | No aplica | No aplica | No disponible | Referenciado en la model card |

No se dispone de datos de rendimiento ni de especificaciones de red para establecer comparaciones cuantitativas entre alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no sirve para generacion de texto, codigo, razonamiento ni tareas de vision.
- No incluye una politica lista para inferencia; para desplegar hay que acudir a los repositorios ONNX referenciados.
- Licencia no disponible: no puede asumirse permiso de uso comercial sin confirmacion del autor.
- La model card no documenta arquitectura, hiperparametros, recompensas ni metricas, lo que limita la evaluacion tecnica.
- El repositorio figura con 0 descargas en el momento de la consulta, lo que sugiere un proyecto muy reciente (creado el 2026-12-24) y poca validacion externa.
- La trazabilidad depende de que los commits de codigo citados (`5b46fc9f0`, `3d4da3dd8`) sigan disponibles en el repositorio de origen.
- Los resultados de busqueda web encontrados corresponden al termino culinario "dashi" y no aportan informacion tecnica sobre el modelo; no deben confundirse con este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/dashi/microduck-training
- Repositorio de codigo de temas de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Politica desplegable de backroll: https://huggingface.co/dashi/microduck-backroll
- Politica desplegable de dance: https://huggingface.co/dashi/microduck-dance
- Bundle backroll: https://huggingface.co/dashi/microduck-training/tree/main/bundles/microduck_backroll/local-0b4f9c9525_1999
- Bundle dance: https://huggingface.co/dashi/microduck-training/tree/main/bundles/microduck_dance/local-7b74f29ebb_2199
- Documentacion de checkpoints (referenciada en la model card): `docs/training_checkpoints.md` dentro de `pollen-robotics/microduck_rl`
