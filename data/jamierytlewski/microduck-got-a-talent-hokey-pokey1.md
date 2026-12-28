# jamierytlewski/microduck-got-a-talent-hokey-pokey1

## Resumen
Microduck-got-a-talent-hokey-pokey1 es una política de control para el robot microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo en el simulador mjlab. El modelo no es un modelo de lenguaje: se trata de un artefacto de robótica que recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, con el objetivo de ejecutar una marcha (gait) o baile denominado "hokey pokey" de forma perpetua hasta recibir una orden distinta. El autor es el usuario de Hugging Face `jamierytlewski`, y el artefacto se publica con formato ONNX y bajo la librería `microduck`. Su relevancia reside en que ejemplifica un patrón de distribución de políticas de control listas para desplegar en hardware, con el normalizador de observaciones incluido en el fichero `policy.onnx` y un manifiesto compatible con el esquema 2 de manifiestos de políticas de microduck. No se dispone de datos sobre número de parámetros, arquitectura interna detallada, idiomas ni licencia.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (detalles de red no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control robótico; observación de 61 dimensiones) |
| Tipos de cuantización | no disponible (formato ONNX; el normalizador va integrado en el propio ONNX) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2) |

## Arquitectura y entrenamiento
La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-GotATalent-MicroDuck`, del repositorio `jamierytlewski/microduck-challenges` (rama `main`, commit `f4cc524f9`). El entrenamiento usó `mjlab-microduck 0.1.0 @ 1efd853be` como base, 4096 entornos paralelos (`--env.scene.num-envs 4096`), un máximo de 1500 iteraciones (`--agent.max-iterations 1500`), semilla `1`, y el checkpoint `450` como resultado final. El registro se realizó con TensorBoard bajo el nombre de ejecución `hokey-pokey1`.

La política recibe observaciones brutas de 61 dimensiones y emite 14 acciones a 50 Hz. El normalizador de observaciones está embebido en `policy.onnx`, por lo que no requiere preprocesado externo. El autor advierte de que el entrenamiento no es bit-reproducible entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no pesos idénticos. La arquitectura concreta de la red (capas, unidades, tipo de agente) no se detalla en la información disponible.

## Capacidades
- Control robótico de marcha o baile perpetuo ("hokey pokey") para el robot microduck, ejecutándose hasta recibir una orden de parada o cambio.
- Inferencia en tiempo real a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Integración directa con el daemon de microduck mediante el comando `robotctl policy load <slot> jamierytlewski/microduck-got-a-talent-hokey-pokey1`.
- Normalización de observaciones integrada en el fichero ONNX.
- Distribución mediante manifiesto compatible con el esquema 2 de microduck.
- No dispone de capacidades de lenguaje, visión, tool calling, agentes, razonamiento multietapa ni multilingüismo.

## Casos de uso
- Demostraciones robóticas en ferias y eventos: cargar la política en un slot del microduck para que ejecute un baile reconocible de forma continua sin intervención, aprovechando su carácter perpetuo hasta nueva orden.
- Prueba de integración del flujo `robotctl`: validar el pipeline de carga de políticas desde Hugging Face en un robot real, incluyendo la resolución de manifiestos y la ejecución del ONNX embebido.
- Benchmarking de políticas en simulación: comparar esta política con otras del repositorio `microduck-challenges` bajo el mismo entorno `Mjlab-GotATalent-MicroDuck` y las mismas condiciones (semilla 1, 4096 entornos).
- Docencia en robótica y aprendizaje por refuerzo: usar la política y su comando de reproducción como ejemplo reproducible de extremo a extremo, desde el entrenamiento hasta el despliegue en hardware.
- Evaluación de robustez de control a 50 Hz: someter la política a perturbaciones externas y medir su comportamiento perpetuo en condiciones de carga variable.
- Base para ajuste fino o destilación: partir de esta política como referencia de comportamiento de baile y entrenar variantes con modificaciones en el entorno o en la recompensa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; al ser una política pequeña en ONNX (repositorio de 0,0 GB), es presumible que quepa en CPU, pero no se confirma el tamaño del modelo.
- GPU recomendadas: no disponible para inferencia; para entrenamiento el autor indica uso de GPU con 4096 entornos paralelos, sin especificar modelo.
- Cabe en GPU de consumo: no confirmado, aunque el tamaño del repositorio sugiere que sí; no hay dato explícito.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load <slot> <repo>`, ejecución del fichero `policy.onnx` con un runtime ONNX estándar.
- Latencia y throughput estimados: frecuencia de control de 50 Hz por diseño; no se publican cifras de latencia ni throughput medidos.

## Comparativa con modelos similares
No se dispone de información sobre otras políticas publicadas del mismo autor o del ecosistema microduck en la información proporcionada. La comparativa con alternativas concretas no está disponible.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-got-a-talent-hokey-pokey1 | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- No se especifica la licencia, por lo que el uso comercial queda sin autorización explícita hasta que el autor la defina.
- El entrenamiento no es bit-reproducible: los pesos obtenidos variando la máquina o el hardware no serán idénticos aunque se use la misma semilla y el mismo commit.
- El modelo está especializado en una sola tarea (baile o marcha "hokey pokey") y no generaliza a otras tareas de control.
- No se detalla la arquitectura de la red ni el número de parámetros, lo que dificulta evaluar su coste computacional y su robustez teórica.
- No hay resultados de benchmarks ni métricas de rendimiento publicadas; no se puede verificar su calidad frente a otras políticas.
- El despliegue requiere el daemon de microduck y el esquema de manifiestos 2; no es un modelo utilizable fuera de ese ecosistema.
- No hay información sobre sesgos, alucinación ni capacidades multilingües porque el artefacto no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/jamierytlewski/microduck-got-a-talent-hokey-pokey1
- Repositorio de entrenamiento: https://github.com/jamierytlewski/microduck-challenges
- Repositorio de microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck (no se proporciona URL directa)
