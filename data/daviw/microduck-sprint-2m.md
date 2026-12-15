# Daviw/microduck-sprint-2m

## Resumen

microduck-sprint-2m es una política de control robótico en formato ONNX desarrollada por el usuario Daviw, consistente en un fine-tune de la política Kyry10/microduck-arena-lab (a su vez derivada de HannesVonEssen/microduck-running) para el robot bípedo microduck de Pollen Robotics. El modelo implementa una marcha perpetua de sprint a 2 metros que se ejecuta de forma continua hasta que se le indica lo contrario, cargándose en una ranura de política del demonio del robot.

La política opera a 50 Hz con un espacio de observación de 61 dimensiones y un espacio de acción de 14 dimensiones, y está entrenada mediante aprendizaje por refuerzo dentro del repositorio pollen-robotics/microduck_rl. El artefacto principal es un archivo policy.onnx con el normalizador de observaciones integrado, por lo que acepta observaciones en bruto sin preprocesado adicional, y un manifest.json que sigue el esquema 2 del manifiesto de políticas de microduck.

Su relevancia es acotada pero específica: se trata de un ejemplo reproducible de fine-tuning de políticas de locomoción para robótica de bajo coste, empaquetado para despliegue directo en hardware mediante el comando robotctl policy load, sin dependencias de frameworks de inferencia de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (arquitectura de red no detallada) |
| Parámetros totales | no disponible (el nombre "2m" sugiere ~2 millones, sin confirmar) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (esquema 2) |
| Frecuencia de control | 50 Hz |
| Espacio de observación | 61 dimensiones |
| Espacio de acción | 14 dimensiones |
| Modelo base | Kyry10/microduck-arena-lab (fine-tune) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red neuronal de la política. Se trata de una política de control entrenada mediante aprendizaje por refuerzo (tags: reinforcement-learning) en el repositorio pollen-robotics/microduck_rl, rama main, commit 5cee942d8. La cadena de fine-tuning documentada es HannesVonEssen/microduck-running, seguida de Kyry10/microduck-arena-lab, y finalmente este modelo Daviw/microduck-sprint-2m.

El modelo se exporta a ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el consumidor alimenta observaciones sin normalizar y obtiene las 14 acciones directamente. El comportamiento es perpetuo: la política ejecuta la marcha de sprint de forma indefinida hasta que el demonio del robot la descarga o la sustituye. No se han publicado detalles sobre número de tokens, composición del dataset, algoritmo de RL, ni si hubo etapas de recompensa específicas para el sprint de 2 metros.

## Capacidades

- Locomoción bípeda: genera una marcha de sprint de 2 metros para el robot microduck a 50 Hz.
- Control continuo perpetuo: la política se ejecuta de forma indefinida hasta recibir una orden de parada o cambio de política.
- Consumo de observaciones en bruto: el normalizador integrado en policy.onnx elimina la necesidad de preprocesado externo.
- Integración con el demonio microduck: compatible con robotctl policy load para carga en una ranura de política.
- Exportación ONNX: permite inferencia portable sin depender de frameworks de RL.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Demostración de locomoción en el robot microduck: cargar la política en una ranura con robotctl policy load y ejecutar el sprint de 2 metros como gait perpetua para validar el hardware y el demonio de control.
- Investigación en aprendizaje por refuerzo para robótica: usar la cadena de fine-tuning (running → arena-lab → sprint-2m) como referencia reproducible para estudiar cómo se especializa una política de marcha mediante fine-tuning sucesivos.
- Punto de partida para nuevos fine-tunes: emplear esta política como base para entrenar variantes de marcha (cambios de velocidad, terreno o estilo) sobre el mismo espacio de observación de 61 dimensiones y acción de 14 dimensiones.
- Benchmark de control a 50 Hz: medir latencia de inferencia ONNX y estabilidad de la marcha en el robot real como línea base frente a otras políticas del ecosistema microduck.
- Integración en pipelines de robótica educativa: desplegar la política mediante el manifiesto esquema 2 en entornos docentes donde se requiera una marcha funcional sin entrenamiento adicional.
- Validación de compatibilidad ONNX: comprobar que el normalizador embebido y el formato del manifiesto funcionan correctamente en el demonio antes de desplegar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0.0 GB) y el nombre "2m", el modelo es muy pequeño y probablemente se ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: no disponible; no se requiere GPU para una política ONNX de este tamaño.
- Compatibilidad con GPU de consumo: presumiblemente sí, aunque no hay datos confirmados.
- Opciones de despliegue: demonio microduck con robotctl policy load (integración nativa); inferencia ONNX Runtime en cualquier plataforma compatible con ONNX.
- Latencia y throughput: no disponibles; el requisito de control es de 50 Hz (20 ms por ciclo), pero no se han publicado mediciones reales.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acción | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Daviw/microduck-sprint-2m | Política RL (ONNX) | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face |
| Kyry10/microduck-arena-lab | Política RL (modelo base) | no disponible | no disponible | no disponible | Hugging Face |
| HannesVonEssen/microduck-running | Política RL (origen de la cadena) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de un despliegue productivo.
- Modelo con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de pruebas reportadas en hardware real.
- Arquitectura interna no documentada: no se conocen el número exacto de parámetros, la topología de red ni el algoritmo de entrenamiento.
- Comportamiento perpetuo: la política ejecuta la marcha hasta que se le indica lo contrario; es necesario gestionar explícitamente la parada desde el demonio.
- Especialización estrecha: está entrenada para un sprint de 2 metros en el robot microduck; no es transferible a otros robots ni tareas sin reentrenamiento.
- Sin datos de robustez: no hay información sobre comportamiento ante terrenos irregulares, perturbaciones o fallos de sensores.
- Riesgo de alucinación no aplica (no es un modelo de lenguaje), pero sí existe riesgo de inestabilidad de la marcha no cuantificado.
- Dependencia del ecosistema microduck: el manifiesto sigue el esquema 2 del demonio de Pollen Robotics, por lo que la integración está ligada a ese software.

## Enlaces

- Hugging Face: https://huggingface.co/Daviw/microduck-sprint-2m
- Modelo base: https://huggingface.co/Kyry10/microduck-arena-lab
- Modelo origen de la cadena: https://huggingface.co/HannesVonEssen/microduck-running
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: pollen-robotics/microduck_rl (rama main, commit 5cee942d8)
