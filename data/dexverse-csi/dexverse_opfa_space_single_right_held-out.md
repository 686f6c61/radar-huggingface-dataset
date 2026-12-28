# Dexverse-CSI/DexVerse_OPFA_space_single_right_held-out

## Resumen

DexVerse_OPFA_space_single_right_held-out es un artefacto de política robótica publicado por Dexverse-CSI en Hugging Face dentro del pipeline `robotics`. Se trata de una política entrenada para manipulación diestra con una sola mano, en concreto la mano derecha, sobre el benchmark DexVerse de tareas de un solo brazo.

El elemento diferencial del repositorio es su espacio de representación: la política opera sobre un espacio latente de mano OPFA de 1024 dimensiones, reducido a sus 32 coordenadas principales. El entrenamiento cubrió 54 celdas (combinaciones tarea-mano) y se dejaron fuera explícitamente 6 celdas de evaluación no vistas durante el entrenamiento: FunctionalHammerStrike-v0 con shadow, FunctionalPourCan-v0 con allegro, GraspPot-v0 con leap, LiftLid-v0 con sharpa, OpenMicrowave-v0 con wuji y PickCube-v0 con inspire.

Es relevante porque ejemplifica el entrenamiento *cross-embodiment*: una misma política debe transferir entre morfologías de mano distintas usando un espacio latente compartido. El repositorio tiene un tamaño aproximado de 0,1 GB, lo que sugiere pesos compactos de política, no un modelo de lenguaje de gran escala. No hay información pública sobre licencia, idiomas ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | politica de robot para manipulacion diestra de un solo brazo; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (tamano del repo: 0,1 GB) |

## Arquitectura y entrenamiento

La model card describe el artefacto como una política para tareas de un solo brazo con la mano derecha, entrenada en el benchmark DexVerse. La representación de la mano es un espacio latente OPFA de 1024 dimensiones del que se utilizan sus 32 coordenadas principales, lo que actúa como cuello de botella de baja dimensión sobre la morfología de la mano. El entrenamiento abarcó 54 celdas tarea-mano y excluyó seis celdas reservadas para evaluación, con morfologías shadow, allegro, leap, sharpa, wuji e inspire.

La model card no detalla el tipo de red (transformer, difusión, MLP u otra), el número de parámetros, la composición del dataset, el número de demostraciones, ni si se empleó aprendizaje por refuerzo, imitación o técnicas de destilación. Indica únicamente que los ajustes de entrenamiento están en `settings.json`, fichero que no se incluye en la información disponible. Tampoco se documenta ninguna innovación técnica adicional más allá del uso del espacio latente OPFA compartido entre morfologías.

## Capacidades

- Generación de acciones de control para manipulación diestra con una mano derecha en tareas de un solo brazo.
- Operación en un espacio latente de mano compartido (OPFA, 1024-D, truncado a 32 componentes principales), pensado para transferencia entre morfologías de mano.
- Seis morfologías de mano aparecen en las celdas reservadas (shadow, allegro, leap, sharpa, wuji, inspire); no se confirma su cobertura en las 54 celdas de entrenamiento.
- Tareas identificadas en el repositorio: FunctionalHammerStrike-v0, FunctionalPourCan-v0, GraspPot-v0, LiftLid-v0, OpenMicrowave-v0 y PickCube-v0 (todas en celdas no usadas para entrenar).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.
- No se documentan capacidades multilingües.

## Casos de uso

- Evaluación de transferencia cross-embodiment: usar las seis celdas reservadas como protocolo de test para medir la degradación de la política al cambiar de morfología de mano (por ejemplo, de shadow a allegro en FunctionalPourCan-v0).
- Investigación en espacios latentes de mano: comparar el efecto de truncar el latente OPFA de 1024 a 32 dimensiones frente a representaciones de mayor dimensión en las mismas tareas.
- Línea base para políticas de un solo brazo: servir como referencia reproducible en tareas como PickCube-v0 o GraspPot-v0 antes de entrenar políticas específicas por mano.
- Generación de pares de entrenamiento sintéticos: ejecutar la política en simulación sobre las 54 celdas de entrenamiento para producir trayectorias y enriquecer datasets de manipulación diestra.
- Estudio de generalización a objetos y tareas no vistos: LiftLid-v0 y OpenMicrowave-v0 con sharpa y wuji permiten medir el comportamiento en tareas con contacto y articulación.
- Selección de morfología para una tarea concreta: comparar el rendimiento de la misma política sobre distintas manos en la tarea asignada a cada celda reservada.
- Integración en un pipeline de simulación para robótica de investigación: cargar los pesos (0,1 GB) en un entorno de benchmark DexVerse para barridos de hiperparámetros o ablaciones del espacio latente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el peso en memoria de los artefactos es reducido, pero se desconoce el estado de observación (imágenes, nubes de puntos) y su coste asociado.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño del repositorio sería esperable que sí, pero no hay datos de arquitectura ni de entrada.
- Opciones de despliegue: no disponible; el artefacto pertenece al pipeline `robotics`, no a un runtime de LLM, por lo que vLLM, llama.cpp, Ollama o TGI no aplican según la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye otros modelos comparables de manipulación diestra cross-embodiment con espacio latente de mano compartido ni resultados que permitan comparar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexVerse_OPFA_space_single_right_held-out | no disponible | no aplica | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no hay autorización explícita para uso comercial ni para redistribución; debe consultarse al autor antes de cualquier despliegue.
- Solo mano derecha y un único brazo: no cubre manipulación bimanual ni mano izquierda.
- Las seis celdas reservadas no se usaron para entrenar, por lo que el rendimiento en esas combinaciones tarea-morfoología es incierto y debe medirse.
- No se documenta el tipo de arquitectura, el número de parámetros ni las entradas del modelo (observaciones visuales, propiocepción, estado de la mano), lo que impide reproducir el entrenamiento solo con la model card.
- El fichero `settings.json` mencionado no está disponible en la información proporcionada; sin él no se pueden replicar los ajustes de entrenamiento.
- Riesgo de sobreajuste a las 54 celdas de entrenamiento y de sesgo hacia las morfologías allí presentes.
- Repositorio sin descargas ni likes y creado y actualizado el mismo día (2026-12-28): no hay evidencia pública de validación por terceros.
- No hay datos de benchmarks, latencias ni requisitos de hardware, por lo que no puede avalarse su uso en producción sin una evaluación propia.
- Al ser una política de control y no un modelo de lenguaje, no aplican consideraciones de alucinación textual, pero sí el riesgo de acciones fuera de distribución en estados no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexVerse_OPFA_space_single_right_held-out
- No se han encontrado otros enlaces (paper, blog, repositorio de código o demo) en la información disponible.
