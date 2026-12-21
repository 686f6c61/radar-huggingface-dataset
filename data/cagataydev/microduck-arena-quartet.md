# cagataydev/microduck-arena-quartet

## Resumen

`cagataydev/microduck-arena-quartet` es una política de control robótico en formato ONNX publicada por el usuario cagataydev dentro del ecosistema MicroDuck de Pollen Robotics. No es un modelo de lenguaje: es un controlador de red neuronal entrenado para coordinar cuatro robots bípedos tipo MicroDuck en una coreografía de 20 segundos ("The Tipsy Barbershop Quartet") para el evento Got a Talent de la MicroDuck Arena. Deriva del modelo base `cagataydev/microduck-002-drunk-duck-v4`, cuyos pesos permanecen congelados.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de exportación de una política de locomoción a un formato de inferencia estandarizado (ONNX) y de validación en un simulador con evaluador propio. El repositorio incluye el ONNX, un manifiesto, el timeline de la coreografía, el resultado oficial y los datos de la prueba local. El tamaño del repositorio es de 0.0 GB y no se dispone de información sobre parámetros, arquitectura interna ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (controlador); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control) |
| Tipos de cuantizacion | no disponible (exportación a ONNX; el autor indica que los pesos entrenados permanecen congelados) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) |
| Entradas / salidas | 61 entradas y 14 articulaciones en el entorno Arena (adaptadas desde 65 entradas / 15 salidas del controlador original) |
| Modelo base | `cagataydev/microduck-002-drunk-duck-v4` |
| Pipeline | robotics |
| Libreria | microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, tipo de red, número de parámetros ni datos de entrenamiento). Lo que sí se documenta es el proceso de adaptación: el exportador `arena_export.py` transforma un controlador original de 65 entradas y 15 salidas al formato de la Arena, con 61 entradas y 14 articulaciones. Durante esa adaptación se fija un pico cerrado y estacionario y se elimina la acción de pico; los 13 valores de comando restantes provienen de la Arena. La red entrenada no se modifica.

La política se apoya en el stack de control y la marcha entrenada de Pollen Robotics (`pollen-robotics/microduck-training`). El autor referencia la revisión fuente y los digests en `source.json` para trazar el origen de la política original.

## Capacidades

- Control de locomoción y coordinación de cuatro robots MicroDuck en una coreografía de 20 segundos.
- Ejecución de una secuencia con turnos de "canto", propagación de una ondulación a lo largo de la fila y acorde final, según el timeline original de cuatro partes.
- Mantenimiento de la postura: los cuatro performers permanecieron de pie durante los 1.000 fotogramas de la traza oficial.
- Inferencia en formato ONNX, ejecutable mediante el evaluador de la Arena.
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Evaluación reproducible en simulador: ejecutar `uv run arena score policy.onnx --event got-a-talent --timeline timeline.json` en un checkout de la Arena permite puntuar la política con el evaluador oficial y comparar resultados entre revisiones.
- Coreografía multi-robot en simulación: sirve como referencia para coordinar varios agentes con un mismo controlador y un timeline compartido en eventos de tipo exhibición.
- Estudio de exportación de políticas: el par `arena_export.py` + `source.json` documenta cómo adaptar un controlador de 65/15 a 61/14 sin reentrenar, útil como plantilla para otros proyectos.
- Investigación en control de locomoción bípeda: la traza de 1.000 fotogramas con los cuatro robots en pie es un punto de partida para analizar estabilidad y sincronización.
- Benchmarking de stacks de simulación: comparar los resultados locales (`local.json`) con los oficiales (`result.json`) permite medir diferencias numéricas y de hardware entre entornos.
- Docencia y demos: el replay (`replay.mp4`) y el manifiesto (`manifest.json`) facilitan presentar el flujo completo de una política entrenada hasta su validación en arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.). Los únicos datos de rendimiento son los del evento:

| Metrica | Resultado |
|---|---|
| Duracion de la actuacion | 20 s |
| Performers | 4 |
| Fotogramas en pie (traza oficial) | 1.000 de 1.000 por performer |
| Prueba local de 20 s | 4 de 4 completada, todos en pie |
| Evaluador | Arena stage evaluator (servidor oficial de la Arena) |
| Clasificacion | decidida por voto del publico |

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0.0 GB y la política es un ONNX de control, por lo que la huella debería ser mínima, aunque no se publican cifras.
- GPU recomendadas: no disponibles; al ser una política de control en ONNX, la inferencia puede ejecutarse en CPU.
- Compatibilidad con GPU de consumo: no documentada; previsiblemente sí por el tamaño reducido, sin datos confirmados.
- Opciones de despliegue: evaluador de la MicroDuck Arena (`uv run arena score ...`) y runtime ONNX estándar; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor advierte que las diferencias de hardware y numéricas pueden alterar el resultado.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único pariente documentado es su modelo base:

| Modelo | Relacion | Formato | Contexto | Licencia |
|---|---|---|---|---|
| `cagataydev/microduck-arena-quartet` | Adaptacion para Arena (61 entradas / 14 articulaciones) | ONNX | no aplica | no disponible |
| `cagataydev/microduck-002-drunk-duck-v4` | Modelo base (65 entradas / 15 salidas) | no disponible | no aplica | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: el autor indica explícitamente que no se utilice esta exportación para controlar un robot físico.
- Los comandos de la competición difieren de la rutina original del dashboard, por lo que el comportamiento no es transferible sin revisión.
- La clasificación final depende del voto del público, no de una métrica objetiva.
- El resultado puede variar por diferencias de hardware y numéricas entre el entorno local y el servidor oficial de la Arena.
- Licencia no disponible: no puede confirmarse el permiso de uso comercial.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma porque no aplican a una política de control; tampoco se publican parámetros, arquitectura interna ni datos de entrenamiento.
- La adaptación fija el pico cerrado y elimina su acción, lo que restringe las capacidades del controlador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cagataydev/microduck-arena-quartet
- Modelo base: https://huggingface.co/cagataydev/microduck-002-drunk-duck-v4
- Revision original de la politica: https://huggingface.co/cagataydev/microduck-002-drunk-duck-v4/tree/af44c6a71fe280288e06b0428bf98004be31ea4f
- MicroDuck Arena (Space): https://pollen-robotics-microduck-arena.hf.space
- Repositorio de la Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena/tree/a49419a8911052d75628072a38fd3acf1b37abeb
- Replay del evento: https://huggingface.co/spaces/pollen-robotics/microduck-arena#/r/01MAB53VKQN1PN058HCNTA
- Stack de entrenamiento MicroDuck: https://huggingface.co/pollen-robotics/microduck-training
- Revision enviada: https://huggingface.co/cagataydev/microduck-arena-quartet/tree/6d20dd62ac8c87b846028d7ed34403dfeb7e0b56
- Ficheros del repositorio: `policy.onnx`, `manifest.json`, `timeline.json`, `result.json`, `local.json`, `source.json`, `arena_export.py`, `replay.mp4`, `poster.png`
