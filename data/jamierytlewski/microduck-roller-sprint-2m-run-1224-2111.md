# jamierytlewski/microduck-roller-sprint-2m-run-1224-2111

## Resumen

`microduck-roller-sprint-2m-run-1224-2111` es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, un robot pequeño de patas que en este caso opera sobre ruedas (rollers). El modelo ha sido publicado por el usuario `jamierytlewski` y su model card lo describe explícitamente como un primer intento del autor, no como un modelo de producción.

La política se distribuye en formato ONNX (`policy.onnx`) y mapifica una observación de 61 dimensiones a 14 acciones a 50 Hz, con el normalizador de observaciones ya integrado en el propio grafo, de modo que el consumidor puede alimentar observaciones en bruto. El entrenamiento se realizó con `mjlab-microduck 0.1.0` y el framework `microduck`, usando 4096 entornos paralelos y hasta 3000 iteraciones por agente (checkpoint 250, semilla 1).

Es relevante ahora como ejemplo temprano de la cadena de herramientas de microduck para políticas de locomoción de cuerpo entero, con un proceso de reproducción documentado (commit, semilla, `uv.lock`) que permite repetir el entrenamiento y obtener políticas comparables, aunque no idénticas bit a bit. El tamaño de parámetros no se declara en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control de robot (probablemente red tipo MLP) entrenada por aprendizaje por refuerzo; arquitectura exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; control reactivo a 50 Hz con observación de 61 dimensiones |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política es un controlador entrenado con refuerzo para el entorno `Mjlab-RollerSprint2m-MicroDuck`: recibe una observación de 61 dimensiones y produce 14 acciones a 50 Hz, con una marcha (gait) perpetua que corre hasta que se le indica lo contrario. El normalizador de observaciones está embebido dentro de `policy.onnx`, por lo que la política consume observaciones crudas sin preprocesado por parte del usuario. La arquitectura concreta de la red (capas, unidades, activaciones) no está detallada en la información disponible.

El entrenamiento se llevó a cabo con `mjlab-microduck 0.1.0` (commit `1efd853be`), 4096 entornos en paralelo, hasta 3000 iteraciones por agente, semilla 1 y el checkpoint 250, iniciado el 2026-12-25T02:16:25Z. El autor advierte de que el aprendizaje por refuerzo en GPU no es reproducible bit a bit entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla da una política comparable, no los mismos pesos.

## Capacidades

- Control de locomoción de cuerpo entero del robot microduck sobre ruedas (rollers) mediante una marcha perpetua.
- Mapeo de observación de 61 dimensiones a 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el grafo ONNX (entrada en bruto).
- Ejecución continua: la política corre hasta que el daemon la detiene o la sustituye.
- Carga en una ranura de política del robot mediando el comando `robotctl policy load`.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multilingüe ni capacidades de visión o audio.

## Casos de uso

- Marcha continua de un microduck sobre ruedas: cargar la política en una ranura con `robotctl policy load` para obtener una marcha perpetua en un robot físico.
- Simulación y validación de políticas: usar `policy.onnx` y `manifest.json` en el entorno `mjlab-microduck` para comprobar el comportamiento antes de desplegarlo en el robot.
- Base para experimentos de locomoción: la cadena documentada (commit `5cee942d8`, semilla 1, `uv.lock`) permite reentrenar o modificar la tarea y comparar políticas.
- Benchmark interno de RL en robótica: servir como referencia de un entrenamiento completo (4096 entornos, 3000 iteraciones) para nuevos experimentos del autor.
- Integración en el daemon de microduck: el manifiesto sigue el esquema 2 de `docs/policy-manifest.md`, lo que facilita su gestión como política instalable.
- Enseñanza y prototipado de RL aplicado a robots: es un ejemplo pequeño y reproducible con el que estudiar el flujo completo de entrenamiento y carga de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control a 50 Hz con 61 observaciones y 14 acciones, la inferencia es muy ligera, pero el tamaño exacto no se declara.
- GPU recomendadas: el entrenamiento se ejecutó con GPU (el autor indica que el RL en GPU no es reproducible bit a bit), pero el modelo de GPU no se especifica.
- Cabe en GPU de consumo: no disponible de forma explícita; por la naturaleza de la política, la inferencia debería poder ejecutarse en CPU o en GPU de gama baja, aunque no hay datos publicados.
- Opciones de despliegue: `robotctl policy load` (daemon de microduck) y ejecución de ONNX mediante el runtime del daemon; no se indican compatibilidades con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tarea | Observación / acción | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-roller-sprint-2m-run-1224-2111 | Locomoción RL sobre rollers | 61 dim / 14 acciones a 50 Hz | ONNX + manifest | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas de microduck | Locomoción RL | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas RL de robots cuadrúpedos (p. ej. familias publicadas para otros robots) | Locomoción RL | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor la describe como su primer intento; no hay evaluación de robustez ni de rendimiento publicada.
- No se declara licencia, por lo que el uso comercial y la redistribución quedan sin autorización explícita; conviene contactar con el autor antes de usarla en producción.
- No hay información sobre sesgos, dominios de validez ni condiciones de fallo de la marcha.
- El entrenamiento no es reproducible bit a bit: los pesos exactos no pueden regenerarse, solo una política comparable.
- El repositorio ocupa 0.0 GB y no se detalla el tamaño de los archivos; no se han publicado descargas ni valoraciones.
- Depende del daemon de microduck y del esquema 2 del manifiesto de políticas; cambios en el daemon podrían romper la carga.
- Es una política perpetua: no incluye lógica de parada segura salvo la que gestione el daemon del robot.

## Enlaces

- Hugging Face: https://huggingface.co/jamierytlewski/microduck-roller-sprint-2m-run-1224-2111
- Repositorio de entrenamiento: https://github.com/jamierytlewski/microduck-challenges (commit `5cee942d8`, rama `main`)
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
