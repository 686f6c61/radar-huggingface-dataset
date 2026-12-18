# GinDuck/microduck-gin-sock-e18

## Resumen

`GinDuck/microduck-gin-sock-e18` es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics, no un modelo de lenguaje. Se distribuye como un grafo ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas del demonio `robotctl`, y se carga directamente en una ranura de política del robot.

La política es de tipo perpetuo: genera una marcha continua a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones de control, ejecutándose hasta que se le indique lo contrario. Según la model card, el entrenamiento es únicamente en simulación y recombina ejecuciones públicas de otros autores (semillas 1-4 de `alinalabaz/sock-heist-tape-v5` y semilla 5 de `alinalabaz/tape-v4` sobre `GinDuck/gin-sock-d12`).

Su relevancia es acotada pero concreta: es un artefacto de despliegue listo para el robot microduck, con el normalizador de observaciones ya integrado en el ONNX (se alimentan observaciones en bruto), lo que simplifica la integración en el daemon. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red neuronal de la política. Lo que sí se especifica es la interfaz: entrada de 61 dimensiones (observación), salida de 14 acciones y frecuencia de control de 50 Hz, con comportamiento perpetuo. El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe pasar observaciones sin normalizar.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar. La model card indica que el entrenamiento es solo en simulación y que la política recombina ejecuciones públicas: semillas 1-4 procedentes de `sock-heist-tape-v5` (de alinalabaz, con rumezhak y jrubiosainz) y semilla 5 de `tape-v4` de alinalabaz sobre `GinDuck/gin-sock-d12`. No se indican número de pasos de entrenamiento, algoritmo de RL, función de recompensa ni detalles del simulador.

## Capacidades

- Generación de una marcha perpetua para el robot bípedo microduck a 50 Hz.
- Control de 14 acciones a partir de observaciones de 61 dimensiones.
- Normalización de observaciones integrada en el modelo ONNX (acepta observaciones en bruto).
- Carga directa en una ranura de política mediante `robotctl policy load`.
- Compatibilidad con el formato de manifiesto esquema 2 del daemon de microduck.
- No dispone de capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Despliegue de marcha en el robot microduck real: cargar la política en una ranura con `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-e18` y alimentar observaciones en bruto, aprovechando que el normalizador está embebido en el ONNX.
- Investigación en locomoción bípeda simulada: usar la política como línea base perpetua para comparar gaits y políticas derivadas en el simulador de `microduck_rl`.
- Reentrenamiento y ajuste fino: partir de este artefacto o de los datasets de ejecuciones citados (`sock-heist-tape-v5`, `tape-v4`) para generar nuevas políticas en la rama `talent-3`.
- Evaluación de pipelines de exportación ONNX: servir como caso de prueba de la conversión de políticas de RL a ONNX con normalizador embebido y manifiesto esquema 2.
- Competiciones y seguimiento de carreras: la model card remite a las carreras y copas de Arena seguidas con la aplicación QuackPack, por lo que la política puede emplearse como participante en esos eventos.
- Integración en el daemon `robotctl`: validar el flujo de carga de políticas, gestión de ranuras y compatibilidad de manifiestos en el software de control del robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y la política se ejecuta en el ordenador de a bordo del microduck o en el host que ejecute el daemon.
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU, aunque no se especifica el backend de inferencia.
- Cabe en GPU de consumo: no disponible (no se detallan requisitos).
- Opciones de despliegue: `robotctl policy load` en el daemon de microduck; inferencia ONNX con cualquier runtime compatible con ONNX (runtime concreto no especificado).
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `GinDuck/microduck-gin-sock-e18` | Política RL para microduck (ONNX) | 61-D / 14 | 50 Hz | no disponible | Hugging Face |
| `GinDuck/gin-sock-d12` | Política RL para microduck (citada como base) | no disponible | no disponible | no disponible | Hugging Face |
| `alinalabaz/sock-heist-tape-v5` | Conjunto de ejecuciones de entrenamiento | no aplica | no disponible | no disponible | citado en la model card |
| `alinalabaz/tape-v4` | Conjunto de ejecuciones de entrenamiento | no aplica | no disponible | no disponible | citado en la model card |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Entrenamiento exclusivamente en simulación: la model card advierte "Simulation only", por lo que el rendimiento en el robot físico puede degradarse respecto al simulador (brecha sim-a-real).
- Exportada desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad exacta del entrenamiento.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Sin métricas publicadas de rendimiento, robustez ni tasa de caídas.
- Depende de la interfaz exacta del robot microduck (61-D de observación, 14 acciones, 50 Hz); no es transferible a otras plataformas sin reentrenamiento.
- El comportamiento es perpetuo: no incorpora lógica de parada ni de recuperación ante perturbaciones más allá de lo aprendido en simulación.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-e18
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Aplicación QuackPack: https://www.imundo.ch/quackpack/
- Referencia del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
