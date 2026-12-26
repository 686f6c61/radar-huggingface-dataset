# alinalabaz/microduck-sock-heist-tape-v14

## Resumen

`sock-heist-tape-v14` es una entrada para la Microduck Arena, la competición de simulación de robots manipuladores de Pollen Robotics, en la categoría de 6 m denominada Sock Heist. Lo publica el usuario `alinalabaz` y no es un controlador para un robot real: es un artefacto de simulación que empaqueta en un único fichero ONNX cinco secuencias de acciones en bucle abierto, una por cada semilla oficial de la competición.

No contiene ninguna red neuronal entrenada. El fichero recibe 61 observaciones y emite 14 acciones; la política identifica la semilla a partir de los ángulos articulares de la pose inicial y reproduce la secuencia previamente grabada para esa semilla, encadenando cada paso con la acción que produjo el anterior. Las cinco secuencias provienen íntegramente de entradas publicadas por otros participantes (`jrubiosainz` y `DenRakEiw`), sin modificación.

Su relevancia es acotada y de tipo benchmarking: sirve como referencia de cuánto se puede optimizar una tarea de manipulación en simulación combinando las mejores trayectorias publicadas por semilla. El autor declara un tiempo medio de 4,611 s en el evaluador oficial x86-64, frente a los 4,612 s de la entrada líder en el momento de su construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: fichero ONNX con cinco tablas de acciones en bucle abierto y máquina de estados indexada por la acción anterior. Sin red neuronal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (sin contexto textual; memoria de un paso de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible (el autor no declara licencia y no reclama ni concede derechos sobre las trayectorias de origen) |
| Formato de pesos | ONNX (fichero único) |
| Entrada / salida | 61 observaciones de entrada, 14 acciones de salida |
| Libreria | microduck |
| Pipeline | robotics |
| Tarea | 6 m Sock Heist (Microduck Arena), cinco semillas oficiales |
| Tamano del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

El artefacto no sigue un esquema de aprendizaje automático convencional. Es una política determinista implementada como grafo ONNX que almacena cinco trayectorias de acción en bucle abierto, una por semilla oficial del entorno Sock Heist. En cada episodio, la política lee los ángulos articulares de la pose inicial, deduce a qué semilla corresponde y selecciona la cinta oportuna. El índice del siguiente paso de la cinta se recupera a partir de la acción emitida en el paso inmediatamente anterior, de modo que la secuencia se reproduce sin realimentación del estado del entorno.

Las cintas se obtuvieron ejecutando cada política publicada sobre una réplica exacta x86-64 del evaluador de la Arena y almacenando la secuencia de acciones resultante. Las fuentes son: semilla 1, `jrubiosainz/microduck-sock-heist-tide-fe6ff63f@47597f55867fcfea4b1c1afd8992638d1358d378` (4,495 s); semilla 2, `DenRakEiw/microduck-sockrates-v8-4612@478e10f18c1325641576db21a90f66aa9e6e7a0d` (4,935 s); semilla 3, la misma entrada de `sockrates-v8-4612` (4,485 s); semilla 4, `DenRakEiw/microduck-sockrates-v6-4617@dc69c407303a65c511ee06f50e685989ad59898c` (4,490 s); y semilla 5, `jrubiosainz/microduck-sock-heist-tide2-815928ba@5219fce93b1b61a4156df5d305880c36a54e1fb0` (4,650 s). No hay entrenamiento, ajuste fino, RLHF, DPO ni fase de datos propia; la única operación realizada es la selección, semilla a semilla, de la trayectoria publicada más rápida. Varias de esas entradas son a su vez remezclas de otras, según sus propias model cards. El autor indica que el artefacto fue construido y medido por un asistente de IA en una ejecución sin supervisión.

## Capacidades

- Reproducción determinista de cinco trayectorias sobre las cinco semillas oficiales de Sock Heist en la Microduck Arena.
- Reconocimiento de semilla a partir de los 61 valores de observación inicial (ángulos articulares de la pose de partida).
- Encadenamiento de acciones mediante memoria de un paso (la acción anterior actúa como índice de la cinta).
- Ejecución de la tarea de manipulación de 6 m en el simulador con finalización en 5 de 5 episodios evaluadas.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión ni audio.
- No dispone de capacidades multilingües ni de modo de pensamiento.

## Casos de uso

- Referencia de línea base en la Microduck Arena: usar el tiempo medio de 4,611 s como cota a batir o superar al evaluar nuevas políticas en las cinco semillas oficiales.
- Comparativa rápida de entradas de competición: al ser una agregación de las mejores trayectorias publicadas por semilla, permite comprobar cuánto margen queda entre una política propia y el techo de lo ya publicado.
- Test de regresión del evaluador: como las cintas se grabaron sobre una réplica exacta del evaluador x86-64, sirven para verificar que una reinstalación del entorno `arena.evaluate` reproduce los mismos tiempos en esas semillas.
- Validación de ficheros ONNX en el pipeline `microduck`: el modelo es un grafo ONNX pequeño con entrada de 61 valores y salida de 14, útil para comprobar la compatibilidad de la librería de carga con el formato esperado.
- Documentación didáctica sobre políticas en bucle abierto: el repositorio ilustra de forma explícita la diferencia entre inferencia reactiva y reproducción de acciones, con total transparencia sobre el origen de cada cinta.
- Reproducción acotada de una entrada de leaderboard en entornos de laboratorio sin GPU: al no haber red neuronal, no requiere aceleración y se ejecuta con el intérprete de ONNX.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Evaluador oficial (`arena.evaluate`, x86-64 Linux) | 4,611 s de media |
| Tiempos por semilla (s) | 4,495 / 4,935 / 4,485 / 4,490 / 4,650 |
| Episodios finalizados | 5 de 5 |
| Comparacion declarada | 4,612 s de `DenRakEiw/sockrates-v8-4612`, lider en el momento de la construccion |
| Alcance de la evaluacion | Solo muestras dentro de las cinco semillas oficiales; cualquier otra semilla no esta evaluada |

No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible, dado que el artefacto no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: no aplica; el repositorio ocupa 0,0 GB y el ONNX contiene únicamente tablas de acciones, sin parámetros de red neuronal.
- GPU: no requiere GPU; la evaluación oficial se realizó en Linux x86-64 con el evaluador `arena.evaluate`.
- Ejecución en hardware de consumo: sí, funciona en CPU en cualquier equipo de escritorio; no hay requisitos de aceleración.
- Despliegue: ricacón mediante la libreria `microduck` y runtime de ONNX (ONNX Runtime o similar). No aplica vLLM, llama.cpp, Ollama ni TGI, que son servidores para modelos de lenguaje.
- Latencia y throughput: no disponible de forma desglosada; el tiempo medio de episodio comunicado es de 4,611 s sobre el evaluador oficial, con el coste añadido de la simulación física del entorno.

## Comparativa con modelos similares

| Entrada | Tiempo medio en las 5 semillas | Enfoque | Licencia declarada | Observaciones |
|---|---|---|---|---|
| `alinalabaz/microduck-sock-heist-tape-v14` | 4,611 s (5/5) | Reproducción de las mejores trayectorias publicadas, un ONNX sin red neuronal | No disponible | Selección por semilla de cintas ajenas, sin modificación |
| `DenRakEiw/microduck-sockrates-v8-4612` | 4,612 s (lider segun el autor en el momento de la construccion) | Politica entrenada/desarrollada por el autor | No disponible | Fuente de las semillas 2 y 3 |
| `DenRakEiw/microduck-sockrates-v6-4617` | no disponible | Politica del autor | No disponible | Fuente de la semilla 4 |
| `jrubiosainz/microduck-sock-heist-tide-fe6ff63f` | no disponible | Politica del autor | No disponible | Fuente de la semilla 1 |
| `jrubiosainz/microduck-sock-heist-tide2-815928ba` | no disponible | Politica del autor | No disponible | Fuente de la semilla 5 |

## Limitaciones y advertencias

- No es un controlador para un robot real; el propio autor indica que es un artefacto exclusivo de simulación.
- Sobreajuste total al conjunto de evaluación: solo reconoce las cinco semillas oficiales mediante la pose inicial. Cualquier variación de pose, semilla, física o entorno no está cubierta y no se ha evaluado.
- Riesgo de fallo por desincronización: al ser bucle abierto y encadenar pasos con la acción previa, un único error en la secuencia de acciones rompe la recuperación del índice de la cinta.
- Nula capacidad de recuperación o adaptación ante perturbaciones del entorno.
- Derechos de autoría: ninguna de las cinco trayectorias es propia y las entradas de origen tampoco declaran licencia. No se conceden ni se asumen permisos de uso. El autor pide abrir una discusión en el repositorio si algún autor original se opone.
- Varias de las políticas de origen son a su vez remezclas, de modo que la cadena de atribución puede ser más larga que la declarada explícitamente.
- Construido y medido por un asistente de IA en una ejecución no supervisada: conviene verificar de forma independiente tanto los tiempos como el contenido de las cintas.
- Licencia y términos de uso comercial no disponibles: en ausencia de licencia declarada debe asumirse que no hay permiso implícito de explotación.
- La comparativa contra `sockrates-v8-4612` se refiere al estado del leaderboard en el momento de la construcción; pueden existir entradas posteriores con tiempos menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-sock-heist-tape-v14
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entrada de origen, semilla 1: https://huggingface.co/jrubiosainz/microduck-sock-heist-tide-fe6ff63f
- Entrada de origen, semillas 2 y 3: https://huggingface.co/DenRakEiw/microduck-sockrates-v8-4612
- Entrada de origen, semilla 4: https://huggingface.co/DenRakEiw/microduck-sockrates-v6-4617
- Entrada de origen, semilla 5: https://huggingface.co/jrubiosainz/microduck-sock-heist-tide2-815928ba
- Repositorio de la libreria `microduck`: no disponible en la informacion proporcionada
- Paper o publicacion tecnica asociada: no disponible en la informacion proporcionada
