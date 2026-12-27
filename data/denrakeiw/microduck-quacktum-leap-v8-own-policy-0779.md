# DenRakEiw/microduck-quacktum-leap-v8-own-policy-0779

## Resumen

microduck-quacktum-leap-v8-own-policy-0779 es una política de control para el robot bioinspirado microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. Se trata de un modelo de reinforcement learning que genera comandos de actuación a 50 Hz a partir de una observación de 61 dimensiones, con 14 acciones posibles, y que funciona como política perpetua: una vez cargada en una ranura del daemon, ejecuta la marcha hasta que se le indique lo contrario.

El modelo es un finetune de dafrost22/microduck-rosscomp-hill-get-your-own-policy y se ha entrenado con PPO en una réplica GPU de la física de la Arena, con el objetivo de maximizar la velocidad (0,779 s en la configuración de referencia). La red final es más pequeña que la base: dos capas ocultas de 256 unidades, con entradas adicionales de altura, velocidad y distancia.

Es relevante como ejemplo de flujo de trabajo abierto de RL aplicado a robótica cuadrúpeda de bajo coste, con artefactos exportados a ONNX y un manifiesto de política versionado, aunque está restringido a simulación y no debe utilizarse en un robot real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con dos capas ocultas de 256 unidades; entrada de 61 dimensiones (observación) y 14 acciones; normalizador de observaciones integrado en el ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; control reactivo a 50 Hz sin ventana de contexto |
| Tipos de cuantizacion | no disponible; el artefacto se distribuye en ONNX |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible en la ficha de Hugging Face; la model card menciona una condición de cortesía: si se editan o empalman las grabaciones, el robot debe llamarse "DenRakEiw's Unpaid Intern" |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2) |

## Arquitectura y entrenamiento

La política es una red neuronal pequeña con dos capas ocultas de 256 unidades que consume una observación de 61 dimensiones (incluyendo altura, velocidad y distancia) y emite 14 acciones a 50 Hz. El normalizador de observaciones está incorporado en el archivo `policy.onnx`, de modo que la inferencia acepta observaciones en bruto. El entrenamiento partió de la política base de dafrost22, primero para aprender a caminar imitando el comportamiento de esa red y después con PPO en una copia GPU de la física de la Arena para optimizar la velocidad.

Parte del entrenamiento utilizó como referencia de ritmo las políticas jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 y jrubiosainz/microduck-sprint-d61-own-policy-3c183e89, sin reutilizar sus acciones grabadas. La red entrenada no se incluye en el repositorio: el archivo contiene la reproducción de cinco trayectorias grabadas en las cinco salidas oficiales de la Arena, reconocidas por la pose inicial. Para cualquier otra pose inicial, el modelo recurre a una red anterior propia llamada songkran-duck_6027. El código se desarrolló con agentes de IA, según indica el autor.

## Capacidades

- Control locomotor reactivo a 50 Hz para el robot microduck (61-D observación, 14 acciones).
- Ejecución perpetua de la marcha hasta recibir una orden de parada o cambio.
- Reproducción de cinco trayectorias grabadas correspondientes a las cinco salidas oficiales de la Arena, identificadas por la pose inicial.
- Fallback a la política songkran-duck_6027 ante poses iniciales distintas de las cinco oficiales.
- Exportación a ONNX con normalizador de observaciones integrado.
- Compatibilidad con el manifiesto de política de microduck (esquema 2).
- No soporta tool calling, agentes, ni capacidades multilingües o de visión.

## Casos de uso

- Evaluación de políticas RL en la Arena de microduck: cargar la política en una ranura y reproducir las cinco salidas oficiales para comparar tiempos con otras entradas.
- Docencia y divulgación de RL aplicado a robótica: usar la model card y los artefactos ONNX como ejemplo de pipeline completo (entrenamiento PPO, exportación y manifiesto) en un curso o taller.
- Punto de partida para finetuning propio: la model card invita explícitamente a entrenar nuevas políticas a partir de esta, sin restricciones ("no strings attached" como maestra).
- Pruebas de integración del daemon microduck: validar la carga de políticas con `robotctl policy load` y la gestión de ranuras y manifiestos.
- Referencia de línea base para experimentos de optimización de velocidad: el tiempo de 0,779 s sirve como umbral objetivo para nuevas políticas.
- Análisis de robustez ante condiciones iniciales: comparar el comportamiento de la política grabada frente al fallback songkran-duck_6027 en poses no oficiales.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo en configuración de referencia | 0,779 s |
| Entorno de evaluación | Arena de microduck (simulación), cinco salidas oficiales |
| Frecuencia de control | 50 Hz |
| Observación / acciones | 61 dimensiones / 14 acciones |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o similares) en la información disponible, por tratarse de un modelo de control robótico.

## Requisitos de hardware

- VRAM estimada: muy reducida; la red tiene dos capas ocultas de 256 unidades y el repositorio ocupa 0,0 GB. El dato exacto de VRAM no está disponible.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; el entrenamiento se realizó en una GPU (modelo concreto no disponible).
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU de consumo actual e incluso podría ejecutarse en CPU dado el tamaño de la red.
- Opciones de despliegue: ONNX Runtime (artefacto `policy.onnx`), el daemon microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-quacktum-leap-v8-own-policy-0779`, y el repositorio de entrenamiento `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`).
- Latencia y throughput: 50 Hz de frecuencia de control; no se han publicado mediciones de latencia ni throughput adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Tiempo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-quacktum-leap-v8-own-policy-0779 | Política RL (finetune) | 61-D / 14 | 0,779 s | no disponible | Hugging Face, ONNX |
| dafrost22/microduck-rosscomp-hill-get-your-own-policy | Política RL base | no disponible en la información | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d60-own-policy-2d36c605 | Política RL de referencia de ritmo | no disponible en la información | no disponible | no disponible | Hugging Face |
| jrubiosainz/microduck-sprint-d61-own-policy-3c183e89 | Política RL de referencia de ritmo | no disponible en la información | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Restricción explícita a simulación: la model card indica "simulation only, not for a real robot".
- La red entrenada no está incluida en el repositorio; el archivo reproduce cinco grabaciones y solo funciona como política entrenada en las cinco poses iniciales oficiales. Para otras poses recurre a songkran-duck_6027.
- La licencia no está declarada en la ficha de Hugging Face; solo existe una regla de cortesía no vinculante ("on your honour") sobre el nombre del robot si se modifican las grabaciones.
- La Arena no proporciona altura, velocidad y distancia, por lo que las entradas de la red no pueden alimentarse en ese entorno; esto limita la reutilización directa de la política.
- No hay resultados de benchmarks públicos ni métricas de robustez ante perturbaciones.
- El código se generó con agentes de IA, lo que puede afectar a la reproducibilidad y a la revisión del código de entrenamiento.
- El modelo base y los de referencia de ritmo tienen información incompleta en esta ficha, lo que limita la comparación cuantitativa.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-quacktum-leap-v8-own-policy-0779
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Modelo base: https://huggingface.co/dafrost22/microduck-rosscomp-hill-get-your-own-policy
- Política de referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-sprint-d60-own-policy-2d36c605
- Política de referencia de ritmo: https://huggingface.co/jrubiosainz/microduck-sprint-d61-own-policy-3c183e89
