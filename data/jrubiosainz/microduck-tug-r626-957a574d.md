# jrubiosainz/microduck-tug-r626-957a574d

## Resumen
`jrubiosainz/microduck-tug-r626-957a574d` es una política de control para robótica simulada presentada como entrada en la competición Tug of War de la Microduck Arena, un espacio de simulación de MuJoCo. No es un modelo de lenguaje ni un controlador para un robot real: su único propósito es ejecutar la tarea de tire y afloje en el simulador y maximizar la distancia lograda en centímetros.

El autor, `jrubiosainz`, lo describe como un "remix" que parte de las mejores políticas publicadas por otros participantes. Se compara con varios modelos base de la comunidad, como `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66` y `DenRakEiw/microduck-git-pull-force-v17zm-169009`, y se declara un ajuste local sobre esos resultados. El modelo usa el formato ONNX y la librería `microduck`, y su pipeline es `robotics`.

La relevancia es limitada fuera de su contexto: es una entrada de competición con fines de simulación y estudio de estrategias de control. La ficha documenta sus resultados en la arena, su procedencia y las limitaciones de licencia de las fuentes combinadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red de política para control robótico simulado (detalles no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (según tags y evidencia de replay con ONNX Runtime) |

## Arquitectura y entrenamiento
La arquitectura exacta de la política no se detalla en la información disponible. El modelo se distribuye en ONNX y se ejecuta con ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 en Linux x86_64. El autor lo describe como una política de control para la tarea "Tug of War" de la Microduck Arena.

El proceso de construcción es un "search remix": cada combate de rating comienza desde la mejor política publicada para esa semilla y añade una búsqueda local del autor que modifica unas pocas acciones cerca del final del combate. Los cambios se reproducen con el código de la arena y solo se conservan si mejoran la puntuación. Las primeras 26 acciones de cada combate no se tocan. El resto de combates, incluidos los de copa, usan la red de `microduck-tug-cup8-a66-g66-centre`, que es un fine-tuning de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez construido sobre `DenRakEiw/microduck-songkran-duck-tug14`.

## Capacidades
- Control de política para la tarea simulada de Tug of War en la Microduck Arena.
- Ejecución reproducible en Linux x86_64 con MuJoCo 3.10.0 y ONNX Runtime 1.24.4.
- Resultados de rating en cinco semillas, con distancias entre 168.55830 cm y 169.71433 cm y una media de 169.179896 cm.
- Reproducibilidad verificada por el autor en dos procesos separados con los mismos cinco resultados y la misma traza.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni agentes.
- No soporta conversación ni razonamiento multi-paso fuera de la política de control.

## Casos de uso
- Evaluación de estrategias de control en simulación: sirve para comparar políticas de Tug of War en la Microduck Arena y medir mejoras en centímetros por semilla.
- Reproducción de experimentos: el archivo `x86-replay-receipt.json` y el hash SHA-256 de la política permiten verificar que la ejecución produce los mismos resultados en el entorno declarado.
- Estudio de búsqueda local sobre políticas: documenta un método de refinamiento de acciones finales que mejora ligeramente políticas base publicadas.
- Benchmark comunitario de políticas: se puede usar como referencia de una entrada de rating con media publicada y procedencia detallada de cada semilla.
- Investigación sobre ensembles o merges de políticas: su procedencia combina múltiples modelos base de `alinalabaz`, `DenRakEiw`, `rumezhak` y otros, lo que permite analizar el efecto de heredar políticas previas.
- Validación de pipelines de ONNX Runtime en robótica simulada: permite probar la carga y ejecución de una política en CPU/GPU con las versiones exactas de las dependencias documentadas.

## Benchmarks y rendimiento
El autor publica resultados de la tarea de Tug of War por semilla. No son benchmarks de lenguaje (MMLU, HumanEval, GSM8K), sino distancias en centímetros en la Microduck Arena.

| Semilla | Distancia (cm) | Política de partida | Mejora de la búsqueda (cm) |
|---|---:|---|---:|
| Seed 1 | 169.71433 | `alinalabaz/tug-rating-v88` (169.19082 cm) | 0.523502 |
| Seed 2 | 169.21842 | `alinalabaz/tug-rating-v66` (169.13251 cm) | 0.085908 |
| Seed 3 | 168.93792 | `alinalabaz/tug-rating-v88` (168.93774 cm) | 0.000179 |
| Seed 4 | 169.47052 | `DenRakEiw/git-pull-force-v17zm-169009` (169.46935 cm) | 0.001168 |
| Seed 5 | 168.55830 | `alinalabaz/tug-rating-v94` (168.55829 cm) | 0.000012 |
| Media | 169.179896 | — | — |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo se ejecuta con ONNX Runtime, por lo que el consumo debería ser reducido, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; el autor solo documenta ejecución en Linux x86_64 con ONNX Runtime 1.24.4, sin especificar GPU.
- Opciones de despliegue: ONNX Runtime 1.24.4 sobre MuJoCo 3.10.0 en Linux x86_64.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resultado en Tug of War | Licencia | Disponibilidad |
|---|---|---|---|---|
| `jrubiosainz/microduck-tug-r626-957a574d` | Política de control simulada | Media 169.179896 cm en 5 semillas | no disponible | Hugging Face, 0 descargas, 0 likes |
| `alinalabaz/microduck-tug-rating-v88` | Política de rating | 169.19082 cm (Seed 1) y 168.93774 cm (Seed 3) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v66` | Política de rating | 169.13251 cm (Seed 2) | no declarada | Hugging Face |
| `DenRakEiw/microduck-git-pull-force-v17zm-169009` | Política de control | 169.46935 cm (Seed 4) | no declarada | Hugging Face |
| `alinalabaz/microduck-tug-rating-v94` | Política de rating | 168.55829 cm (Seed 5) | no declarada | Hugging Face |

## Limitaciones y advertencias
- El modelo está destinado exclusivamente a simulación; el autor advierte expresamente de que no es un controlador para un robot real.
- Las licencias de los modelos base combinados no están declaradas en la mayoría de los casos; solo el trabajo de `alexhegit` es Apache-2.0 y su texto se incluye en `NOTICE`. El autor indica que no pidió permiso antes de publicar la entrada y que atenderá objeciones en la discusión del repositorio.
- La licencia del propio modelo no está disponible.
- El modelo no tiene utilidad fuera de la tarea de Tug of War en la Microduck Arena.
- Las mejoras de la búsqueda son muy pequeñas en varias semillas (0.000012 cm en Seed 5 y 0.000179 cm en Seed 3), por lo que la ganancia práctica frente a las políticas base es marginal en esos casos.
- No se publican datos de hardware, latencia ni consumo, lo que dificulta estimar requisitos de despliegue.
- Los resultados publicados son de ejecuciones en un entorno concreto (numpy 2.4.1, MuJoCo 3.10.0, ONNX Runtime 1.24.4) y pueden variar con otras versiones.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-r626-957a574d
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: `jrubiosainz/microduck-tug-cup8-a66-g66-centre` (no se proporciona URL)
- Fuentes destacadas citadas: `alinalabaz/microduck-tug-rating-v88`, `alinalabaz/microduck-tug-rating-v66`, `DenRakEiw/microduck-git-pull-force-v17zm-169009`, `alinalabaz/microduck-tug-rating-v94`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` (sin URL en la información disponible)
