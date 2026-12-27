# DenRakEiw/microduck-git-pull-force-v17t-169007

## Resumen

`microduck-git-pull-force-v17t-169007` es una politica de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. No es un modelo de lenguaje: es una politica de aprendizaje por refuerzo (RL) exportada a ONNX que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, pensada para ejecutarse de forma indefinida ("perpetual") como una marcha cargada en una ranura de politica del demonio `robotctl`.

El modelo es un fine-tune declarado de `jrubiosainz/microduck-tug-r79-c0ff0158` y se presenta como un "remix" de varias politicas de la misma familia centrada en la tarea de Tug of War (tirar de una cuerda). El archivo contiene dos partes: una red de "copa" entrenada por el autor mediante self-play y promediado de checkpoints, y cinco "rating bouts" que son cintas de acciones fijas derivadas por búsqueda local iterativa entre varios autores (DenRakEiw, jrubiosainz, alinalabaz).

Es relevante dentro de esta familia por su puntuación declarada de 169,00706 cm en la tarea, y por ilustrar un patrón de desarrollo colaborativo con cadenas de derivación muy largas entre autores. El autor indica explícitamente que es solo una simulación y no debe usarse en un robot real. El repositorio ocupa 0,0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (arquitectura interna no disponible); fichero ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (politica de control; entrada de 61 dimensiones, salida de 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red. Lo que se conoce es la interfaz: observaciones de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con el normalizador de observaciones integrado en `policy.onnx` (se alimentan observaciones en bruto). El fichero combina una red de "copa" propia entrenada mediante self-play y promediado de checkpoints propios, y cinco cintas de acciones fijas ("rating bouts") obtenidas por búsqueda local sucesiva sobre bouts de modelos anteriores.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. No hay datos sobre número de pasos de entrenamiento, hiperparámetros, función de recompensa ni currículo. La cadena de derivación remite a politicas de jrubiosainz y alinalabaz, incluyendo `microduck-tug-r79-c0ff0158`, `microduck-tug-r49-0963c7b2`, `microduck-tug-rating-v41`, `v42`, `v43`, `v40`, `v38`, `v25` y `v20`, entre otras. El autor indica que no se reutiliza ninguna de las redes de esas entradas, solo sus cintas de acciones.

## Capacidades

- Control motor continuo a 50 Hz: transforma 61 observaciones en 14 acciones, pensado para ejecutarse de forma perpetua como marcha cargada.
- Generación de marchas ("gait") para el robot microduck, ejecutable con `robotctl policy load <slot> <repo>`.
- Normalización de observaciones integrada en el ONNX, por lo que la entrada es directamente la observación en bruto.
- Empaquetado en un único fichero ONNX más un `manifest.json` compatible con el schema 2 del policy manifest de microduck.
- Parte de "copa" generada por self-play y promediado de checkpoints propios para la tarea de Tug of War.
- Cinco bouts de valoración con cintas de acciones fijas, resultado de búsqueda local iterativa entre autores.
- No ofrece capacidad de texto, código, visión ni tool calling; no es un modelo multimodal ni de lenguaje.

## Casos de uso

- Evaluación comparativa de politicas en simulación: cargar la politica en el simulador del demonio microduck y medir la puntuación declarada (169,00706 cm) frente a otras entradas de la familia Tug.
- Referencia de marcha para brazos robóticos y prototipos sim bípedos: permite reproducir la marcha en un banco de pruebas simulado antes de diseñar un controller propio.
- Estudio de técnicas de self-play en control: usar la parte de copa como ejemplo de promedio de checkpoints y self-play aplicado a una tarea de tirar de una cuerda.
- Análisis de cadenas de derivación colaborativas: reconstruir la genealogía de bouts entre autores (jrubiosainz, alinalabaz, DenRakEiw) para estudiar cómo la búsqueda local encadenada mejora una métrica de 169 cm.
- Suite de regresión del demonio `robotctl`: validar que un `manifest.json` con schema 2 y `policy.onnx` carga y arranca a 50 Hz sin normalizador externo.
- Demo de pipeline ONNX en robótica: ejemplo mínimo de política ONNX con entrada de 61 dimensiones y salida de 14 acciones, útil como plantilla de exportación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica declarada es la puntuación de la tarea de Tug of War: 169,00706 cm, donde mayor es mejor. El autor aporta referencias de la cadena de derivación: 169,05842 cm para el seed 1 (partiendo del bout de `jrubiosainz/microduck-tug-r79-c0ff0158`), 169,12675 cm para el seed 2 (de `git-pull-force-v17c-169006`), 168,82380 cm para el seed 3 (el mismo de `alinalabaz/microduck-tug-rating-v25`), 169,46835 cm para el seed 4 (bout sin cambios de `jrubiosainz/microduck-tug-r79-c0ff0158`) y 168,55797 cm para el seed 5 (de `git-pull-force-v17r-169007`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del fichero y el número de parámetros no figuran en la información; el repositorio ocupa 0,0 GB).
- GPU recomendadas: no disponible. La política ONNX está pensada para inferencia a 50 Hz, potencialmente en CPU por su aparente tamaño reducido, pero no hay datos confirmados.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dada la cadena de derivación de modelos microduck pequeños, pero no está confirmado.
- Opciones de despliegue: `robotctl` (Pollen Robotics) con `policy.onnx` + `manifest.json`; el runtime ONNX estándar puede consumir el fichero, aunque no está documentado en la tarjeta.
- Latencia y throughput estimados: no disponible. Solo se conoce la frecuencia de control objetivo de 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento Tug | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17t-169007` | no disponible | 61 obs → 14 acciones @ 50 Hz | 169,00706 cm (sim) | no disponible | Hugging Face (0 descargas) |
| `jrubiosainz/microduck-tug-r79-c0ff0158` | no disponible | misma familia microduck | no disponible | no disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v43` | no disponible | misma familia microduck | 168,55795 cm (declarado en cadena) | no disponible | Hugging Face |
| `git-pull-force-v17r-169007` | no disponible | misma familia microduck | 168,55797 cm (declarado en cadena) | no disponible | Hugging Face |

Todas las entradas de la familia comparten la misma interfaz (observation 61-D, 14 acciones, 50 Hz) y se usan en la misma tarea; la diferencia principal son los bouts heredados y la puntuación resultante.

## Limitaciones y advertencias

- Simulación únicamente: el autor advierte explícitamente de que es "simulation only, not for a real robot". No debe cargarse en un microduck físico.
- Licencia no disponible: no hay claridad sobre uso comercial, redistribución ni condiciones de atribución.
- Repositorio sin descargas ni likes y de 0,0 GB: posible fichero vacío o mal empaquetado; verificar antes de usar.
- Entrenamiento exportado desde un checkout con cambios sin confirmar en el commit `6c0b5d452`, lo que compromete la reproducibilidad exacta.
- Derivación encadenada de bouts y redes de terceros (jrubiosainz, alinalabaz, GinDuck). El autor deja abierta la posibilidad de que algún autor objete; existe riesgo de reclamación de licencia o atribución.
- Arquitectura, número de parámetros, hiperparámetros y dataset no documentados: difícil de auditar.
- Solo disponible en formato ONNX; sin cuantizaciones ni versiones GGUF.
- Dependencia del demonio `robotctl` y del schema 2 del policy manifest; incompatible con runtimes que no sigan ese contrato.
- Riesgo de sobreajuste a la tarea Tug of War; no está pensado para tareas generales de locomoción.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17t-169007
- Modelo base: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Referencia de bouts: https://huggingface.co/jrubiosainz/microduck-tug-r79-c0ff0158, https://huggingface.co/alinalabaz/microduck-tug-rating-v43
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
