# learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s44-80k

## Resumen

`learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s44-80k` es un checkpoint de una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot 0.4.4. El modelo aprende a controlar un brazo robótico con mano antropomórfica de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha) para realizar la tarea de colocar un saggar cuadrado en la bandeja derecha, en un entorno simulado en MuJoCo que replica la configuración real (modelo real2sim con la pantalla derecha como muro de colisión).

El entrenamiento se realizó sobre un dataset mixto de 90 episodios: 45 episodios de teleoperación humana reproducidos en el modelo MuJoCo v7 y 45 episodios de "Plain MP" (trayectorias del planificador v7 sin esperas), todos sobre los mismos 45 layouts reales. Se entrenó durante 80.000 pasos con semilla 44 en una NVIDIA B200, guardando un checkpoint cada 10.000 pasos.

El interés de este repositorio es acotado: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigación reproducible para experimentos de aprendizaje por imitación en manipulación robótica. Su relevancia radica en documentar una comparativa de datos (teleoperación frente a planificación) sobre una tarea concreta de ensamblaje industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, pesos y estadísticas de normalización) |
| Entrada visual | Cámaras head + right wrist, render MuJoCo, imágenes 192 x 336 |
| Espacio de estado/acción | joint27: brazo derecho 7 + mano derecha 20, objetivos articulares absolutos |
| Tamaño del repo | 0,6 GB |
| Checkpoints | Cada 10.000 pasos hasta 80.000 |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un chunk de 30 acciones futuras a partir de observaciones visuales y propioceptivas, lo que reduce el error de acumulación típico del control paso a paso. La entrada combina imágenes de dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336 píxeles, y el estado articular de 27 dimensiones. La salida son objetivos articulares absolutos normalizados con media y desviación estándar calculadas sobre el dataset.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32 y 80.000 pasos en una NVIDIA B200. El dataset `posco_r2s_v7_mixtp45d0n45_m45_square_joint27` contiene 45 episodios de teleoperación humana reproducidos en el modelo MuJoCo v7 más 45 episodios del planificador "Plain MP" sin esperas, todos sobre los mismos 45 layouts reales. El entorno simulado incluye el saggar de 400 g y la pantalla derecha como muro de colisión. No se documenta uso de RLHF, DPO ni refuerzo; el aprendizaje es puramente por imitación supervisada.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado en la bandeja derecha.
- Generación de chunks de 30 acciones articulares absolutas para 27 grados de libertad.
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con estado articular.
- Operación en simulación MuJoCo con modelo real2sim.
- No soporta tool calling, ni agentes multi-paso, ni capacidades multilingües, ni visión general fuera del dominio de la tarea.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Reproducción de experimentos de imitación: sirve para replicar la comparativa entre datos de teleoperación y datos de planificación sobre los mismos 45 layouts, evaluando qué fuente de datos produce políticas más robustas.
- Evaluación de políticas en simulación: permite medir tasas de éxito de la tarea de colocación del saggar en MuJoCo antes de transferir a un robot físico.
- Estudio de chunking de acciones: con chunk de 30 pasos, se puede analizar el compromiso entre reactividad y estabilidad en tareas de contacto.
- Benchmark interno de manipulación diestra: el espacio joint27 (brazo más mano de 20 grados) permite comparar controladores de mano antropomórfica en tareas de agarre y colocación.
- Base para fine-tuning en tareas de ensamblaje industrial: el checkpoint puede servir como inicialización para tareas relacionadas con saggars o bandejas en el mismo entorno real2sim.
- Análisis de sensibilidad a la cámara: al depender de dos vistas concretas, es útil para estudiar cómo afecta la oclusión o el cambio de punto de vista al rendimiento de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,6 GB y contiene pesos de una política ACT, por lo que la inferencia cabe holgadamente en GPUs de consumo, aunque no se especifica el consumo exacto.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos.
- GPU recomendadas para inferencia: cualquier GPU con al menos unos pocos GB de VRAM; no se detalla un mínimo oficial.
- Despliegue: el checkpoint está en formato PyTorch (`model.pt`) para LeRobot 0.4.4; no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s44-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas, 0 likes |
| Otros checkpoints ACT de LeRobot | ACT | no disponible | chunk configurable | según repo | no disponible |
| Políticas de imitación tipo Diffusion Policy | Diffusion Policy | no disponible | horizonte configurable | según repo | no disponible |

No se dispone de datos comparativos publicados para este checkpoint concreto; la comparativa queda limitada a la categoría de políticas de imitación ACT y Diffusion Policy, sin cifras de rendimiento verificables.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza fuera de la colocación del saggar cuadrado en la bandeja derecha en el modelo MuJoCo v7.
- Entrenado íntegramente en simulación (real2sim); el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas de éxito publicadas; no hay evidencia cuantitativa de robustez ante variaciones de layout, iluminación o peso del saggar.
- Depende de dos cámaras concretas (cabeza y muñeca derecha) y de resolución fija 192 x 336; cambios en la configuración de sensores invalidan la política.
- El dataset mezcla teleoperación y planificación sin pesos documentados; el efecto de cada fuente no está cuantificado en la model card.
- Riesgo de sobreajuste a los 45 layouts del dataset; no se documenta evaluación en layouts no vistos.
- Repositorio sin descargas ni likes y con fecha de creación posterior a la actualidad indicada en los metadatos, lo que sugiere un artefacto de investigación no validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s44-80k
- LeRobot (librería referenciada): no disponible en la información proporcionada
- Dataset `posco_r2s_v7_mixtp45d0n45_m45_square_joint27`: no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible en la información proporcionada
