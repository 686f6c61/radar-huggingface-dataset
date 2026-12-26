# DenRakEiw/microduck-git-pull-force-v17n-169006

## Resumen

Microduck-git-pull-force-v17n-169006 es una política de control para el robot microduck de Pollen Robotics, publicada por el usuario DenRakEiw en Hugging Face. El modelo resuelve una tarea concreta de robótica: jugar al "tug of war" (tirar de la cuerda) mediante una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz. Está exportado en formato ONNX y se carga en la ranura de políticas del daemon robotctl.

El artefacto combina dos componentes en un mismo archivo: una red de "cup" entrenada por self-play y promediado de checkpoints propios, y cinco "rating bouts" implementados como cintas de acciones fijas, que son remezclas iterativas de bouts de otros autores (alinalabaz, jrubiosainz y GinDuck). Esta estructura refleja un proceso de optimización colaborativa y acumulativa típico de los entornos de competición de microduck.

Es relevante como ejemplo de fine-tuning en robótica de bajo nivel y de cómo las políticas ONNX ligeras pueden versionarse y compartirse en Hugging Face. Sin embargo, el propio autor advierte que es solo simulación y no está destinado a un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para microduck; red neuronal exportada a ONNX (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; política perpetua con ventana de observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política se integra en el daemon de microduck como una política perpetua: no tiene una secuencia de parada natural, sino que ejecuta una marcha continuamente hasta que se le indica lo contrario. La observación tiene 61 dimensiones, la acción 14 y el bucle corre a 50 Hz. El normalizador de observaciones está horneado dentro de `policy.onnx`, por lo que la entrada debe ser la observación en bruto. Los detalles de la arquitectura interna de la red no están documentados en la ficha.

El entrenamiento combina dos fuentes. Por un lado, una red de "cup" entrenada mediante self-play y promediado de checkpoints propios del autor. Por otro, cinco "rating bouts" que son cintas de acciones fijas construidas por remezcla iterativa de bouts de modelos previos de alinalabaz, jrubiosainz y GinDuck, mejorados con búsqueda local propia y ajena. El código de entrenamiento se encuentra en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No se especifican detalles sobre RLHF, DPO ni innovaciones técnicas adicionales.

## Capacidades

- Control locomotriz perpetuo para el robot microduck: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.
- Comportamiento de "tug of war" mediante una red de cup entrenada por self-play.
- Ejecución de cinco cintas de acciones fijas ("rating bouts") con semillas 1 a 5.
- Integración con el daemon robotctl mediante carga en una ranura de política.
- Normalización de observaciones integrada en el ONNX (entrada en bruto).
- No es un modelo de lenguaje: no soporta tool calling, agentes, visión, audio, ni capacidades multilingües.

## Casos de uso

- Competiciones simuladas de tug of war: sirve para medir y comparar políticas de microduck en el entorno de evaluación de bouts, con resultados en centímetros por semilla (por ejemplo, 169,05825 cm en la semilla 1).
- Investigación en self-play y optimización colaborativa: el artefacto documenta la cadena de remezclas entre autores y puede estudiarse como caso de evolución de políticas.
- Referencia de integración robotctl: permite validar el flujo de carga de políticas ONNX en una ranura del daemon de microduck.
- Benchmarking de fine-tuning sobre `jrubiosainz/microduck-tug-r51-3ef4f085`: útil para comparar cuánto mejora o degrada una remezcla respecto al modelo base.
- Pruebas de pipelines de carga de manifiestos: el `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck, por lo que sirve para validar herramientas de estandarización.
- Demostración educativa de políticas perpetuas: ejemplo mínimo de cómo se estructura una política de 61 observaciones y 14 acciones a 50 Hz en ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las únicas métricas presentes en la ficha son las distancias por semilla de los bouts: semilla 1 = 169,05825 cm, semilla 2 = 169,12675 cm, semilla 3 = 168,82380 cm, semilla 4 = 169,46831 cm y semilla 5 = 168,55786 cm. No hay tabla comparativa formal de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo pesa 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo hace poco probable que requiera GPU dedicada.
- Opciones de despliegue: daemon robotctl (`sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17n-169006`); ejecución con ONNX Runtime en CPU o GPU.
- Latencia y throughput estimados: la política opera a 50 Hz por requisito del robot; no se especifican latencias de inferencia medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17n-169006 | Política RL ONNX | 61 obs / 14 acciones @ 50 Hz | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r51-3ef4f085 | Política RL ONNX (modelo base) | no disponible | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v41 | Política RL ONNX | no disponible | no disponible | Hugging Face |

No se dispone de datos de parámetros, contexto o rendimiento numérico de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica explícitamente: "Simulation only, not for a real robot". No debe desplegarse en un microduck físico sin validación.
- Estado del entrenamiento: exportado desde un checkout con cambios sin confirmar; no es reproducible de forma determinista con el commit indicado.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Depende de la cadena de bouts de terceros (alinalabaz, jrubiosainz, GinDuck); el autor pide abrir una discusión si algún autor pone objeción.
- Ausencia de resultados de benchmarks formales; no se puede inferir su rendimiento frente a alternativas.
- Modelo altamente específico: no es un modelo de lenguaje y no tiene aplicaciones fuera del control del robot microduck.
- Algunos componentes son cintas de acciones fijas (no aprendidas de forma general), lo que limita su adaptabilidad a condiciones fuera de las simuladas.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17n-169006
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r51-3ef4f085
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
- Menciones en la ficha: alinalabaz/microduck-tug-rating-v41, alinalabaz/microduck-tug-rating-v25, jrubiosainz/microduck-tug-r50-81602baf, jrubiosainz/microduck-tug-r45-ae0ff665 y otros en Hugging Face.
