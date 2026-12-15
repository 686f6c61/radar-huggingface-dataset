# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-square-joint27-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-square-joint27-50k` es un checkpoint de política robótica de tarea única derivado de GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), publicado por el usuario `learner1119` en Hugging Face. El modelo resuelve una tarea concreta de manipulación: colocar la "square saggar" (bandeja cuadrada) con el brazo y la mano derechos sobre la bandeja derecha, en un entorno de simulación Isaac Sim/Isaac Lab con aleatorización de dominio.

Técnicamente es un modelo de visión-lenguaje-acción (VLA) con el backbone VLM congelado y un cabezal de acción entrenado durante 50.000 pasos (checkpoint cada 10.000) sobre un horizonte de acción de 30 pasos. El espacio de estado y acción es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos. El repositorio ocupa 42,9 GB y contiene pesos en formato safetensors.

Su relevancia es acotada: no es un modelo de propósito general sino un artefacto de investigación reproducible para una tarea y una configuración de robot específicas, con 0 descargas y 0 likes en el momento de la consulta. Sirve como referencia de entrenamiento de políticas VLA con datos simulados y como punto de partida para experimentos de generalización a layouts reales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA basada en GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), backbone VLM congelado más cabezal de acción |
| Parámetros totales | no disponible (el backbone de referencia se denomina 3B en el identificador del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un modelo de visión-lenguaje-acción en el que el VLM permanece congelado durante el ajuste y se entrena únicamente el módulo de generación de acciones. La salida es un horizonte de acción de 30 pasos sobre un espacio conjunto de 27 articulaciones (7 del brazo derecho activo y 20 de la mano derecha), con objetivos articulares absolutos. La configuración de entrenamiento indicada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` ubicado en `meta/` del dataset.

Los datos de entrenamiento provienen de `MP_Isaac_DR_GRP v6`: episodios MP v6 ejecutados con una banda de trayectoria aleatoria gaussiana alrededor de la trayectoria planificada (sigma de 0,15 rad, escala de longitud de 1,0 s, con banda lejana y banda cercana al agarre), usando como etiqueta el comando ejecutado. Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), con bandejas y la pieza recogida expresadas en el marco del brazo. Los mismos comandos se ejecutan de nuevo en Isaac Sim PhysX (de donde se toman los estados y las poses de objetos) y se renderizan en Isaac Lab con aleatorización de dominio. La acción es idéntica a la de los datos MuJoCo v6. Se incluyen los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de la muñeca activa, con render de aleatorización de dominio de Isaac.

Hiperparámetros: semilla 42, 50.000 pasos, checkpoint cada 10.000 pasos, tasa de aprendizaje 1e-4, tamaño de lote 32, entrenado en una única NVIDIA B200.

## Capacidades

- Generación de acciones de manipulación robótica en espacio articular (`joint27`) con horizonte de 30 pasos.
- Control de brazo de 7 articulaciones y mano de 20 articulaciones con objetivos articulares absolutos.
- Percepción visual multimodal a partir de dos cámaras: cabeza y muñeca activa.
- Ejecución de una única tarea: colocar la pieza cuadrada con el brazo y la mano derechos sobre la bandeja derecha.
- No dispone de generación de texto libre, razonamiento conversacional, tool calling, function calling ni capacidades de agente multi-paso.
- No se declara soporte multilingüe ni capacidades de visión general fuera del bucle de control robótico.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación de políticas VLA en simulación: el checkpoint permite reproducir la tarea de colocación de la pieza cuadrada en Isaac Sim/Isaac Lab y comparar curvas de éxito frente a otros checkpoints de la misma serie (10k, 20k, 30k, 40k, 50k).
- Estudio de aleatorización de dominio: al haberse entrenado con bandas gaussianas de trayectoria y render con DR, sirve para medir la sensibilidad de la política a variaciones de trayectoria (sigma 0,15 rad) y de apariencia.
- Transferencia sim-to-real controlada: los 10 layouts reales reservados por tarea permiten cuantificar la brecha entre el entorno simulado y el real antes de desplegar la política en hardware.
- Línea base para comparativas de arquitectura: al mantener el VLM congelado y variar solo el cabezal de acción, es un punto de referencia para experimentos sobre representaciones de acción (joint27 frente a espacio cartesiano).
- Generación de datos sintéticos de manipulación: la política puede ejecutar rollouts en Isaac para producir trayectorias etiquetadas adicionales con las que ampliar el dataset de entrenamiento.
- Docencia e investigación en robótica: caso reproducible de extremo a extremo (dataset, configuración, hiperparámetros, semilla y hardware) para estudiar el ajuste de políticas VLA de tarea única.
- Integración en pipelines de evaluación automatizada: el checkpoint puede cargarse en un bucle de evaluación por lotes en Isaac Lab para medir tasa de éxito por layout sin intervención humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 42,9 GB, lo que sugiere pesos en precisión alta o varios ficheros de checkpoint; no se detalla el desglose por fichero.
- GPU de entrenamiento declarada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible. Por el tamaño del repositorio, es previsible que no quepa en GPU de consumo sin cuantización, pero no hay datos confirmados.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan. Al ser una política VLA de GR00T N1.7, el despliegue esperado es mediante el stack de GR00T/Isaac, no mediante servidores de inferencia de texto como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`gr00t-n1.7-posco-r2s-v6-...-50k`) | no disponible | no disponible | Colocación de pieza cuadrada, `joint27`, horizonte 30 | no disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` (modelo base) | 3B (según el identificador) | no disponible | VLA generalista de robótica | no disponible en la información proporcionada | Hugging Face (referenciado en la model card) |
| Otros checkpoints de la misma serie (10k, 20k, 30k, 40k) | no disponible | no disponible | Misma tarea, distinto número de pasos | no disponible | No confirmada su publicación |

## Limitaciones y advertencias

- Modelo de tarea única: no generaliza a otras tareas, objetos, bandejas ni configuraciones de robot distintas de la descrita.
- Entrenado íntegramente en simulación (Isaac Sim PhysX e Isaac Lab): el rendimiento en el mundo real no está cuantificado en la información disponible, más allá de la existencia de 10 layouts reales reservados.
- Licencia no especificada: no puede asumirse uso comercial sin consultar al autor y las condiciones del modelo base `nvidia/GR00T-N1.7-3B`.
- Sin métricas publicadas: no hay tasas de éxito, curvas de entrenamiento ni comparativas numéricas en la model card.
- Repositorio de 42,9 GB: coste de almacenamiento y de transferencia elevado para pruebas rápidas.
- 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente.
- Dependencia fuerte del stack de simulación: la política asume observaciones de cámara de cabeza y muñeca con el render y la aleatorización de dominio de Isaac; cambios en la cámara o en la iluminación pueden degradar el comportamiento.
- Riesgo de sobreajuste a los layouts de entrenamiento: los layouts compartidos y los 10 reservados son el único marco de evaluación descrito.
- Sesgos: no disponibles. Al ser un modelo de control robótico, los sesgos relevantes serían de dominio (geometrías, materiales y físicas simuladas) más que lingüísticos.
- Riesgo de alucinación: no aplica en el sentido habitual; el riesgo equivalente es la generación de trayectorias inviables o inseguras fuera de la distribución de entrenamiento.
- Idiomas: no aplica; no hay interfaz de lenguaje natural documentada.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacphys-square-joint27-50k
- Modelo base referenciado en la model card: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
