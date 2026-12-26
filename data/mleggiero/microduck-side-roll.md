# MLeggiero/microduck-side-roll

## Resumen

Microduck side roll es una política de control entrenada mediante aprendizaje por refuerzo que permite al robot Microduck de Pollen Robotics realizar una voltereta lateral (hacia la izquierda o la derecha) partiendo de la posición de pie y aterrizar de nuevo sobre sus pies. Lo publica el usuario MLeggiero en Hugging Face y se distribuye bajo licencia Apache 2.0, con el formato ONNX y la librería `microduck` como interfaz de carga.

El modelo resuelve una habilidad motora concreta y muy específica: una acrobacia de un solo giro que el robot no puede ejecutar con sus políticas de locomoción habituales. Su relevancia es doble: por un lado, demuestra el flujo de trabajo de políticas de refuerzo comunitarias para un robot de bajo coste; por otro, sirve de ejemplo de una política restringida a simulación, con métricas de éxito declaradas del 95 % de aterrizajes en simulación y del 74 % cuando se incluye el suavizado que aplica el software del robot.

Se trata de un modelo de robótica, no de un modelo de lenguaje: no genera texto ni razona sobre datos, sino que produce comandos de actuación para los servos del robot. El repositorio no incluye parámetros totales, longitud de contexto ni tipos de cuantización, porque estos conceptos no aplican a este tipo de política. Los únicos metadatos técnicos disponibles son el formato ONNX, el idioma inglés en la documentación y la etiqueta explícita `simulation-only`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con aprendizaje por refuerzo, exportada a ONNX (arquitectura de red no disponible) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de robótica; no hay ventana de contexto textual) |
| Tipos de cuantización | No disponible (los pesos se distribuyen en formato ONNX) |
| Idiomas soportados | Inglés (etiqueta `en` en los metadatos; la documentación está en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Pipeline | `robotics` |
| Librería | `microduck` |
| Etiquetas | `microduck`, `robotics`, `reinforcement-learning`, `onnx`, `simulation-only` |
| Tamaño del repositorio | 0,0 GB (según metadatos de Hugging Face) |
| Descargas / likes | 0 / 0 |
| Fecha de creación | 2026-12-26 |
| Última actualización | 2026-12-26 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red: únicamente indica que se trata de una política de aprendizaje por refuerzo exportada a ONNX y que se carga a través de la librería `microduck` y de la herramienta `robotctl`. No se especifican el número de capas, el tipo de red (por ejemplo MLP o transformer), el algoritmo de RL empleado, el número de pasos de entrenamiento ni la composición del conjunto de datos de simulación.

Sí se documentan los créditos técnicos: el robot, su modelo y el código base de entrenamiento son de Pollen Robotics; los modelos de servo son de Rhoban; y xinhuagu publicó la primera voltereta lateral para Microduck en su repositorio `my-microduck-journal`. El autor no indica si existió ajuste posterior (RLHF, DPO u otros), algo que en cualquier caso no aplica a una política de control. La innovación relevante es la propia habilidad: un giro completo de 360 grados lateral con recuperación de la postura de pie, ejecutado con comandos de dirección entre `0,-1,0` y `0,1,0`.

## Capacidades

- Ejecución de una voltereta lateral completa (giro de 360 grados) hacia la izquierda o hacia la derecha desde la postura de pie, aterrizando de nuevo sobre los pies.
- Selección de dirección mediante comandos: `--command 0,1,0` para la izquierda y `--command 0,-1,0` para la derecha.
- Integración como habilidad del robot a través de `robotctl`, con un tiempo de retención configurable (`--hold 0.6`).
- Funcionamiento exclusivamente en simulación; no hay evidencia de ejecución en hardware real.
- No soporta locomoción: la model card advierte explícitamente de que no debe cargarse en el slot `walk`.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües, por su naturaleza de política de control robótico.

## Casos de uso

- Demostración de acrobacias en simulación: la política permite reproducir una voltereta lateral completa en el simulador de Microduck con un 95 % de aterrizajes correctos, útil para vídeos de presentación y validación de comportamiento antes de pasar a hardware.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de una habilidad acrobática entrenada con el código base de Pollen Robotics, con métricas de éxito declaradas y comandos de dirección acotados.
- Base para entrenamiento de habilidades derivadas: el flujo de entrenamiento y la política exportada a ONNX pueden reutilizarse como punto de partida para giros más largos, recuperaciones o secuencias de acrobacias encadenadas.
- Evaluación de la cadena de despliegue `robotctl`: la política permite probar el ciclo completo de carga de una política comunitaria, asignación de comandos y ejecución controlada con `--hold`, sin necesidad de entrenar nada nuevo.
- Banco de pruebas de robustez frente al suavizado del software del robot: la diferencia entre el 95 % en simulación pura y el 74 % con el suavizado propio del robot cuantifica el impacto del filtrado de comandos, un dato útil para calibrar políticas de locomoción.
- Educación y divulgación en robótica de bajo coste: el caso ilustra de forma tangible cómo una política de refuerzo puede añadir una habilidad no prevista a un robot pequeño, con instrucciones de instalación de una sola línea.
- Pruebas de tolerancia a impactos en simulación: dado que la cabeza y el cuerpo golpean el suelo en cada giro, la política permite estudiar la carga mecánica de la secuencia antes de considerar una ejecución real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara dos tasas de éxito relacionadas con la tarea:

| Métrica | Valor |
|---|---|
| Aterrizajes correctos en simulación | ~95 % |
| Aterrizajes correctos con el suavizado del software del robot | ~74 % |
| Ejecución en robot real | No probada (0 ejecuciones documentadas) |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 0,0 GB según los metadatos de Hugging Face y la política se exporta a ONNX, por lo que su huella de memoria es pequeña, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. No se especifica hardware de entrenamiento ni de inferencia.
- Ejecución en GPU de consumo: no confirmada; el formato ONNX permite inferencia en CPU, pero la model card no detalla requisitos mínimos.
- Opciones de despliegue: la vía documentada es `robotctl`, con los comandos `robotctl policy add` y `robotctl robot do`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. El único parámetro temporal documentado es `--hold 0.6`, que fija la retención de la política durante la ejecución.
- Requisito de software: hace falta una versión reciente del software del robot que permita políticas de la comunidad.

## Comparativa con modelos similares

Únicamente se conoce una referencia previa en la información disponible: la primera voltereta lateral para Microduck publicada por xinhuagu en `my-microduck-journal`. No obstante, no se detallan parámetros, contexto, rendimiento ni licencia de esa política, por lo que la comparación cuantitativa no es posible.

| Modelo | Tipo | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Microduck side roll (MLeggiero) | Política de RL en ONNX | No disponible | No aplica | 95 % sin suavizado, 74 % con suavizado (simulación) | Apache 2.0 | Hugging Face, 0 descargas |
| Primera voltereta lateral de xinhuagu | Política de RL | No disponible | No aplica | No disponible | No disponible | Repositorio `my-microduck-journal` |

## Limitaciones y advertencias

- La política solo se ha probado en simulación y nunca se ha ejecutado en un Microduck real.
- La cabeza y el cuerpo golpean el suelo en cada giro, y la protección anti-caídas del robot permanece desactivada mientras se ejecuta la política; la model card recomienda usar una colchoneta gruesa y mantener una forma de cortar la alimentación.
- Requiere una versión reciente del software del robot que permita políticas de la comunidad.
- No puede caminar: no debe cargarse en el slot `walk`, sino añadirse como habilidad con los comandos indicados.
- El suavizado que aplica el software del robot reduce la tasa de éxito del 95 % al 74 %, una caída de 21 puntos porcentuales que conviene tener en cuenta antes de plantear una transferencia a hardware.
- Riesgo de alucinación y sesgos: no aplican en el sentido habitual, pero la política puede fallar en condiciones de simulación distintas de las de entrenamiento; no se documentan rangos de robustez.
- El vídeo asociado incluye los modelos 3D de Pollen Robotics y se distribuye bajo CC BY-NC-SA 4.0, es decir, con restricción de uso no comercial, a diferencia de la política, que es Apache 2.0.
- El modelo no tiene descargas ni valoraciones en el momento de redactar esta ficha, por lo que no existe validación independiente de sus métricas.

## Enlaces

- Hugging Face: https://huggingface.co/MLeggiero/microduck-side-roll
- Repositorio de Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Modelos de servo (Rhoban): https://github.com/Rhoban/bam
- Repositorio de referencia de xinhuagu: https://github.com/xinhuagu/my-microduck-journal
- Licencia del vídeo (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
