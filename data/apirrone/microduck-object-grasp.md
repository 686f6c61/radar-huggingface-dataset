# apirrone/microduck-object-grasp

## Resumen

Microduck object-grasp es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo resuelve una tarea concreta de manipulación: recoger un objeto pequeño del suelo con el pico del robot y volver a una postura erguida sosteniéndolo. Se publica como un archivo ONNX exportado desde el repositorio de entrenamiento `pollen-robotics/microduck_rl`, con el normalizador de observaciones integrado en el propio grafo.

La política es episódica, opera a 50 Hz con observaciones de 65 dimensiones y 15 acciones, y ejecuta una secuencia de 3,0 segundos tras la cual el robot regresa por sí mismo a una pose de pie. El interés actual del modelo es acotado: demuestra un flujo completo de entrenamiento en simulación y despliegue en un robot real mediante el daemon `robotctl`, pero todavía no ha sido validado en hardware físico, solo en un ensayo de MuJoCo en CPU.

Por su naturaleza no es un modelo de lenguaje ni un modelo fundacional: es un controlador específico de tarea, con licencia no especificada, sin datos de idiomas y sin benchmarks de propósito general. Su relevancia radica en servir como referencia de cómo se empaqueta y distribuye una política RL para robótica de consumo dentro del ecosistema microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política episódica de 3,0 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto JSON (`manifest.json`, esquema 2) |
| Dimension de observacion | 65 |
| Dimension de accion | 15 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 3,0 s |
| Libreria | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La model card no detalla la topología de la red neuronal de la política; solo indica que se trata de una política episódica entrenada con aprendizaje por refuerzo y exportada a ONNX. El archivo `policy.onnx` incorpora el normalizador de observaciones dentro del grafo, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar. El manifiesto `manifest.json` sigue el esquema 2 del manifiesto de políticas de microduck, documentado en `docs/policy-manifest.md` del repositorio del daemon.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `worktree-object-grasp`, commit `05464117c`, exportado desde un checkout con cambios sin confirmar. La evaluación se llevó a cabo en un ensayo de MuJoCo sobre CPU (`scripts/object_grasp_rehearsal.py`) con servos modelados como BAM, retardo de comandos y sin aleatorización de dominio. El objeto de entrenamiento y evaluación es una caja de aproximadamente 2 x 2 x 1,6 cm y 12 g, situada entre 7 y 13 cm por delante del origen del tronco y con un desplazamiento lateral de ±3 cm, con pose inicial de la cabeza aleatoria.

## Capacidades

- Control locomotor y de manipulación para la tarea específica de recoger un objeto del suelo con el pico y volver a ponerse de pie.
- Ejecución episódica autónoma de 3,0 s con retorno a postura erguida al finalizar.
- Consumo de observaciones en bruto de 65 dimensiones con normalización integrada en el ONNX.
- Generación de 15 acciones de control a 50 Hz.
- Aceptación de comandos de tarea: `twist` (posición del objeto en el suelo, en metros, en el marco de orientación del robot) y `mouth` (ángulo de la boca en radianes respecto a HOME, de -0,087 cerrada a 0,524 abierta).
- Integración con el daemon `robotctl` mediante `robotctl policy add` y `robotctl robot do`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües, visión, audio ni modo de pensamiento.

## Casos de uso

- Demostración de recogida de objetos en simulación: la política se ejecuta en el ensayo MuJoCo para validar el pipeline completo de entrenamiento y exportación antes de probar en hardware.
- Despliegue en el robot microduck real mediante `robotctl`: instalación de la política con `robotctl policy add object-grasp apirrone/microduck-object-grasp` y ejecución con `robotctl robot do object-grasp` para pruebas de campo.
- Referencia para desarrolladores de políticas RL en microduck: el manifiesto y el ONNX sirven como plantilla para empaquetar nuevas políticas con normalizador integrado y esquema 2.
- Investigación en robótica de bajo coste: permite estudiar la robustez de políticas episódicas ante variaciones de batería y componentes (el ensayo reporta diferencias entre engranajes de plástico y batería a 6,5 V).
- Pruebas de integración del daemon `robotctl`: la política actúa como carga de trabajo realista para validar el ciclo de vida de políticas en el daemon.
- Evaluación comparativa de entornos de simulación: el ensayo con retardo de comandos y sin aleatorización de dominio sirve para medir la brecha sim-a-real antes de añadir randomización.

## Benchmarks y rendimiento

Resultados del ensayo de MuJoCo en CPU reportados en la model card (100 ensayos, caja de 2 x 2 x 1,6 cm y 12 g):

| Metrica | Resultado |
|---|---|
| held_at_end_on_feet_only | 98 / 100 |
| held_and_in_standing_pose | 96 / 100 |
| fell | 1 / 100 |
| time_to_standing_with_block_s | 1,16 s |
| all_plastic_gears_held | 99 / 100 |
| battery_6v5_held | 89 / 100 |
| battery_6v5_fell | 10 / 100 |
| not_tested | robot real y objetos distintos de una caja pequeña |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable en una política robótica específica de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política se ejecuta en CPU en el ensayo de MuJoCo.
- GPU recomendadas: no aplica para el despliegue previsto; la evaluación se realizó en CPU.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo ONNX de política, probablemente irrelevante para el caso de uso.
- Opciones de despliegue: daemon `robotctl` del ecosistema microduck (comandos `robotctl policy add` y `robotctl robot do`); ejecución en MuJoCo mediante `scripts/object_grasp_rehearsal.py`; runtime ONNX estándar para inferencia directa.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por paso); no se reportan cifras de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La política es específica del robot microduck y de la tarea de recogida con el pico, por lo que las alternativas serían otras políticas del mismo ecosistema (`pollen-robotics/microduck_rl`) o controladores clásicos de agarre, para los que no hay datos en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-object-grasp | no disponible | no aplica (episodio de 3,0 s) | 96/100 en pose erguida con bloque (sim) | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No validado en el robot real: la model card indica explícitamente que el hardware físico no se ha probado.
- Solo evaluado con una caja pequeña de 2 x 2 x 1,6 cm y 12 g; no se ha probado con otros objetos.
- El ensayo de evaluación no aplica aleatorización de dominio, lo que reduce la garantía de robustez ante variaciones reales.
- Degradación con batería a 6,5 V: 89/100 agarres correctos y 10 caídas, frente a 99/100 con engranajes de plástico.
- Licencia no especificada: no hay autorización explícita para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Exportado desde un checkout con cambios sin confirmar (commit `05464117c`), lo que dificulta la reproducibilidad exacta del entrenamiento.
- Sin información sobre sesgos, alucinación o limitaciones de idioma, al no ser un modelo de lenguaje.
- Dependencia del ecosistema microduck y del daemon `robotctl`; no es portable a otras plataformas sin adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apirrone/microduck-object-grasp
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `worktree-object-grasp`, commit `05464117c`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
