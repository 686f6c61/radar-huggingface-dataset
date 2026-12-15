# learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-eef29-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-eef29-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA, `nvidia/GR00T-N1.7-3B`), un modelo fundacional visión-lenguaje-acción (VLA) para control de robots. El autor es el usuario de Hugging Face `learner1119` y el repositorio ocupa 42,9 GB en formato safetensors.

La tarea entrenada es concreta: coger con el brazo y la mano izquierdos el "round saggar" (una bandeja circular) y depositarlo sobre la bandeja izquierda. El entrenamiento se realizó sobre episodios generados mediante planificación de movimiento en un modelo MuJoCo de real2sim (MP_MuJoCo v6), derivados de los mismos diseños y estados iniciales reales, con 10 diseños reales reservados para validación. El modelo se entrenó 50.000 pasos con un único NVIDIA B200, con el VLM congelado.

Es relevante ahora porque muestra el patrón actual de adaptación de modelos fundacionales de robótica: congelar el backbone VLM preentrenado y entrenar únicamente el cabezal de acciones sobre datos sintéticos de real2sim, lo que permite obtener políticas de manipulación específicas con un coste de cómputo acotado (un solo B200) y sin necesidad de grandes volúmenes de demostraciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo fundacional VLA con backbone VLM congelado y cabezal de acciones; detalles internos del backbone no disponibles en la información) |
| Parametros totales | No disponible (el modelo base se denomina `nvidia/GR00T-N1.7-3B`, lo que sugiere aproximadamente 3B, pero no se confirma en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica formato safetensors) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 |
| Espacio de estado/accion | eef29: pose del sitio de la palma de trabajo (lpalm/rpalm) en `arm_base_link` como xyz + las dos primeras filas de R (9 valores) + 20 articulaciones de la mano de trabajo |
| Tamano del repositorio | 42,9 GB |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7 (`nvidia/GR00T-N1.7-3B`), un modelo fundacional visión-lenguaje-acción. En este checkpoint el VLM se mantiene congelado y se entrena el módulo de predicción de acciones con horizonte 30. La configuración de entrenamiento citada es `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` junto con `modality.json` (colocado en `meta/` del dataset).

Los datos proceden de MP_MuJoCo v6: episodios planificados por movimiento en un modelo MuJoCo de real2sim construido a partir de los mismos diseños reales (`layout_real_v6.json`, sha256 `961b7a1b...`) y de los mismos estados iniciales reales. Cada mano se planifica con su propio brazo (`posco_square_round_tray_mp_real2sim_mujoco_v6`). Se incluyen los episodios "round" de los diseños compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`), y se reservan 10 diseños reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de la muñeca en tarea (render de MuJoCo).

En inferencia, la salida de acción en el espacio eef29 se convierte en consignas articulares mediante la cinemática inversa (IK) de `rim_v6`. El estado se calcula con cinemática directa (FK) sobre las articulaciones medidas y la acción con FK sobre las articulaciones comandadas, ambos sobre el modelo `rim_v6 ffw_sh5`.

Hiperparámetros de entrenamiento: semilla 42, 50.000 pasos, checkpoint cada 10.000 pasos, learning rate 1e-4, batch 32, entrenado en una NVIDIA B200.

## Capacidades

- Generación de acciones robóticas de manipulación en el espacio eef29 (pose de palma en xyz + dos filas de la matriz de rotación + 20 articulaciones de la mano) con horizonte de predicción de 30 pasos.
- Política de una sola tarea: transporte del "round saggar" con brazo y mano izquierdos hasta la bandeja izquierda.
- Condicionamiento multimodal: observaciones de cámara de cabeza y de muñeca (render MuJoCo) más estado propioceptivo.
- Conversión de acciones a consignas articulares mediante IK en tiempo de inferencia.
- Planificación de movimiento implícita en los datos de entrenamiento (episodios motion-planned), no como módulo separado en inferencia.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje conversacional).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan (ni modo de razonamiento, ni visión general, ni audio).

## Casos de uso

- Manipulación pick-and-place en célula de laboratorio: el modelo recibe las imágenes de cabeza y muñeca y el estado propioceptivo, y devuelve una secuencia de 30 acciones eef29 que, pasadas por la IK de `rim_v6`, generan consignas articulares para el brazo y la mano izquierdos. Es adecuado porque el entrenamiento cubre exactamente esa tarea con los mismos diseños y estados iniciales reales.
- Validación de pipelines real2sim antes de despliegue físico: al haberse entrenado con episodios MuJoCo derivados de diseños reales y reservar 10 diseños reales por tarea, el checkpoint sirve para medir la brecha sim-a-real de la política antes de llevarla al robot.
- Generación de datos sintéticos y aumento de dataset: las trayectorias predichas pueden ejecutarse en MuJoCo para filtrar o ampliar episodios, aprovechando que el modelo predice 30 pasos por inferencia.
- Evaluación de configuraciones de horizonte y espacio de acción: al estar parametrizado por `eef29` y horizonte 30, permite comparar variantes (por ejemplo, MP frente a TP frente a GRP, tal como indica el sufijo del nombre) bajo la misma arquitectura base.
- Prototipado de control de manos articuladas: las 20 articulaciones de la mano de trabajo incluidas en la acción permiten probar agarres y liberaciones sobre el saggar sin diseñar un controlador específico.
- Benchmark interno de adaptación de GR00T N1.7: el checkpoint documenta una receta completa (VLM congelado, lr 1e-4, batch 32, 50.000 pasos, un B200) que puede replicarse para otras tareas de una sola manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha del autor no incluye tasas de éxito, métricas de simulación ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 42,9 GB en safetensors; con el modelo base descrito como `nvidia/GR00T-N1.7-3B`, una carga en precisión completa requeriría del orden de decenas de GB, aunque no se confirma el tamaño exacto del checkpoint.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; no se documentan requisitos mínimos de inferencia.
- Cabe en GPU de consumo: no disponible (no se indica).
- Opciones de despliegue: no se documentan en la ficha; al ser un modelo de política robótica con backbone VLM, no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-eef29-50k` | No disponible (base denominada 3B) | No disponible | Sin benchmarks publicados | No disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | Aproximadamente 3B (según el nombre) | No disponible | No disponible en la información | No disponible en la información | Modelo base citado por el autor |
| Otras políticas derivadas de GR00T N1.7 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Política de una sola tarea: solo está entrenada para transportar el "round saggar" con brazo y mano izquierdos a la bandeja izquierda; fuera de ese escenario no hay garantía de comportamiento.
- Entrenamiento predominantemente sintético (MP_MuJoCo v6, real2sim): el rendimiento en el robot real no está cuantificado en la información disponible.
- Validación limitada a 10 diseños reales por tarea reservados; no se publican métricas de éxito sobre ellos.
- Sin licencia declarada en el repositorio: el uso comercial queda sin cobertura explícita y debe consultarse con el autor o con la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: no hay evidencia de uso comunitario ni de revisión externa.
- Dependencia de la IK de `rim_v6` y del modelo `ffw_sh5` para convertir acciones en consignas articulares: un desajuste de cinemática entre entrenamiento y despliegue degradaría la política.
- Dependencia de las cámaras de cabeza y muñeca con el render MuJoCo empleado en entrenamiento: cambios de cámara, iluminación o calibración pueden afectar la generalización.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe porque no es un modelo de lenguaje de propósito general; no hay información al respecto.
- Ausencia de benchmarks y de requisitos de hardware publicados: la evaluación en producción debe hacerse íntegramente por cuenta del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-eef29-50k
- Modelo base citado: `nvidia/GR00T-N1.7-3B` (referencia textual en la model card; no se proporcionó URL)
- Wikipedia (único resultado de la búsqueda web): https://www.wikipedia.org/
