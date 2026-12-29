# jrubiosainz/microduck-tug-r1181-5fd81097

## Resumen

`jrubiosainz/microduck-tug-r1181-5fd81097` es una política entrenada para la competición de robots simulados Tug of War de la Microduck Arena, un entorno de MuJoCo publicado por Pollen Robotics en Hugging Face Spaces. No es un modelo de lenguaje ni un controlador para robots físicos: es una red neuronal pequeña exportada en ONNX que genera acciones de control a partir de observaciones de la simulación.

El modelo es un "remix": parte de las mejores políticas publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit, GinDuck) para cada una de las cinco semillas de la competición y añade una búsqueda propia sobre las acciones finales de cada combate. El resultado son cinco marcas (una por semilla) que promedian 169,724543 cm, con una mejora marginal de 0,000197 cm en la semilla 1 y de 0,015682 cm en la semilla 4 respecto a los mejores combates previos.

Su relevancia es acotada al ámbito de la Arena: documenta de forma reproducible un proceso de optimización por búsqueda sobre políticas existentes, con verificación mediante hash SHA-256 del fichero de política y reproducción en dos procesos independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política exportada a ONNX (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (política de control; no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (el autor declara que las fuentes no especifican licencia; solo alexhegit es Apache-2.0) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: solo se indica que la política se distribuye en formato ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 con numpy 2.4.1 en Linux x86_64. La política SHA-256 del fichero es `5fd81097e664b87118643048b10523622445bd94ecf4047fda429323d17e7724`.

El proceso de construcción es un merge y posterior búsqueda. Para cada una de las cinco semillas del modo Rating, se parte del mejor combate publicado por otro autor (identificado en la tabla de la model card) y se aplica una búsqueda local que modifica unas pocas acciones cerca del final del combate; cada cambio se reproduce con el código de la Arena y se conserva solo si mejora la puntuación. Las primeras 26 acciones de cada combate no se tocan. El resto de combates (todos los de copa) los juega la red de `microduck-tug-cup8-a66-g66-centre`, un fine-tuning de alinalabaz sobre `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez se basa en `DenRakEiw/microduck-songkran-duck-tug14`, con un pequeño ajuste adicional del autor.

## Capacidades

- Generación de acciones de control para la simulación Microduck Arena (Tug of War), no de texto.
- Ejecución en modo Rating con cinco semillas y ejecución del resto de combates (incluidos los de copa) mediante la red de `microduck-tug-cup8-a66-g66-centre`.
- Exportación a ONNX y ejecución con ONNX Runtime.
- Reproducibilidad verificada: dos procesos Linux x86_64 independientes producen las mismas cinco marcas y la misma traza (`x86-replay-receipt.json`).
- No dispone de tool calling, function calling, capacidades multilingües, visión, audio ni modo de razonamiento.

## Casos de uso

- Investigación reproducible sobre optimización de políticas: la ficha documenta con detalle qué autor aporta cada combate y cuánto añade la búsqueda propia, lo que permite replicar el proceso y medir la ganancia marginal.
- Participación en la Microduck Arena (modo Rating): sustituye directamente las políticas previas en las cinco semillas con marcas ligeramente superiores (media de 169,724543 cm).
- Comparación de métodos de búsqueda: los incrementos registrados (0,015682 cm en la semilla 4 frente a 0,000197 cm en la semilla 1) sirven para calibrar la sensibilidad de la búsqueda según la semilla.
- Validación de pipelines de inferencia ONNX en entornos de simulación: el modelo se ejecuta con ONNX Runtime 1.24.4 y MuJoCo 3.10.0, por lo que es un caso práctico para probar versiones y compatibilidad de ambos.
- Auditoría de atribución y licencias: el campo `NOTICE` y la tabla de fuentes permiten rastrear la procedencia de cada política y comprobar el cumplimiento de atribución en trabajos derivados.
- Reproducción de trazas en entornos de integración: el hash SHA-256 y el recibo de repetición facilitan comprobar que un despliegue ejecuta exactamente el mismo fichero que el publicado.

## Benchmarks y rendimiento

Resultados publicados en la model card (distancia en centímetros, modo Rating de la Arena):

| Rating bout | Resultado (cm) | Política de partida | Incremento propio |
|---|---|---|---|
| Seed 1 | 169,71931 | alinalabaz `tug-rating-v123` (169,71912 cm) | 0,000197 cm |
| Seed 2 | 169,23400 | jrubiosainz `tug-r806-21fea38e` (169,23400 cm) | sin cambios |
| Seed 3 | 170,02007 | alinalabaz `tug-rating-v176` (170,02007 cm) | sin cambios |
| Seed 4 | 170,32757 | alinalabaz `tug-rating-v157` (170,31189 cm) | 0,015682 cm |
| Seed 5 | 169,32176 | alinalabaz `tug-rating-v150` (169,32176 cm) | sin cambios |
| Media | 169,724543 | — | — |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a una política de control robótico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y la política es un fichero ONNX de red neuronal de control, no un modelo de lenguaje.
- GPU recomendadas: no disponible. La evidencia de ejecución corresponde a la CPU de Linux x86_64 del runner 5 de la Arena.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime 1.24.4 junto con MuJoCo 3.10.0 y numpy 2.4.1, usando el código de la Microduck Arena.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Política | Semillas destacadas | Media declarada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r1181-5fd81097` | cinco semillas con mejoras en seed 1 y seed 4 | 169,724543 cm | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v123` | mejor combate previo en seed 1 (169,71912 cm) | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v176` | mejor combate previo en seed 3 (170,02007 cm) | no disponible | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup8-a66-g66-centre` | red usada para combates de copa y resto de combates | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo para simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Las mejoras propias sobre las políticas de partida son muy pequeñas (0,000197 cm en la semilla 1 y 0,015682 cm en la semilla 4) y nulas en tres de las cinco semillas; la contribución original del modelo es marginal.
- Licencias: solo alexhegit declara Apache-2.0. El resto de fuentes no declara licencia y el autor indica que no las relicencia y que no pidió permiso previo; cualquier autor puede abrir una discusión en el repositorio. Esto limita el uso comercial hasta que se aclare la situación licencial.
- El modelo base y el resto de combates dependen de `microduck-tug-cup8-a66-g66-centre`, por lo que su comportamiento fuera del modo Rating viene determinado por esa red.
- No hay información sobre sesgos, alucinación, idiomas ni contexto: son categorías no aplicables a una política de control, pero tampoco hay documentación técnica de su comportamiento fuera de las cinco semillas evaluadas.
- La reproducibilidad se ha verificado únicamente en Linux x86_64 con las versiones indicadas (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4); otras combinaciones no están validadas en la información disponible.
- El repositorio ocupa 0,0 GB y las descargas y likes son 0 en el momento de la consulta; el proyecto no tiene aún validación externa más allá de la comprobación del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r1181-5fd81097
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
