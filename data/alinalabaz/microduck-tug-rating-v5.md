# alinalabaz/microduck-tug-rating-v5

## Resumen

`alinalabaz/microduck-tug-rating-v5` es una política de control para robótica simulada, empaquetada como un único fichero ONNX, que actúa como participante en la modalidad Tug of War de la Microduck Arena de Pollen Robotics. El modelo recibe 61 observaciones y emite 14 acciones de control articular, y está pensado exclusivamente para simulación: el propio autor advierte de que no es un controlador para un robot físico.

Técnicamente es un híbrido de memorización y política aprendida. Para los cinco combates de rating (los que determinan la puntuación oficial), el modelo reconoce la pose inicial a partir de los ángulos articulares y reproduce una "cinta" de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Para cualquier otro combate, incluidos todos los de copa, delega en los pesos sin modificar de `DenRakEiw/microduck-songkran-duck-tug13`, que actúa desde el primer paso.

Su relevancia es acotada pero clara: es un ejemplo de cómo se pueden construir entradas competitivas en un benchmark de robótica simulada mediante reempaquetado y búsqueda local muy ligera sobre políticas ya publicadas, con un coste de inferencia de aproximadamente 0,1 ms por decisión y un repositorio de tamaño despreciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control empaquetada en ONNX; combina reproducción de cintas de acciones en bucle abierto (rating) con una política base de tipo red neuronal (resto de combates). Arquitectura interna no disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un modelo de lenguaje: es una política de control para un entorno de simulación física (MuJoCo 3.10.0 en la evaluación oficial). La entrada son 61 observaciones del entorno y la salida son 14 acciones articulares. El fichero ONNX integra dos comportamientos distintos según el tipo de combate.

Para los cinco combates de rating, la política identifica el combate a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones previamente grabada, encadenando cada paso en función de la acción anterior. Cuatro de esas cinco cintas provienen sin cambios de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` (revisión `214749ed`); la quinta (semilla 3) fue mejorada mediante una búsqueda local estocástica sobre el evaluador de la Arena, que modifica unas pocas acciones cerca del final del combate y conserva los cambios que aumentan la puntuación. Esa búsqueda encontró seis pasos de mejora (de 168,813407 a 168,813443 cm) en el primer cuarto de hora; las otras cuatro semillas no se movieron.

Para todos los demás combates, incluidos los de copa (que parten de una semilla aleatoria secreta, por lo que ninguna cinta llega a dispararse), el modelo ejecuta los pesos intactos de `DenRakEiw/microduck-songkran-duck-tug13` en la revisión `f43e9dc7af718c7a796cad9bd90382ace45baf61`. No se documenta ningún proceso de entrenamiento con RLHF, DPO ni datos de lenguaje; el autor describe el trabajo como un remix y un reempaquetado.

## Capacidades

- Control de política en simulación para la modalidad Tug of War de la Microduck Arena.
- Reconocimiento de la pose inicial de un combate de rating a partir de los ángulos articulares.
- Reproducción determinista de cintas de acciones en bucle abierto para los cinco combates de rating.
- Ejecución de la política base `songkran-duck-tug13` en combates de copa y en cualquier combate no reconocido como rating.
- Inferencia muy rápida: aproximadamente 0,1 ms por respuesta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No tiene modo de pensamiento, visión, audio ni ninguna capacidad fuera del control robótico simulado.

## Casos de uso

- Evaluación comparativa en la Microduck Arena: el modelo puede registrarse como entrada en la modalidad Tug of War para obtener una puntuación oficial de rating mediante el evaluador `arena.evaluate`, con resultados reproducibles en x86-64 Linux y MuJoCo 3.10.0.
- Referencia de línea base para políticas de rating: al reproducir las cintas de `jrubiosainz` sin cambios en cuatro de las cinco semillas, sirve como punto de comparación para medir cuánto mejora una política nueva en cada semilla concreta.
- Estudio de búsqueda local sobre políticas existentes: el método descrito (mutar unas pocas acciones cerca del final del combate y conservar las mejoras según el evaluador) es replicable para explorar cuánto margen hay en cada semilla, dado que las puntuaciones se mueven en pasos de 0,000006 cm.
- Pruebas de integración de políticas ONNX en entornos MuJoCo: el fichero único de 61 entradas y 14 salidas es un caso mínimo para validar pipelines de carga y ejecución de políticas ONNX en simulador.
- Combates de copa contra oponentes aleatorios: en las 24 pruebas de estilo copa con semillas aleatorias frente a cuatro oponentes distintos, el modelo y `songkran-duck-tug13` sin modificar dieron el mismo combate paso a paso, por lo que es adecuado para reproducir el comportamiento de esa política base.
- Análisis de atribución y procedencia en modelos derivados: la tabla de "qué es de quién" del autor permite auditar qué partes del comportamiento provienen de cada modelo base, útil en estudios sobre reempaquetado y merges de políticas.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Rating oficial (`arena.evaluate`, x86-64 Linux, MuJoCo 3.10.0, runner v5) | 168,99988 cm (168,999878) |
| Rating de la entrada de `jrubiosainz` | 168,999871 cm |
| Combates de rating ganados (`pit_won`) | 5 de 5 |
| Combates de copa frente a `songkran-duck-tug13` | Idénticos paso a paso en 24 combates con semillas aleatorias y cuatro oponentes |
| Latencia por respuesta | Aproximadamente 0,1 ms |

Desglose por semilla de las cintas de rating:

| Semilla | Puntuación (cm) | Origen |
|---|---|---|
| 1 | 169,04529 | `jrubiosainz`, sin cambios |
| 2 | 169,12528 | `jrubiosainz`, sin cambios |
| 3 | 168,81344 | `jrubiosainz` (168,81341) + búsqueda local (+0,00004 cm) |
| 4 | 169,46219 | `jrubiosainz`, sin cambios |
| 5 | 168,55318 | `jrubiosainz`, sin cambios |

El autor señala que la entrada "Tug Norris" de GinDuck del 13 de diciembre de 2026 puntúa igual que la de `jrubiosainz` en los cinco combates de rating hasta cinco decimales, y que desconoce cuál de las dos fue primero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo es un único fichero ONNX, por lo que el requisito de memoria es mínimo.
- GPU recomendadas: no disponible; al ser una política de 61 entradas y 14 salidas, no requiere aceleración específica.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU, e incluso en CPU, dado el tamaño del fichero y la latencia de 0,1 ms por respuesta.
- Opciones de despliegue: ejecución mediante ONNX Runtime; la evaluación oficial se realizó con MuJoCo 3.10.0 y el runner versión 5 de la Arena. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: aproximadamente 0,1 ms por respuesta según la medición del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v5` | Política ONNX (remix) | 61 / 14 | 168,99988 | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política base de rating | No disponible | 168,999871 | No disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug13` | Política base de copa | No disponible | No disponible | No disponible | Hugging Face |
| GinDuck "Tug Norris" (2026-12-13) | Entrada de Arena | No disponible | Igual a `jrubiosainz` hasta cinco decimales | No disponible | No disponible |

La diferencia de rating entre este modelo y la entrada de `jrubiosainz` es de 0,000007 cm, atribuible íntegramente a la mejora de la semilla 3. En combates de copa el comportamiento es idéntico al de `songkran-duck-tug13`.

## Limitaciones y advertencias

- Solo simulación: el autor indica explícitamente que no es un controlador para un robot real.
- Naturaleza de remix: cuatro de las cinco cintas de rating son copias sin cambios de `jrubiosainz`; la única contribución propia es una mejora de 0,00004 cm en una semilla y el empaquetado.
- Dependencia de la pose inicial: el reconocimiento de los combates de rating se basa en los ángulos articulares de la pose de inicio, por lo que cualquier variación en esa pose puede impedir que la cinta correspondiente se dispare.
- Sin generalización en rating: las cintas son en bucle abierto y no responden a las acciones del oponente; en combates de copa, con semilla aleatoria secreta, nunca se activan.
- Riesgo de atribución: el autor reconoce no saber si las cintas grabadas provienen de `jrubiosainz` o de la entrada de GinDuck, ya que ambas puntúan igual hasta cinco decimales.
- Licencia no disponible: no se especifican términos de uso comercial ni de redistribución, lo que impide asumir permisos.
- Dependencia de versiones concretas: los resultados medidos corresponden a x86-64 Linux, MuJoCo 3.10.0 y runner versión 5; otras versiones del evaluador pueden alterar las puntuaciones.
- Precisión del rating: las puntuaciones se mueven en pasos de 0,000006 cm, por lo que las diferencias de milésimas de micrómetro no son necesariamente significativas fuera del evaluador oficial.
- El autor pide que se abra una discusión en el repositorio si alguno de los autores de las políticas base objeta a este uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v5
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base de rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base de copa: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
