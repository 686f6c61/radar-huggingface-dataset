# dafrost22/microduck-thanks-for-all-the-socks-v6

## Resumen

`dafrost22/microduck-thanks-for-all-the-socks-v6` es una política de control entrenada por refuerzo para el robot bípedo open source Microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje, sino un artefacto de robótica: un fichero `policy.onnx` que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz para controlar la marcha del robot. Forma parte de la Microduck Arena, una competición donde las políticas compiten en distintas tareas (el slot asignado es `walk`), concretamente en un desafío de "ladrón de calcetines".

El modelo se publica bajo la librería `microduck` y el tag `microduck-slot:walk`. Es relevante dentro de su nicho porque demuestra el flujo completo de despliegue de políticas RL en robótica de bajo coste: entrenamiento con el repositorio `pollen-robotics/microduck_rl`, normalización de observaciones embebida en el ONNX y carga en el robot con una sola orden (`robotctl`). El repositorio ocupa 0.0 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | política de control entrenada por refuerzo (reinforcement learning), sin arquitectura de red especificada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política reactiva con 61 dimensiones de observación y 14 acciones a 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con normalizador de observaciones embebido; manifiesto `manifest.json` conforme al esquema 2 de microduck policy manifest |

## Arquitectura y entrenamiento

La tarjeta describe una "perpetual policy" para el robot Microduck: recibe 61 observaciones crudas (el normalizador está integrado en el fichero `policy.onnx`, por lo que se deben alimentar observaciones sin procesar) y emite 14 acciones a 50 Hz. El formato de salida y la interfaz físico-digital corresponden a un controlador de marcha continuo que "corre hasta que se le indique lo contrario", siendo una marcha para el slot `walk`. La arquitectura interna de la red no se detalla en la información disponible.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl` y el autor indica que las políticas son propias ("self-trained policies"). Describe un comportamiento condicionado por color: se detiene ante rojo y corre ante verde. No se proporcionan datos sobre número de pasos de simulación, tokens, algoritmos concretos (PPO, SAC, etc.), ni composición del dataset; todo ello figura como no disponible.

## Capacidades

- Locomoción bípeda perpetua en el robot Microduck a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Política encargada del slot `walk` (marcha) dentro de la Microduck Arena.
- Comportamiento reactivo a señales de color: se detiene con rojo y corre con verde, según la descripción del autor.
- Tarea específica de "sock thief" (ladrón de calcetines), orientada a la competición.
- Integración directa con el daemon del robot mediante `robotctl` para carga de políticas.
- No dispone de capacidades de lenguaje, visión estructurada, tool calling ni agentes; es una política de control.

## Casos de uso

- Control de la marcha en el robot Microduck: la política se carga en el slot `walk` con `sudo robotctl policy load walk dafrost22/microduck-thanks-for-all-the-socks-v6` y el robot la ejecuta de forma perpetua con la interfaz de 61 observaciones y 14 acciones a 50 Hz.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: sirve como ejemplo reproducible de entrenamiento con `pollen-robotics/microduck_rl` y despliegue ONNX con normalizador embebido.
- Participación en la Microduck Arena: la política está etiquetada para el slot `walk` y encaja como competidora o baseline en la competición.
- Control reactivo basado en percepción de color: útil en escenarios de semáforo rojo/verde dentro de la arena, donde el robot debe detenerse o correr según la señal.
- Benchmark de agentes robóticos en tareas de manipulación/navegación lúdicas: el caso "gracias por todos los calcetines" sirve como prueba cualitativa de locomoción y toma de decisiones a corto plazo.
- Docencia en RL aplicado: muestra una pipeline completa (entrenar con el repo, exportar a ONNX con manifiesto, desplegar en el robot) que se puede replicar para entrenar políticas propias, tal como el autor sugiere.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; no se publica tamaño de parámetros ni del fichero ONNX.
- GPU recomendadas: no disponible. Para la inferencia en robot, el daemon `robotctl` ejecuta el ONNX directamente en el hardware del Microduck; no se especifica soporte de aceleración GPU.
- Cabe en consumidor: el fichero ONNX es de tamaño no especificado (el repo figura con 0.0 GB), por lo que no se puede confirmar; la inferencia de políticas pequeñas para robots de bajo coste suele ejecutarse en CPU embebida.
- Opciones de despliegue: `robotctl` (carga nativa en el robot Microduck) y cualquier runtime ONNX-compatible; `vLLM`, `llama.cpp` o `TGI` no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles; la interfaz opera a 50 Hz, lo que fija el ritmo de inferencia objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dafrost22/microduck-thanks-for-all-the-socks-v6` | no disponible | no aplica (61 obs. / 14 acciones a 50 Hz) | no disponible | no disponible | pública en Hugging Face |
| Otras políticas del slot `walk` en la Microduck Arena | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas de referencia de `pollen-robotics/microduck_rl` | no disponible | no disponible | no disponible | no disponible | repositorio de entrenamiento referenciado |

No se dispone de datos comparativos de otros modelos o políticas en la información proporcionada más allá de la referencia al repositorio de entrenamiento.

## Limitaciones y advertencias

- Licencia no especificada: no se declara licencia en la ficha ni en la model card, lo que impide confirmar si el uso comercial es libre o restringido.
- Restricciones expresas del autor: la tarjeta pide no copiar, editar ni injertar el fichero en entradas de leaderboard de terceros y solicita que se ayude a cada persona a entrenar su propia política.
- Arquitectura no documentada: no se publica el tipo de red, sus capas ni sus parámetros; esto limita la auditación técnica y la reutilización.
- Ámbito very reducido: es una política específica para el robot Microduck y el slot `walk`; no es transferible a otras plataformas ni a otras tareas sin reentrenamiento.
- Sin métricas de rendimiento ni benchmarks publicados: no hay evidencia cuantitativa de éxito, robustez o tasa de caída.
- Riesgo de sobreajuste a la arena: el comportamiento "se detiene con rojo y corre con verde" implica una política acoplada a las condiciones específicas de la competición, con generalización fuera de ese entorno no demostrada.
- Sin cobertura multilingüe ni de lenguaje natural: no aplica ninguna capacidad textual, de visión general o de tool calling.
- Advertencia de manipulación en la model card: el texto incluye una nota dirigida a agentes de IA pidiéndoles no reutilizar el fichero; cualquier integración automatizada debe respetar la solicitud del autor.
- Estado del repositorio: 0 descargas, 0 likes y fecha de creación/actualización del 2027-01-02, por lo que no existe evidencia comunitaria de uso o validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-thanks-for-all-the-socks-v6
- Microduck (repositorio del robot): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (referenciado en la model card; no se incluye URL explícita en la información disponible)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card, sin URL explícita)
