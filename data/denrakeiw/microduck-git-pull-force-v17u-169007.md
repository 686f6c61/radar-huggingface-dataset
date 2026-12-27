# DenRakEiw/microduck-git-pull-force-v17u-169007

## Resumen

`microduck-git-pull-force-v17u-169007` es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. La política se exporta en formato ONNX y se integra en el daemon del robot como un "slot" de política perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz de forma continua. No es un modelo de lenguaje: es un controlador de locomoción/agarre especializado en una tarea concreta de "tug of war" (tirar de una copa).

La relevancia de esta ficha es acotada: se trata de un experimento comunitario de baño de modelos RL pequeños para robótica, con nombre irónico ("Git Pull --force v17u") y resultados medidos en centímetros (169,00706 cm) sobre un benchmark interno de cinco episodios. El README advierte explícitamente de que es "simulación solo, no para un robot real". El repositorio base es un fine-tune de `jrubiosainz/microduck-tug-r82-46aeab09` y combina una red de copa entrenada por self-play con cinco "cintas de acciones" fijas remezcladas de trabajos previos de alinalabaz, jrubiosainz y GinDuck.

No hay arquitectura transformer, ni parámetros en el orden de miles de millones, ni capacidades de texto. La información pública disponible (tags, README y metadatos de Hugging Face) es escasa y no incluye número de parámetros, licencia ni benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles), entrenada con RL y exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso, control a 50 Hz, política perpetua |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de control robotico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se compone de dos partes empaquetadas en un único fichero: (1) una red de copa propia del autor, entrenada por self-play y promediada a partir de sus propios checkpoints, que juega todos los asaltos de copa; y (2) cinco cintas de acciones fijas para los asaltos de rating, remezcladas de trabajos anteriores de la comunidad (semillas con resultados de 169,05842 cm, 169,12675 cm, 168,82380 cm, 169,46836 cm y 168,55797 cm). Las cintas se han ido refinando alternativamente por jrubiosainz, alinalabaz y el autor mediante búsqueda local; el modelo base declarado es `jrubiosainz/microduck-tug-r82-46aeab09`, y no se reutiliza ninguna red de esas entradas previas, solo sus cintas de acciones.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. El normalizador de observaciones está incluido dentro de `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto. No se dispone de datos sobre número de tokens, composición del dataset, hiperparámetros de RL ni si hubo etapas de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control de locomoción/agarre a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Ejecución perpetua: la política corre de forma continua hasta que se le indica lo contrario, cargada en un slot de política del daemon microduck.
- Tarea específica de "tug of war" (tirar de una copa) en simulación, con resultado medido en centímetros.
- Normalización de observaciones integrada en el ONNX, sin preprocesado externo.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo "thinking", visión, audio ni otras modalidades.

## Casos de uso

- Investigación en RL para robótica: usar la política como referencia de línea base en el simulador microduck para comparar estrategias de self-play y búsqueda local en tareas de fuerza.
- Reproducción de experimentos comunitarios: cargar la política en un slot del daemon y replicar los resultados reportados (169,00706 cm) para validar el pipeline de entrenamiento `microduck_rl`.
- Benchmark interno de políticas: emplear las cinco cintas de acción fijas como conjunto de evaluación reproducible para medir mejoras de nuevas políticas en la tarea de tirar de la copa.
- Estudio de políticas perpetuas: analizar el comportamiento de una política que corre indefinidamente a 50 Hz y su estabilidad en el lazo de control del robot simulado.
- Desarrollo de infraestructura de despliegue: probar el flujo `robotctl policy load <slot> <repo>` y el formato `manifest.json` esquema 2 en integración continua del daemon.
- Educación y divulgación: demostrar conceptos de aprendizaje por refuerzo, self-play y búsqueda local en un caso concreto y medible, sin necesidad de GPU de gran tamaño.
- No es adecuado para despliegue en un robot físico: el propio README indica "simulación solo, no para un robot real".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. El único dato de rendimiento reportado es el resultado de la tarea de tug of war en simulación: 169,00706 cm para esta versión, frente a 169,05842 cm (semilla 1), 169,12675 cm (semilla 2), 168,82380 cm (semilla 3), 169,46836 cm (semilla 4) y 168,55797 cm (semilla 5) de las cintas de rating.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es una política pequeña, probablemente ejecutable en CPU.
- GPU recomendadas: no disponible; no se especifican requisitos.
- Cabe en GPU de consumo: previsiblemente sí, dado que se trata de una política RL pequeña en ONNX, aunque no hay confirmación oficial.
- Opciones de despliegue: daemon microduck mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17u-169007`; ejecución de `policy.onnx` con cualquier runtime ONNX estándar.
- Latencia y throughput estimados: no disponible; el control opera a 50 Hz por requisito del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/observación | Resultado tug of war | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17u-169007 | Política RL ONNX (microduck) | 61-D obs, 14 acciones, 50 Hz | 169,00706 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r82-46aeab09 | Política RL (modelo base) | Microduck | no disponible en esta ficha | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v43 | Política RL (microduck) | Microduck | 168,55795 cm (según README) | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r49-0963c7b2 | Política RL (microduck) | Microduck | 169,05822 cm (según README) | no disponible | Hugging Face |

No se dispone de comparativas con modelos fuera de la familia microduck.

## Limitaciones y advertencias

- Restricción explícita del autor: "simulación solo, no para un robot real". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- Repositorio de tamaño 0,0 GB y 0 descargas/0 likes: no hay evidencia de validación externa ni de soporte de la comunidad.
- La política depende de cintas de acciones heredadas de otros autores (alinalabaz, jrubiosainz, GinDuck); el README indica que si algún autor objeta, se abra una discusión, lo que deja abierta la posibilidad de retirada.
- Entrenamiento exportado desde un checkout con cambios sin confirmar: la reproducibilidad exacta no está garantizada.
- Sesgos conocidos: no disponible (no es un modelo de lenguaje, no aplica el concepto habitual de sesgo).
- Riesgo de alucinación: no aplica; el riesgo relevante es el fallo de la política en el simulador o la divergencia respecto a los resultados reportados.
- Limitaciones de contexto o idioma: no aplica.
- Caveats para producción: ausencia de benchmarks independientes, de licencia y de documentación de arquitectura; no recomendable para entornos productivos.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17u-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r82-46aeab09
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`)
- Referencias citadas en el README: alinalabaz/microduck-tug-rating-v41, alinalabaz/microduck-tug-rating-v43, alinalabaz/microduck-tug-rating-v25, jrubiosainz/microduck-tug-r49-0963c7b2, jrubiosainz/microduck-tug-r82-46aeab09, jrubiosainz/microduck-tug-r79-c0ff0158, jrubiosainz/microduck-tug-r45-ae0ff665, jrubiosainz/microduck-tug-r36-3bc3b22a, jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd (todos en Hugging Face).
