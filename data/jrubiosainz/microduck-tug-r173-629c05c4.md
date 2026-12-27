# jrubiosainz/microduck-tug-r173-629c05c4

## Resumen

Microduck Tug R173 (identificador completo `jrubiosainz/microduck-tug-r173-629c05c4`) es una política neuronal de simulación desarrollada por el usuario de Hugging Face jrubiosainz para participar en la competición Tug of War de Microduck Arena, un entorno de robótica simulado gestionado por Pollen Robotics. No es un modelo de lenguaje ni un controlador para robots físicos: es una red entrenada exclusivamente para una tarea de arrastre en simulación, evaluada mediante métricas de distancia en centímetros.

El modelo es el resultado de una fusión (`merge`) de veinte políticas publicadas por autores de la comunidad (alinalabaz, DenRakEiw, rumezhak, jrubiosainz y alexhegit) y de una búsqueda posterior que ajusta un pequeño número de valores de acción al final de cinco combates de rating. Su arquitectura concreta, número de parámetros y contexto no se describen en la información disponible; el repositorio pesa 0.0 GB y la librería declarada es `microduck`, con formato ONNX.

Su relevancia es limitada fuera del ámbito de la competición: se trata de una entrada de arena que documenta de forma trazable qué política base y qué búsqueda han producido cada puntuación, con verificación reproducida en dos procesos independientes sobre el runner de la Arena.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal en formato ONNX para simulación robótica) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (no es un modelo lingüístico) |
| Licencia | no disponible para el conjunto; el código de uno de los orígenes (alexhegit) es Apache-2.0 y el resto de fuentes no declara licencia |
| Formato de pesos | ONNX |

Datos adicionales de trazabilidad: SHA-256 de la política `629c05c430cb6d024d44ceeea7478656eff30d5c72e29099fb06d604d0ca43e1`; biblioteca `microduck`; tarea `robotics`; tamaño del repositorio 0.0 GB.

## Arquitectura y entrenamiento

No se documenta la arquitectura interna de la red en la información disponible. Lo que sí se especifica es el proceso de obtención de la política final: una fusión de veinte políticas base (las de `alinalabaz/microduck-tug-rating-v7`, `v19`, `v20`, `v21`, `v22`, `v23`, `v49`, `v50`, `v52` y `tug-cup8`; las de `DenRakEiw/microduck-git-pull-force-rating-v2-169002`, `v16-169004`, `v17-169005`, `v17v-169007` y `songkran-duck-tug14`; las de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `acf0caaa` y `tug-cup8-a66-g66-centre`; la de `rumezhak/microduck-tug-cup7-tug14-search-own`; y la de `alexhegit/microduck-tug-rocm`), declarada con `base_model_relation: merge`.

El procedimiento de refinamiento descrito consiste en partir, para cada semilla de combate de rating, de la mejor puntuación publicada por otro autor, ejecutar una búsqueda local sobre las acciones finales del combate, reproducir el resultado con el código propio de la Arena y conservar el cambio solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. El incremento máximo reportado es de 0.000495 cm sobre la política de partida. No se mencionan datos de entrenamiento, número de tokens, RLHF ni DPO, por lo que no procede detallar nada más allá de lo expuesto. La validación se realizó en dos procesos Linux x86_64 independientes sobre el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, con resultados y traza idénticos, registrados en `x86-replay-receipt.json`.

## Capacidades

- Control de política para la tarea Tug of War dentro de Microduck Arena, exclusivamente en simulación.
- Ejecución como red ONNX en un runtime compatible (ONNX Runtime).
- Reproducibilidad de resultados documentada mediante huella SHA-256 y recibo de ejecución.
- Trazabilidad de procedencia de cada puntuación: la model card asigna, por semilla (del 1 al 5), la política de origen y la mejora aportada por la búsqueda.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es una política de control, no un modelo fundacional.

## Casos de uso

- Evaluación experimental en Microduck Arena: el modelo actúa como contendiente en combates de Tug of War, donde la métrica es la distancia en centímetros obtenida por la política.
- Reproducción de puntuaciones de la arena: un investigador puede ejecutar la política con ONNX Runtime y MuJoCo 3.10.0 y comparar la traza con `x86-replay-receipt.json` para verificar la reproducibilidad del resultado.
- Investigación sobre fusión de políticas: el repositorio sirve como ejemplo documentado de merge de veinte políticas con linaje trazable, útil para estudiar cómo se combinan políticas de control locales.
- Búsqueda local sobre acciones: el método descrito (ajustar acciones finales y conservar la mejora validada por el código de la arena) es reutilizable como plantilla experimental para optimización de trayectorias cortas en simulación.
- Auditoría de procedencia y licencias: el archivo `NOTICE` lista cada origen con su revisión exacta, lo que lo hace útil como caso de estudio de gestión de licencias en modelos derivados de la comunidad.
- Benchmarking de políticas de la comunidad: las cinco puntuaciones por semilla y su media (169.009619 cm) permiten comparar de forma directa con otras entradas de la Arena publicadas por los mismos autores.

## Benchmarks y rendimiento

| Semilla | Distancia (cm) | Origen de partida | Mejora de la búsqueda |
|---|---|---|---|
| Seed 1 | 169.07006 | `alinalabaz/tug-rating-v52` (169.07006 cm) | sin cambios |
| Seed 2 | 169.12689 | `DenRakEiw/git-pull-force-v17v-169007` (169.12681 cm) | +0.000072 cm |
| Seed 3 | 168.82381 | `alinalabaz/tug-rating-v23` (168.82331 cm) | +0.000495 cm |
| Seed 4 | 169.46933 | `alinalabaz/tug-rating-v50` (169.46933 cm) | misma puntuación, 56 valores de acción ajustados |
| Seed 5 | 168.55801 | `alinalabaz/tug-rating-v49` (168.55801 cm) | misma puntuación, 7 valores de acción ajustados |

Media de los cinco combates de rating: 169.009619 cm. No se han publicado resultados de benchmarks en la información disponible más allá de estas puntuaciones de la Arena; no hay datos de MMLU, HumanEval, GSM8K ni similares porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.0 GB, lo que indica una política de muy pequeño tamaño, pero no se especifica el número de parámetros ni el consumo de memoria.
- GPU recomendadas: no disponible; la model card no indica GPU concretas.
- Cabe en GPU de consumo: previsiblemente sí por tamaño de repositorio, aunque no hay confirmación expresa en la información disponible.
- El caso de ejecución documentado es CPU Linux x86_64 con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, en el runner 5 de la Arena.
- Opciones de despliegue: ONNX Runtime como runtime principal; MuJoCo 3.10.0 como simulador necesario para el entorno de la Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que son irrelevantes para este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación | Puntuación / datos | Licencia |
|---|---|---|---|
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política base usada para todos los combates de copa del remix | no se indica puntuación en la información disponible | no disponible |
| `alinalabaz/microduck-tug-rating-v52` | Origen del combate de Seed 1 | 169.07006 cm | no disponible |
| `DenRakEiw/microduck-git-pull-force-v17v-169007` | Origen del combate de Seed 2 | 169.12681 cm | no disponible |
| `alinalabaz/microduck-tug-rating-v23` | Origen del combate de Seed 3 | 168.82331 cm | no disponible |

No se dispone de comparaciones adicionales con modelos de la misma categoría fuera del conjunto de políticas del Tug of War de la Arena. Los números de la tabla proceden directamente de la model card y de la comparación implícita que hace el autor entre sus puntuaciones y las de partida.

## Limitaciones y advertencias

- Es un modelo exclusivamente de simulación: la propia model card advierte de que no es un controlador para un robot real.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling; no debe evaluarse con benchmarks de LLM.
- Mejoras marginales: el refinamiento aportado por el autor es del orden de 0.000072 cm y 0.000495 cm en dos semillas, y en dos de las cinco semillas la puntuación no mejora; cualquier ventaja competitiva es muy reducida.
- Sesgos: no aplica en el sentido habitual de sesgo demográfico o lingüístico, dado que no procesa texto ni personas; no se han documentado sesgos específicos de comportamiento en el entorno de simulación.
- Riesgo de alucinación: no aplica como tal; el riesgo relevante es de sobreajuste al entorno de la Arena y de no generalización fuera de él.
- Idiomas: no soporta idiomas, ya que no es un modelo lingüístico.
- Licencias: la condición de las fuentes es heterogénea. Solo el trabajo de alexhegit es Apache-2.0 y su texto de licencia se incluye; las demás fuentes no declaran licencia y no se relicencian, según los términos de servicio de Hugging Face. El autor reconoce que no contactó con los otros autores antes de publicar la entrada y que abrirá discusión ante objeciones. El uso comercial del conjunto no es seguro sin revisar el `NOTICE` y contactar con los autores originales.
- Para producción: este modelo no está pensado para entornos productivos ni para robótica real; su ámbito es la competición y la experimentación en simulación.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r173-629c05c4
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Política base de copa del remix: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Orígenes citados: https://huggingface.co/alinalabaz/microduck-tug-rating-v52, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17v-169007, https://huggingface.co/alinalabaz/microduck-tug-rating-v23, https://huggingface.co/alinalabaz/microduck-tug-rating-v50, https://huggingface.co/alinalabaz/microduck-tug-rating-v49
- Recbido de ejecución indicado en la card: `x86-replay-receipt.json` (y `NOTICE` con las fuentes y revisiones) dentro del repositorio.
