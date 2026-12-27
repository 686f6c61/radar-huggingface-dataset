# DenRakEiw/microduck-git-pull-force-v17q-169007

## Resumen

`DenRakEiw/microduck-git-pull-force-v17q-169007` es una política de control entrenada mediante aprendizaje por refuerzo para el robot microduck de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política perpetua que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, exportada en formato ONNX y pensada para cargarse en un slot de política del daemon `robotctl`. Lo publica el usuario DenRakEiw como un finetune derivado de `jrubiosainz/microduck-tug-r61-12fafc8c`.

La model card describe el artefacto como una mezcla ("remix") de dos componentes en un mismo archivo: una red de "cup" propia, entrenada por self-play y promediada a partir de checkpoints propios, que juega todos los asaltos de copa; y cinco asaltos de rating implementados como cintas de acciones fijas procedentes de búsquedas y refinamientos iterativos de varios autores (jrubiosainz, alinalabaz, GinDuck y el propio DenRakEiw). El identificador del modelo y las distancias asociadas se expresan en centímetros (por ejemplo, 169,00702 cm como marca de la entrada).

Su relevancia es limitada pero concreta: documenta un caso extremo de entrenamiento colaborativo por iteración entre autores sobre una tarea de robótica simulada (Tug of War), con una cadena de ascendencia larga y trazable. El autor advierte explícitamente de que es solo simulación y no debe ejecutarse en un robot real. El repositorio ocupa 0,0 GB, no tiene descargas ni likes, y la licencia no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de política; detalles de capas no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (política perpetua; observación de 61 dimensiones por paso, sin ventana de contexto) |
| Tipos de cuantizacion | No disponible; exportación ONNX (`policy.onnx`) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck |

Otros datos disponibles: entrada de 61-D, salida de 14 acciones, frecuencia de control de 50 Hz, pipeline `robotics`, librería `microduck`, modelo base `jrubiosainz/microduck-tug-r61-12fafc8c` con relación `finetune`.

## Arquitectura y entrenamiento

La ficha pública no detalla la arquitectura interna de la red más allá de su interfaz: 61 observaciones de entrada que producen 14 acciones a 50 Hz, con normalizador de observaciones incrustado en `policy.onnx` (se deben alimentar observaciones sin procesar). El modelo se describe como una política perpetua: ejecuta una marcha ("gait") hasta que se le indique lo contrario, cargada en un slot de política.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde una copia de trabajo con cambios sin confirmar. La red de copa se entrenó por self-play y se promedió a partir de checkpoints propios. En paralelo, cinco asaltos de rating son cintas de acciones fijas obtenidas por búsquedas encadenadas entre autores: la semilla 1 (169,05832 cm) es el asalto de `jrubiosainz/microduck-tug-r61-12fafc8c` sin cambios; la semilla 4 (169,46833 cm) procede de `jrubiosainz/microduck-tug-r56-c24e33d8`; la semilla 5 (168,55789 cm) parte de `alinalabaz/microduck-tug-rating-v42` (168,55788 cm) y de una búsqueda local propia; la semilla 2 (169,12675 cm) procede de `git-pull-force-v17c-169006`; la semilla 3 (168,82380 cm) es idéntica a la de `alinalabaz/microduck-tug-rating-v25`. La cadena de ascendencia incluye numerosas entradas previas de jrubiosainz, alinalabaz y GinDuck, cuyas redes no se reutilizan.

## Capacidades

- Control robótico simulado de tipo Tug of War: marcha perpetua a 50 Hz con observación de 61 dimensiones y 14 acciones.
- Ejecución de cintas de acciones fijas (cinco asaltos de rating) además de la red de política entrenada por self-play.
- Integración directa con el daemon `robotctl` mediante el comando de carga de política en un slot.
- Normalización de observaciones incluida en el ONNX, sin preprocesado externo.
- Reproducibilidad parcial: manifest conforme al esquema 2 y trazabilidad de la cadena de finetunes.
- Sin capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Evaluación de políticas en simulación de microduck: cargar el modelo en un entorno simulado con `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17q-169007` y medir la distancia alcanzada en Tug of War frente a las entradas de la cadena de ascendencia.
- Reproducción de experimentos de self-play: usar la rama `denrakeiw-070` del repositorio `pollen-robotics/microduck_rl` en el commit `6c0b5d452` para regenerar o ampliar el entrenamiento de la red de copa.
- Análisis de cadenas de finetune colaborativo: estudiar cómo búsquedas locales sucesivas de varios autores (jrubiosainz, alinalabaz, DenRakEiw) mejoran la distancia en centímetros desde 168,55780 cm hasta 169,05832 cm y más allá.
- Referencia en investigación sobre políticas perpetuas: el modelo documenta el patrón de "gait como política" cargada en slots y receptora directa de observaciones sin normalizar.
- Integración en pipelines de evaluación automatizada del daemon: el manifest conforme al esquema 2 permite que herramientas de `robotctl` consulten metadatos y carguen el ONNX sin adaptadores personalizados.
- Docencia y divulgación sobre experimentación en RL para robótica: la cadena de ascendencia explícita sirve como estudio de caso de iteración, atribución de créditos y remezcla de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos valores numéricos de rendimiento que aparecen en la model card son distancias en centímetros asociadas a las semillas: 169,05832 cm (semilla 1), 169,12675 cm (semilla 2), 168,82380 cm (semilla 3), 169,46833 cm (semilla 4) y 168,55789 cm (semilla 5). No hay tablas comparativas ni protocolos de medición publicados.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio es de 0,0 GB y no se publica el número de parámetros; el ONNX está diseñado para una interfaz de 61 entradas y 14 salidas, lo que sugiere un modelo pequeño, pero no hay cifras confirmadas.
- GPU recomendadas: no disponibles. Al ejecutarse como política de control a 50 Hz, la inferencia requiere baja latencia; puede correr en CPU o en GPU de consumidor, aunque no se especifican modelos concretos.
- Cabe en GPU de consumidor: no confirmado por el autor.
- Opciones de despliegue: daemon `robotctl` de microduck (comando `sudo robotctl policy load <slot> ...`), con `policy.onnx` y `manifest.json`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: no disponibles. La frecuencia de control objetivo es de 50 Hz (paso de 20 ms), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Base | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `DenRakEiw/microduck-git-pull-force-v17q-169007` | Política ONNX (microduck) | 61-D / 14 acciones a 50 Hz | `jrubiosainz/microduck-tug-r61-12fafc8c` | No disponible | Hugging Face, 0 descargas, 0 likes |
| `jrubiosainz/microduck-tug-r61-12fafc8c` | Política (microduck) | No disponible | No disponible | No disponible | Hugging Face |
| `alinalabaz/microduck-tug-rating-v42` | Política (microduck) | No disponible | No disponible | No disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r56-c24e33d8` | Política (microduck) | No disponible | No disponible | No disponible | Hugging Face |

Comparación de rendimiento no disponible: las distancias citadas (168,55789–169,46833 cm) se mencionan sin datos comparativos de los modelos alternativos.

## Limitaciones y advertencias

- El autor advierte explícitamente: "Simulation only, not for a real robot". No debe cargarse en un robot físico.
- Licencia no disponible: no se puede asumir viabilidad de uso comercial ni de redistribución derivada sin contacto con el autor.
- El modelo es un remix: reutiliza asaltos de otros autores (jrubiosainz, alinalabaz, GinDuck) y el propio autor invita a estos a abrir una discusión si tienen objeciones, lo que indica que la atribución y las condiciones de reutilización no están cerradas.
- Exportado desde una copia de trabajo con cambios sin confirmar, lo que debilita la reproducibilidad exacta del entrenamiento.
- Repositorio de 0,0 GB, sin descargas ni likes, y creado el mismo día de su publicación: no hay evidencia de uso ni de validación por terceros.
- No hay documentación de parámetros, arquitectura ni cuantizaciones; el único artefacto que se describe es `policy.onnx` y el manifest.
- Sin sesgo, alucinación ni multilingüismo aplicables, pero tampoco hay métricas de robustez fuera de la tarea simulada de Tug of War.
- Las cinco cintas de rating fijas introducen comportamiento memorizado (open-loop parcial) junto a la política reactiva, lo que puede complicar el diagnóstico de fallos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17q-169007)
- [Modelo base: jrubiosainz/microduck-tug-r61-12fafc8c](https://huggingface.co/jrubiosainz/microduck-tug-r61-12fafc8c)
- [Repositorio microduck (Pollen Robotics)](https://github.com/pollen-robotics/microduck)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`
- Documentación del manifest de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
- Modelos citados en la cadena de ascendencia: `alinalabaz/microduck-tug-rating-v25`, `alinalabaz/microduck-tug-rating-v38`, `alinalabaz/microduck-tug-rating-v41`, `alinalabaz/microduck-tug-rating-v42`, `jrubiosainz/microduck-tug-r26-ef18844f`, `jrubiosainz/microduck-tug-r27-8ad6477d`, `jrubiosainz/microduck-tug-r30-1c749083`, `jrubiosainz/microduck-tug-r31-42efc183`, `jrubiosainz/microduck-tug-r32-ee4ff315`, `jrubiosainz/microduck-tug-r36-3bc3b22a`, `jrubiosainz/microduck-tug-r45-ae0ff665`, `jrubiosainz/microduck-tug-r49-0963c7b2`, `jrubiosainz/microduck-tug-r56-c24e33d8`, `jrubiosainz/microduck-tug-r61-12fafc8c`, `jrubiosainz/tug-cup8-a66-g66-centre`, `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`
- Papeles, blogs y demos: no disponibles
