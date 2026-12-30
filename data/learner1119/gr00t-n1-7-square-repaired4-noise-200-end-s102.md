# learner1119/gr00t-n1.7-square-repaired4-noise-200-end-s102

## Resumen

gr00t-n1.7-square-repaired4-noise-200-end-s102 es un ajuste fino (*fine-tuning*) del modelo base NVIDIA GR00T N1.7 3B, orientado a robótica y control de manipuladores, sobre la tarea `Square` del entorno de simulación robomimic. Lo publica el usuario `learner1119` en Hugging Face y se distribuye únicamente como pesos en formato `safetensors` en un repositorio de 12,6 GB.

El modelo resuelve el problema de la política de acción continua en un escenario de manipulación de un solo brazo: recibe observaciones de dos cámaras (exterior y de muñeca) junto con el estado de la pose de la mano y la apertura de los dedos, y emite 16 acciones a 20 Hz. Está etiquetado con el *embodiment* `LIBERO_PANDA`, lo que lo vincula a un robot tipo Panda.

Su relevancia es acotada: se trata de un artefacto experimental de investigación, sin tarjeta de modelo con licencia, idiomas ni especificaciones declaradas, y sin descargas registradas en el momento de su publicación. Su interés reside en documentar una receta concreta de ajuste fino (200 demostraciones, ruido de acción, relleno del tramo final con la última acción repetida) más que en ofrecer un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no se describe en la información proporcionada; el modelo deriva de NVIDIA GR00T N1.7 3B) |
| Parámetros totales | no disponible (el nombre del modelo base sugiere 3B; no confirmado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 12,6 GB) |

## Arquitectura y entrenamiento

No se proporciona descripción de la arquitectura interna. El modelo es un ajuste fino de `nvidia/GR00T-N1.7-3B`, por lo que hereda la arquitectura del modelo base, pero la información disponible no detalla su composición (transformer, módulos de visión u otras capas).

Sí se documenta la receta de entrenamiento: 200 demostraciones generadas por guion en la tarea `Square` de robomimic (manipulación de un solo brazo en simulación), procedentes de una reparación anterior del código de recolección (versión 4) con ruido añadido a las acciones. Cada paso de cada demostración se usa como entrada y las acciones más allá del final repiten la última acción, dado que el *loader* público omite los últimos 15 pasos. Las entradas incluyen dos cámaras (exterior y de muñeca), la pose de la mano y la apertura de los dedos como estado, con la etiqueta de embodiment `LIBERO_PANDA` y 16 dimensiones de acción a 20 Hz. El entrenamiento se realizó con tamaño de *batch* 64 y tasa de aprendizaje 1e-4. No se informa de RLHF, DPO ni de otra innovación técnica.

## Capacidades

- Control robótico de manipulación de un solo brazo mediante generación de acciones continuas.
- Consumo de observaciones multimodales: dos cámaras (exterior y de muñeca) más estado propioceptivo (pose de mano y apertura de dedos).
- Generación de trayectorias de acción de 16 dimensiones a 20 Hz.
- Condicionamiento por etiqueta de *embodiment* (`LIBERO_PANDA`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, *tool calling*, agentes, multilingüismo, modo de razonamiento ni visión general fuera del control robótico.

## Casos de uso

- Evaluación de políticas en robomimic Square: ejecutar el modelo en el entorno de simulación para medir su tasa de éxito en la tarea de inserción de un cuadrado, aprovechando que el ajuste fino se hizo específicamente sobre ese *benchmark*.
- Comparación de recetas de datos: usar este modelo como referencia frente a otros ajustes finos con distinto número de demostraciones o distinto nivel de ruido para aislar el efecto de esas variables.
- Reproducción de experimentos de manipulación: servir de punto de partida para réplicas en laboratorio con un Panda y dos cámaras, dado que las etiquetas de *embodiment* y la configuración de sensores están fijadas.
- Transferencia a entornos reales con cámara exterior y de muñeca: la política acepta directamente las dos vistas y la pose de la mano, por lo que puede integrarse en una pila robótica que replique esas entradas.
- Generación sintética de trayectorias de referencia: las 16 acciones a 20 Hz permiten obtener secuencias de control de referencia para imitar o corregir en una máquina cuyos actuadores tengan un periodo de control compatible.
- Análisis de robustez ante ruido de la última acción: la estrategia de repetir la acción final tras el término de la demostración hace del modelo un caso de estudio sobre el efecto de ese relleno en la precisión del cierre de la tarea.
- Investigación de sesgo de simulación: medir la diferencia entre el rendimiento en simulación y la ejecución real del mismo *checkpoint* para cuantificar la brecha sim-to-real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de 12,6 GB de pesos en `safetensors`; la VRAM de inferencia depende del modelo base, no confirmado, pero el tamaño del fichero sugiere que la carga en memoria no es trivial.
- GPU recomendadas: no disponibles en la información proporcionada; no se confirma si cabe en GPU de consumo (RTX 4090, etc.).
- Opciones de despliegue: no disponibles; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no a políticas robóticas).
- Latencia y throughput: no disponibles; el modelo emite 16 acciones a 20 Hz, es decir, 50 ms por paso de control como referencia temporal del entorno, no como rendimiento medido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-square-repaired4-noise-200-end-s102 | no disponible (base 3B) | no disponible | no disponible | no disponible | Hugging Face (`learner1119`) |
| nvidia/GR00T-N1.7-3B | 3B (según nombre) | no disponible | no disponible | no disponible | Hugging Face (modelo base citado) |
| Otros ajustes finos de GR00T sobre robomimic | no disponible | no disponible | no disponible | no disponible | no disponible |

No se identifican en la información proporcionada otros modelos comparables con los que este ajuste fino pueda contrastarse cifra a cifra.

## Limitaciones y advertencias

- No se proporciona licencia ni información de idiomas; no puede asumirse autorización para uso comercial sin contactar con el autor y, en su caso, con el propietario del modelo base NVIDIA GR00T N1.7 3B.
- El entrenamiento se limita a la tarea `Square` de robomimic en simulación con un solo brazo y un único *embodiment* (`LIBERO_PANDA`); no hay evidencia de generalización a otras tareas, brazos o robots.
- La política consume únicamente dos cámaras y el estado de la mano; cualquier discrepancia de sensores o calibración en el despliegue puede degradar la salida.
- El relleno de acciones más allá del final con la última acción repetida es un sesgo artificial de los datos que puede repetirse en la inferencia.
- El conjunto de entrenamiento es reducido (200 demostraciones) y añade ruido de acción, lo que puede limitar la precisión en tareas de inserción de alta tolerancia.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta; los ficheros se actualizaron en el mismo minuto de creación, sin revisión ni validación pública conocida.
- No hay benchmarks ni mediciones de latencia; no se debe asumir un rendimiento cuantitativo concreto en producción.
- No se indica el pipeline; no se confirma compatibilidad con orquestadores o servidores de inferencia habituales.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired4-noise-200-end-s102
- Modelo base citado en la model card: nvidia/GR00T-N1.7-3B (no se ha encontrado enlace en la información proporcionada)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
