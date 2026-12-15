# learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacphys-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-mp-isaacphys-round-joint27-50k` es un checkpoint de política robótica de una sola tarea, derivado de NVIDIA GR00T N1.7 (3B), publicado por el usuario `learner1119`. La tarea consiste en coger con el brazo y la mano izquierdos un saggar redondo y colocarlo sobre la bandeja izquierda, en un escenario industrial POSCO v6.

El modelo se ha entrenado sobre datos de motion planning generados en un gemelo digital real2sim con MuJoCo, reejecutados en Isaac Sim PhysX y renderizados en Isaac Lab con domain randomization. La acción se representa como objetivos absolutos de 27 articulaciones (7 del brazo activo y 20 de la mano activa) con un horizonte de acción de 30 pasos.

Es relevante porque muestra un flujo completo de entrenamiento de políticas robóticas con GR00T N1.7 sobre hardware de gama alta (una NVIDIA B200), con 50.000 pasos de entrenamiento y checkpoints cada 10.000. El repositorio pesa 42,9 GB y no tiene descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base nvidia/GR00T-N1.7-3B); política de acción con VLM congelado |
| Parametros totales | Aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |

Otros datos técnicos: horizonte de acción 30; espacio de acción joint27 (7 articulaciones del brazo activo + 20 de la mano activa, objetivos absolutos); learning rate 1e-4; batch 32; seed 42; 50.000 pasos de entrenamiento con checkpoint cada 10.000; entrenado en una NVIDIA B200.

## Arquitectura y entrenamiento

El modelo se basa en NVIDIA GR00T N1.7 (3B), un modelo fundacional para robótica con un VLM congelado que actúa como codificador de percepciones y un módulo de política entrenado para producir acciones. En este checkpoint el VLM permanece congelado y solo se entrena la cabeza de acción, configurada mediante `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` (ubicado en `meta/` del dataset).

Los datos de entrenamiento provienen de `MP_Isaac_DR v6`: episodios generados con motion planning en un modelo MuJoCo real2sim construido a partir de los mismos layouts y estados iniciales reales. Cada mano se planifica con su propio brazo, sobre layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) con bandejas y el saggar recogido en el marco del brazo. Los comandos se reejecutan en Isaac Sim PhysX (de donde se toman estados y poses de objetos) y se renderizan en Isaac Lab con domain randomization; la acción es idéntica a la de los datos MuJoCo v6. Se incluyen los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea como conjunto de evaluación. Las cámaras son la de cabeza y la de la muñeca activa (render Isaac DR).

## Capacidades

- Política robótica de una sola tarea: recogida de un saggar redondo con brazo y mano izquierdos y colocación en la bandeja izquierda.
- Control de 27 articulaciones en espacio conjunto: 7 del brazo activo y 20 de la mano activa, con objetivos absolutos.
- Planificación de acciones con horizonte de 30 pasos.
- Percepción multimodal basada en dos cámaras: cabeza y muñeca activa.
- Generalización a variaciones de dominio mediante domain randomization en Isaac Lab.
- Entrenamiento real2sim: transferencia desde MuJoCo y Isaac Sim PhysX a la política.
- No se documentan capacidades de tool calling, agentes, multilingüismo ni modos de razonamiento explícito en la información disponible.

## Casos de uso

- Automatización de manipulación industrial en líneas POSCO: el modelo ejecuta la tarea de coger un saggar redondo y depositarlo en la bandeja izquierda, adecuado por estar entrenado específicamente sobre layouts reales de esa tarea.
- Validación de pipelines real2sim: sirve para comprobar que políticas entrenadas en MuJoCo e Isaac Sim PhysX con domain randomization se comportan de forma consistente antes de desplegar en hardware real.
- Investigación en políticas fundacionales de robótica: útil como referencia de fine-tuning de GR00T N1.7 con VLM congelado y espacio de acción joint27.
- Generación de datos sintéticos y aumento de datasets: el checkpoint puede emplearse para evaluar la calidad de los episodios MP_Isaac_DR v6 frente a los 10 layouts reales reservados.
- Benchmarking de control bimanual asimétrico: al separar brazo y mano activos con 27 articulaciones, permite estudiar coordinación brazo-mano en tareas de pick-and-place.
- Prototipado de control de manos de 20 articulaciones: el espacio de acción incluye la mano completa, lo que resulta adecuado para probar estrategias de agarre fino en simulación antes de transferir a hardware.
- Evaluación de robustez ante domain randomization: los episodios renderizados en Isaac Lab con DR permiten medir la sensibilidad de la política a cambios de iluminación, texturas y poses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base GR00T N1.7 es de 3B parámetros y el repositorio ocupa 42,9 GB, lo que sugiere pesos en precisión alta o múltiples checkpoints.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-isaacphys-round-joint27-50k | ~3B (base GR00T N1.7) | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | ~3B | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| Otras políticas robóticas de una tarea | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base `nvidia/GR00T-N1.7-3B`, del que este checkpoint es un fine-tuning para una tarea concreta. No se dispone de datos de rendimiento ni de licencia para establecer comparativas cuantitativas con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas fuera de la recogida y colocación del saggar redondo en la bandeja izquierda.
- Entrenado exclusivamente con datos simulados (MuJoCo, Isaac Sim PhysX, Isaac Lab); el rendimiento en hardware real no está documentado en la información disponible.
- Licencia no especificada: no se puede confirmar si se permite uso comercial.
- Sin descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Dependencia de la configuración exacta (`gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`) para reproducir el entrenamiento o la inferencia.
- El repositorio ocupa 42,9 GB, lo que implica requisitos de almacenamiento y posiblemente de VRAM elevados no cuantificados.
- Riesgo de sobreajuste a los layouts v6 de entrenamiento; solo 10 layouts reales por tarea se reservaron para evaluación.
- No se documentan sesgos, idiomas ni capacidades de razonamiento lingüístico por tratarse de una política de control robótico.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-isaacphys-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
