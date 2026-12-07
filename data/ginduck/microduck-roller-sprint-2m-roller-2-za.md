# GinDuck/microduck-roller-sprint-2m-roller-2-za

## Resumen

Microduck-roller-sprint-2m-roller-2-za es una política de control entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje, sino un controlador de locomoción que se ejecuta sobre ruedas (rollers) y produce una marcha perpetua a 50 Hz. El autor, GinDuck, lo publica como un checkpoint de su segunda tanda de experimentos centrada en optimizar la receta para velocidad, y reporta que la política se mantiene sobre sus ruedas y cruza la línea de meta en las cinco pruebas realizadas.

El modelo se distribuye en formato ONNX (`policy.onnx`) junto con un `manifest.json` conforme al esquema 2 del manifiesto de políticas de microduck. El normalizador de observaciones está embebido en el propio fichero ONNX, de modo que el robot puede alimentar observaciones en crudo. La política se carga en una ranura (slot) del daemon del robot mediante el comando `robotctl policy load`.

Se trata de un artefacto muy específico y de nicho: un checkpoint de un pipeline de entrenamiento reproducible sobre mjlab, orientado a competiciones de robótica (Arena races y cups). Su relevancia es práctica para quien trabaja con el ecosistema microduck y quiere reproducir o reutilizar una política de locomoción rápida sobre ruedas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning para control robótico (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La política se entrena con reinforcement learning sobre el simulador mjlab, en el marco del repositorio `microduck-challenges` de Pollen Robotics (rama `race-2`, commit `b44f7ffc9`). El entorno de entrenamiento es `Mjlab-RollerSprint2m-MicroDuck`, con 2048 entornos paralelos, un máximo de 6000 iteraciones y semilla 1. El checkpoint publicado corresponde a la iteración 4250. La base es `mjlab-microduck 0.1.0 @ 1efd853be`.

El controlador opera a 50 Hz con una observación de 61 dimensiones y 14 acciones, sobre un robot equipado con rollers. La política es perpetua: una vez cargada, ejecuta la marcha de forma continua hasta que se le indique lo contrario. El normalizador de observaciones está integrado en `policy.onnx`, por lo que la interfaz de entrada es directamente la observación cruda del robot. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetir la receta con el mismo código, `uv.lock`, comando y semilla produce una política comparable, pero no idéntica en pesos.

## Capacidades

- Locomoción sobre ruedas del microduck: mantiene el equilibrio y avanza de forma perpetua a 50 Hz.
- Ejecución de una marcha (gait) como política cargable en una ranura del daemon del robot.
- Entrada de observaciones en crudo gracias al normalizador embebido en el ONNX.
- Despliegue directo en el robot mediante `robotctl policy load <slot> ...`.
- Orientada a competiciones de velocidad (sprint) en el ecosistema microduck.
- Reproducibilidad del pipeline de entrenamiento mediante comando documentado.

## Casos de uso

- Competiciones de robótica: cargar la política en el robot para disputar carreras y copas de la Arena, aprovechando que el autor la validó cruzando la línea en cinco pruebas.
- Demostraciones de locomoción sobre ruedas: usar la marcha perpetua como ejemplo funcional de control aprendido en el microduck para talleres o exhibiciones.
- Punto de partida para ajuste fino: reentrenar o modificar la receta a partir del mismo repositorio y comando para explorar variantes de velocidad o estabilidad.
- Validación de la cadena de despliegue: probar el flujo `robotctl policy load` y el manifiesto de políticas en un robot real o simulado.
- Investigación en RL aplicado a robótica: comparar checkpoints de distintas tandas (roller-2 frente a otras) para estudiar el efecto de la receta de entrenamiento.
- Integración en pipelines de evaluación automatizada: ejecutar la política en el simulador mjlab con los mismos parámetros para medir tiempos de cruce de línea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta una validación cualitativa: la política se mantiene sobre sus ruedas y cruzó la línea de meta en las cinco pruebas realizadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control exportada a ONNX, la huella es previsiblemente muy reducida, pero no se publican cifras.
- GPU recomendadas: no disponible. El despliegue objetivo es el propio robot microduck, no un servidor.
- ¿Cabe en consumer GPU? No disponible; el artefacto está pensado para ejecutarse en el robot.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load`; ejecución del ONNX con un runtime compatible con ONNX.
- Latencia y throughput: el control opera a 50 Hz (periodo de 20 ms por paso); no se publican cifras adicionales de latencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otras políticas comparables del ecosistema microduck (por ejemplo, otras tandas del mismo autor) con parámetros, contexto o rendimiento medibles.

## Limitaciones y advertencias

- Específico del hardware: diseñado para el microduck con rollers; no es transferible a otras plataformas sin reentrenamiento.
- Validación limitada: la evidencia de rendimiento se reduce a cinco pruebas del autor, sin benchmarks publicados.
- No reproducible bit a bit: el mismo comando y semilla producen pesos distintos en otra máquina.
- Licencia no disponible: no se especifican condiciones de uso comercial; conviene consultar al autor antes de un uso en producción.
- Ámbito restringido: no es un modelo de lenguaje ni procesa texto, imágenes o audio; no aplican capacidades de razonamiento, código o tool calling.
- Sin datos de sesgos ni de alucinación: no aplica en el sentido habitual, pero tampoco se documentan modos de fallo de la política.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-roller-sprint-2m-roller-2-za
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada): `docs/policy-manifest.md` en el repositorio del daemon
- QuackPack (Arena races y cups): https://www.imundo.ch/quackpack/
