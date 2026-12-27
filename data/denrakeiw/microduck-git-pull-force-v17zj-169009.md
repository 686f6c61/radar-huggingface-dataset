# DenRakEiw/microduck-git-pull-force-v17zj-169009

## Resumen
`DenRakEiw/microduck-git-pull-force-v17zj-169009` es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. Se distribuye como un fichero ONNX que contiene dos componentes: una red de "Cup" (Tug of War) entrenada por self-play y cinco "rating bouts" fijas (tiras de acciones) obtenidas por búsqueda local iterativa sobre políticas de terceros (alinalabaz, jrubiosainz y el propio autor).

El modelo resuelve el problema de generar una marcha perpetua (bucle infinito hasta que se le indique lo contrario) para microduck, con una observación de 61 dimensiones y 14 acciones a 50 Hz. Es relevante en el ecosistema microduck por su proceso de construcción acumulativo: cada versión parte de la política de otro autor y la mejora marginalmente, lo que documenta una cadena de linaje de políticas y resultados en centímetros (de 169.06990 cm a 169.07018 cm en el mejor bout).

No dispone de descargas ni likes, el repositorio pesa 0.0 GB y la model card advierte explícitamente: "Simulation only, not for a real robot".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico, exportada a ONNX (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (exportación ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del policy manifest de microduck) |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de la red neuronal. Se sabe que el fichero contiene dos componentes: (1) una red "Cup" propia (Tug of War) entrenada mediante self-play y promediada a partir de checkpoints propios, que juega todos los combates de copa; y (2) cinco "rating bouts" que son tiras de acciones fijas, remezcladas a partir de políticas de alinalabaz, jrubiosainz y versiones anteriores del propio autor.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin confirmar. La política es "perpetua": se ejecuta hasta que se le indique lo contrario, funcionando como una marcha cargada en un slot de política. El normalizador de observaciones está integrado en `policy.onnx`, por lo que se alimentan observaciones en bruto. El proceso de mejora de los bouts es búsqueda local iterativa encadenada sobre políticas previas de otros autores, con métricas de distancia en centímetros por seed (por ejemplo, seed 1 de 169.06990 cm a 169.07018 cm).

## Capacidades
- Control locomotor perpetuo para el robot microduck (observación de 61 dimensiones, 14 acciones, 50 Hz).
- Ejecución de "Cup network" entrenada por self-play para combates de Tug of War.
- Reproducción de cinco "rating bouts" fijas (tiras de acciones) con métricas de distancia documentadas por seed.
- Integración con el daemon de microduck mediante `robotctl policy load <slot> ...`.
- Normalización de observaciones integrada en el ONNX (no requiere preprocesado externo).
- Uso en simulación (no validado para robot real, según la model card).
- No soporta tool calling, agentes, razonamiento multi-paso, multilingüismo ni capacidades de visión/audio (no es un modelo de propósito general).

## Casos de uso
- Evaluación de políticas de locomoción en simulación: cargar la política en el simulador de microduck para medir distancias en los cinco seeds de rating (168.55801 cm a 169.46933 cm) y comparar con versiones previas del linaje.
- Investigación en RL por self-play: usar la red Cup como referencia para estudiar dinámicas de Tug of War y el efecto del promediado de checkpoints.
- Reproducción de linajes de políticas: seguir la cadena documentada (v17za, v17zh, v17m, v17v, v17i, tug-rating-v41 a v51, etc.) para analizar mejoras incrementales por búsqueda local.
- Benchmarking de pipelines de exportación ONNX para robótica: el manifest schema 2 y el `robotctl` permiten validar el flujo de carga de políticas en daemon.
- Comparación de estrategias de mejora (self-play vs búsqueda local): el fichero combina ambos enfoques y sirve para diseñar experimentos controlados en simulación.
- Docencia y prototipado en RL robótico: ejemplo compacto de política perpetua con observación de 61 dimensiones y 14 acciones a 50 Hz, con instrucciones de carga reproducibles.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta distancias en centímetros por seed para los rating bouts: seed 1 (169.07018 cm), seed 2 (169.12692 cm), seed 3 (168.82381 cm), seed 4 (169.46933 cm) y seed 5 (168.55801 cm). No se proporcionan métricas de velocidad, éxito de tarea ni comparativas numéricas contra otros modelos en formato de tabla.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el tamaño del fichero ONNX no se indica; el repo pesa 0.0 GB, lo que sugiere un modelo muy pequeño).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible por falta de datos de tamaño; probablemente ejecutable en CPU o GPU integrada dado el tamaño aparente del artefacto.
- Opciones de despliegue: `policy.onnx` con el daemon de microduck vía `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zj-169009`; ejecución en el entorno de simulación de microduck (pollen-robotics/microduck_rl).
- Latencia y throughput: no disponibles (se especifica frecuencia de control de 50 Hz como requisito de la tarea, no como medición del modelo).

## Comparativa con modelos similares

| Modelo | Tipo | Metrica documentada | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zj-169009 | Política microduck (ONNX) | 169.07018 cm (seed 1) | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v51 | Política microduck | 169.06990 cm (fuente del seed 1) | no disponible | Hugging Face |
| DenRakEiw/microduck-git-pull-force-v17zh-169009 | Política microduck | 169.06943 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r164-9ed1f945 | Política microduck | 169.06707 cm | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-rating-v49 | Política microduck | 169.46931 cm (seed 4) | no disponible | Hugging Face |

No se dispone de comparativa de parámetros, contexto ni licencia para estos modelos, ya que las model cards de referencia no aportan esos datos en la información disponible.

## Limitaciones y advertencias
- La model card advierte explícitamente que es "Simulation only, not for a real robot": no debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni las condiciones de redistribución.
- El modelo está construido como remezcla de políticas de terceros (alinalabaz, jrubiosainz, GinDuck); la model card pide abrir una discusión si algún autor objeta, lo que introduce un riesgo legal/de atribución.
- Exportado desde un checkout del repositorio `microduck_rl` con cambios sin confirmar (commit `6c0b5d452`), lo que reduce la reproducibilidad exacta del entrenamiento.
- Cadena de linaje compleja y difícil de auditar: hay decenas de versiones encadenadas con mejoras marginales (diferencias de centésimas de centímetro en varios casos), lo que limita la señal de mejora real.
- No es un modelo de lenguaje: no tiene capacidades de texto, código, visión, tool calling ni multilingüismo.
- Sin descargas ni likes y sin resultados de benchmarks públicos más allá de las distancias por seed; no hay evidencia externa de rendimiento.
- Riesgo de sobreajuste a las condiciones de simulación y a los cinco bouts de rating documentados.

## Enlaces
- Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zj-169009
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v51
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; URL no disponible en la información proporcionada)
- Políticas de referencia mencionadas: `alinalabaz/microduck-tug-rating-v45`, `v47`, `v49`, `v51`; `jrubiosainz/microduck-tug-r49-0963c7b2`, `r79-c0ff0158`, `r121-e6a4763f`, `r134-d7d8e28d`, `r164-9ed1f945`, `r169-7bcb0965` (URLs no proporcionadas en la ficha)
- Documentación del policy manifest: `docs/policy-manifest.md` en el repositorio del daemon (URL no disponible)
