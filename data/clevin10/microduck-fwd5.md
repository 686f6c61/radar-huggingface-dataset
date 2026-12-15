# Clevin10/microduck-fwd5

## Resumen

`Clevin10/microduck-fwd5` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo de texto: se trata de un policy de locomoción exportado en formato ONNX que se carga en un slot de política del daemon `robotctl` para que el robot camine de forma continua ("perpetual policy") hasta que se le indique lo contrario.

El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a una frecuencia de 50 Hz, con el normalizador de observaciones ya integrado en el fichero `policy.onnx`, de modo que la entrada debe ser la observación cruda. Fue entrenado en el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `microduck-challenges` (commit `ea6c1d41e`, checkpoint 1000, semilla 1) usando `mjlab-microduck 0.1.0` como base, con 3072 entornos paralelos y hasta 3000 iteraciones del agente.

Su relevancia es acotada: es un artefacto de experimentación publicado por un autor individual, con 0 descargas y 0 likes en el momento de la consulta, y sin licencia declarada. Resulta útil como ejemplo reproducible de un pipeline de RL para robótica con exportación a ONNX y manifiesto de política versionado (schema 2), más que como componente listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada por reinforcement learning (arquitectura de red no detallada en la información disponible) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible (exportado en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) acompañado de `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

Datos operativos adicionales:

| Parámetro | Valor |
|---|---|
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Frecuencia de control | 50 Hz |
| Normalizador de observaciones | Integrado en `policy.onnx` (alimentar observaciones crudas) |
| Tarea de entrenamiento | `Mjlab-Sprint2m-MicroDuck` |
| Checkpoint | 1000 |
| Semilla | 1 |
| Entornos paralelos | 3072 |
| Iteraciones máximas del agente | 3000 |
| Framework base | `mjlab-microduck 0.1.0 @ 1efd853be` |
| Librería declarada | `microduck` |
| Pipeline | `robotics` |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de política ni si emplea actor-crítico con observaciones privilegiadas). Lo que sí se documenta es el procedimiento de entrenamiento: la política se entrena en el entorno `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `ea6c1d41e`, sobre la base `mjlab-microduck 0.1.0` en el commit `1efd853be`. La ejecución usa 3072 entornos simulados en paralelo, un máximo de 3000 iteraciones del agente, semilla 1, registro en TensorBoard y nombre de ejecución `fwd5`. El checkpoint publicado corresponde a la iteración 1000.

El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con el mismo `uv.lock` y la misma semilla produce una política "comparable", no los mismos pesos. Además, la exportación se realizó desde un checkout con cambios sin confirmar, lo que introduce una fuente adicional de divergencia respecto al código versionado. La política resultante es "perpetua": una marcha que se mantiene activa de forma indefinida hasta que se descarga o se sustituye en el slot correspondiente.

## Capacidades

- Locomoción continua del robot microduck: la política genera 14 acciones de control a 50 Hz a partir de 61 observaciones, manteniendo la marcha de forma indefinida hasta recibir una orden de parada o cambio de política.
- Integración directa con el daemon `robotctl`: se carga en un slot de política mediante `sudo robotctl policy load <slot> Clevin10/microduck-fwd5`.
- Normalización de observaciones incluida en el grafo ONNX, lo que elimina la necesidad de preprocesar la entrada en el lado del robot.
- Compatibilidad con el manifiesto de políticas de microduck en su schema 2 (`manifest.json`), lo que permite al daemon descubrir metadatos y parámetros de ejecución.
- Ejecución en inferencia ONNX, apta para hardware embebido del robot.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni uso de etiquetas think: no es un modelo de lenguaje.

## Casos de uso

- Marcha continua en el robot microduck: cargar la política en un slot con `robotctl policy load` y dejar que el robot avance de forma indefinida en una superficie plana, aprovechando que la política está diseñada como marcha perpetua a 50 Hz.
- Base para experimentos de locomoción en simulación: usar el ONNX exportado como política de referencia en el entorno `Mjlab-Sprint2m-MicroDuck` para comparar curvas de recompensa o como línea base frente a nuevas políticas entrenadas con otras semillas.
- Reproducción de pipelines de RL para robótica: emplear el bloque de entrenamiento documentado (`uv sync`, `uv run train ... --env.scene.num-envs 3072 --agent.max-iterations 3000 --agent.seed 1`) como plantilla para lanzar experimentos propios en el repositorio `microduck-challenges`.
- Validación de la cadena de exportación a ONNX y manifiesto: servir como caso de prueba para verificar que un pipeline de exportación produce un `policy.onnx` con normalizador embebido y un `manifest.json` conforme al schema 2.
- Pruebas de integración del daemon `robotctl`: usar la política como carga de prueba para validar la gestión de slots, la carga remota desde Hugging Face y el ciclo de vida de políticas en el daemon.
- Docencia y divulgación sobre RL aplicado a robótica: ilustrar el flujo completo observación-acción a 50 Hz, el papel de los entornos masivos (3072 en paralelo) y las limitaciones de reproducibilidad en entrenamiento con GPU.
- Evaluación de robustez de marchas: comparar el comportamiento de esta política con otras políticas del mismo repositorio de desafíos para estudiar sensibilidad a la semilla y al checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.0 GB y el artefacto principal es un `policy.onnx` de tamaño no documentado; por la naturaleza de una política de control de 61 entradas y 14 salidas, la huella esperada es pequeña, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. La inferencia se plantea en el propio robot mediante ONNX, no en GPU de servidor.
- Cabe en GPU de consumo: no disponible como dato confirmado; el despliegue previsto es en el hardware embebido del microduck, no en una GPU de consumo.
- Opciones de despliegue: runtime ONNX en el robot a través del daemon `robotctl` (`robotctl policy load <slot> Clevin10/microduck-fwd5`). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. El único dato temporal es la frecuencia de control de 50 Hz (periodo de 20 ms por paso de política).
- Requisitos de entrenamiento: el comando documentado usa 3072 entornos paralelos, lo que implica un entorno de simulación con GPU; no se especifica el modelo de GPU empleado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el propio repositorio `pollen-robotics/microduck-challenges` alberga otras políticas de la misma familia (mismo formato ONNX y mismo manifiesto), pero no se han proporcionado sus fichas ni métricas, por lo que no es posible establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clevin10/microduck-fwd5 | no disponible | no aplica | no disponible | no disponible | Hugging Face, 0 descargas |
| Otras políticas de microduck-challenges | no disponible | no aplica | no disponible | no disponible | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, no hay autorización clara para uso comercial ni para redistribución; debe contactarse con el autor antes de cualquier uso fuera de experimentación personal.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni informes de uso en robot real.
- Exportado desde un checkout con cambios sin confirmar: el artefacto publicado puede no corresponder exactamente al commit `ea6c1d41e`, lo que dificulta la auditoría y la reproducción exacta.
- No reproducibilidad bit a bit: el propio autor indica que reentrenar con la misma semilla produce una política comparable, no idéntica; no debe asumirse equivalencia exacta de comportamiento.
- Ámbito muy restringido: es una política de marcha para una tarea concreta (`Mjlab-Sprint2m-MicroDuck`) y un robot concreto; no hay evidencia de generalización a otros terrenos, cargas, velocidades o variantes de hardware.
- Ausencia de métricas de rendimiento: no se publican recompensas, tasas de éxito, distancias recorridas ni curvas de entrenamiento, por lo que no es posible evaluar su calidad frente a alternativas.
- Sin documentación de seguridad: no se describe el comportamiento ante fallos, pérdida de observaciones, saturación de acciones o superficies no vistas, aspectos críticos en un robot físico.
- Sin soporte multilingüe ni de texto: cualquier expectativa de uso como modelo de lenguaje es improcedente.
- Dependencia del daemon y del schema 2 del manifiesto: la carga requiere una versión de `robotctl` compatible con dicho schema; versiones distintas pueden rechazar el manifiesto.

## Enlaces

- Hugging Face: https://huggingface.co/Clevin10/microduck-fwd5
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: https://github.com/pollen-robotics/microduck-challenges/commit/ea6c1d41e
- Documentación del manifiesto de políticas (schema 2): `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa en la información disponible)
