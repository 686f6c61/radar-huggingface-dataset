# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-round-joint27-50k` es una política de robótica de una sola tarea publicada por el usuario `learner1119` en Hugging Face, derivada del modelo base NVIDIA GR00T N1.7 (3B parámetros). El modelo aprende a colocar el "saggar" redondo (crisol cerámico de la siderúrgica POSCO) con el brazo y la mano izquierdos sobre la bandeja izquierda, mediante control a nivel de articulación (27 dimensiones: 7 del brazo + 20 de la mano).

Se trata de un fine-tuning de imitación sobre el checkpoint `nvidia/GR00T-N1.7-3B`, con el VLM congelado y entrenamiento únicamente de las cabezas de acción. El dataset combina episodios de MuJoCo con ruido gaussiano sobre la trayectoria planificada (sigma 0.15 rad) y retornos DART desde estado medido hacia la ruta del motion planner, con 10 layouts reales reservados por tarea para evaluación.

El interés de esta ficha es acotado: es un artefacto de investigación de un solo autor, sin descargas ni validación externa, útil como referencia de cómo se configura un fine-tuning de GR00T N1.7 para manipulación bimanual con horizonte de acción 30. No es un modelo de propósito general ni un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLM congelado + cabezas de acción tipo flow matching, según el modelo base NVIDIA) |
| Parametros totales | 3B (heredados del modelo base GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica a política robótica; horizonte de acción = 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje de uso directo) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de estado/acción | joint27 (7 articulaciones del brazo + 20 de la mano), objetivos absolutos |
| Tamano del repositorio | 12.6 GB |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T N1.7-3B, una política de visión-lenguaje-acción (VLA) que combina un backbone VLM congelado con un decodificador de acciones. En este fine-tuning el VLM permanece congelado y solo se entrenan las cabezas de acción, con horizonte de acción de 30 pasos, learning rate 1e-4, batch de 32 y semilla 42, durante 50.000 pasos en una única NVIDIA B200. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos provienen del dataset "MP_MuJoCo_GRP v6". Por un lado, episodios del motion planner (MP v6) ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la ruta planificada (sigma 0.15 rad, escala de longitud 1.0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando ejecutado. Por otro, los mismos episodios GRP v6 en crudo, etiquetados con un retorno desde el estado medido hacia la ruta del MP (DART, `posco_square_round_tray_mp_grp_dart_real2sim_mujoco_v6`). Se emplean los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, con bandejas y el saggar en el marco del brazo) y los episodios redondos de los layouts de entrenamiento compartidos. Las cámaras son la de cabeza y la de la muñeca activa, renderizadas en MuJoCo. Se reservan 10 layouts reales por tarea como conjunto de evaluación.

## Capacidades

- Ejecución de una única tarea de manipulación: colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Control a nivel de articulación con objetivos absolutos en 27 dimensiones (7 del brazo + 20 de la mano).
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Percepción visual desde dos cámaras (cabeza y muñeca activa) en entornos renderizados en MuJoCo.
- Seguimiento de trayectorias generadas por un motion planner con robustez ante ruido gaussiano en la ruta (sigma 0.15 rad).
- No soporta tool calling, function calling, agentes multi-paso, generación de texto ni capacidades multilingües: es una política robótica, no un LLM de uso conversacional.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de un fine-tuning de GR00T N1.7 con VLM congelado y horizonte de acción 30 para una tarea de pick-and-place.
- Manipulación bimanual en simulación: evaluar la política en MuJoCo sobre los 10 layouts reales reservados por tarea para medir generalización a configuraciones no vistas.
- Estudio de robustez ante ruido de trayectoria: analizar cómo afecta el entrenamiento con banda gaussiana (sigma 0.15 rad) al éxito en el agarre del saggar.
- Comparación de estrategias de datos: contrastar el etiquetado por comando ejecutado (MP con ruido) frente al etiquetado por retorno DART hacia la ruta del planner.
- Base para transferencia sim-to-real: el dataset mezcla datos real2sim (`real2sim_mujoco_v6`), lo que permite estudiar el gap entre simulación y realidad antes de desplegar en un brazo físico.
- Docencia y divulgación: ejemplo didáctico de configuración de GR00T N1.7 con `modality.json` y layout de articulaciones joint27 para tareas de manipulación de precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de seguimiento ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12.6 GB en safetensors, lo que sugiere pesos en precisión completa o alta para un modelo de 3B con cabezas de acción adicionales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se desconoce el requisito mínimo exacto.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 3B en FP16 requiere aproximadamente 6-7 GB solo para pesos, pero las cabezas de acción y el pipeline de GR00T pueden elevar el consumo; no hay datos publicados para esta variante.
- Opciones de despliegue: no disponible. GR00T N1.7 se distribuye habitualmente con su propio stack de inferencia (no vLLM ni llama.cpp, que están orientados a LLMs).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (gr00t-n1.7-posco-...) | 3B | Horizonte de acción 30 | Colocación de saggar redondo (1 tarea) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Política VLA generalista | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA (p. ej. RT-2, OpenVLA) | 3B-7B | no disponible | Manipulación generalista | variable | Hugging Face / repos públicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos del saggar redondo.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad; el artefacto es de un único autor.
- Licencia no declarada: no se puede asumir uso comercial; debe consultarse al autor o al modelo base NVIDIA GR00T N1.7.
- Entrenado principalmente en MuJoCo (renderizado): el gap sim-to-real no está cuantificado en la model card.
- Dependencia del layout: la política asume los layouts v6 y el marco del brazo; cambios en la disposición de bandejas o del saggar pueden degradar el comportamiento.
- Riesgo de alucinación de acciones: como toda política de imitación, puede generar comandos articulares fuera de distribución ante estados no vistos.
- Sin información sobre sesgos, idiomas ni seguridad: no aplica el marco de evaluación de LLMs, pero tampoco hay análisis de fallos publicado.
- Repositorio de 12.6 GB: requiere espacio y ancho de banda considerables para su descarga y evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-dart-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
