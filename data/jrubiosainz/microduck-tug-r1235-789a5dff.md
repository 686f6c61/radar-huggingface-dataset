# jrubiosainz/microduck-tug-r1235-789a5dff

## Resumen

`jrubiosainz/microduck-tug-r1235-789a5dff` es una política de control para la tarea "Tug of War" (tirar de la cuerda) del entorno de simulación Microduck Arena, publicado por el usuario jrubiosainz el 28 de diciembre de 2026. El modelo se enmarca en la familia Microduck, un conjunto de políticas robóticas de código abierto asociadas a Pollen Robotics, y se distribuye en formato ONNX con la librería `microduck` y el pipeline `robotics`.

Se trata de un *remix* construido mediante fusión de pesos (*merge*) de veinte modelos base procedentes de cinco autores distintos (alinalabaz, DenRakEiw, jrubiosainz, rumezhak y alexhegit). La aportación propia es una búsqueda local que retoca unas pocas acciones al final de determinados combates de rating: de los cinco combates evaluados, en dos casos mejora la puntuación anterior (Seed 1 y Seed 4), mientras que en los otros tres el resultado queda idéntico al de los modelos de partida.

El resultado agregado es una media de 169,726398 cm en los cinco combates de rating, partiendo de las mejores puntuaciones publicadas por cada semilla. Es relevante para la comunidad de benchmarking robótico en simulación porque documenta explícitamente la trazabilidad de cada fuente y la evidencia de reproducibilidad (dos procesos Linux x86_64 independientes con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4), aunque no es un controlador para robots reales.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal de control exportada a ONNX; arquitectura interna no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor declara que las fuentes no declaran licencia salvo una de ellas, Apache-2.0) |
| Formato de pesos | ONNX |
| ID en Hugging Face | jrubiosainz/microduck-tug-r1235-789a5dff |
| Autor | jrubiosainz |
| Librería | microduck |
| Pipeline | robotics |
| Etiquetas | microduck, microduck-policy, microduck-arena, robotics, onnx |
| Tamaño del repositorio | 0.0 GB |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creación | 2026-12-28 |
| Fecha de actualización | 2026-12-28 |
| Relación con modelos base | merge (20 modelos base) |
| Hash SHA-256 de la política | `789a5dffdbd6eaf9594a6fba9a141b06eb424f63da9c8f60291b0d764f509fd3` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal (capas, número de parámetros, tipo de red). Se sabe que la política se distribuye en formato ONNX, que se ejecuta dentro del entorno Microduck Arena y que está orientada a la tarea de tirar de la cuerda. El modelo no se ha entrenado *from scratch*: es el resultado de un *merge* de veinte modelos base, entre los que figuran:

- `jrubiosainz/microduck-tug-cup8-a66-g66-centre`
- `alinalabaz/microduck-tug-rating-v123`, `v176`, `v157`, `v150`, `v22`, `v21`, `v20`, `v19`, `v7`
- `jrubiosainz/microduck-tug-r806-21fea38e`
- `DenRakEiw/microduck-git-pull-force-v17-169005`, `v16-169004`, `git-pull-force-rating-v2-169002`
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa`
- `rumezhak/microduck-tug-cup7-tug14-search-own`
- `DenRakEiw/microduck-songkran-duck-tug14`
- `alinalabaz/microduck-tug-cup8`
- `alexhegit/microduck-tug-rocm`

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, ni sobre si hubo RLHF, DPO o refuerzo por recompensa. La innovación técnica destacable es procedimental: el autor parte del mejor combate publicado para cada semilla y aplica una búsqueda local que modifica unas pocas acciones al final del combate, reejecuta la política con el código oficial de la Arena y conserva el cambio solo si la puntuación mejora. Las primeras 26 acciones de cada combate no se tocan.

El modelo arrastra un linaje documentado: `microduck-tug-cup8-a66-g66-centre` es un ajuste fino de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste propio de jrubiosainz.

## Capacidades

- Control robótico en simulación para la tarea "Tug of War" del Microduck Arena.
- Ejecución de políticas en formato ONNX Runtime (versión verificado 1.24.4) sobre MuJoCo 3.10.0.
- Reproducibilidad determinista verificada en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena, con idénticos resultados y trazas.
- Reutilización de combates de rating de otros modelos base con trazabilidad por semilla.
- Generación de acciones de control secuenciales en episodios de simulación (las primeras 26 acciones provienen de las políticas base).

No se documentan capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión, audio, tool calling, function calling, agentes, razonamiento multi-paso ni multilingüismo. El modelo no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas robóticas en simulación: el modelo sirve como punto de partida o referencia para comparar políticas de la tarea Tug of War en el Microduck Arena, con resultados de rating medidos en centímetros (media 169,726398 cm en cinco semillas).
- Investigación en búsqueda local sobre políticas existentes: el método de retocar acciones finales y revalidar con el código oficial es reproducible y aplicable a otros episodios y otras tareas del Arena.
- Reproducibilidad de benchmarks: el repositorio incluye `x86-replay-receipt.json` con evidencia de dos ejecuciones independientes idénticas, útil para estudios que requieran trazabilidad de resultados.
- Estudio de fusiones de modelos (*model merging*): al combinar veinte políticas base con `base_model_relation: merge`, permite analizar cómo contribuye cada fuente al rendimiento final por semilla.
- Auditoría de licencias y atribuciones: `NOTICE` lista cada fuente con su revisión exacta y el autor documenta explícitamente la situación de licencias (solo `alexhegit` declara Apache-2.0), lo que sirve como caso práctico de gestión de atribución en modelos derivados.
- Desarrollo de pipelines de simulación robótica: se puede integrar en un runner propio con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4 para validar políticas antes de proponerlas al Arena.

## Benchmarks y rendimiento

Resultados de rating en la tarea Tug of War (medidos en centímetros; mayor es mejor). La tabla compara el resultado del modelo con el de su modelo de partida para cada semilla:

| Semilla | Puntuación final (cm) | Modelo de partida | Puntuación de partida (cm) | Mejora (cm) |
|---|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz/`tug-rating-v123` | 169,71912 | +0,000197 |
| Seed 2 | 169,23400 | jrubiosainz/`tug-r806-21fea38e` | 169,23400 | sin cambio |
| Seed 3 | 170,02007 | alinalabaz/`tug-rating-v176` | 170,02007 | sin cambio |
| Seed 4 | 170,33685 | alinalabaz/`tug-rating-v157` | 170,31189 | +0,024956 |
| Seed 5 | 169,32176 | alinalabaz/`tug-rating-v150` | 169,32176 | sin cambio |
| **Media** | **169,726398** | — | — | — |

Otros combates (todos los de copa) se juegan con la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, sin resultados numéricos individuales publicados en la información disponible.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el modelo no es de lenguaje.

## Requisitos de hardware

- La información disponible no publica requisitos de VRAM ni modelo de GPU recomendado.
- El entorno de ejecución verificado es CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en el runner 5 del Microduck Arena.
- No se documenta si cabe en GPU de consumo ni en qué modelos.
- Opciones de despliegue: inferencia con ONNX Runtime; el modelo está etiquetado con la librería `microduck` y el pipeline `robotics`.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Semilla / referencia | Resultado publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-tug-r1235-789a5dff` (este) | Remix por merge de 20 políticas | Media 5 semillas | 169,726398 cm | no disponible | HF (0 descargas) |
| `alinalabaz/microduck-tug-rating-v123` | Política base | Seed 1 | 169,71912 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v157` | Política base | Seed 4 | 170,31189 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v176` | Política base | Seed 3 | 170,02007 cm | no disponible | HF |
| `jrubiosainz/microduck-tug-r806-21fea38e` | Política base | Seed 2 | 169,23400 cm | no disponible | HF |
| `alinalabaz/microduck-tug-rating-v150` | Política base | Seed 5 | 169,32176 cm | no disponible | HF |
| `alexhegit/microduck-tug-rocm` | Política base | — | no disponible | Apache-2.0 | HF |

La comparativa se limita a las políticas de la misma familia Microduck documentadas en el propio repositorio; no se dispone de modelos externos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente "Simulation only" y "Not a controller for a real robot". No debe desplegarse en hardware físico.
- Licencias: solo `alexhegit/microduck-tug-rocm` declara Apache-2.0 y su texto se incluye en el repositorio. Los demás modelos base no declaran licencia; el autor no ha relicenciado su trabajo y no pidió permiso previo a los autores. Si algún autor objeta, el autor pide abrir una discusión en el repositorio. Para uso comercial, la situación jurídica de las fuentes no está clara.
- Atribución: el uso en producción o publicación requiere revisar `NOTICE`, que lista cada fuente con su revisión exacta.
- Las mejoras de rendimiento son marginales: +0,000197 cm en Seed 1 y +0,024956 cm en Seed 4; Seed 2, 3 y 5 quedan sin cambio.
- El modelo no aporta arquitectura propia: depende completamente de las políticas base y hereda cualquier sesgo o limitación de estas.
- No hay información sobre parámetros, tamaño, cuantizaciones disponibles, sesgos, riesgo de alucinación (no aplica a un modelo no lingüístico), ni sobre estabilidad en episodios distintos de los cinco combates de rating evaluados.
- La evaluación se limita a cinco semillas en el runner 5 de la Arena; la generalización a otras semillas o configuraciones no está documentada.
- El repositorio ocupa 0,0 GB y no se listan archivos de pesos accesibles en la información disponible, salvo la referencia al hash SHA-256 de la política.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1235-789a5dff
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Política base Seed 1: https://huggingface.co/alinalabaz/microduck-tug-rating-v123
- Política base Seed 2: https://huggingface.co/jrubiosainz/microduck-tug-r806-21fea38e
- Política base Seed 3: https://huggingface.co/alinalabaz/microduck-tug-rating-v176
- Política base Seed 4: https://huggingface.co/alinalabaz/microduck-tug-rating-v157
- Política base Seed 5: https://huggingface.co/alinalabaz/microduck-tug-rating-v150
- Política base con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
