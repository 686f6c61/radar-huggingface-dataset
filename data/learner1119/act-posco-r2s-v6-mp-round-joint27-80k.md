# learner1119/act-posco-r2s-v6-mp-round-joint27-80k

## Resumen

`act-posco-r2s-v6-mp-round-joint27-80k` es un checkpoint de política robótica entrenado con el algoritmo ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y resuelve una tarea única de manipulación: colocar el saggar redondo (un recipiente metalúrgico) con el brazo y la mano izquierdos sobre la bandeja izquierda. El modelo está entrenado sobre episodios generados mediante planificación de movimiento en un modelo MuJoCo de real2sim, partiendo de los mismos layouts y estados iniciales que los episodios reales de POSCO v6.

La política opera sobre 27 articulaciones (7 del brazo de trabajo más 20 de la mano) y predice objetivos articulares absolutos, con dos cámaras de entrada (cabeza y muñeca de trabajo). El entrenamiento se realizó durante 80.000 pasos en una NVIDIA B200, con checkpoints cada 10.000 pasos. Es relevante como ejemplo de transferencia real2sim en robótica industrial: se entrena en simulación con planificación de movimiento y se despliega sobre estados reales, lo que reduce el coste de recolección de datos reales.

El repositorio ocupa 0,8 GB, no tiene descargas ni likes, y la model card no documenta licencia, idiomas ni pipeline. Se trata de un artefacto de investigación de nicho, no de un modelo de lenguaje de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch `model.pt`) |
| Idiomas soportados | no aplica (política robótica, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` por checkpoint (`checkpoint-<step>/model.pt`) |
| Entrada de estado/acción | joint27: 7 articulaciones del brazo + 20 de la mano, objetivos absolutos |
| Entrada visual | 2 cámaras (cabeza y muñeca de trabajo), render MuJoCo, 192 x 336 px |
| Chunk de acción | 30 |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, lr 5e-5, batch 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 42 |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

ACT es un transformer encoder-decoder que predice un chunk de acciones futuras (30 pasos en este caso) a partir de observaciones visuales y del estado articular, con normalización media/desviación estándar de las entradas. El modelo consume dos cámaras (cabeza y muñeca de trabajo) renderizadas en MuJoCo a resolución 192 x 336 y emite objetivos articulares absolutos para las 27 articulaciones del brazo y la mano izquierdos.

Los datos de entrenamiento provienen de la variante MP_MuJoCo v6: episodios planificados por movimiento en el modelo real2sim de MuJoCo (`posco_square_round_tray_mp_real2sim_mujoco_v6`), generados a partir de los mismos layouts reales (layout_real_v6.json) y estados iniciales reales, planificando cada mano con su propio brazo. Se usan los episodios redondos de los layouts de entrenamiento compartidos (meta/episodes.jsonl, real_episode) y se reservan 10 layouts reales por tarea para validación. No se documenta el número de tokens ni composición de dataset más allá de esta descripción, ni si hubo RLHF/DPO (no aplica en este dominio).

## Capacidades

- Manipulación robótica de una sola tarea: colocar el saggar redondo con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Predicción de chunks de 30 acciones con objetivos articulares absolutos (joint27).
- Control combinado de brazo (7 articulaciones) y mano antropomórfica (20 articulaciones).
- Percepción visual desde dos cámaras (cabeza y muñeca de trabajo) con render MuJoCo.
- Transferencia real2sim: la política se entrena en simulación y se evalúa sobre estados iniciales reales.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Automatización de colocación de piezas en línea de producción: la política ejecuta la tarea de depositar el saggar redondo en la bandeja izquierda con el brazo izquierdo, adecuada para celdas robotizadas repetitivas donde la variabilidad de layout es limitada.
- Prototipado real2sim: sirve como base para validar pipelines de planificación de movimiento en MuJoCo antes de desplegar en el robot real, reduciendo el coste de recolección de episodios reales.
- Investigación en manipulación bimanual: al planificar cada mano con su propio brazo, el checkpoint es útil para estudiar coordinación brazo-mano en tareas de pick-and-place.
- Evaluación de generalización a layouts: con 10 layouts reales reservados por tarea, se puede medir la robustez de la política ante variaciones de posición de bandejas y saggar.
- Benchmark de algoritmos de imitación: al ser un checkpoint ACT estándar de LeRobot, permite comparar contra otras políticas (Diffusion Policy, VQ-BeT) en la misma tarea y dataset.
- Formación y docencia en robótica: ejemplo reproducible de entrenamiento con LeRobot 0.4.4, normalización media/desviación y checkpoints periódicos para estudiar el efecto del número de pasos.
- Integración en pipelines de simulación a gran escala: al entrenarse en una B200 con 80.000 pasos, es adecuado para barridos de hiperparámetros en clústeres con GPU de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,8 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, lo que no implica requisitos de inferencia equivalentes.
- GPU de consumo: probablemente compatible con RTX 4090 y superiores por el tamaño del checkpoint, aunque no está confirmado en la documentación.
- Opciones de despliegue: LeRobot 0.4.4 (script `posco_act_task_train.py` para entrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto/chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v6-mp-round-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 | no disponible | Hugging Face, 0 descargas |
| Diffusion Policy (alternativa típica en LeRobot) | difusión sobre acciones | no disponible | no disponible | según implementación | disponible en LeRobot |
| VQ-BeT (alternativa típica en LeRobot) | transformer discreto | no disponible | no disponible | según implementación | disponible en LeRobot |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a la familia de algoritmos disponibles en LeRobot.

## Limitaciones y advertencias

- Tarea única y altamente especializada: solo coloca el saggar redondo con el brazo izquierdo; no generaliza a otras tareas ni a otros objetos.
- Dependencia de layouts concretos: entrenado sobre layout_real_v6.json y estados iniciales reales; cambios en la disposición física pueden degradar el rendimiento.
- Brecha real2sim: los episodios son planificados en MuJoCo, por lo que el rendimiento en el robot real no está garantizado ni documentado.
- Sin métricas publicadas: no hay tasas de éxito ni evaluación cuantitativa en la model card.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue en producción.
- Sin idiomas ni texto: no es un modelo de lenguaje; no admite prompts, tool calling ni razonamiento.
- Sesgos: no aplica en el sentido de sesgos lingüísticos, pero la política puede heredar sesgos de los layouts y estados de entrenamiento (por ejemplo, posiciones preferentes de bandejas).
- Riesgo de alucinación: no aplica como tal, pero sí riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Repositorio sin descargas ni likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-mp-round-joint27-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
