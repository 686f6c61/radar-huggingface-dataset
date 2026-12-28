# jrubiosainz/microduck-tug-r591-84903b95

## Resumen

`microduck-tug-r591-84903b95` es una política de control entrenada para la modalidad Tug of War de Microduck Arena, una competición de simulación gestionada en Hugging Face Spaces por Pollen Robotics. Lo publica el usuario `jrubiosainz` el 27 de diciembre de 2026 y se distribuye como un modelo de robótica en formato ONNX con el pipeline `robotics`, pensado exclusivamente para su ejecución dentro del simulador, no como controlador de un robot físico.

El modelo es un remix construido mediante fusión de pesos (`merge`) a partir de diecinueve políticas publicadas por otros participantes (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz). Sobre esa base, el autor aplica una búsqueda local que modifica un pequeño número de acciones cerca del final de cada combate y conserva el cambio solo si la puntuación reproducida en el código oficial de la Arena mejora. El resultado son cinco combates de rating con una media de 169,176461 cm.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de competición que ilustra una práctica cada vez más habitual en comunidades de modelos abiertos, el remix y la fusión de políticas con verificación reproducible mediante recibos de ejecución y hashes SHA-256. El repositorio ocupa 0,0 GB y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para simulación; formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el autor indica que las fuentes no declaran licencia salvo alexhegit, Apache-2.0) |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Modelo base | fusión de 19 políticas (relación `merge`) |
| Huella SHA-256 de la política | `84903b9574f526cbd59a0412edc093f4d259ff2ca13ba91794d26a8c6225ab81` |
| Tamano del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no se indica si es un MLP, una red recurrente o un transformer pequeño, ni el número de parámetros. Lo que sí se documenta es el procedimiento de construcción. Cada combate de rating parte del mejor combate publicado para esa semilla y se identifica su origen: las semillas 1 y 3 arrancan de `alinalabaz/microduck-tug-rating-v88`, la semilla 2 de `alinalabaz/microduck-tug-rating-v66`, la semilla 4 de `DenRakEiw/microduck-git-pull-force-v17zm-169009` y la semilla 5 de `alinalabaz/microduck-tug-rating-v94`.

Sobre esas trayectorias, el autor ejecuta una búsqueda que altera unas pocas acciones cerca del final de cada combate, reproduce el resultado con el código propio de la Arena y mantiene la modificación solo si la puntuación sube. Las primeras 26 acciones de cada combate no se tocan. Las mejoras son muy desiguales: 0,506419 cm en la semilla 1, 0,085908 cm en la semilla 2, 0,000143 cm en la semilla 3, 0,001121 cm en la semilla 4 y ningún cambio en la semilla 5. Los combates de copa, en cambio, los juega la red de `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, construido a su vez sobre `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste del autor.

La verificación se apoya en dos procesos Linux x86_64 independientes ejecutados en el runner 5 de la Arena con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4, que produjeron los mismos cinco resultados y la misma traza. El recibo correspondiente se distribuye como `x86-replay-receipt.json`.

## Capacidades

- Generación de acciones de control para la modalidad Tug of War del simulador Microduck Arena.
- Ejecución de combates de rating sobre cinco semillas documentadas, con una media de 169,176461 cm.
- Ejecución de combates de copa mediante la red asociada `microduck-tug-cup8-a66-g66-centre`.
- Inferencia en ONNX Runtime sobre Linux x86_64, con resultados reproducibles entre procesos.
- Trazabilidad mediante hash SHA-256 de la política y recibo de repetición de la ejecución.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe: no es un modelo de lenguaje.

## Casos de uso

- Competición en Microduck Arena: el modelo se envía como entrada de la modalidad Tug of War y se evalúa con el código oficial del espacio, que mide la distancia alcanzada en centímetros por combate.
- Investigación sobre fusión de políticas: sirve como ejemplo reproducible de una fusión de diecinueve checkpoints con una búsqueda local que solo acepta cambios que mejoran la métrica en el evaluador oficial.
- Análisis de sensibilidad de acciones tardías: los registros permiten estudiar cómo unas pocas acciones cerca del final de un combate alteran la puntuación, con deltas que van de 0,000143 cm a 0,506419 cm.
- Verificación de reproducibilidad en infraestructura de simulación: el recibo `x86-replay-receipt.json` y el hash SHA-256 permiten comprobar que dos procesos independientes obtienen la misma traza con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Integración en pipelines de evaluación de ONNX Runtime: al ser un artefacto ONNX de tamaño despreciable (repositorio de 0,0 GB), encaja en baterías de pruebas automatizadas de bajo coste.
- Estudio de atribución y créditos en modelos derivados: el archivo `NOTICE` lista cada fuente con su revisión exacta, lo que permite auditar la cadena de derivación desde `microduck-songkran-duck-tug14` hasta este checkpoint.
- Benchmarking interno de políticas de la Arena: las cinco puntuaciones por semilla funcionan como referencia para comparar nuevas entradas antes de publicarlas.

## Benchmarks y rendimiento

Los únicos datos publicados son las puntuaciones de los cinco combates de rating, en centímetros. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Semilla | Puntuacion (cm) | Punto de partida | Delta de la busqueda |
|---|---|---|---|
| Seed 1 | 169.69724 | `alinalabaz/microduck-tug-rating-v88` (169.19082 cm) | +0.506419 cm |
| Seed 2 | 169.21842 | `alinalabaz/microduck-tug-rating-v66` (169.13251 cm) | +0.085908 cm |
| Seed 3 | 168.93789 | `alinalabaz/microduck-tug-rating-v88` (168.93774 cm) | +0.000143 cm |
| Seed 4 | 169.47047 | `DenRakEiw/microduck-git-pull-force-v17zm-169009` (169.46935 cm) | +0.001121 cm |
| Seed 5 | 168.55829 | `alinalabaz/microduck-tug-rating-v94` (168.55829 cm) | sin cambios |
| Media | 169.176461 | — | — |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estas puntuaciones de simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, por lo que el modelo cabe con holgura en cualquier GPU consumer, aunque el dato de memoria no se publica.
- GPU recomendadas: no disponibles; la inferencia documentada se ha ejecutado en CPU mediante ONNX Runtime 1.24.4 en Linux x86_64.
- Cabe en GPU consumer: sí, previsiblemente, aunque el autor no publica requisitos; también se ejecuta sin GPU.
- Opciones de despliegue: ONNX Runtime (versión verificada 1.24.4), con MuJoCo 3.10.0 y numpy 2.4.1 como dependencias del entorno de la Arena.
- Latencia y throughput estimados: no disponibles.
- Reproducibilidad: verificada en dos procesos independientes sobre el runner 5 de la Arena, con resultados y traza idénticos.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuacion de referencia (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r591-84903b95` | Fusión de 19 políticas + búsqueda local | 169.176461 de media en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v88` | Política de rating | 169.19082 (seed 1) y 168.93774 (seed 3) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating | 169.13251 (seed 2) | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de rating | 169.46935 (seed 4) | no declarada | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | Política de copa | no disponible | no disponible | Hugging Face |

La comparación directa en parámetros, contexto y rendimiento general no está disponible, porque ninguno de los modelos de la familia Microduck publica esos datos.

## Limitaciones y advertencias

- Solo simulación: la model card advierte explícitamente de que no es un controlador para un robot real.
- Uso restringido a la modalidad Tug of War de Microduck Arena; no hay evidencia de transferencia a otras tareas.
- Arquitectura, número de parámetros y requisitos de cómputo no documentados, lo que impide estimar coste y latencia sin ejecutarlo.
- Licencia no disponible: el autor indica que las fuentes salvo alexhegit no declaran licencia, que ninguna obra se relicencia aquí y que no se solicitó permiso previo a los autores; si alguno presenta objeción, pide abrir una discusión en el repositorio.
- Cadena de derivación larga (diecinueve modelos base en la fusión, más tres niveles en el caso de los combates de copa) que complica la atribución y la auditoría de derechos.
- Riesgo de alucinación no aplicable, pero sí riesgo de sobreajuste a las semillas concretas: las mejoras de la búsqueda son minúsculas en varias semillas (0,000143 cm en la semilla 3) y nulas en la semilla 5.
- Las mejoras se aceptan únicamente frente al evaluador de la Arena; no hay validación en un entorno distinto ni con más semillas que las cinco publicadas.
- Validación limitada a Linux x86_64 con versiones concretas de numpy, MuJoCo y ONNX Runtime; el comportamiento en otras plataformas o versiones no está documentado.
- Repositorio de 0,0 GB con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni comunidad activa.
- No apto para tareas de lenguaje, visión, agentes o tool calling; no debe confundirse con un modelo fundacional pese a aparecer en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r591-84903b95
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de la red de copa: https://huggingface.co/jrubiosainz/microduck-tug-cup8-a66-g66-centre
- Fuente de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Fuente de esa a su vez: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Política de rating v88: https://huggingface.co/alinalabaz/microduck-tug-rating-v88
- Política de rating v66: https://huggingface.co/alinalabaz/microduck-tug-rating-v66
- Política de rating v94: https://huggingface.co/alinalabaz/microduck-tug-rating-v94
- Política git-pull-force v17zm: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zm-169009
- Política con licencia Apache-2.0: https://huggingface.co/alexhegit/microduck-tug-rocm
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
