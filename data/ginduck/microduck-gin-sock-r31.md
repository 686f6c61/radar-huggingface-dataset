# GinDuck/microduck-gin-sock-r31

## Resumen

`microduck-gin-sock-r31` (QuackPack Sock r31) es una política de control para el robot microduck de Pollen Robotics, desarrollada por el autor GinDuck y publicada en Hugging Face. No es un modelo de lenguaje sino un policy de reinforcement learning exportado a ONNX que genera comandos motores a 50 Hz a partir de una observación de 61 dimensiones y produce 14 acciones, siguiendo el esquema de políticas del repositorio `microduck_rl`.

La política se describe como "perpetual": está pensada para ejecutarse de forma continua hasta que se le indique lo contrario, funcionando como una marcha (gait) cargable en un slot de política del demonio `robotctl`. La model card indica explícitamente que es de simulación ("Simulation only") y que recombina runs públicos de `jrubiosainz` (relay109, seed 2 de relay107).

Su relevancia es limitada y experimental: el repositorio ocupa 0.0 GB, no tiene descargas ni likes, la licencia y los idiomas no están disponibles, y la información técnica publicada es muy escasa. Sirve como ejemplo de pipeline de políticas robóticas ligeras exportadas a ONNX para un robot open source concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de reinforcement learning para robótica, exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (formato ONNX; el normalizador de observaciones está integrado en `policy.onnx`) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con `manifest.json` en esquema 2 de microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: solo se indica que es una política de reinforcement learning para el robot microduck con 61-D de observación, 14 acciones y frecuencia de control de 50 Hz. El artefacto principal es `policy.onnx`, que incluye el normalizador de observaciones, de modo que se le pueden alimentar observaciones crudas. El `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck (documentado en `docs/policy-manifest.md` del repositorio del demonio).

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, exportado desde un checkout con cambios sin confirmar. La model card señala que la política recombina runs públicos del usuario `jrubiosainz` (relay109, seed 2 procedente de relay107). No se indican número de tokens ni datos comparables, porque el entrenamiento es de RL sobre simulación, no de aprendizaje supervisado sobre texto. Tampoco se documentan innovaciones técnicas adicionales ni detalles del entorno de simulación o del bucle de recompensas.

## Capacidades

- Control de locomoción del robot microduck a 50 Hz mediante 14 acciones a partir de 61 dimensiones de observación.
- Comportamiento "perpetual": la política se ejecuta de forma continua hasta que se detiene o se reemplaza, funcionando como una marcha.
- Carga en un slot de política del demonio `robotctl` mediante `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-r31`.
- Preprocesado de observaciones integrado en el propio ONNX, sin necesitar normalizador externo.
- Despliegue descrito exclusivamente en simulación; no se documentan capacidades de texto, código, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Experimentación con el robot microduck en simulación: cargar la política en un slot mediante `robotctl` y estudiar su marcha perpetua para comparar configuraciones de control.
- Banco de pruebas para RL robótico: usar la política como línea base y reproducir el pipeline `microduck_rl` (rama `talent-3`) para iterar sobre recompensas y seeds.
- Análisis de exportación ONNX: estudiar un `policy.onnx` con normalizador embebido y `manifest.json` (esquema 2) como referencia para integrar políticas en el demonio.
- Investigación de recombinación de runs: partir de los runs públicos de `jrubiosainz` (relay109, relay107) para explorar cómo se combinan semillas y checkpoints.
- Docencia y divulgación en robótica: demostrar el ciclo completo de entrenar una política en simulación y desplegarla con `robotctl` en un robot open source.
- Referencia para desarrolladores del ecosistema microduck: validar el formato de manifiesto y el flujo de carga de slots antes de publicar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas de recompensa, tasa de éxito de la marcha, estabilidad ni comparativas numéricas en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un ONNX muy pequeño, pero no se publica el tamaño exacto ni el número de parámetros.
- GPU recomendadas: no disponible; no es imprescindible una GPU para inferencia ONNX de este tipo, pero la información no lo confirma.
- Cabe en consumer GPU: no disponible de forma explícita; por el tamaño del repositorio es plausible, pero sin datos no puede afirmarse.
- Opciones de despliegue: demonio `robotctl` del ecosistema microduck (carga de políticas por slot); también puede ejecutarse el ONNX con un runtime ONNX en simulación.
- Latencia y throughput estimados: no disponible; el único dato de cadencia es la frecuencia de control de 50 Hz que exige la interfaz.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-r31 | Política RL para microduck (ONNX) | 61-D / 14 acciones, 50 Hz | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Otras políticas de microduck | Políticas RL del mismo robot | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |
| Alternativas generales de RL robótico | no disponible | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables concretos en la búsqueda proporcionada.

## Limitaciones y advertencias

- "Simulation only": el autor indica explícitamente que la política es solo para simulación; no hay evidencia de transferencia a un robot real.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido.
- Idiomas no disponibles: no aplica, pero el campo aparece vacío en Hugging Face.
- Exportada desde un checkout con cambios sin confirmar (rama `talent-3`, commit `debcfcae0`): la reproducibilidad exacta del entrenamiento no está garantizada.
- Recombina runs de terceros (`jrubiosainz`, relay109 y seed 2 de relay107): las condiciones y licencias de esos runs no se detallan.
- Sin benchmarks ni métricas: no hay forma de evaluar objetivamente la calidad de la marcha a partir de la información publicada.
- Sin descargas ni likes: proyecto sin validación externa conocida.
- El resultado de la búsqueda web proporcionada no guarda relación con el modelo (página de IKEA) y no aporta información adicional relevante.

## Enlaces

- [Hugging Face: GinDuck/microduck-gin-sock-r31](https://huggingface.co/GinDuck/microduck-gin-sock-r31)
- [microduck (Pollen Robotics) en GitHub](https://github.com/pollen-robotics/microduck)
- [QuackPack en iMundo](https://www.imundo.ch/quackpack/)
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0` (sin URL directa en la información proporcionada)
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio (sin URL directa en la información proporcionada)
