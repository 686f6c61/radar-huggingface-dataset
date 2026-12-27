# DenRakEiw/microduck-quacktum-leap-v9-own-policy-0778

## Resumen

Quacktum Leap v9 es una política de control para el robot bípedo microduck (observación de 61 dimensiones, 14 acciones, 50 Hz), desarrollada por DenRakEiw como entrada para el entorno competitivo Arena del proyecto microduck de Pollen Robotics. Se trata de un fine-tune de `dafrost22/microduck-rosscomp-hill-get-your-own-policy` en el que se entrena una red nueva más pequeña (dos capas ocultas de 256 neuronas) que incorpora altura, velocidad y distancia como observaciones adicionales, primero mediante aprendizaje por imitación de la política base y después con PPO para optimizar velocidad.

La relevancia de esta ficha es acotada: el artefacto publicado no contiene la red entrenada, sino un reproductor de cinco trayectorias grabadas que aplica la política solo desde las cinco poses iniciales oficiales de Arena; desde cualquier otra pose recurre a una política anterior distinta (`songkran-duck_6027`). El autor indica explícitamente que es solo simulación y no apta para un robot real.

El repositorio figura con 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red con dos capas ocultas de 256 neuronas según la model card; control de política sobre observación de 61 dimensiones y 14 acciones a 50 Hz) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; política reactiva de control robótico) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo lingüístico) |
| Licencia | No disponible (la model card recoge una "house rule" de atribución para derivados que editen las trayectorias grabadas) |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` según el esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card describe una red más pequeña que la política base: dos capas ocultas de 256 neuronas, con entrada ampliada para incluir altura, velocidad y distancia junto a la observación estándar de 61 dimensiones del microduck. El entrenamiento se organiza en dos fases: primero imitación de la política incluida en `dafrost22/microduck-rosscomp-hill-get-your-own-policy`, y a continuación ajuste con PPO para maximizar velocidad en una réplica GPU de la física de Arena. Parte del entrenamiento usó como referencia de ritmo (distancia sobre tiempo) las políticas de jrubiosainz `microduck-sprint-d60-own-policy-2d36c605` y `microduck-sprint-d61-own-policy-3c183e89`, sin reutilizar acciones grabadas de ellas ni carreras de dafrost22.

El dato técnico crítico es que el archivo publicado no incluye la red entrenada: Arena no proporciona a las entradas la altura, la velocidad y la distancia que la red necesita, por lo que el artefacto reproduce las cinco ejecuciones grabadas, reconocidas a partir de la pose inicial. Para poses distintas se delega en una política anterior propia, `songkran-duck_6027`. El entrenamiento se realizó sobre el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El autor indica que el código se escribió con agentes de IA.

## Capacidades

- Locomoción bípeda perpetua en el simulador Arena del microduck, con bucle de control a 50 Hz sobre observación de 61 dimensiones y 14 acciones.
- Reproducción fiable de las cinco trayectorias grabadas correspondientes a las cinco salidas oficiales de Arena, seleccionadas por reconocimiento de la pose inicial.
- Fallback a la política `songkran-duck_6027` cuando la pose inicial no coincide con ninguna de las cinco reconocidas.
- Integración mediante el manifiesto de política de microduck (esquema 2) y carga en un slot con `robotctl policy load`.
- Normalizador de observaciones embebido en `policy.onnx`, de modo que se alimenta directamente con observaciones sin normalizar.
- Tiempo declarado de 0.778 s en la entrada de Arena (según el identificador v9 y la model card).
- No dispone de generación de texto, razonamiento lingüístico, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación de políticas en Arena: cargar el modelo en un slot y reproducir las cinco salidas oficiales para comparar el tiempo de 0.778 s frente a otras entradas, sabiendo que solo cubre esas posiciones iniciales.
- Punto de partida para fine-tuning propio: el autor permite explícitamente usar el modelo como profesor y entrenar una política propia a partir de él, sin apenas restricciones, lo que sirve para inicializar experimentos de locomoción con RL.
- Docencia y demostración de RL para robótica bípeda: el flujo completo (imitación de una política base, ajuste con PPO, exportación a ONNX con manifiesto) es replicable con el repositorio `pollen-robotics/microduck_rl` en la rama `denrakeiw-070`.
- Desarrollo de herramientas de manipulación de manifiestos y replays: el paquete incluye `policy.onnx` y `manifest.json` conformes al esquema 2, útiles para probar cargadores, validadores y utilidades de `robotctl` sin necesidad de una red nueva.
- Referencia de ingeniería para observar altura, velocidad y distancia: la documentación del autor explica que añadir esas variables mejora la política pero rompe la compatibilidad con el contrato de observación de Arena, lo que sirve como caso práctico de diseño de interfaces sim-a-real.
- Replicación de experimentos de ritmo: permite estudiar cómo se usó la referencia de velocidad de las políticas de jrubiosainz sin reutilizar sus acciones, como ejemplo metodológico de entrenamiento guiado por referencia externa.
- Base de comparación rápida en competiciones internas: al no incluir la red, sirve como referencia fija de tiempo y trayectorias grabadas frente a políticas que sí generalizan a poses arbitrarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato cuantitativo aportado por la model card es el tiempo de 0.778 s registrado por el autor en las cinco salidas oficiales de Arena, sin mecanismo de medida ni comparativa oficial.

## Requisitos de hardware

- El artefacto no contiene una red neuronal entrenada, sino la reproducción de trayectorias en ONNX; el repositorio ocupa 0.0 GB, por lo que el coste de almacenamiento y de carga es mínimo.
- No se especifica VRAM para inferencia. El tamaño de la red descrita (dos capas ocultas de 256 neuronas) es compatible con ejecución en CPU, aunque el dato no está confirmado en la información disponible.
- GPU recomendadas: no disponibles. El entrenamiento con PPO se realizó en una copia GPU de la física de Arena, pero no se indica el modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga como política de microduck con `sudo robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v9-own-policy-0778`; el artefacto es un paquete de política (no un modelo de servidor de inferencia como vLLM, llama.cpp o TGI).
- Latencia y throughput estimados: no disponibles, más allá de que el bucle de control de microduck funciona a 50 Hz.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-quacktum-leap-v9-own-policy-0778 (este) | — | No disponible (red de dos capas de 256 neuronas según la model card) | No aplica | 0.778 s en las cinco salidas oficiales de Arena, solo simulación | No disponible | Hugging Face, 0 descargas, 0 likes |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Modelo base del que se parte | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política de velocidad usada como referencia de ritmo | No disponible | No aplica | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política de velocidad usada como referencia de ritmo | No disponible | No aplica | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El archivo publicado no incluye la red entrenada: solo reproduce cinco ejecuciones grabadas identificadas por la pose inicial. No es una política generalizable a posiciones de partida arbitrarias.
- La model card advierte de forma explícita que es una entrada de Arena, solo simulación y no apta para un robot real.
- Fuera de las cinco poses iniciales reconocidas, el comportamiento lo determina la política previa `songkran-duck_6027`, no la red descrita en la ficha.
- La red entrenada necesita altura, velocidad y distancia, variables que Arena no entrega a las entradas; esa incompatibilidad condiciona su uso fuera del repositorio del autor.
- No se declara licencia en el repositorio. La autorización del autor tiene forma de regla de honor y no de licencia jurídica: permite usar el modelo como profesor y entrenar políticas propias, y admite pulir, editar o empalmar las ejecuciones grabadas con la condición de que el resultado se llame "DenRakEiw's Unpaid Intern". La aplicabilidad en producción debe tratarse con cautela.
- No hay datos de benchmarks independientes, evaluación reproducible ni normalización de la medición de 0.778 s.
- Sin estadísticas de descarga ni valoraciones (0 descargas, 0 likes) y con el repositorio vacío en tamaño, no existe evidencia comunitaria de robustez.
- El código se escribió con agentes de IA y el artefacto se exportó desde un checkout con cambios sin confirmar, lo que reduce la trazabilidad del proceso.
- Sesgos y riesgo de alucinación descritos en la ficha: no disponibles (el artefacto no es un modelo de lenguaje).
- Idiomas y limitaciones lingüísticas: no aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v9-own-policy-0778
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Política de referencia de velocidad (d60): https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Política de referencia de velocidad (d61): https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa proporcionada)
- Esquema del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon (sin URL directa proporcionada)
