# humanoid-benchmark/psi0

## Resumen

Psi-Zero (Psi0) es un conjunto de checkpoints de un "action expert" basado en flow matching, entrenado por el proyecto Humanoid Benchmark para resolver tareas de manipulación robótica con robots humanoides. No se trata de un modelo de lenguaje: es una política visuomotora que, a partir de observaciones de cámara y propriocepción, genera acciones de control para robots Unitree G1 (con manos Inspire) y H2 (con manos Sharpa). El repositorio publicado en Hugging Face agrupa decenas de entrenamientos independientes, uno por tarea del benchmark, con 100 demostraciones por tarea como base de datos de imitación.

La relevancia del artefacto es doble. Por un lado, sirve como referencia reproducible de un protocolo de evaluación de políticas robóticas: el autor documenta explícitamente el tamaño de batch global, el esquema de aumento de propriocepción y la versión de la receta de entrenamiento, lo que permite comparar entrenamientos entre sí. Por otro lado, el repositorio incluye reentrenamientos bajo un protocolo "actual" (fechado el 2026-11-12) alineado con la receta GR00T A20, lo que facilita la comparación cruzada con otros métodos del benchmark (GR00T, pi0.5, Delta Flow, ACT, DiT4DiT).

El tamaño del repositorio (aproximadamente 1,47 TB) y la ausencia de una model card con especificaciones de arquitectura, parámetros o contexto indican que se trata de un artefacto de investigación orientado a la reproducción de experimentos, no a un despliegue genérico. La información disponible no permite determinar el número de parámetros ni la longitud de contexto del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Action expert con flow matching (detalles de la red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors sin variantes cuantizadas publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Robots objetivo | Unitree G1 (manos Inspire), H2 (manos Sharpa) |
| Entradas | Cámaras ego_view/chest/head/wrist + propriocepción |
| Datos de entrenamiento | 100 demostraciones por tarea (algunas variantes con 115, 125 o 148 episodios) |
| Tamaño del repositorio | ~1.469,9 GB |

## Arquitectura y entrenamiento

La model card describe Psi-Zero como un "action expert" entrenado con flow matching, una formulación de modelado generativo de acciones que aprende un campo de velocidades entre una distribución de ruido y las trayectorias de acción demostradas. No se especifica en la información disponible el backbone visual, el número de capas, la dimensión de los embeddings ni el número total de parámetros. Las entradas del modelo son imágenes de cámara (ego_view y chest en el caso de Unitree G1; head, chest y, en algunos reentrenamientos, wrist en el caso de H2) junto con propriocepción del robot.

El entrenamiento es de imitación supervisada sobre 100 demostraciones por tarea, con variantes que alcanzan 115, 125 o 148 episodios en algunas tareas. El protocolo documenta dos recetas de aumento de propriocepción: una "anterior" (con delay/drop) y una "alineada" con la receta GR00T A20 (sesgo por trayectoria, sin delay/drop). Los reentrenamientos bajo el protocolo actual usan un batch global de 512 para Psi-Zero (frente a 256 para GR00T, pi0.5, Delta Flow y ACT, y 64 para DiT4DiT), lo que sitúa a Psi-Zero con el mayor batch del conjunto comparado. Los checkpoints publicados son de tipo `epoch-010`/`epoch-020` en la ronda anterior y `step-002000`/`step-004000` en la ronda actual.

## Capacidades

- Generación de acciones de control para robots humanoides a partir de observaciones visuales y propriocepción.
- Ejecución de tareas de manipulación de objetos: abrir nevera, cerrar armario, tirar de una puerta, empujar un carrito, transferir una cesta, verter agua, desenroscar tapones y bombillas, limpiar una mesa, recoger objetos del suelo.
- Control bimanual con manos Inspire (Unitree G1) y manos Sharpa (H2).
- Navegación y locomoción básica combinada con manipulación (por ejemplo, caminar hasta un cartón, agacharse y recogerlo).
- Políticas específicas por tarea: cada checkpoint está especializado en una única tarea del benchmark, no es un modelo generalista multi-tarea.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje natural.

## Casos de uso

- Evaluación reproducible de políticas de imitación: usar los checkpoints `b512/` como referencia del protocolo actual para comparar nuevos métodos de flow matching contra Psi-Zero en las mismas tareas y con las mismas 100 demostraciones.
- Investigación en manipulación bimanual: los checkpoints de H2 con manos Sharpa (verter agua, desenroscar tapones, insertar bombillas) permiten estudiar control fino de dedos y coordinación entre manos.
- Estudio de recetas de aumento de propriocepción: la coexistencia de la receta "anterior" y la "alineada con GR00T A20" en el mismo repositorio permite aislar el efecto del esquema de augmentación sobre el rendimiento final.
- Benchmarking de hardware humanoide: los checkpoints de Unitree G1 con manos Inspire cubren tareas de locomoción y manipulación (recoger objetos del suelo, empujar sillas, abrir puertas) útiles para validar pilas de control en robots reales.
- Análisis de sensibilidad al número de demostraciones: las variantes con 115, 125 y 148 episodios frente a las de 100 permiten estudiar curvas de escalado en imitación con pocos datos.
- Reproducción de experimentos de flow matching en robótica: el repositorio conserva tanto la ronda de entrenamiento anterior como la actual, lo que facilita auditorías de reproducibilidad y comparaciones entre rondas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enumera tareas, robots, cámaras, batch global y checkpoints, pero no incluye tasas de éxito, métricas de error de seguimiento ni comparaciones numéricas con otros métodos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa ~1,47 TB, pero ese tamaño agrega decenas de checkpoints independientes; el tamaño de un checkpoint individual no se especifica en la información disponible.
- GPU recomendadas: no disponible. Al tratarse de un modelo de robótica con entradas visuales y flow matching, es plausible que requiera GPU con memoria moderada, pero no hay datos publicados que lo confirmen.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de robótica). El despliegue típico sería mediante un runtime de robótica que cargue los safetensors y ejecute la política en bucle cerrado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

La model card menciona explícitamente los métodos con los que se compara el protocolo del benchmark: GR00T, pi0.5, Delta Flow, ACT y DiT4DiT. Sin embargo, no se proporcionan parámetros, contexto ni métricas de rendimiento de ninguno de ellos en la información disponible.

| Modelo | Tipo | Batch global (protocolo actual) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Psi-Zero | Action expert, flow matching | 512 | no disponible | Hugging Face (humanoid-benchmark/psi0) |
| GR00T | Política robótica (referencia del benchmark) | 256 | no disponible | no disponible en esta ficha |
| pi0.5 | Política robótica (referencia del benchmark) | 256 | no disponible | no disponible en esta ficha |
| Delta Flow | Política robótica (referencia del benchmark) | 256 | no disponible | no disponible en esta ficha |
| ACT | Política robótica (referencia del benchmark) | 256 | no disponible | no disponible en esta ficha |
| DiT4DiT | Política robótica (referencia del benchmark) | 64 | no disponible | no disponible en esta ficha |

## Limitaciones y advertencias

- Especialización por tarea: cada checkpoint resuelve una única tarea; no existe un checkpoint multi-tarea ni un modelo base generalista documentado.
- Volumen y granularidad del repositorio: ~1,47 TB con decenas de carpetas y dos rondas de entrenamiento mezcladas; es fácil cargar por error la ronda anterior en lugar de la actual. La model card indica que los subdirectorios `bNNN/` son los que deben usarse.
- Ausencia de licencia: no se especifica licencia, lo que impide determinar si el uso comercial está permitido. Cualquier despliegue en producción requiere aclaración previa con el autor.
- Ausencia de métricas: sin tasas de éxito ni curvas de aprendizaje publicadas, no es posible evaluar la calidad de los checkpoints sin ejecutarlos en simulación o en robot real.
- Dependencia de hardware específico: los checkpoints están entrenados para Unitree G1 con manos Inspire y H2 con manos Sharpa; no se garantiza transferencia a otras plataformas.
- Riesgo de sobreajuste a las demostraciones: con 100 episodios por tarea, la generalización a variaciones de iluminación, posiciones de objetos o distractores no está documentada.
- Sin información sobre sesgos ni alucinación en el sentido lingüístico; el riesgo análogo es la ejecución de acciones fuera de distribución ante observaciones no vistas.
- Idiomas no aplicables: el modelo no procesa lenguaje, por lo que no hay soporte multilingüe que evaluar.

## Enlaces

- Hugging Face: https://huggingface.co/humanoid-benchmark/psi0
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios de código o demos.
