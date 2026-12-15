# learner1119/gr00t-n1.7-posco-r2s-v6-tp-mujocodr-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-tp-mujocodr-square-joint27-50k` es una política robótica de tarea única ("one-task policy") derivada de NVIDIA GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), publicada por el usuario `learner1119` en Hugging Face. Su cometido concreto es depositar un "square saggar" (un tipo de bandeja/vasija industrial) con el brazo y la mano derechos sobre la bandeja derecha, en el contexto de un entorno de laboratorio POSCO v6 (TP frente a MP y GRP).

El modelo ha sido ajustado (fine-tuning) sobre el backbone GR00T N1.7 con el VLM congelado, entrenado en una única NVIDIA B200 durante 50.000 pasos con learning rate 1e-4, batch 32, semilla 42 y horizonte de acción de 30 pasos. Los datos proceden de episodios de teleoperación real (12-09) reproducidos en un modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_mujoco_dr_v6`) con randomización de dominio (colores e iluminación de los datos Isaac DR) y re-renderizado de imágenes en MuJoCo, manteniendo estado y acción idénticos a los datos MuJoCo v6.

Es relevante porque muestra el patrón habitual de despliegue de políticas robóticas basadas en VLM: partir de un modelo generalista (GR00T N1.7-3B), congelar el backbone visual-lenguaje y entrenar una cabeza de acción específica para una tarea de manipulación concreta con espacio de acciones `joint27` (7 articulaciones del brazo + 20 de la mano) y cámaras de cabeza y muñeca. El repositorio ocupa 65,7 GB y no tiene descargas ni "likes" en el momento de la consulta, lo que sugiere un artefacto de investigación o experimental más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM + cabeza de acción; VLM congelado durante el fine-tuning). Configuración `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` |
| Parametros totales | No disponible de forma explícita; el modelo base es `nvidia/GR00T-N1.7-3B` (aprox. 3B en el backbone) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (horizonte de acción = 30 pasos) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (política robótica; no es un modelo de lenguaje de propósito general) |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamaño del repo: 65,7 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de `nvidia/GR00T-N1.7-3B`, un modelo fundacional de robótica que combina un backbone vision-language (VLM) con una cabeza de acción que predice comandos motores a partir de observaciones visuales y de estado. En este ajuste el VLM se mantiene congelado y se entrena la parte de acción para una tarea única: colocar el square saggar en la bandeja derecha con el brazo y la mano derechos.

El espacio de estado/acción es `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos y un horizonte de acción de 30. Los datos de entrenamiento provienen de 12 episodios de teleoperación real (fechados el 12-09) reproducidos en el modelo real2sim de MuJoCo `posco_square_round_tray_tp_real2sim_mujoco_dr_v6`, con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, bandejas y saggar tomado en el marco del brazo). Las imágenes se re-renderizaron en MuJoCo aplicando randomización de dominio (colores e iluminación de los datos Isaac DR) mientras estado y acción se mantienen idénticos a los datos MuJoCo v6. Se incluyen además los episodios "square" de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`), reservando 10 layouts reales por tarea como conjunto de validación. Cámaras utilizadas: cabeza y muñeca activa (render MuJoCo DR). El entrenamiento se realizó con learning rate 1e-4, batch 32, semilla 42, 50.000 pasos y un checkpoint cada 10.000 pasos, en una NVIDIA B200.

## Capacidades

- Política de manipulación robótica de tarea única: colocar el square saggar en la bandeja derecha con brazo y mano derechos.
- Control articular de 27 grados de libertad (`joint27`: 7 del brazo + 20 de la mano) con objetivos absolutos.
- Predicción de secuencias de acción con horizonte de 30 pasos.
- Entrada multimodal: imágenes de cámara de cabeza y de muñeca activa más estado articular.
- Robustez a variaciones visuales mediante randomización de dominio (colores e iluminación) aplicada en el render de entrenamiento.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, multilingüismo, visión general, audio ni modo "thinking".

## Casos de uso

- Automatización de una celda de manipulación concreta: el modelo ejecuta la tarea de colocar el saggar cuadrado en la bandeja derecha a partir de observaciones de cámara de cabeza y muñeca, siendo adecuado porque está entrenado específicamente sobre el espacio `joint27` y el horizonte de 30 pasos de esa tarea.
- Investigación en real2sim y sim2real: sirve como referencia para evaluar cómo se transfieren políticas entrenadas con datos re-renderizados en MuJoCo (con DR de Isaac) a layouts reales, ya que se reservaron 10 layouts reales por tarea para validación.
- Benchmark interno de configuraciones POSCO v6 (TP frente a MP y GRP): el checkpoint permite comparar variantes de la misma tarea bajo el mismo backbone GR00T N1.7 y el mismo esquema de datos.
- Generación de datos sintéticos y aumento de dataset: al estar entrenado con render MuJoCo DR, puede usarse para estudiar la sensibilidad de la política a cambios de iluminación y color antes de desplegar en el entorno real.
- Prototipado de pipelines de robótica basados en VLM: como ejemplo reproducible de fine-tuning de GR00T N1.7 con el VLM congelado, lr 1e-4, batch 32 y 50.000 pasos, útil para calibrar costes de entrenamiento en una B200.
- Evaluación de checkpoints intermedios: al guardarse un checkpoint cada 10.000 pasos, permite analizar la curva de aprendizaje de la tarea y seleccionar el punto de parada óptimo para el layout real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 65,7 GB en safetensors y el backbone base es de aproximadamente 3B parámetros; el tamaño exacto en VRAM depende de la precisión de carga y del número de checkpoints incluidos, dato no confirmado.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se espera que una GPU de datacenter (A100, H100, B200) sea el escenario natural, aunque no se documentan requisitos mínimos.
- Compatibilidad con GPU de consumo: no disponible; no se confirma que quepa en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: no se documentan (no se mencionan vLLM, llama.cpp, Ollama ni TGI); al ser una política robótica GR00T, el despliegue esperado sería mediante el stack de GR00T/Isaac, dato no confirmado en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-tp-mujocodr-square-joint27-50k` | Base ~3B (GR00T N1.7-3B), VLM congelado | Horizonte de acción 30 | Colocar square saggar en bandeja derecha (joint27) | No disponible | Hugging Face (0 descargas, 0 likes) |
| `nvidia/GR00T-N1.7-3B` | ~3B | No disponible | Modelo fundacional de robótica (multi-tarea) | No disponible en la información proporcionada | Hugging Face (referenciado como base) |
| Otras políticas POSCO v6 (MP, GRP) | No disponible | No disponible | Variantes de la misma tarea | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: solo está entrenado para colocar el square saggar en la bandeja derecha con brazo y mano derechos; no generaliza a otras tareas ni objetos.
- Licencia no especificada: no se indica la licencia del checkpoint ni la del modelo base en la información disponible, por lo que el uso comercial queda sin aclarar y debe verificarse antes de cualquier despliegue.
- Repositorio de 65,7 GB: el tamaño sugiere que puede incluir múltiples checkpoints (uno cada 10.000 pasos), lo que incrementa los requisitos de almacenamiento y descarga.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni curvas de evaluación en la información disponible, por lo que no se puede valorar su rendimiento real.
- Dependencia del entorno de simulación: los datos se re-renderizaron en MuJoCo con DR de Isaac; el rendimiento en el entorno real no está cuantificado en la información disponible.
- Riesgo de sobreajuste a layouts: se reservaron 10 layouts reales por tarea para validación, pero no se reportan resultados sobre ellos.
- Sin descargas ni "likes": el artefacto no cuenta con validación de la comunidad en el momento de la consulta.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código, razonamiento general ni tareas multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-mujocodr-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
