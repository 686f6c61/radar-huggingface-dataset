# jrubiosainz/microduck-tug-r642-0c2bc0b2

## Resumen

`microduck-tug-r642-0c2bc0b2` es una política neuronal publicada por el usuario `jrubiosainz` en el ecosistema Microduck, un entorno de simulación robótica orientado al juego del tira y afloja ("Tug of War") explotado en la Microduck Arena. No es un modelo de lenguajes ni un controlador para robots reales: es un artefacto de inferencia en formato ONNX que produce acciones de control dentro de la simulación.

El modelo es un "remix" construido mediante fusiones (`base_model_relation: merge`) de diecinueve policies publicadas por otros autores (alinalabaz, DenRakEiw, rumezhak, alexhegit y el propio jrubiosainz) y una búsqueda local que modifica las últimas acciones de cada combate. El resultado es una puntuación media de 169,18 cm en las cinco pruebas de rating evaluadas en la Arena.

Su relevancia es acotada: sirve como referencia reproducible y trazable de búsqueda sobre políticas existentes en un entorno de competición, no como base para tareas generales de IA. La licencia no está declarada y el tamaño del repositorio es de 0,0 GB.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para control robótico simulado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

No hay información publicada sobre la arquitectura interna: ni número de capas, ni tipo de red, ni dimensiones de entrada o salida. La tag `onnx` indica exclusivamente que los pesos se exportan en formato ONNX y se ejecutan con ONNX Runtime (versión 1.24.4 en la verificación del autor).

El proceso de construcción descrito es una fusión de diecinueve fuentes (`base_model` con `relation: merge`) más una búsqueda local que "cambia unas pocas acciones cerca del final de un combate", las reproduce con el código propio de la Arena y conserva la modificación si mejora la puntuación. Las primeras 26 acciones de cada combate no se modifican. Los combates de copa los juega la red de la fuente principal, `microduck-tug-cup8-a66-g66-centre`, que a su vez deriva de un fine-tuning de alinalabaz sobre `microduck-tug-cup7-tug14-search-own` de rumezhak, construido sobre `microduck-songkran-duck-tug14` de DenRakEiw. No se documenta ningún punto de control de entrenamiento, conjunto de datos ni proceso de optimización más allá de esa búsqueda.

## Capacidades

- Control de acciones dentro de la simulación Microduck Arena en la prueba Tug of War (no genera texto ni imágenes).
- Política específica para "rating bouts" y combates de copa, con dos roles diferenciados: la red principal para copa y las variantes de rating por semilla.
- Reproducibilidad determinista verificada: dos procesos separados en Linux x86_64 (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) obtuvieron los mismos cinco resultados y la misma traza.
- Inspección de resultado por semilla (cinco semillas con puntuaciones en centímetros).
- No soporta tool calling, ni function calling, ni capacidades multilingües, ni razonamiento multi-paso, ni modalidad de visión o audio.
- No es un controlador para robots reales (declarado explícitamente por el autor).

## Casos de uso

- Evaluación reproducible de políticas en Microduck Arena: el modelo permite reproducir los cinco combates de rating (169,18 cm de media) con el runner de la Arena y comparar resultados frente a otras entradas, gracias al recibo de replay `x86-replay-receipt.json`.
- Competición de Tug of War en la Arena: sirve como entrada oficial en la categoría de rating y en combates de copa, ejecutándose sobre el código de la Arena con ONNX Runtime.
- Línea base para búsqueda local: el prefijo intocable de 26 acciones y las modificaciones acotadas del final ofrecen una referencia clara para diseñar experimentos de refinamiento sobre políticas ya publicadas.
- Auditoría de procedencia de modelos: el SHA-256 de la política (`0c2bc0b2...032b3fc`) y la lista de revisiones de las diecinueve fuentes permiten verificar exactamente qué combinación produjo cada resultado.
- Investigación sobre fusión de políticas (`merge`): el modelo es un caso práctico de combinación de diecinueve policies heterogéneas con métricas de mejora por semilla documentadas.
- Integración en pipelines de evaluación sin GPU: al ser ONNX y ejecutarse con ONNX Runtime en CPU en el runner 5 de la Arena, es usable en entornos de CI para validar cambios de política sin hardware acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí publica los resultados por semilla de la prueba de rating:

| Prueba de rating | Resultado (cm) | Fuente base base | Ganancia de la búsqueda (cm) |
|---|---|---|---|
| Seed 1 | 169,71608 | alinalabaz `tug-rating-v88` (169,19082) | +0,525260 |
| Seed 2 | 169,21842 | alinalabaz `tug-rating-v66` (169,13251) | +0,085908 |
| Seed 3 | 168,93792 | alinalabaz `tug-rating-v88` (168,93774) | +0,000179 |
| Seed 4 | 169,47052 | DenRakEiw `git-pull-force-v17zm-169009` (169,46935) | +0,001168 |
| Seed 5 | 168,55830 | alinalabaz `tug-rating-v94` (168,55829) | +0,000012 |
| **Media** | **169,180248** | — | — |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la verificación se hizo con ONNX Runtime 1.24.4 en Linux x86_64.
- No se especifican GPU recomendadas.
- Ejecución en CPU documentada: el runner 5 de la Arena (dos procesos Linux x86_64 con numpy 2.4.1 y MuJoCo 3.10.0) reproduce los resultados, por lo que no requiere GPU dedicada.
- Opciones de despliegue: ONNX Runtime; la librería declarada es `microduck`, con dependencia del motor de simulación MuJoCo 3.10.0.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r642-0c2bc0b2` | Política ONNX (microduck) | 169,18 cm de media en 5 semillas | no disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v88` | Política ONNX (microduck) | 169,19082 cm (semilla 1) y 168,93774 cm (semilla 3) | no disponible | Pública en Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política ONNX (microduck) | 168,55829 cm (semilla 5) | no disponible | Pública en Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política ONNX (microduck) | 169,46935 cm (semilla 4) | no disponible | Pública en Hugging Face |

No hay datos de parámetros, contexto ni arquitectura de ninguna de las alternativas, por lo que la comparación se limita a la métrica de la Arena y a la licencia.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor declara explícitamente "Simulation only" y "Not a controller for a real robot". No debe emplearse en un robot físico.
- Licencia indefinida: los modelos fuente (salvo alexhegit, que usa Apache-2.0 y cuyo texto está incluido) no declaran licencia, y el autor señala que no se ha relicenciado su trabajo ni se ha solicitado permiso previo. El uso comercial queda sujeto a la licencia de cada fuente.
- Procedencia mixta: el modelo es una fusión de diecinueve políticas de cinco autores distintos; cualquier redistribución debe revisar `NOTICE` y las condiciones de cada revisión original.
- Mejora marginal en varias semillas: las ganancias de la búsqueda son de 0,000012 cm y 0,000179 cm en las semillas 3 y 5, lo que puede quedar dentro del ruido de evaluación.
- Sin documentación de arquitectura ni de datos de entrenamiento, ni de parámetros o cuantización.
- No es un modelo de lenguajes: no tiene capacidades de generación de texto, razonamiento, código ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Dependencia de versión: los resultados se verificaron con numpy 2.4.1, MuJoCo 3.10.0 y ONNX Runtime 1.24.4; otras versiones podrían alterar la traza.
- Riesgo de alucinación no aplicable (no genera texto), pero sí de sobreajuste a la recompensa de la Arena.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r642-0c2bc0b2
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
