# humanoid-benchmark/deltaflow

## Resumen

Delta Flow es una política de imitación para robótica humanoide publicada por el proyecto Humanoid Benchmark bajo el identificador `humanoid-benchmark/deltaflow`. Se distribuye como un conjunto de checkpoints entrenados sobre tareas concretas del benchmark (manipulación de objetos, apertura de puertas, empuje de carros, etc.) con el robot Unitree G1 equipado con manos Inspire. No es un modelo de lenguaje: es un modelo de control visuomotor que mapea observaciones (imágenes de cámara y estado propioceptivo) a acciones de las articulaciones.

El nombre "ImageWAM / HumanWAM whole-body delta-flow policy" indica que se trata de una política de flujo (flow matching) aplicada a acciones delta sobre el cuerpo completo del humanoide. Cada checkpoint corresponde a una tarea específica, entrenado con 100 demostraciones por tarea (algunas con 125 o 148 episodios) durante 40 épocas o un número fijo de pasos, y se publican los dos últimos checkpoints de cada ejecución.

La relevancia actual es doble: por un lado, ofrece checkpoints autocontenidos listos para evaluación y despliegue (pesos, configuración, estadísticas de normalización y `protocol.json`); por otro, forma parte de un protocolo de benchmark común (2026-11-12) que alinea el entrenamiento con recetas como GR00T, pi0.5, ACT o Psi-Zero, lo que permite comparar políticas de imitación de forma reproducible. El repositorio ocupa 262,1 GB, lo que refleja la acumulación de múltiples tareas y checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política visuomotora de flow matching (delta-flow) para cuerpo completo; familia ImageWAM / HumanWAM |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la "ventana" es el horizonte de observación/acción definido en `protocol.json`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | pesos del checkpoint junto con configuración, estadísticas de normalización y `protocol.json`; formato exacto no especificado |

## Arquitectura y entrenamiento

Delta Flow es una política de imitación basada en flow matching que predice acciones delta para el cuerpo completo del Unitree G1. Las entradas son imágenes de dos cámaras (vista egocéntrica y pecho) más el estado propioceptivo de 44 dimensiones del G1 (29 ángulos articulares + 6 + 6 valores medidos de las manos + 3 componentes de gravedad proyectada), sin velocidades articulares. Para el robot H2 se contempla un estado de 78 dimensiones (75 ángulos + 3 de gravedad). A diferencia de otras políticas del benchmark, Delta Flow coloca las vistas de cámara una al lado de otra en un único frame, igual que DiT4DiT y FastWAM.

El entrenamiento se realiza con 100 demostraciones por tarea (125 en A3 v4, 148 en A10 v3) durante 40 épocas o un número fijo de pasos, publicándose los dos últimos checkpoints. Se aplica la especificación de aumento de datos online v2 del Humanoid Benchmark (15 efectos fotométricos, geométricos, de sensor e iluminación, con uno amplificado 1,5x por muestra) y se desactiva el aumento de imagen propio del modelo. La propiocepción se aumenta con sesgo y ruido en ángulos articulares según la receta GR00T A20. Los reentrenamientos con subcarpeta `bNNN/` (por ejemplo `b256/`) siguen el protocolo vigente desde 2026-11-12 con batch global 256 para GR00T, pi0.5, Delta Flow y ACT, 512 para Psi-Zero y 64 para DiT4DiT. Cada checkpoint incluye registros de entrenamiento para reproducibilidad, aunque no el estado de optimizador, scheduler, RNG ni DeepSpeed.

## Capacidades

- Control visuomotor de cuerpo completo para el robot humanoide Unitree G1 con manos Inspire.
- Ejecución de tareas de manipulación específicas: recoger un barril de chips y depositarlo en un cubo con pedal, limpiar una mesa con un bloque, transferir una cesta, colgar y descolgar ropa, abrir puertas, empujar carros y sillas, abrir nevera y cerrar armarios.
- Entrada multimodal compuesta por imágenes de cámara (ego view y pecho) y estado propioceptivo de 44 dimensiones.
- Política de flujo (flow matching) sobre acciones delta, adecuada para control continuo de articulaciones.
- No soporta tool calling, function calling, agentes multi-paso ni razonamiento simbólico: es un modelo de control motor.
- No tiene capacidades multilingües ni de generación de texto.
- Cada checkpoint está especializado en una única tarea; no es un modelo generalista multi-tarea.

## Casos de uso

- Evaluación reproducible en el Humanoid Benchmark: usar los checkpoints `b256/` de cada tarea para comparar Delta Flow con GR00T, pi0.5, ACT, Psi-Zero y DiT4DiT bajo el protocolo vigente, gracias a que cada carpeta incluye `protocol.json` con la definición exacta de entradas, salidas y aumentos.
- Despliegue en el Unitree G1 para tareas de manipulación doméstica: cargar el checkpoint de `b6-pedal-bin/` o `b7-black-clothes-hamper/` y ejecutar la política en bucle cerrado con las cámaras ego y pecho, ya que el modelo está entrenado con exactamente esas vistas.
- Investigación en imitación con pocas demostraciones: los checkpoints permiten estudiar cómo 100 demostraciones por tarea y 40 épocas afectan al rendimiento, comparando los dos checkpoints publicados por ejecución.
- Reentrenamiento y ajuste fino: la carpeta `code/` incluye el código de adaptador y `code/VERSIONS.json` con commits y versiones de paquetes, lo que facilita reproducir el pipeline de entrenamiento y adaptarlo a nuevas tareas.
- Análisis de robustez ante aumentos de datos: comparar los checkpoints de la ronda anterior (directamente bajo la carpeta de tarea) con los reentrenados `b256/` permite medir el efecto del protocolo 2026-11-12 y de la amplificación 1,5x de un efecto por muestra.
- Estudio de políticas de flujo frente a políticas de difusión o transformer: al compartir entradas y aumentos con DiT4DiT, FastWAM y ACT, Delta Flow sirve como línea base controlada para aislar el efecto de la formulación delta-flow.
- Validación de despliegue en hardware real: cada checkpoint es autocontenido (pesos, configuración, normalización), lo que simplifica la integración en un stack de control del G1 sin depender de artefactos externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio (262,1 GB) incluye múltiples tareas y checkpoints, no el peso de un único modelo, por lo que no permite derivar la VRAM necesaria.
- GPU recomendadas: no disponible. Al tratarse de una política visuomotora con dos entradas de imagen y un estado de 44 dimensiones, es plausible que quepa en GPU de consumo, pero no hay datos en la información proporcionada para confirmarlo.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: la carpeta `code/` contiene el código de adaptador de entrenamiento e inferencia con `VERSIONS.json`; no se especifican frameworks de servicio como vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entradas | Protocolo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Delta Flow | Política delta-flow (ImageWAM/HumanWAM) | Ego view + pecho (vistas lado a lado en un frame), estado 44-D | Batch global 256 (protocolo 2026-11-12) | no disponible | Hugging Face, 262,1 GB |
| GR00T | Política de imitación | Ego view + pecho, estado 44-D | Batch global 256 | no disponible | Referenciado en el benchmark |
| pi0.5 | Política de imitación | Ego view + pecho, estado 44-D | Batch global 256 | no disponible | Referenciado en el benchmark |
| ACT | Política de imitación | Ego view + pecho, estado 44-D | Batch global 256 | no disponible | Referenciado en el benchmark |
| Psi-Zero | Política de imitación | Ego view + pecho, estado 44-D | Batch global 512 | no disponible | Referenciado en el benchmark |
| DiT4DiT | Política basada en transformer de difusión | Ego view + pecho (vistas lado a lado), estado 44-D | Batch global 64 | no disponible | Referenciado en el benchmark |

No se dispone de datos de parámetros, contexto ni rendimiento numérico de estos modelos en la información proporcionada, por lo que la comparación se limita a protocolo de entrenamiento y formato de entradas.

## Limitaciones y advertencias

- Es un modelo de robótica especializado por tarea: no generaliza a tareas no vistas ni a otros robots distintos del Unitree G1 con manos Inspire (y H2 en la definición de entradas).
- No es un modelo de lenguaje: no procesa texto, no soporta tool calling ni razonamiento multi-paso, y no tiene capacidades multilingües.
- La licencia no está disponible, lo que impide confirmar si se permite uso comercial; debe verificarse antes de cualquier despliegue en producción.
- Los checkpoints directamente bajo cada carpeta de tarea corresponden a una ronda de entrenamiento anterior y no siguen el protocolo vigente; para evaluaciones comparativas deben usarse los de las subcarpetas `bNNN/`.
- La carpeta `legacy/` contiene experimentos que no siguen el protocolo del benchmark y no deben usarse para comparaciones.
- No se incluye estado de optimizador, scheduler, RNG ni DeepSpeed, por lo que la reanudación exacta del entrenamiento no es posible con los artefactos publicados.
- El tamaño del repositorio (262,1 GB) exige planificación de almacenamiento y ancho de banda considerables para su descarga.
- Riesgo de alucinación y sesgos: no aplica en el sentido lingüístico; sin embargo, no hay información sobre sesgos de comportamiento de la política ni sobre su robustez fuera de las condiciones de entrenamiento.
- No se han publicado métricas de éxito, latencia ni robustez en la información disponible, lo que limita la evaluación previa al despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/deltaflow
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
