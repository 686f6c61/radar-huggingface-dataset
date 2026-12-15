# herbertyfreire/microduck-sprint-2m-remix

## Resumen

`herbertyfreire/microduck-sprint-2m-remix` es una política de control para robótica y simulación, publicada en Hugging Face dentro de la categoría `microduck-policy` y con pipeline `robotics`. No es un modelo de lenguaje: se trata de un artefacto de decisión entrenado para la tarea "2 m Sprint" de la MicroDuck Arena, exportado en formato ONNX y con licencia Apache-2.0.

El autor, `herbertyfreire`, lo describe explícitamente como un remix sin alteraciones de la política `HlibPlakhtii/microduck-sprint-quicksilver-v5`, que a su vez deriva de `jrubiosainz/microduck-game-sprinter-remix14`. Es decir, el modelo no incorpora un entrenamiento nuevo por parte de este autor: la política original se redistribuye tal cual, y el autor remite a la política entrenada por él mismo (`herbertyfreire/microduck-sprint-2m-auto7`, con un resultado declarado de 2,914 s y 5/5) como su contribución propia.

Su relevancia es acotada: sirve como referencia reproducible de una política de sprint de 2 metros en un entorno de competición, y como ejemplo de redistribución con atribución correcta (LICENSE y NOTICE) dentro del ecosistema MicroDuck. El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control para robótica, no se documenta la arquitectura de red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Modelo base | HlibPlakhtii/microduck-sprint-quicksilver-v5 (relación: finetune) |
| Tarea | MicroDuck Arena, 2 m Sprint |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura de la red: no se indica número de capas, tipo de capa, dimensiones de entrada o salida, ni función de recompensa. El único dato técnico explícito es el formato de exportación (ONNX) y la etiqueta `microduck-policy`, que identifica el artefacto como una política de control dentro del ecosistema MicroDuck.

En cuanto al entrenamiento, el autor declara que este repositorio es un remix sin cambios de `HlibPlakhtii/microduck-sprint-quicksilver-v5`, que a su vez se basa en `jrubiosainz/microduck-game-sprinter-remix14`. No se aportan datos sobre número de episodios, algoritmo de aprendizaje por refuerzo, hiperparámetros ni proceso de destilación. La política entrenada de forma independiente por el autor se publica en un repositorio separado, `herbertyfreire/microduck-sprint-2m-auto7`, con un resultado declarado de 2,914 s y 5/5, pero no se detalla el método de entrenamiento (la card menciona RL en Colab para esa otra política).

## Capacidades

- Ejecución de una política de control para la tarea 2 m Sprint de la MicroDuck Arena, en formato ONNX.
- Inferencia orientada a robótica y simulación, con el pipeline `robotics` declarado en Hugging Face.
- Redistribución con atribución: incluye LICENSE y NOTICE que reconocen la autoría original.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta soporte multilingüe ni modo de razonamiento explícito.
- No se documenta ninguna capacidad adicional más allá de la política de sprint.

## Casos de uso

- Evaluación reproducible en la MicroDuck Arena: el artefacto ONNX permite cargar la política original de Quicksilver Sprint v5 sin reentrenar y comparar tiempos de sprint de 2 m frente a otras entradas de la competición.
- Línea base para investigación en control: al ser una política ya validada en la tarea, sirve como referencia para medir mejoras de políticas propias, como la publicada por el mismo autor en `microduck-sprint-2m-auto7`.
- Integración en pipelines de simulación robótica: el formato ONNX es consumible por runtimes de inferencia estándar (ONNX Runtime), lo que facilita incrustar la política en un bucle de simulación sin dependencias de frameworks de entrenamiento.
- Reproducción de resultados de la comunidad: al estar publicada con licencia Apache-2.0 y con la cadena de modelos base documentada, cualquier equipo puede reconstruir el linaje Quicksilver v5 y verificar el comportamiento declarado.
- Docencia y formación en RL para robótica: el repositorio ilustra el flujo completo de publicación de una política (modelo base, relación de finetune, exportación ONNX, atribución de licencias) en un caso de competición concreto.
- Punto de partida para remixes: la propia naturaleza del repositorio (remix sin alteraciones) lo convierte en plantilla para que otros autores publiquen variantes manteniendo la trazabilidad de autoría y licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara, para la política entrenada por el autor en un repositorio distinto (`herbertyfreire/microduck-sprint-2m-auto7`), un tiempo de 2,914 s con 5/5, sin especificar la métrica completa ni el protocolo de evaluación de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero no se publica el tamaño exacto del fichero ni el número de parámetros.
- GPU recomendadas: no disponible. Al ser una política de control en ONNX, es previsible que pueda ejecutarse en CPU, pero no hay datos publicados que lo confirmen.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ONNX Runtime es la vía natural dado el formato de pesos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de artefacto).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|
| herbertyfreire/microduck-sprint-2m-remix | Política robótica (ONNX) | Remix sin cambios de Quicksilver Sprint v5 | Apache-2.0 | Hugging Face, 0 descargas |
| HlibPlakhtii/microduck-sprint-quicksilver-v5 | Política robótica | Modelo base del remix | Apache-2.0 (según la card) | Hugging Face |
| jrubiosainz/microduck-game-sprinter-remix14 | Política robótica | Base de Quicksilver Sprint v5 | no disponible | Hugging Face |
| herbertyfreire/microduck-sprint-2m-auto7 | Política robótica | Política entrenada por el propio autor (RL en Colab) | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento comparativo para ninguno de estos artefactos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene una política entrenada por el autor: es una copia sin alteraciones de `HlibPlakhtii/microduck-sprint-quicksilver-v5`. Cualquier mérito de rendimiento corresponde a los autores originales.
- No se documenta la arquitectura, el número de parámetros ni el protocolo de entrenamiento, lo que impide auditar el comportamiento de la política más allá de la etiqueta de tarea.
- El resultado declarado de 2,914 s (5/5) corresponde a otro repositorio (`microduck-sprint-2m-auto7`), no a este; no debe atribuirse a este artefacto.
- No hay información sobre sesgos, dominios de generalización ni robustez fuera del entorno MicroDuck Arena; la política está especializada en una única tarea de sprint de 2 m.
- Aunque la licencia es Apache-2.0, la cadena de modelos base incluye un artefacto (`jrubiosainz/microduck-game-sprinter-remix14`) cuya licencia no se detalla en la información disponible; conviene verificar los términos antes de un uso comercial.
- El repositorio presenta 0 descargas y 0 likes, sin evidencia pública de validación por parte de terceros.
- No se declaran idiomas soportados ni capacidades de texto: no debe utilizarse como modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/herbertyfreire/microduck-sprint-2m-remix
- Modelo base: https://huggingface.co/HlibPlakhtii/microduck-sprint-quicksilver-v5
- Base del modelo base: https://huggingface.co/jrubiosainz/microduck-game-sprinter-remix14
- Política entrenada por el autor: https://huggingface.co/herbertyfreire/microduck-sprint-2m-auto7
