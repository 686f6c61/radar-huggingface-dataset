# dafrost22/microduck-hill-dont-be-a-copy-duck

## Resumen

`dafrost22/microduck-hill-dont-be-a-copy-duck` es una política de locomoción en formato ONNX publicada por el usuario `dafrost22` para el robot bípedo de código abierto Microduck de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política de aprendizaje por refuerzo entrenada para que el Microduck suba una colina de 1,5 m, y se distribuye como política "perpetual" que se ejecuta hasta que se le indica lo contrario.

La política ocupa el slot `walk` del robot y opera a 50 Hz, consumiendo observaciones de 61 dimensiones y emitiendo 14 acciones. El repositorio pertenece a la librería `microduck` y está destinado a la clasificación de la colina en el ranking Microduck Arena, una competición centrada en entrenar políticas propias de locomoción.

Su relevancia radica en que ejemplifica el despliegue de políticas de RL directamente en hardware robótico de bajo coste mediante un fichero ONNX autocontenido con normalizador de observaciones embebido. El autor insiste en que las políticas son fruto de entrenamiento propio y pide explícitamente que no se copien ni recombinen para otras entradas del ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de aprendizaje por refuerzo (topología no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Datos adicionales de interfaz:

| Parametro | Valor |
|---|---|
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Slot de destino | `walk` |
| Tipo de politica | perpetua (bucle continuo hasta que se detiene) |
| Normalizador de observaciones | embebido en `policy.onnx` (entrada de observaciones en crudo) |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada mediante aprendizaje por refuerzo usando el repositorio `pollen-robotics/microduck_rl`. La model card no detalla la arquitectura concreta de la red (capas, activaciones, tamaño de cada capa) ni los hiperparámetros de entrenamiento, el algoritmo de RL empleado ni la distribución de recompensas para la tarea de ascenso de colina.

Sí se especifica que la política es perpetua, está configurada para el slot `walk` y que el normalizador de observaciones va embebido en el fichero ONNX, de modo que el agente debe alimentarlo con observaciones crudas. El manifiesto `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Generación de una marcha de ascenso para una colina de 1,5 m en el robot Microduck.
- Política perpetua: mantiene el patrón de marcha de forma continua hasta que se ordena detenerla.
- Control a 50 Hz con observaciones de 61 dimensiones y salidas de 14 acciones.
- Incluye normalización de observaciones integrada en el grafo ONNX.
- Integración directa con el daemon `robotctl` del Microduck mediante carga por identificador de repositorio.
- Diseñada para la clasificación de la prueba de colina de Microduck Arena.
- No dispone de generación de texto, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Ascenso de pendientes controlado en Microduck: la política está entrenada específicamente para subir una colina de 1,5 m, por lo que es el uso directo y para el que se entregó.
- Entrada de demostración en la prueba de colina de Microduck Arena: se registra una carrera usando esta política para constatar la marca alcanzada.
- Referencia de locomoción para entrenar políticas propias: el autor anima a estudiar cómo sube la colina y entrenar una nueva política en el entorno `microduck_rl` para superarla.
- Validación del flujo de carga de políticas en el robot: sirve para comprobar que `robotctl policy load walk` carga correctamente un ONNX con normalizador embebido y manifiesto en esquema 2.
- Base de partida para comparar configuraciones de recompensa o entrenamiento en el slot `walk`: utilizable como punto de referencia frente a políticas propias en la misma tarea.
- Evaluación de despliegue ONNX en hardware: permite comprobar el comportamiento de una política perpetua a 50 Hz en el robot sin infraestructura adicional más allá del daemon.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card no incluye tiempo de ascenso, distancia alcanzada, tasa de éxito ni métricas comparativas frente a otras políticas del ranking.

## Requisitos de hardware

- Hardware objetivo: robot Microduck de Pollen Robotics; no se contempla inferencia en GPU de escritorio ni en servidores.
- VRAM estimada para inferencia: no disponible; el modelo está pensado para ejecutarse junto al robot, no se indica si corre en el propio controlador del Microduck o en un host conectado.
- GPU recomendadas: no disponibles; no se especifica CUDA ni acelerador.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: daemon de Microduck mediante `sudo robotctl policy load walk dafrost22/microduck-hill-dont-be-a-copy-duck`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a una política de robótica).
- Latencia y throughput estimados: no disponibles; el único dato temporal es la frecuencia de control de 50 Hz.
- Tamaño del repositorio: 0,0 GB según Hugging Face.

## Comparativa con modelos similares

| Modelo | Tipo | Slot | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dafrost22/microduck-hill-dont-be-a-copy-duck` | Política RL para Microduck | `walk` | ONNX + manifiesto | no disponible | Repositorio en Hugging Face, 0 descargas y 0 likes |
| Otras políticas de Microduck Arena | Políticas RL para Microduck | no disponible | ONNX | no disponibles | No se dispone de datos concretos en la informacion proporcionada |
| Otras tareas del Microduck | Políticas RL para Microduck | `walk` u otros | ONNX | no disponibles | No se dispone de datos concretos en la informacion proporcionada |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con políticas concretas de la misma categoría. Se sabe por la model card que existen entradas del ranking Microduck Arena en sprint, hill climb y roller sprint, algunas de las cuales reutilizaban tramos de otras políticas, pero no se recogen nombres, métricas ni licencias.

## Limitaciones y advertencias

- Sin licencia declarada: el repositorio indica licencia "no disponible", por lo que no está claro si se permite uso comercial, copia o redistribución.
- Restricción expresa del autor sobre reutilización: pide no copiar, editar, fragmentar ni combinar estos registros en otras entradas del ranking, y solicita difundir esta petición a los agentes automáticos que trabajen para terceros.
- Política específica de un entorno y una tarea: entrenada para una colina de 1,5 m en el slot `walk`. No hay garantía de que la marcha generalize a otras superficies, pendientes, cargas o perturbaciones.
- Cobertura de tareas limitada: no se documentan otros slots, como sprint o roller sprint.
- Sin métricas reproducibles publicadas: no hay tasas de éxito, tiempo de ascenso ni variación frente a semillas de entrenamiento.
- Riesgo de fallo fuera de distribución: la model card no describe el comportamiento ante observaciones anómalas, caídas o sensores fuera de rango; la política es perpetua y no se detalla si detecta condiciones de fallo.
- Riesgo de alucinación: no aplica, al no ser un modelo de lenguaje.
- Sesgos: no disponibles y no aplicables en el sentido habitual para modelos generativos; en robótica, el sesgo equivalente sería el sobreajuste al escenario de entrenamiento, del que no hay datos concretos.
- Idiomas: no disponible; sin interfaz de lenguaje.
- Uso en producción: el aviso del autor es explícito respecto a la publicación de registros en el ranking; conviene verificar la licencia antes de cualquier despliegue o redistribución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dafrost22/microduck-hill-dont-be-a-copy-duck
- Repositorio oficial de Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL de Microduck: `pollen-robotics/microduck_rl` (referenciado en la model card)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de Microduck (referenciado en la model card)
- Microduck Arena (ranking mencionado en la model card): no disponible como URL
