# jrubiosainz/microduck-tug-r744-13f9744c

## Resumen

`jrubiosainz/microduck-tug-r744-13f9744c` es una política de control para robots simulados en MuJoCo, publicada por el usuario jrubiosainz dentro del ecosistema Microduck y destinada a la competición Tug of War de la Microduck Arena de Pollen Robotics. No es un modelo de lenguaje: se trata de una política de robótica en formato ONNX, etiquetada con los tags `microduck-policy`, `microduck-arena` y `robotics`, que genera acciones de control a partir de observaciones del entorno simulado.

El modelo es un "remix" construido mediante fusión de pesos (`base_model_relation: merge`) de 18 políticas publicadas por distintos autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Sobre esa base, el autor aplica una búsqueda local que modifica un pequeño número de acciones al final de cada combate, manteniendo intactas las primeras 26 acciones de cada episodio y conservando el cambio solo si mejora la puntuación en el código oficial de la Arena.

El resultado son cinco combates ("rating bouts", semillas 1 a 5) con distancias medias de 169,196216 cm, mejorando ligeramente los registros previos de alinalabaz. Es relevante como ejemplo de ingeniería de políticas por búsqueda sobre modelos ya publicados, pero debe tratarse estrictamente como artefacto de simulación: la propia model card advierte de que no es un controlador para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control (red neuronal) serializada en ONNX; arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; opera sobre episodios de simulación) |
| Tipos de cuantizacion | No disponible (pesos en ONNX; cuantización no especificada) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | No disponible (las fuentes declaran mayoritariamente ausencia de licencia; solo el trabajo de alexhegit es Apache-2.0) |
| Formato de pesos | ONNX (inferencia con ONNX Runtime 1.24.4) |

Datos adicionales verificables:

| Campo | Valor |
|---|---|
| SHA-256 de la política | `13f9744c2939635b844a34e01853fe70d8f74568ea59ba26fdfc8eb135b2e67b` |
| Tamaño del repositorio | 0,0 GB |
| Librería | microduck |
| Pipeline | robotics |
| Entorno de simulación | MuJoCo 3.10.0, numpy 2.4.1 |
| Modelos base fusionados | 18 (ver sección de enlaces) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que sí documenta es el procedimiento de construcción: el modelo es una fusión de pesos (`merge`) de 18 políticas publicadas en el ecosistema Microduck. Para los combates de rating (semillas 1 a 5), cada episodio parte del mejor combate publicado para esa semilla por alinalabaz (`tug-rating-v88`, `tug-rating-v66`, `tug-rating-v116`), y el autor añade una búsqueda local que altera unas pocas acciones cerca del final del episodio. El cambio se reejecuta con el código propio de la Arena y se conserva únicamente si la puntuación es superior. Las primeras 26 acciones de todos los episodios no se modifican.

El resto de combates —todos los de copa— se resuelven con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que a su vez es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor. No se documenta número de tokens, composición de dataset, ni si hubo RLHF o DPO (categorías no aplicables a este tipo de política, aunque no se especifica el método de entrenamiento original de las versiones base).

La evidencia de reproducibilidad se describe mediante un archivo `x86-replay-receipt.json`: dos procesos separados en Linux x86_64 sobre el runner 5 de la Arena (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) produjeron los mismos cinco resultados y la misma traza.

## Capacidades

- Generación de acciones de control en el entorno simulado de MuJoCo de la Microduck Arena (Tug of War).
- Ejecución de cinco combates de rating con las puntuaciones documentadas por semilla.
- Participación en combates de copa usando la red auxiliar `microduck-tug-cup8-a66-g66-centre`.
- Inferencia reproducible en Linux x86_64 con ONNX Runtime 1.24.4 y numpy 2.4.1.
- No dispone de generación de texto, razonamiento simbólico, código, matemáticas, visión, tool calling ni capacidades multilingües.
- No incluye "thinking mode" ni etiquetas think: no es un modelo de lenguaje.
- No es un controlador para un robot físico; restringido a simulación.

## Casos de uso

- Benchmarking de políticas en la Microduck Arena: el modelo sirve como referencia de puntuación en Tug of War (media de 169,196216 cm en cinco semillas), útil para comparar nuevas políticas contra una línea base reproducible.
- Reproducción de experimentos de simulación: con el SHA-256 documentado y el recibo `x86-replay-receipt.json`, un investigador puede verificar que dos ejecuciones en Linux x86_64 producen resultados idénticos.
- Estudio de búsqueda local sobre políticas fusionadas: el enfoque de modificar solo acciones tardías y conservar el cambio si mejora la puntuación constituye un caso práctico de optimización post-hoc de políticas.
- Punto de partida para nuevos remixes: al ser un `merge` de 18 políticas con sus revisiones exactas listadas en `NOTICE`, facilita que otros autores construyan variantes trazables.
- Comparación entre combates de rating y combates de copa: permite analizar el comportamiento de la red `microduck-tug-cup8-a66-g66-centre` frente a los episodios de rating tratados con búsqueda.
- Integración en pipelines de evaluación automatizada en simulación: el formato ONNX y ONNX Runtime 1.24.4 permiten ejecutar la política dentro de un runner headless de la Arena sin dependencia de frameworks de deep learning específicos.
- Análisis de sensibilidad a semillas: con cinco semillas y distancias entre 168,61554 cm y 169,71900 cm, es posible estudiar la varianza de la política en condiciones controladas.

## Benchmarks y rendimiento

Resultados documentados en la model card, correspondientes a los cinco combates de rating (distancias en centímetros):

| Semilla | Distancia (cm) | Origen del mejor combate base | Mejora aportada |
|---|---|---|---|
| Seed 1 | 169,71900 | `alinalabaz/tug-rating-v88` (169,19082 cm) | +0,528175 cm |
| Seed 2 | 169,23399 | `alinalabaz/tug-rating-v66` (169,13251 cm) | +0,101483 cm |
| Seed 3 | 168,93792 | `alinalabaz/tug-rating-v88` (168,93774 cm) | +0,000179 cm |
| Seed 4 | 169,47463 | `alinalabaz/tug-rating-v116` (169,47455 cm) | +0,000077 cm |
| Seed 5 | 168,61554 | `alinalabaz/tug-rating-v116` (168,61554 cm) | Sin cambios |
| Media | 169,196216 | — | — |

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K y similares no son aplicables a este tipo de artefacto).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio mide 0,0 GB y la política es un ONNX de tamaño no especificado.
- GPU recomendadas: no disponible. El entorno de referencia documentado es Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, sin mención de GPU.
- Cabe en GPU de consumo: previsiblemente sí dada la ausencia de dependencia de GPU en la traza documentada, pero no confirmado en la información proporcionada.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre el runner de la Microduck Arena; integración en MuJoCo 3.10.0; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles. Solo se documenta la reproducción determinista de cinco resultados y de la traza en dos procesos separados.

## Comparativa con modelos similares

| Política | Relación con esta ficha | Resultado destacado | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v88` | Fuente del combate base de semillas 1 y 3 | 169,19082 cm (Seed 1); 168,93774 cm (Seed 3) | No declarada | En Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Fuente del combate base de semilla 2 | 169,13251 cm (Seed 2) | No declarada | En Hugging Face |
| `alinalabaz/microduck-tug-rating-v116` | Fuente del combate base de semillas 4 y 5 | 169,47455 cm (Seed 4); 168,61554 cm (Seed 5) | No declarada | En Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Red usada en todos los combates de copa | No especificado en esta ficha | No declarada | En Hugging Face |

No se dispone de comparativa de parámetros ni de arquitectura frente a las políticas anteriores, ya que ninguna de las fichas consultadas publica esos datos.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente que no es un controlador para un robot real.
- Licencias: la mayoría de las políticas base no declaran licencia; solo el trabajo de alexhegit es Apache-2.0 (con su texto incluido en `NOTICE`). El autor señala que no se relicencia ninguna obra de terceros y que no se pidió permiso previo a los autores; recomienda abrir una discusión en el repositorio si algún autor lo solicita. Para uso comercial, este contexto es ambiguo y requiere revisión legal caso por caso.
- Sesgos: no documentados. No obstante, las mejoras de búsqueda son muy pequeñas en algunas semillas (0,000077 cm, 0,000179 cm) y pueden estar dentro del ruido numérico de la simulación, lo que dificulta atribuir mejoras reales a la búsqueda en esos casos.
- Alucinación: no aplica en el sentido de un modelo de lenguaje; el riesgo aquí es sobreajuste al simulador y a semillas concretas, no documentado.
- Determinismo: la reproducibilidad se valida en un entorno concreto (Linux x86_64, numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4, runner 5). Cambios de versión en estas dependencias pueden alterar los resultados.
- Trazabilidad: al ser un merge de 18 políticas sin arquitectura documentada, es difícil auditar qué componente contribuye a cada comportamiento.
- Repositorio con 0 descargas y 0 likes y sin README más allá de la model card; no se han publicado artefactos de validación adicionales más allá del mencionado `x86-replay-receipt.json` (no se ha verificado su presencia en el listado).
- Idiomas y contexto: no disponibles; no deben asimilarse a las especificaciones de un LLM.

## Enlaces

- Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r744-13f9744c
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados:
  - https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v88
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v66
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v116
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v22
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v21
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v20
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v16-169004
  - https://huggingface.co/alinalabaz/microduck-tug-cup8
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v19
  - https://huggingface.co/alinalabaz/microduck-tug-rating-v7
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-acf0caaa
  - https://huggingface.co/alexhegit/microduck-tug-rocm
- Paper: no disponible
- Blog o demo adicional: no disponible
