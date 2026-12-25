# DenRakEiw/microduck-git-pull-force-v17-169005

## Resumen

`microduck-git-pull-force-v17-169005` es una política de control para el robot bípedo de bajo coste microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: se trata de un modelo de aprendizaje por refuerzo exportado a ONNX que genera una marcha perpetua a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones de control articular. El pipeline declarado en Hugging Face es `robotics` y la librería asociada es `microduck`.

El modelo es un fine-tuning de `alinalabaz/microduck-tug-rating-v20` y se presenta como un "remix" de ese trabajo: combina una red de política propia entrenada por self-play (la "cup network", que disputa todos los combates de copa) con cinco "rating bouts" implementados como cintas de acciones fijas, cuatro de ellas idénticas a las del modelo base y una (seed 1) mejorada mediante búsqueda local. El nombre del repositorio y la puntuación asociada (169,00473 cm) hacen referencia a la distancia obtenida en el juego de "tirar de la cuerda" (tug of war) que se usa como benchmark en esta familia de políticas.

Su relevancia es acotada pero clara dentro del ecosistema microduck: muestra cómo se encadenan fine-tunings comunitarios sobre políticas de RL para robótica de bajo coste, con un formato de despliegue estandarizado (`policy.onnx` + `manifest.json` según el esquema 2 del manifiesto de políticas del daemon) y un comando de carga directo en el robot. El autor advierte explícitamente de que es una simulación y no está pensada para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal para control robótico); topología interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 61 dimensiones por paso a 50 Hz |
| Tipos de cuantizacion | No disponible (exportado en ONNX; el normalizador de observaciones está integrado en el fichero) |
| Idiomas soportados | No aplica (modelo de control robótico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

El modelo es una política de control para el robot microduck: recibe observaciones de 61 dimensiones y emite 14 acciones a una frecuencia de 50 Hz, con comportamiento perpetuo (la marcha continúa hasta que se le indique lo contrario). El fichero `policy.onnx` incorpora el normalizador de observaciones, de modo que la política consume observaciones en bruto sin preprocesado externo por parte del usuario.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, y el autor indica que la exportación se hizo desde un checkout con cambios sin confirmar. La parte de política (la "cup network") se entrenó por self-play y se promedió a partir de checkpoints propios. La parte de evaluación ("rating bouts") son cintas de acciones fijas: los seeds 2, 3, 4 y 5 (169,12583 cm; 168,82313 cm; 169,46390 cm; 168,55677 cm) coinciden con los de `alinalabaz/microduck-tug-rating-v20`, mientras que el seed 1 (169,05403 cm) parte de la cinta de esa entrada (169,05335 cm) y se mejoró con búsqueda local. El autor atribuye el linaje de las cintas a trabajos previos de alinalabaz, jrubiosainz y GinDuck.

## Capacidades

- Generación de una marcha perpetua para el robot microduck a 50 Hz a partir de observaciones de 61 dimensiones.
- Control articular con 14 acciones de salida.
- Comportamiento de "tug of war" (tirar de la cuerda) evaluado mediante cintas de acciones fijas y puntuaciones en centímetros.
- Normalización de observaciones integrada en el modelo ONNX, sin necesidad de pipeline de preprocesado adicional.
- Carga directa en el robot mediante el comando `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17-169005`.
- Compatibilidad con el esquema 2 del manifiesto de políticas de microduck (`manifest.json`).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso: no es un modelo de propósito general.

## Casos de uso

- Despliegue de una marcha perpetua en el robot microduck: la política se carga en un slot mediante `robotctl policy load` y el robot ejecuta la marcha de forma continua a 50 Hz, lo que permite probar de forma rápida variantes de locomoción sin reentrenar desde cero.
- Evaluación comparativa de políticas en el benchmark de tug of war: las cinco cintas de rating fijas permiten reproducir y comparar puntuaciones (en cm) frente a `alinalabaz/microduck-tug-rating-v20`, útil para validar si un fine-tuning mejora o degrada el rendimiento.
- Investigación en aprendizaje por refuerzo con self-play: el modelo sirve como punto de partida documentado (con rama y commit del repo `pollen-robotics/microduck_rl`) para reproducir o extender el entrenamiento de la cup network.
- Integración en el daemon de microduck: al seguir el esquema 2 del manifiesto de políticas, el modelo se puede instalar y gestionar con las mismas herramientas que el resto de políticas del ecosistema, lo que facilita pipelines de prueba automatizados en simulación.
- Experimentación educativa con robótica de bajo coste: el flujo completo (entrenar en `microduck_rl`, exportar a ONNX, cargar en el robot) es un ejemplo reproducible de RL aplicado a robótica para docencia y talleres.
- Pruebas de regresión de locomoción en simulación: dado que el autor indica que es solo simulación, el modelo es adecuado para validar cambios en el entorno simulado o en el pipeline de observaciones antes de transferir cualquier política a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos numéricos son las puntuaciones de los cinco rating bouts del tug of war, expresadas en centímetros:

| Bout (seed) | Puntuación (cm) | Origen |
|---|---|---|
| 1 | 169,05403 | Cinta de `alinalabaz/microduck-tug-rating-v20` (169,05335 cm) mejorada por búsqueda local |
| 2 | 169,12583 | Idéntica a `alinalabaz/microduck-tug-rating-v20` |
| 3 | 168,82313 | Idéntica a `alinalabaz/microduck-tug-rating-v20` |
| 4 | 169,46390 | Idéntica a `alinalabaz/microduck-tug-rating-v20` |
| 5 | 168,55677 | Idéntica a `alinalabaz/microduck-tug-rating-v20` |
| Global (nombre del repo) | 169,00473 | Puntuación agregada indicada en el nombre del modelo |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según Hugging Face y el modelo es un ONNX de política de control con 61 entradas y 14 salidas, por lo que el tamaño real es muy reducido; no se publica el número de parámetros ni el tamaño exacto del fichero.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (inferencia a 50 Hz con observaciones de 61 dimensiones), es previsible que pueda ejecutarse en CPU, pero no hay datos publicados que lo confirmen.
- Cabe en GPU de consumo: no disponible de forma explícita; el tamaño del repositorio (0,0 GB) sugiere que sí, pero no se especifica.
- Opciones de despliegue: el flujo oficial es el daemon de microduck con `robotctl policy load`; el formato ONNX permite inferencia con ONNX Runtime, aunque no se documentan otras opciones de despliegue (vLLM, llama.cpp, Ollama o TGI no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el único dato de temporización es la frecuencia de control de 50 Hz del robot.

## Comparativa con modelos similares

| Modelo | Tipo | Relación | Puntuación tug of war | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17-169005` | Política RL para microduck (ONNX) | Fine-tuning de `alinalabaz/microduck-tug-rating-v20` | 169,00473 cm (agregada); bouts entre 168,55677 y 169,46390 cm | No disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v20` | Política RL para microduck | Modelo base | Bouts 2-5 idénticos; seed 1 en 169,05335 cm | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política RL para microduck | Linaje compartido de cintas | No disponible | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd` | Política RL para microduck | Linaje compartido de cintas | No disponible | No disponible | Hugging Face |

No se dispone de datos de parámetros, contexto ni licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor indica explícitamente que el modelo es solo para simulación y no está pensado para un robot real; usarlo en hardware físico puede provocar comportamientos no validados.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido, lo que es un riesgo para cualquier despliegue en producción.
- El modelo es un remix de trabajos de terceros (alinalabaz, jrubiosainz, GinDuck); el autor pide que cualquier autor que se oponga abra una discusión, lo que implica que la cadena de atribución y permisos no está cerrada.
- La exportación se realizó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), por lo que la reproducibilidad exacta del entrenamiento no está garantizada.
- Cuatro de las cinco cintas de rating son idénticas a las del modelo base; la mejora atribuible a este fine-tuning se limita al seed 1 y a la cup network, por lo que la ganancia frente al modelo base es marginal en la puntuación agregada.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; no aplica.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No se documentan requisitos de hardware ni latencias, lo que dificulta planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17-169005
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v20
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; no se proporciona URL directa en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
- Modelos citados en el linaje: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
