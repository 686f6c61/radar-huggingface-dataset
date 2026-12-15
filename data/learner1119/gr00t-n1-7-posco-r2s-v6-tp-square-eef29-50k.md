# learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-eef29-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-eef29-50k` es un fine-tuning de política robótica de una sola tarea derivado de `nvidia/GR00T-N1.7-3B`, publicado por el usuario `learner1119` en Hugging Face. El modelo aprende a colocar un saggar cuadrado (una bandeja industrial) en la bandeja derecha mediante el brazo y la mano derechos, en el contexto de una tarea POSCO v6 (comparativa TP frente a MP y GRP). Los datos de entrenamiento proceden de episodios de teleoperación real del 12-09 reproducidos en un modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_mujoco_v6`), junto con los episodios cuadrados de los layouts de entrenamiento compartidos y 10 layouts reales por tarea reservados para validación.

El modelo se entrenó durante 50.000 pasos con un checkpoint cada 10.000, learning rate 1e-4, batch 32, semilla 42 y el VLM congelado, sobre una única NVIDIA B200. La representación de estado y acción es `eef29`: la pose del sitio de la palma de trabajo (lpalm/rpalm) en `arm_base_link` como xyz más las dos primeras filas de la matriz de rotación (9 valores, cinemática directa de las articulaciones medidas para el estado y de las comandadas para la acción sobre el modelo `rim_v6 ffw_sh5`), junto con las 20 articulaciones de la mano de trabajo; los objetivos articulares se recuperan mediante IK `rim_v6` en inferencia. El horizonte de acción es 30.

Su relevancia es acotada: se trata de un experimento de investigación reproducible (checkpoints intermedios, configuración y `modality.json` documentados) más que de un modelo de propósito general. El repositorio ocupa 35,3 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`), política visuomotora con VLM congelado y cabeza de acción |
| Parametros totales | 3B (modelo base GR00T-N1.7-3B); parámetros del fine-tuning no disponibles |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (modelo de política robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 |
| Representacion estado/accion | eef29 (pose de palma xyz + 2 filas de rotación + 20 articulaciones de mano) |
| Entrenamiento | 50.000 pasos, lr 1e-4, batch 32, semilla 42, VLM congelado, 1x NVIDIA B200 |
| Checkpoints | cada 10.000 pasos |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, una política visuomotora que combina un VLM congelado con una cabeza de predicción de acciones. En este fine-tuning el VLM permanece congelado y solo se adapta la parte de política, con horizonte de acción 30. Las entradas son dos cámaras renderizadas en MuJoCo: la cámara de cabeza y la del brazo de trabajo (wrist). El estado y la acción se expresan en el espacio `eef29`, que codifica la pose del sitio de la palma en `arm_base_link` (xyz más las dos primeras filas de la matriz de rotación, obtenidas por cinemática directa sobre el modelo `rim_v6 ffw_sh5`) y las 20 articulaciones de la mano de trabajo; en inferencia, las acciones se convierten a objetivos articulares mediante IK `rim_v6`.

Los datos de entrenamiento son episodios de teleoperación real del 12-09 reproducidos en el simulador MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_mujoco_v6`), los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, con bandejas y el saggar recogido en el marco del brazo) y los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea para evaluación. La configuración usada es `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` junto con `modality.json` copiado en `meta/` del dataset. No se documenta el número total de tokens ni el volumen de episodios, ni si hubo RLHF o DPO (no aplica en el sentido habitual a una política robótica).

## Capacidades

- Política visuomotora de una sola tarea: colocar el saggar cuadrado en la bandeja derecha con brazo y mano derechos.
- Predicción de acciones en el espacio `eef29` con horizonte 30 pasos.
- Conversión de acciones a objetivos articulares mediante IK `rim_v6` en inferencia.
- Entrada multimodal basada en dos cámaras (cabeza y muñeca de trabajo) renderizadas en MuJoCo.
- Control de una mano de 20 articulaciones.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de control, no de lenguaje).
- No se documenta modo de pensamiento (thinking), visión general ni audio.

## Casos de uso

- Automatización de manipulación pick-and-place en línea de producción: el modelo ejecuta la colocación del saggar cuadrado en la bandeja derecha a partir de observaciones de cámara de cabeza y muñeca, con acciones de horizonte 30 que se traducen a objetivos articulares por IK.
- Evaluación de políticas real2sim: al haberse entrenado sobre episodios reales reproducidos en MuJoCo, sirve para medir la brecha sim-a-real antes de desplegar en hardware.
- Benchmark comparativo de variantes POSCO v6: el nombre indica comparación TP frente a MP y GRP; el checkpoint permite evaluar la variante TP con la misma configuración y layout reservado (10 layouts reales por tarea).
- Investigación en representaciones de acción: el espacio `eef29` (pose de palma + articulaciones de mano) permite estudiar el efecto de la parametrización de acción en el éxito de la tarea.
- Reproducción de experimentos: con semilla 42, configuración y `modality.json` documentados, y checkpoints cada 10.000 pasos, es útil para replicar curvas de aprendizaje y seleccionar el mejor checkpoint.
- Integración en pipelines de simulación para validación previa: los checkpoints intermedios permiten probar políticas antes de completar el entrenamiento y comparar estabilidad entre pasos.
- Generación de datos sintéticos de manipulación: la política puede ejecutarse en el simulador para producir trayectorias adicionales de la tarea del saggar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de sim-a-real ni comparativas numéricas entre TP, MP y GRP.

## Requisitos de hardware

- El modelo base es de 3B parámetros; el repositorio ocupa 35,3 GB, lo que sugiere pesos en precisión alta (probablemente bf16/fp32) más artefactos de entrenamiento.
- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 3B en bf16 se sitúa en torno a 6-8 GB de pesos, más memoria para el VLM, las dos cámaras y el búfer de acciones (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU.
- Cabe en GPU consumer: previsiblemente sí en tarjetas con 12-16 GB o más (RTX 4090, RTX 4080), aunque no está confirmado por el autor.
- Opciones de despliegue: no disponibles; el formato es safetensors y no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a una política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-eef29-50k` | 3B (base GR00T N1.7-3B) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` (base) | 3B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (referenciado en la model card) |
| Otras variantes POSCO v6 (MP, GRP) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento y licencia con alternativas de la misma categoría más allá del modelo base citado.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas ni a otros objetos o bandejas fuera del saggar cuadrado y la bandeja derecha.
- Entrenada sobre datos real2sim (episodios reales reproducidos en MuJoCo); el rendimiento en hardware real no está cuantificado y puede degradarse por la brecha sim-a-real.
- Depende de dos cámaras renderizadas en MuJoCo (cabeza y muñeca); cambios en la configuración de cámaras o en la iluminación pueden afectar al rendimiento.
- Requiere el modelo `rim_v6 ffw_sh5` para cinemática directa e IK `rim_v6` en inferencia; no es autónoma sin ese entorno.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribución.
- Sin benchmarks publicados ni métricas de éxito: no hay evidencia cuantitativa de rendimiento.
- Sin descargas ni likes: no hay validación comunitaria del checkpoint.
- Riesgo de sobreajuste a los layouts de entrenamiento; solo 10 layouts reales por tarea quedan reservados para evaluación.
- No se documentan sesgos, idiomas ni riesgos de alucinación en el sentido de modelos de lenguaje (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-square-eef29-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
