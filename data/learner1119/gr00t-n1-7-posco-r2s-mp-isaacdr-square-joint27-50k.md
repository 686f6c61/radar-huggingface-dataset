# learner1119/gr00t-n1.7-posco-r2s-mp-isaacdr-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-mp-isaacdr-square-joint27-50k` es una política robótica de una sola tarea publicada por el usuario `learner1119` en Hugging Face. Se construye sobre el modelo base GR00T N1.7 de 3B parámetros de NVIDIA (`nvidia/GR00T-N1.7-3B`), un modelo vision-language-action (VLA) diseñado para control robótico generalista, y lo especializa mediante ajuste fino supervisado para una tarea concreta: colocar un cuenco cuadrado (square saggar) sobre la bandeja derecha con el brazo y la mano derechos.

El interés de esta ficha es doble. Por un lado, documenta un caso real de especialización de un VLA de gran tamaño a una tarea de manipulación concreta mediante un pipeline de real2sim: los episodios de entrenamiento se generan con planificación de movimiento en un modelo MuJoCo derivado de los layouts y estados iniciales reales, complementados con episodios de domain randomization en Isaac Sim. Por otro, ejemplifica el formato de checkpoint que produce el ecosistema GR00T (horizonte de acción, representación de estado/acción en el espacio de efector final más articulaciones de la mano, configuración de modalidades en `modality.json`).

El repositorio ocupa 12,6 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta. No se dispone de información sobre licencia, idiomas ni pipeline en los metadatos de Hugging Face, por lo que muchos campos de esta ficha quedan marcados como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7; no se detalla la composición interna en la información disponible |
| Parametros totales | 3B (modelo base `nvidia/GR00T-N1.7-3B`); el checkpoint ajustado no declara un recuento propio |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de acción | 30 pasos |
| Representación de estado/acción | eef29: pose del sitio de la palma activa (lpalm/rpalm) en `arm_base_link` como xyz + dos primeras filas de R (9 dimensiones, cinemática directa del modelo `rim_v6 ffw_sh5`) + 20 articulaciones de la mano activa |
| Entrenamiento | 50.000 pasos, learning rate 1e-4, batch 32, VLM congelado, semilla 42, checkpoint cada 10.000 pasos, una NVIDIA B200 |
| Configuración | `gr00t_ffw_sh5_posco_task_square_h30_config.py` + `modality.json` en `meta/` del dataset |

## Arquitectura y entrenamiento

El checkpoint es un ajuste fino del modelo GR00T N1.7 de NVIDIA, un VLA de 3B parámetros que combina un backbone vision-language con un cabezal de acción. En este ajuste el VLM permanece congelado y solo se entrena la parte de política, con un horizonte de acción de 30 pasos. La representación de acción es híbrida: la pose del efector final se expresa como posición xyz más las dos primeras filas de la matriz de rotación (9 valores) en el marco `arm_base_link`, calculadas por cinemática directa sobre el modelo `rim_v6 ffw_sh5` a partir de las articulaciones comandadas, y se añaden las 20 articulaciones de la mano activa. En inferencia, los objetivos articulares se recuperan mediante cinemática inversa sobre el mismo modelo `rim_v6`.

Los datos de entrenamiento combinan dos fuentes. La primera son episodios de planificación de movimiento en un modelo MuJoCo de real2sim (`posco_square_round_tray_mp_real2sim_mujoco`), generados a partir de los mismos layouts y estados iniciales reales, con cada mano planificada con su propio brazo. La segunda son episodios de domain randomization en Isaac Sim sobre los layouts de entrenamiento compartidos, referenciados en `meta/episodes.jsonl` como `real_episode`. Se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras de entrada son la de la cabeza y la de la muñeca activa, renderizadas en MuJoCo. El entrenamiento se ejecutó durante 50.000 pasos con una única NVIDIA B200.

## Capacidades

- Manipulación robótica de una sola tarea: colocar el cuenco cuadrado sobre la bandeja derecha con el brazo y la mano derechos.
- Control de efector final con orientación parcial (xyz más dos filas de la matriz de rotación) y control articulado de la mano de 20 grados de libertad.
- Política multi-cámara: consume la vista de cabeza y la vista de la muñeca activa.
- Generalización limitada a los layouts de entrenamiento y a los 10 layouts reales reservados para evaluación; no es un modelo de propósito general.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo de pensamiento; al ser una política VLA, su salida es acción motora, no texto.

## Casos de uso

- Investigación en real2sim para manipulación: el checkpoint sirve como referencia de hasta dónde llega una política entrenada solo con episodios planificados en MuJoCo e Isaac Sim cuando se evalúa sobre layouts reales reservados, lo que permite medir la brecha sim2real de forma controlada.
- Evaluación de pipelines GR00T: al estar construido con la configuración `gr00t_ffw_sh5_posco_task_square_h30_config.py` y un `modality.json` concretos, es útil como ejemplo reproducible de cómo empaquetar un dataset y un checkpoint en el ecosistema GR00T N1.7.
- Benchmark de representaciones de acción: la codificación eef29 (pose de palma más articulaciones de mano con IK en inferencia) puede compararse contra políticas que predicen articulaciones directamente, usando esta como línea base.
- Automatización de una celda de pick-and-place acotada: en un entorno con los mismos layouts y utillaje (cuenco cuadrado, bandeja derecha, brazo derecho), la política puede desplegarse como controlador de la tarea sin planificación explícita en tiempo de ejecución.
- Estudio de domain randomization: los episodios Isaac Sim etiquetados como `real_episode` permiten analizar cuánta variabilidad visual aporta el renderizado fotorrealista frente al render de MuJoCo en el rendimiento final.
- Docencia y reproducción: con 12,6 GB en safetensors y un script de configuración explícito, es un caso manejable para cursos o laboratorios que quieran reproducir un ajuste fino de un VLA de 3B en una sola GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de pose ni comparaciones numéricas con otras políticas; solo describe la partición de datos (10 layouts reales reservados por tarea) sin reportar resultados sobre ellos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 3B parámetros en safetensors ocupa del orden de 6 GB en fp16 y alrededor de 12,6 GB en el repositorio completo, pero el checkpoint incluye componentes adicionales de política cuyo desglose no se detalla.
- GPU de entrenamiento documentada: una NVIDIA B200, 50.000 pasos, batch 32, VLM congelado.
- GPU recomendadas para inferencia: no disponibles. No se indica si el modelo cabe en GPU de consumo; dado el tamaño del repositorio (12,6 GB), una GPU consumer de 16 GB o más podría ser suficiente en teoría, pero no hay confirmación del autor.
- Opciones de despliegue: no se documentan. El ecosistema GR00T de NVIDIA suele desplegarse con sus propias herramientas de inferencia robótica, pero la model card no especifica vLLM, llama.cpp, Ollama, TGI ni ningún otro runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-mp-isaacdr-square-joint27-50k | 3B (base) | no disponible | Colocación de cuenco cuadrado, brazo derecho | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras políticas de una tarea del mismo autor | no disponible | no disponible | Tareas POSCO relacionadas | no disponible | no disponible |

No se dispone de datos de rendimiento de ninguna de las alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos, brazos ni layouts fuera de los contemplados en el entrenamiento.
- Entrenada exclusivamente con datos simulados (MuJoCo real2sim e Isaac Sim); el rendimiento en el mundo real no está cuantificado en la model card y la brecha sim2real puede ser significativa.
- Dependencia fuerte del modelo cinemático `rim_v6 ffw_sh5` y del utillaje concreto (cuenco cuadrado, bandeja derecha, brazo derecho); cualquier cambio de robot o de herramienta invalida la representación de estado/acción.
- Licencia no declarada: no puede asumirse uso comercial sin consultar al autor y al titular del modelo base.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de acciones fuera de distribución cuando la observación se aleja de los layouts de entrenamiento.
- Sesgos: no documentados; al ser un modelo entrenado en simulación, puede heredar sesgos de los layouts y estados iniciales elegidos.
- Sin métricas publicadas: no hay tasas de éxito ni intervalos de confianza, por lo que no es posible evaluar su idoneidad para producción sin una validación propia.
- Repositorio sin descargas ni likes: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-mp-isaacdr-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
