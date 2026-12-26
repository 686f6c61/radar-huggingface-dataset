# DenRakEiw/microduck-git-pull-force-v17k-169006

## Resumen

`microduck-git-pull-force-v17k-169006` es una política de control (política perpetua de locomoción) para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw. El modelo resuelve la tarea "git pull force": ejecutar una marcha continua y estable que mantiene el robot tirando hacia atrás con una fuerza medida de 169,00695 cm en la simulación. Es un derivado por fine-tuning de `alinalabaz/microduck-tug-rating-v38`.

El artefacto es un archivo `policy.onnx` con dos componentes: una red de "cup" propia entrenada por self-play (la que disputa los combates de simulación) y cinco "rating bouts" fijos en forma de cintas de acciones (remix de bouts de los autores `alinalabaz`, `jrubiosainz` y `GinDuck`). El repositorio ocupa 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo experimental de publicación muy reciente (creado el 26 de diciembre de 2026).

Su relevancia es limitada fuera del ecosistema microduck: es un ejemplo de trabajo colaborativo de afinamiento iterativo de políticas RL de robots simulados, empaquetado según el esquema de manifiestos del daemon `robotctl`. El propio autor advierte que es solo para simulación y no para un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico, exportada a ONNX (estructura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje: observación de 61 dimensiones, 14 acciones, 50 Hz) |
| Tipos de cuantizacion | no disponible (formato ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 de manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

El modelo es una política perpetua para el robot microduck, con interfaz de 61 dimensiones de observación, 14 acciones discretas o continuas (no especificado) y frecuencia de control de 50 Hz. Se exporta como `policy.onnx`, con el normalizador de observaciones incluido en el grafo, de modo que la política consume observaciones en bruto.

El entrenamiento se realizó con aprendizaje por refuerzo en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452` (exportado desde un checkout con cambios sin confirmar). El componente de "cup network" se entrenó por self-play y se promedió a partir de checkpoints propios. Los cinco bouts de rating son cintas de acciones fijas derivadas de trabajos previos de `alinalabaz` y `jrubiosainz`: el seed 1 (169,05816 cm) proviene de `alinalabaz/microduck-tug-rating-v36`, el seed 2 (169,12675 cm) de `git-pull-force-v17c-169006`, el seed 3 (168,82380 cm) de `alinalabaz/microduck-tug-rating-v25`, el seed 4 (169,46830 cm) de `microduck-tug-rating-v36` (a su vez de `jrubiosainz/microduck-tug-r40-770a457e`) y el seed 5 (168,55776 cm) de `alinalabaz/microduck-tug-rating-v38`. No se utilizan las redes de esos modelos, solo sus cintas de acciones.

## Capacidades

- Control locomotor continuo del robot microduck a 50 Hz con 61 entradas de observación y 14 acciones.
- Comportamiento "perpetuo": la política sigue ejecutándose hasta que se le indique lo contrario, cargada en una ranura de política del robot.
- Política de tracción ("git pull force") que mantiene al robot tirando con una fuerza de 169,00695 cm en simulación.
- Ejecución de gaits y cintas de acciones fijas (rating bouts) para evaluar el rendimiento en combates de simulación tipo "tug of war".
- Integración con el daemon `robotctl` mediante `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17k-169006`.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento en varios pasos ni multilingüismo.

## Casos de uso

- Investigación en RL para robótica: usar la política como línea base reproducible para comparar estrategias de self-play en el entorno de simulación de microduck, gracias a los bouts y métricas registrados.
- Benchmark de políticas de tracción: emplear las cinco cintas de rating (semillas 1 a 5, con fuerzas entre 168,55776 y 169,46830 cm) como referencia para evaluar políticas propias con el mismo protocolo.
- Validación de herramientas `robotctl` y del esquema 2 de manifiestos de política: el repositorio incluye `manifest.json` para probar la carga, descarga y ejecución de políticas en el daemon.
- Estudio de cadenas de mejora colaborativa: analizar el linaje de fine-tuning y remix entre `alinalabaz`, `jrubiosainz`, `GinDuck` y DenRakEiw como caso de estudio de refinamiento iterativo de políticas.
- Docencia y demostraciones de simulación: mostrar en un aula o demo el funcionamiento de una política perpetua de locomoción en el simulador de microduck, siempre que no se ejecute en robot físico.
- Reproducción de entrenamientos: reutilizar el repositorio `pollen-robotics/microduck_rl` y la rama/commit indicados para reproducir o extender la política de cup network entrenada por self-play.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un modelo de lenguaje. La única métrica reportada por el autor es la fuerza de tracción del modelo en simulación: 169,00695 cm. Los bouts de rating individuales reportados son:

| Semilla | Fuerza (cm) | Origen |
|---|---|---|
| 1 | 169,05816 | `alinalabaz/microduck-tug-rating-v36` |
| 2 | 169,12675 | `git-pull-force-v17c-169006` |
| 3 | 168,82380 | Igual que en `alinalabaz/microduck-tug-rating-v25` |
| 4 | 169,46830 | Mejorado por búsqueda local desde `alinalabaz/microduck-tug-rating-v36` (169,46828 cm) |
| 5 | 168,55776 | `alinalabaz/microduck-tug-rating-v38` |

## Requisitos de hardware

- El modelo es un archivo ONNX de política de control con acciones y observaciones de baja dimensión (61 y 14 respectivamente), por lo que la inferencia es ligera; el tamaño exacto del archivo no está disponible porque el repositorio ocupa 0,0 GB.
- GPU recomendadas: no disponible; al ser una política ONNX de control a 50 Hz, debería ejecutarse en CPU y en GPUs de consumo sin requisitos especiales.
- Cabe en cualquier GPU de consumo; también en CPU. No se especifican VRAM ni memoria necesaria.
- Opciones de despliegue: daemon `robotctl` (`sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17k-169006`), o runtime ONNX. El autor indica que el normalizador está integrado en `policy.onnx` y que se deben alimentar observaciones en bruto.
- Latencia y throughput: no disponibles. La frecuencia de control esperada es 50 Hz, pero no se publican mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Tipo | Fuerza reportada | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `microduck-git-pull-force-v17k-169006` (este) | Política ONNX microduck | 169,00695 cm | Modelo analizado | no disponible |
| `alinalabaz/microduck-tug-rating-v38` | Política microduck | 168,55776 cm (semilla 5) | Modelo base del fine-tuning; su bout se reutiliza sin cambios | no disponible |
| `alinalabaz/microduck-tug-rating-v36` | Política microduck | 169,46828 cm (semilla 4 de origen) | Fuente de las semillas 1 y 4 | no disponible |
| `alinalabaz/microduck-tug-rating-v25` | Política microduck | 168,82380 cm (semilla 3) | Fuente de la semilla 3 | no disponible |

No se dispone de otros modelos comparables fuera del linaje de microduck tug-rating.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only, not for a real robot". No debe desplegarse en un robot microduck físico.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso productivo.
- El modelo se exportó desde un checkout con cambios sin confirmar (rama `denrakeiw-070`, commit `6c0b5d452`), por lo que la reproducibilidad exacta no está garantizada.
- El modelo reutiliza cintas de acciones de otros autores (`alinalabaz`, `jrubiosainz`, `GinDuck`); el autor pide abrir una discusión si algún autor objeta, lo que introduce riesgo legal y de atribución.
- No hay datos de idiomas ni benchmarks estándar; no es un modelo de lenguaje y no sirve para tareas de texto, visión ni razonamiento.
- El repositorio ocupa 0,0 GB y tiene 0 descargas: es un artefacto recién publicado y sin validación externa.
- Riesgo de alucinación no aplica; el riesgo principal es de comportamiento en simulación no transferible a la realidad y de dependencia de versiones concretas del simulador y del daemon `robotctl`.
- No se especifican sesgos conocidos ni limitaciones de contexto (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17k-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v38
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: https://github.com/pollen-robotics/microduck_rl (rama `denrakeiw-070`, commit `6c0b5d452`)
- Manifiesto de políticas (documentación del daemon): `docs/policy-manifest.md` en el repositorio del daemon
- Modelos referenciados en el linaje: `alinalabaz/microduck-tug-rating-v20` a `v37`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-r30-1c749083`, `jrubiosainz/microduck-tug-r31-42efc183`, `jrubiosainz/microduck-tug-r32-ee4ff315`, `jrubiosainz/microduck-tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`
