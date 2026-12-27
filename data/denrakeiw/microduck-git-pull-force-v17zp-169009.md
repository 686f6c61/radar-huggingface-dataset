# DenRakEiw/microduck-git-pull-force-v17zp-169009

## Resumen

microduck-git-pull-force-v17zp-169009 es una política de control para el robot bípedo de código abierto microduck de Pollen Robotics, publicada por el usuario DenRakEiw como un finetune del modelo base jrubiosainz/microduck-tug-r202-5a75c7a7. La política está orientada a la tarea de "tug of war" (tirar de una cuerda) dentro del entorno de simulación del proyecto, y se distribuye como un fichero ONNX en el que conviven dos componentes: una red de "copa" entrenada por autoaprendizaje y cinco "cintas de acciones" fijas para las rondas de evaluación.

El modelo destaca no por su tamaño, que no se detalla en la información disponible, sino por su metodología: las cintas de acciones son el resultado de una cadena de búsqueda local iterativa y colaborativa entre distintos autores de la comunidad (DenRakEiw, jrubiosainz y alinalabaz), con incrementos documentados del orden de centésimas de centímetro en la métrica de la tarea. Es, por tanto, un ejemplo de entrenamiento por evolución comunitaria sobre una política de control, no un modelo de lenguaje.

Su relevancia actual es acotada: se trata de un artefacto de investigación y simulación, con cero descargas y cero likes en el momento de la consulta, y con una advertencia explícita del autor de que no debe usarse en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para control robótico; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no aplicable: observación de 61 dimensiones por paso (61-D observation) |
| Tipos de cuantizacion | no disponible (el artefacto se distribuye en ONNX) |
| Idiomas soportados | no aplicable (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (librería microduck) |

## Arquitectura y entrenamiento

El modelo no es un transformer ni un LLM: es una política de control para el microduck, un robot bípedo de código abierto de Pollen Robotics. Según la model card, la política consume una observación de 61 dimensiones y emite 14 acciones a una frecuencia de control de 50 Hz, y opera de forma perpetua (denominada "perpetual" policy), ejecutándose de forma continua hasta que se le indica lo contrario. El fichero ONNX contiene dos partes: (1) una red de "copa" o "cup network", que es una red de tug of war entrenada mediante self-play por el autor y promediada a partir de sus propios checkpoints, y que juega todos los combates de copa; y (2) cinco "cintas de acciones" fijas (fixed action tapes) para las cinco rondas de evaluación.

El entrenamiento de las cintas es el aspecto más singular: cada cinta corresponde a un "bout" (combate) que procede de una cadena de búsqueda local entre distintos modelos y autores de la comunidad. En la cadena aparecen versiones de DenRakEiw, jrubiosainz y alinalabaz, con retroalimentación mutua y mejoras marginales tras cada paso de búsqueda local. La model card detalla los valores de longitud asociados a cada semilla (por ejemplo, semilla 1 con 169.071048 cm, semilla 4 con 169.469422 cm, semilla 5 con 168.55801 cm). El autor indica explícitamente que no se usa ninguna de las redes de las entradas fuente, solo sus cintas de acciones. No se informa del número de tokens de entrenamiento, de la composición del dataset ni del uso de RLHF o DPO, dado que no se trata de un modelo de lenguaje.

## Capacidades

- Control de política para el robot microduck: genera acciones de control a 50 Hz a partir de una observación de 61 dimensiones.
- Ejecución perpetua: la política corre de forma continua hasta que se le indica lo contrario, sin horizonte de episodio fijo.
- Juego de tug of war: la red de copa aprende la tarea mediante self-play.
- Reproducción de cintas de acciones fijas para las cinco rondas de evaluación del benchmark de la comunidad.
- Integración con el robot real mediante el comando `robotctl policy load <slot> <modelo>` (el normalizador de observaciones va integrado en el artefacto).
- Capacidades de lenguaje, visión, tool calling, agentes o multilingüismo: no disponibles (no aplicable).
- Capacidad de simulación: sí, es el contexto de uso declarado por el autor.

## Casos de uso

- Investigación en control robótico por aprendizaje: replicar el entorno de tug of war del microduck y comparar variantes de política en un benchmark controlado y reproducible.
- Evaluación comparativa de políticas de la comunidad: cargar la política en un slot y medir su longitud de empuje contra las cintas de referencia que el propio autor documenta.
- Estudio de evolución colaborativa de políticas: analizar cómo la búsqueda local incremental entre varios autores produce mejoras marginales a lo largo de la cadena de versiones.
- Benchmarking de entornos de simulación de robots bípedos: usar el artefacto como caso de prueba para verificar entornos de simulación del microduck en 50 Hz con observaciones de 61 dimensiones.
- Educación y divulgación sobre self-play y controles perpetuos: ejemplo accesible de cómo se entrena una política sin supervisión humana directa en una tarea física.
- Testing de integración de ONNX en pipelines de control: validar la carga del artefacto y la ejecución del bucle de control a 50 Hz sobre el hardware de destino (simulador).
- Reproducción de experimentos: la cadena de dependencias documentada en la model card permite reproducir el historial de cintas de acciones de versiones anteriores.

## Benchmarks y rendimiento

No hay datos de benchmarks en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). La única métrica reportada por el autor es la longitud de empuje (en cm) de cada una de las cinco semillas del benchmark interno de tug of war, con valores aproximados en el rango de 168.5 a 169.5 cm. No se ofrece comparativa numérica entre versiones ni frente a otros modelos en formato de tabla.

| Semilla | Longitud reportada (cm) |
|---|---|
| 1 | 169.071048 |
| 2 | 169.126952 |
| 3 | 168.82381 |
| 4 | 169.469422 |
| 5 | 168.55801 |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamaño del repositorio se reporta como 0.0 GB, por lo que el artefacto es muy pequeño; la política consume una observación de 61 dimensiones y produce 14 acciones, por lo que la inferencia es ligera.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: muy probablemente sí, dado el reducido tamaño del artefacto ONNX, aunque no se documenta.
- Opciones de despliegue: carga mediante el comando `sudo robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17zp-169009`; librería `microduck`; formato ONNX.
- Latencia y throughput: el bucle de control se ejecuta a 50 Hz (20 ms por paso); la latencia específica no está documentada.

## Comparativa con modelos similares

| Modelo | Tarea | Observación / acción | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17zp-169009 (este) | Tug of war, política perpetua | 61-D / 14 acciones a 50 Hz | No aplica | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r202-5a75c7a7 | Tug of war | No disponible en la consulta | No aplica | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v58 | Tug of war (rondas de evaluación) | No disponible en la consulta | No aplica | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 | Tug of war (copa) | No disponible en la consulta | No aplica | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso restringido: el autor indica de forma explícita "simulation only, not for a real robot". No debe desplegarse en hardware físico.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Tamaño de muestra mínimo: cero descargas y cero likes en el momento de la consulta; no hay validación externa documentada.
- La métrica de evaluación (longitud de empuje en cm) es específica de la tarea tug of war y no se corresponde con ningún benchmark estándar.
- Riesgo de sobreajuste al benchmark: las cintas de acciones fijas están optimizadas contra rondas de evaluación concretas del entorno de simulación, lo que puede reducir su capacidad de generalización.
- Dependencia de la cadena de versiones: la model card describe las fuentes de las cintas y advierte de que, si algún autor objeta, se abra una discusión; no hay procedimiento de gobernanza formal documentado.
- Idiomas: no aplicable; no es un modelo de lenguaje y no tiene capacidades lingüísticas.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez, al no tratarse de un modelo generativo.
- Sin normalizador de observaciones visible en la model card: se indica que va integrado en el artefacto, por lo que cualquier uso fuera del comando `robotctl` requiere verificar que la normalización se aplica de forma correcta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zp-169009
- Repositorio microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Modelo base: jrubiosainz/microduck-tug-r202-5a75c7a7
- Referencias citadas en la model card: alinalabaz/microduck-tug-rating-v58, alinalabaz/microduck-tug-rating-v54, alinalabaz/microduck-tug-rating-v50, alinalabaz/microduck-tug-rating-v49, alinalabaz/microduck-tug-rating-v43, alinalabaz/microduck-tug-rating-v42, alinalabaz/microduck-tug-rating-v45, alinalabaz/microduck-tug-rating-v47, alinalabaz/microduck-tug-rating-v41, alinalabaz/microduck-tug-rating-v38, alinalabaz/microduck-tug-rating-v23, jrubiosainz/microduck-tug-r195-5e76a3d2, jrubiosainz/microduck-tug-r179-645fe756, jrubiosainz/microduck-tug-r187-35f36e4a, jrubiosainz/microduck-tug-r169-7bcb0965, jrubiosainz/microduck-tug-r153-5b274b23, jrubiosainz/microduck-tug-r164-9ed1f945, jrubiosainz/microduck-tug-r134-d7d8e28d, jrubiosainz/microduck-tug-r121-e6a4763f, jrubiosainz/microduck-tug-r84-b7ac35e2, jrubiosainz/microduck-tug-r79-c0ff0158, jrubiosainz/microduck-tug-r49-0963c7b2, jrubiosainz/microduck-tug-r45-ae0ff665, jrubiosainz/microduck-tug-r36-3bc3b22a, jrubiosainz/microduck-tug-r26-ef18844f, jrubiosainz/microduck-tug-r27-8ad6477d, jrubiosainz/microduck-tug-r30-1c749083, jrubiosainz/microduck-tug-r31-42efc183, jrubiosainz/microduck-tug-r32-ee4ff315, jrubiosainz/microduck-tug-cup8-a66-g66-centre, jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Proyecto GinDuck (Tug Norris): mencionado en la model card, sin URL directa disponible
- Papers y blogs: no disponibles en la información proporcionada
