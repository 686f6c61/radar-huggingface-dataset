# DenRakEiw/microduck-git-pull-force-rating-v2-169002

## Resumen

`DenRakEiw/microduck-git-pull-force-rating-v2-169002` es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: se trata de un fichero `policy.onnx` que define una marcha (gait) perpetua entrenada mediante reinforcement learning para el entorno de simulación de tugs of force, con 61 dimensiones de observación, 14 acciones y frecuencia de control de 50 Hz.

El modelo es un remix de `alinalabaz/microduck-tug-rating-v11`, que a su vez se apoya en los trabajos de `jrubiosainz` y GinDuck. El autor ha aplicado una búsqueda local sobre cinco "rating bouts" fijos (películas de acción predefinidas), con ganancias marginales de hasta unas milésimas de centímetro por bout. La evaluación se reduce a la puntuación obtenida en esos cinco bouts, con valores entre 168,55 y 169,46 cm.

Su relevancia es muy limitada y de nicho: no aporta arquitectura, licencia ni idiomas declarados y el repositorio está vacío (0,0 GB), por lo que no hay pesos descargables. Además, el propio autor advierte explícitamente de que es un modelo de simulación y no está pensado para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning exportada a ONNX (arquitectura de red no especificada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (entrada de 61-D de observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con manifiesto `manifest.json` schema 2 |

## Arquitectura y entrenamiento

La política actúa como un controlador de marcha perpetua para microduck: recibe observaciones brutas de 61 dimensiones en cada paso a 50 Hz y emite 14 acciones. El normalizador de observaciones está integrado en el propio `policy.onnx`, por lo que se alimentan observaciones crudas sin preprocesado externo. Se carga en una ranura de política del demonio del robot (`robotctl policy load`).

El entrenamiento se realizó con el repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, aunque el propio autor indica que el export se generó desde un checkout con cambios sin confirmar. Se trata de un fine-tuning sobre `alinalabaz/microduck-tug-rating-v11` en el que las cinco películas de rating se hereda de las entradas registradas por `alinalabaz` (microduck-tug-rating-v11 y posteriores), construidas estas sobre los trabajos de `jrubiosainz` (microduck-tug-cup7-rocm-2c9884b2 y -5a2c67fd) y con bouts equivalentes en el modelo de GinDuck. Sobre esos cinco bouts se aplicó una búsqueda local propia, con mejoras de como mucho unas milésimas de centímetro por bout. En el resto de bouts se usa sin cambios la red de `DenRakEiw/microduck-songkran-duck-tug15`.

## Capacidades

- Control locomotor de marcha perpetua para el robot microduck en simulación.
- Política de sailor adaptada a la tarea de tirar de fuerza (tug of force) en el entorno de rating.
- Integración directa con el demonio del robot mediante `robotctl policy load`.
- Normalización de observaciones integrada en el fichero ONNX.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingües ni de vision o audio.
- No dispone de modo de razonamiento (thinking) ni de decodificación especulativa.

## Casos de uso

- Experimentos de investigación sobre entrenamiento de políticas de locomoción en simulación: permite cargar rápidamente una marcha concreta y comparar su puntuación en cinco bouts estandarizados frente a otras entradas del ecosistema microduck.
- Evaluación comparativa de algoritmos de RL: las cinco películas de acción fijas ofrecen una referencia reproducible para medir ganancias marginales sobre `alinalabaz/microduck-tug-rating-v11` y sus ancestros.
- Reproducción de resultados en entornos de laboratorio: al fijar los bouts y la arquera heredada, sirve para verificar que un pipeline de export a ONNX produce las mismas puntuaciones (168,55 a 169,46 cm).
- Pruebas de integración del demonio del robot: se puede usar para validar el flujo `robotctl policy load <slot> DenRakEiw/...` y el esquema 2 del `manifest.json`.
- Base para remixes posteriores: al documentar el linaje (alinalabaz, jrubiosainz, GinDuck, DenRakEiw) y las mejoras marginales, sirve como ponto de partida para búsquedas locales adicionales.
- Validación de pipelines de exportación ONNX para políticas de control de 50 Hz con 61-D de entrada y 14 de salida, por ejemplo en pruebas de latencia del bucle de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. La unica métrica objetiva son las puntuaciones de los cinco bouts de rating declarados por el autor:

| Bout | Puntuacion (cm) |
|---|---|
| 1 | 169.04791 |
| 2 | 169.12543 |
| 3 | 168.81927 |
| 4 | 169.46362 |
| 5 | 168.55458 |

No hay comparación numérica con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo ocupa 0,0 GB y no se han publicado pesos descargables.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinada; el modelo es una política de control de pequeña dimensión (61 entradas, 14 salidas), típica de incluso CPU.
- Opciones de despliegue: demonio del robot microduck mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-rating-v2-169002`; ejecución ONNX estándar.
- Latencia y throughput estimados: no disponibles. La frecuencia de operación declarada es de 50 Hz.
- Rozwiazanie en eslabón: el AUTHOR indica que es "simulation only, not for a real robot", por lo que no se recomienda su despliegue en hardware físico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / E/S | Rating (bouts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-rating-v2-169002 | no disponible | 61-D obs / 14 acciones, 50 Hz | 168,55-169,46 cm (5 bouts) | no disponible | repo 0,0 GB, 0 descargas |
| alinalabaz/microduck-tug-rating-v11 | no disponible | mismo entorno microduck | base para este modelo; valores exactos no disponibles | no disponible | en Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug15 | no disponible | mismo entorno microduck | red usada sin cambios en bouts no rating | no disponible | en Hugging Face |

No hay datos de parametros, licencia ni benchmarks comparables disponibles para los modelos de referencia en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es "simulation only, not for a real robot"; no debe usarse en hardware físico.
- Repositorio vacío (0,0 GB) y 0 descargas: no hay pesos descargables ni verificación independiente de que el ONNX citado exista.
- Licencia no disponible, lo que impide determinar su uso comercial o redistribución.
- Export generado desde un checkout con cambios sin confirmar (commit `6c0b5d452`, rama `denrakeiw-070`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Las mejoras sobre el modelo base son marginales (unas milésimas de centímetro por bout), por lo que la diferencia funcional frente a `alinalabaz/microduck-tug-rating-v11` es muy pequeña y difícil de medir.
- En bouts distintos de los cinco ratings se usa sin cambios la red de `DenRakEiw/microduck-songkran-duck-tug15`, de modo que el modelo no añade capacidades fuera de esos casos.
- Sesgos conocidos: no disponibles. Riesgo de alucinación: no aplica (no es un modelo generativo de lenguaje).
- El autor pide abrir una discussion si algún autor de los modelos base objeta el remix, lo que deja la situación de atribución abierta.

## Enlaces

- [Hugging Face: DenRakEiw/microduck-git-pull-force-rating-v2-169002](https://huggingface.co/DenRakEiw/microduck-git-pull-force-rating-v2-169002)
- [Modelo base: alinalabaz/microduck-tug-rating-v11](https://huggingface.co/alinalabaz/microduck-tug-rating-v11)
- [Repo microduck (Pollen Robotics)](https://github.com/pollen-robotics/microduck)
- Repo de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (sin URL directa disponible)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repo del daemon (sin URL directa disponible)
