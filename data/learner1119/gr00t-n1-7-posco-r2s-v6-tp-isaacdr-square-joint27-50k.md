# learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr-square-joint27-50k

## Resumen

El repositorio `learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr-square-joint27-50k` contiene una política robótica de una sola tarea ("one-task policy") entrenada sobre la arquitectura GR00T N1.7, orientada a manipulación con brazo y mano diestra. La tarea concreta consiste en coger un saggar cuadrado (una bandeja refractaria industrial) con el brazo y la mano derechos y depositarlo sobre la bandeja derecha. El autor del repositorio es el usuario `learner1119`, y el modelo se distribuye en formato safetensors con un tamaño de repositorio de 12,6 GB.

El entrenamiento combina datos de teleoperación real con réplicas en simulación: los episodios reales del 12-09 se reproducen en el modelo MuJoCo de real2sim (`posco_square_round_tray_tp_real2sim_isaac_dr_v6`) y las imágenes se re-renderizan en Isaac Lab con domain randomization, manteniendo estados y acciones idénticos a los datos de MuJoCo v6. El checkpoint publicado corresponde a 50 000 pasos de entrenamiento (con guardado cada 10 000), ejecutado sobre una única NVIDIA B200, y emplea cámaras de cabeza y de muñeca activa.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje, sino de un artefacto de investigación en robótica con fines de reproducción de una tarea de pick-and-place. La model card no proporciona información sobre licencia, idiomas, benchmarks ni pipeline, por lo que muchos campos de la ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (política visuomotora para manipulación robótica; detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente fp32/bf16) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Acciones | 27 dimensiones (sufijo `joint27` en el nombre) |
| Cámaras de entrada | cabeza + muñeca activa (render Isaac DR) |
| Pasos de entrenamiento | 50 000 (checkpoint cada 10 000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Semilla | no disponible en el extracto |

## Arquitectura y entrenamiento

El modelo se basa en GR00T N1.7, una familia de políticas visuomotoras para robots humanoides y brazos manipuladores. La información disponible no detalla el número de parámetros, la composición interna de la red ni si emplea componentes tipo transformer, difusión o flow matching; únicamente se especifica que la política opera sobre un espacio de acciones de 27 dimensiones (articulaciones) y consume dos flujos de imagen (cámara de cabeza y cámara de muñeca activa). El checkpoint publicado corresponde a 50 000 pasos de entrenamiento sobre una NVIDIA B200, con guardado cada 10 000 pasos.

El dato más relevante del entrenamiento es la estrategia de real2sim con domain randomization: los episodios de teleoperación reales del 12-09 se reproducen en el modelo MuJoCo `posco_square_round_tray_tp_real2sim_isaac_dr_v6`, y las imágenes se re-renderizan en Isaac Lab aplicando randomización de dominio, mientras que los estados y acciones se mantienen idénticos a los de MuJoCo v6. Los layouts de entrenamiento corresponden a `layout_real_v6.json` (sha256 `961b7a1b...`), con las bandejas y el saggar recogido expresados en el marco del brazo. Se reservan 10 layouts reales por tarea como conjunto de evaluación (held out). No se indica si hubo RLHF, DPO ni ninguna fase de ajuste por preferencias, lo cual es esperable en una política de control.

## Capacidades

- Ejecución de una única tarea de pick-and-place: coger el saggar cuadrado con el brazo y la mano derechos y colocarlo sobre la bandeja derecha.
- Control articular de 27 dimensiones (joint space), adecuado para brazos con mano diestra.
- Percepción visuomotora a partir de dos cámaras: cabeza y muñeca activa.
- Generalización limitada a los layouts de entrenamiento y a los 10 layouts reales reservados; no se documenta generalización a objetos, tareas o entornos distintos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documenta modo "thinking", visión general, audio ni ninguna capacidad fuera del dominio robótico de la tarea.

## Casos de uso

- Reproducción de la tarea POSCO v6 en simulación: cargar el checkpoint en el entorno MuJoCo/Isaac Lab de real2sim para validar la política frente a los 10 layouts reales reservados y medir la tasa de éxito del pick-and-place.
- Evaluación de sim2real: desplegar la política en el brazo físico con la misma configuración de cámaras (cabeza y muñeca) para medir la brecha entre el dominio simulado con DR y el real.
- Benchmark interno de políticas GR00T N1.7: usar este checkpoint como referencia de una tarea concreta (saggar cuadrado sobre bandeja derecha) frente a otras variantes del mismo autor (TP, MP, GRP) en el mismo conjunto de layouts.
- Estudio de domain randomization: comparar el rendimiento del modelo entrenado con render Isaac DR frente a variantes sin DR, aislando el efecto de la randomización visual en la transferencia.
- Generación de datos sintéticos etiquetados: reutilizar los rollouts de la política en Isaac Lab para ampliar el dataset de entrenamiento con estados y acciones coherentes con la tarea.
- Docencia e investigación en manipulación diestra: emplear el checkpoint como ejemplo reproducible de pipeline real2sim (teleoperación real → MuJoCo → render Isaac Lab → política) para cursos o laboratorios de robótica.
- Pruebas de integración de hardware: validar la cadena de percepción (dos cámaras), el espacio de acciones de 27 dimensiones y la frecuencia de control antes de entrenar políticas propias sobre GR00T N1.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio pesa 12,6 GB en safetensors, por lo que la carga en memoria requiere al menos ese orden de magnitud, más el coste de los dos flujos de cámara y del entorno de simulación.
- GPU recomendadas: no se especifican. El entrenamiento se realizó en una NVIDIA B200; para inferencia se desconoce el mínimo, aunque por tamaño de pesos cabría esperar GPUs de gama alta (A100, H100, L40S) y posiblemente RTX 4090 con cuantización, sin confirmación del autor.
- ¿Cabe en GPU de consumo? No confirmado. El tamaño de 12,6 GB sugiere que una RTX 4090 (24 GB) podría alojar los pesos, pero se desconoce el overhead de las cámaras y del stack de inferencia.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica); el despliegue esperado es mediante el stack de GR00T/Isaac Lab y MuJoCo, sin instrucciones publicadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-isaacdr-square-joint27-50k | Política GR00T N1.7 | Pick-and-place saggar cuadrado (brazo derecho) | no disponible | no disponible | no disponible | Hugging Face (0 descargas) |
| Otras variantes del mismo autor (TP, MP, GRP) | Política GR00T N1.7 | Misma tarea, distintas configuraciones | no disponible | no disponible | no disponible | No verificadas en la información disponible |
| Políticas de manipulación tipo Diffusion Policy / ACT | Política visuomotora | Pick-and-place genérico | no disponible | no disponible | variable | Repositorios públicos |

No se dispone de datos cuantitativos (parámetros, contexto, rendimiento) de alternativas comparables en la información proporcionada, por lo que la comparación queda limitada a la categoría y a la tarea.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otros objetos, bandejas ni configuraciones de brazo distintas de las entrenadas.
- Sesgos conocidos: no documentados; en robótica, el sesgo principal es la sobrerrepresentación de los layouts de entrenamiento y de las condiciones de iluminación/textura del render Isaac DR.
- Riesgo de fallo en sim2real: la política se entrena sobre imágenes re-renderizadas con domain randomization; el rendimiento en el robot físico no está cuantificado en la model card.
- Idiomas: no aplica; no es un modelo de lenguaje y no se documenta interacción en lenguaje natural.
- Licencia: no disponible, lo que impide confirmar si el uso comercial está permitido. Se recomienda contactar con el autor antes de cualquier despliegue productivo.
- Reproducibilidad: la model card menciona una semilla pero el extracto no la incluye; el sha256 del layout está truncado (`961b7a1b...`), lo que dificulta la reproducción exacta.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación por terceros.
- Dependencia de hardware específico: entrenado en una B200; no se documentan requisitos mínimos de inferencia ni tiempos de ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr-square-joint27-50k
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios de código o demos.
