# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-50k` es una política de robot de una sola tarea derivada de NVIDIA GR00T N1.7 (3B), publicada por el usuario `learner1119` en Hugging Face. La tarea concreta es depositar una bandeja cuadrada (square saggar) con el brazo y la mano derechos sobre la bandeja derecha. Se trata de un ajuste fino de una política visomotora sobre el modelo base GR00T N1.7, no de un modelo de lenguaje general.

La política opera sobre un espacio de acciones `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano de trabajo, con objetivos articulares absolutos. El entrenamiento se realizó durante 50.000 pasos con un horizonte de acción de 30, congelando el VLM del modelo base, sobre un único NVIDIA B200, con semilla 42 y checkpoints cada 10.000 pasos.

El interés de la ficha es acotado: documenta un artefacto de investigación de robótica (manipulación con datos sintéticos MuJoCo y despliegue en simulación). No hay información pública sobre licencia, idiomas, pipeline ni benchmarks, y el repositorio tiene cero descargas y cero likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política derivada de NVIDIA GR00T N1.7, modelo base de 3B) |
| Parametros totales | no disponible (modelo base GR00T N1.7: 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/accion | joint27: 7 articulaciones del brazo de trabajo + 20 articulaciones de la mano de trabajo |
| Horizonte de accion | 30 |
| Tamano del repositorio | 12,6 GB |
| Pipeline declarado | no disponible |

## Arquitectura y entrenamiento

El modelo se construye por ajuste fino del modelo base `nvidia/GR00T-N1.7-3B`, una política visomotora de NVIDIA orientada a manipulación robótica. La configuración de entrenamiento indicada en la model card es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset. El VLM del modelo base se mantiene congelado durante el ajuste, de modo que el entrenamiento afecta a las cabezas de acción y a la integración visomotora, no al codificador visión-lenguaje.

Los datos proceden del conjunto `MP_MuJoCo_GRP v6`: episodios de movimiento planificado (MP v6) ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la ruta planificada (sigma 0,15 rad, escala de longitud 1,0 s, banda lejana y banda cercana al agarre), donde la etiqueta es el comando ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y la pieza recogida en el marco del brazo, y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`); se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de la muñeca de trabajo (renderizado MuJoCo). El entrenamiento usó learning rate 1e-4, batch 32, semilla 42 y 50.000 pasos con checkpoint cada 10.000, en una NVIDIA B200.

## Capacidades

- Ejecución de una política de manipulación de una sola tarea: colocar la bandeja cuadrada (square saggar) con el brazo y la mano derechos sobre la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 del brazo + 20 de la mano de trabajo).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Consumo de observaciones visuales de dos cámaras (cabeza y muñeca de trabajo) en entorno MuJoCo.
- Robustez a variaciones de trayectoria inducidas por la banda gaussiana usada en la generación de datos (sigma 0,15 rad).
- No se documentan capacidades de tool calling, agentes, multilingüismo, razonamiento textual, visión general ni audio.

## Casos de uso

- Investigación en imitación visomotora: servir como referencia reproducible de ajuste fino de GR00T N1.7 sobre una tarea de pick-and-place con un espacio de acción articular de 27 dimensiones, útil para comparar configuraciones de entrenamiento.
- Evaluación de robustez ante variación de trayectoria: la banda gaussiana (sigma 0,15 rad) permite estudiar cómo generaliza la política a desviaciones respecto de la ruta planificada, midiendo tasa de éxito en los 10 layouts reservados.
- Simulación de manipulación bimanual asimétrica: aunque la política controla solo el brazo y la mano derechos, el escenario (bandeja sobre bandeja) es representativo de tareas de ensamblaje y apilado en MuJoCo.
- Generación de datos sintéticos y aumento de datasets: el pipeline MP + banda gaussiana documentado puede reutilizarse para producir episodios etiquetados con el comando ejecutado en nuevas tareas.
- Estudio de congelación del VLM: al mantener el backbone visión-lenguaje congelado, el modelo sirve para analizar cuánto rendimiento se obtiene solo con el ajuste de las cabezas de acción.
- Reproducción de experimentos en un solo acelerador: el entrenamiento en una única B200 con 50.000 pasos y checkpoints cada 10.000 facilita la replicación y el análisis de curvas de aprendizaje.
- Base para transferencia a hardware real: al usar layouts `real_episode` y un layout real reservado, el modelo puede emplearse como punto de partida para ajuste con datos reales del mismo montaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- Entrenamiento documentado: una NVIDIA B200, 50.000 pasos, batch 32, learning rate 1e-4, VLM congelado.
- VRAM de inferencia: no disponible. El repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá de la precisión de carga y del modelo base de 3B.
- GPU recomendadas: no disponible. El modelo base es de 3B, por lo que en teoría cabría en GPUs de consumo con suficiente VRAM, pero no hay datos publicados que lo confirmen para esta política.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al tratarse de una política robótica, el despliegue esperado es mediante el stack de GR00T y un simulador MuJoCo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-50k | no disponible (base 3B) | no disponible | Política de una tarea (square saggar) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política visomotora general | no disponible | Modelo base en Hugging Face |
| Otras políticas derivadas de GR00T N1.7 | no disponible | no disponible | Tareas de manipulación específicas | variable | no disponible |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas de colocar la bandeja cuadrada sobre la bandeja derecha.
- Entrenado principalmente con datos sintéticos de MuJoCo; el propio autor reserva 10 layouts reales por tarea para evaluación, lo que indica una brecha sim-to-real no resuelta.
- Sin licencia declarada: no se puede asumir permiso de uso comercial ni redistribución; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas; al no ser un modelo de lenguaje de propósito general, estas categorías no aplican directamente, pero tampoco hay evaluación de seguridad.
- Repositorio sin descargas ni likes y con pipeline no declarado: la reproducibilidad y el soporte de la comunidad no están verificados.
- Dependencia del stack GR00T y de MuJoCo para su ejecución; no es desplegable como un modelo de texto estándar.
- El espacio de acción está fijado a 27 articulaciones concretas (brazo y mano derechos); no es trasladable a otras morfologías sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la búsqueda web papers, blogs, repositorios o demos adicionales asociados a este modelo.
