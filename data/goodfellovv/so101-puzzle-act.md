# goodfellovv/so101-puzzle-act

## Resumen

SO-101 Puzzle es un conjunto de 13 políticas de imitación basadas en ACT (Action Chunking Transformer) entrenadas desde cero para controlar un brazo robótico SO-101 en tareas de manipulación de cubos (voltear, girar y colocar piezas en celdas de una cuadrícula). Lo desarrolla el usuario goodfellovv y se publica bajo el ecosistema LeRobot de Hugging Face. Cada política corresponde a una habilidad concreta: ocho variantes de volteo (`flip/0_to_2` a `flip/5_to_1`), una de rotación en el plano (`yaw`) y cuatro de colocación en celda (`place/cell_0` a `place/cell_3`).

El modelo no es un LLM ni un modelo generativo de texto: es un controlador visomotor que recibe dos cámaras RGB (vista superior y de muñeca) más el estado articular (qpos de seis articulaciones) y emite comandos de posición a 30 Hz. La arquitectura es ACT, un transformer con backbone ResNet-18 preentrenado en ImageNet, entrenado con 18.000 pasos por política en BF16 con `chunk_size=32` y `n_action_steps=8`.

Su relevancia es la reproducibilidad de un pipeline completo de aprendizaje por imitación en robótica de bajo coste: dataset público, configuraciones de entrenamiento, checkpoints con normalización embebida y evaluación estandarizada en MuJoCo. Los resultados, sin embargo, son modestos: 26/130 episodios exitosos en total, lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18 preentrenado en ImageNet |
| Parametros totales | no disponible (13 checkpoints independientes; tamano de repo 2,7 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de accion `chunk_size=32`, `n_action_steps=8` |
| Tipos de cuantizacion | no disponible (pesos en safetensors BF16/FP32) |
| Idiomas soportados | no aplica (modelo de robotica, sin procesamiento de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors` por politica, mas procesadores LeRobot y `stats.json`) |

## Arquitectura y entrenamiento

Cada una de las 13 políticas es un ACT independiente entrenado desde cero en LeRobot 0.4.4. La entrada combina dos flujos de imagen RGB de 640×480 en formato `C, H, W` con rango `[0, 1]` (`observation.images.top` y `observation.images.wrist`) y un vector de estado de seis articulaciones en radianes, en el orden `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll`, `gripper`. La salida es la siguiente comandación de seis articulaciones a 30 Hz. Solo se cargan los pesos de ResNet-18 preentrenados en ImageNet; el resto se inicializa aleatoriamente.

El entrenamiento usa 60 demostraciones por política: 20 episodios originales más 40 aumentados con desplazamientos en XY de hasta 8 mm y guiñada de hasta 8°. Se ejecutan 18.000 pasos de optimizador en GPU con BF16, batch de 16, `chunk_size=32` y `n_action_steps=8`. La normalización de entradas y acciones se calcula por separado sobre los 60 episodios de cada carpeta y se guarda en los procesadores del checkpoint. La conversión de datos empareja el frame y qpos del paso `i` con el comando del paso `i+1`, generando `T−1` filas por episodio. Se conservan 180 valores de loss por política (media cada 100 pasos) en `train_loss.csv`.

## Capacidades

- Control visomotor de un brazo SO-101 de seis grados de libertad a partir de dos cámaras RGB y estado articular.
- Ejecución de habilidades discretas y especializadas: volteo de cubos entre caras (ocho variantes), rotación en el plano (`yaw`) y colocación en celdas de una cuadrícula (cuatro celdas).
- Generalización limitada a perturbaciones: posiciones iniciales de cubos desplazadas hasta 8 mm por eje y guiñada inicial hasta 8°.
- Generación de secuencias de acción por chunks (`chunk_size=32`) con ejecución de 8 pasos por inferencia, lo que reduce la frecuencia efectiva de cómputo del transformer.
- Integración con LeRobot: checkpoints cargables con `lerobot-train`, evaluación con `act_pipeline.evaluate` y fine-tuning sobre datasets locales.
- No soporta tool calling, agentes, razonamiento multi-paso, ni capacidades multilingües o de visión general; es un controlador específico de tarea.

## Casos de uso

- Reproducción de investigación en imitación robótica: sirve como referencia completa (dataset, config, checkpoints, evaluación) para replicar un pipeline ACT en un brazo SO-101 de bajo coste y comparar variantes de aumento de datos.
- Benchmark de aumento de datos: los tres regímenes comparados (20 episodios desde cero, 60 con fine-tuning y 60 desde cero) permiten estudiar el efecto del aumento sintético con desplazamientos de 8 mm y guiñada de 8° sobre la tasa de éxito.
- Punto de partida para fine-tuning en una tarea nueva: `lerobot-train` acepta `--policy.path` apuntando a una carpeta descargada, de modo que un laboratorio puede adaptar una política de volteo a su propia celda y geometría de cubos.
- Evaluación en simulación MuJoCo antes de despliegue físico: el script `act_pipeline.evaluate` con `MUJOCO_GL=osmesa` permite medir tasas de éxito con semillas y horizontes fijos sin riesgo sobre hardware.
- Docencia y prototipado en robótica de manipulación: la separación en 13 políticas por habilidad facilita explicar el diseño de tareas discretas y las métricas de éxito por condición geométrica.
- Estudio de límites de generalización: las tasas por habilidad (de 0/10 a 7/10) permiten analizar qué transformaciones espaciales son más difíciles para ACT con pocos datos, útil para diseñar campañas de recolección adicionales.

## Benchmarks y rendimiento

Evaluación en simulación MuJoCo con 10 episodios por política, semilla `341727`, horizontes de 1,25 veces la longitud máxima de demostración redondeados hacia arriba, y éxito verificado geométricamente (cara superior, inclinación ≤3°, error de rotación ≤5°, tolerancias de 2 mm y 2 cm según la habilidad).

| Habilidad | 20 episodios, desde cero | 60 episodios, fine-tuning | 60 episodios, desde cero |
|---|---:|---:|---:|
| `flip/0_to_2` | 3/10 | 2/10 | 3/10 |
| `flip/0_to_3` | 5/10 | 2/10 | 7/10 |
| `flip/0_to_4` | 4/10 | 1/10 | 6/10 |
| `flip/0_to_5` | 6/10 | 1/10 | 0/10 |
| `flip/2_to_1` | 1/10 | 0/10 | 1/10 |
| `flip/3_to_1` | 0/10 | 0/10 | 0/10 |
| `flip/4_to_1` | 0/10 | 0/10 | 0/10 |
| `flip/5_to_1` | 0/10 | 2/10 | 1/10 |
| `yaw` | 1/10 | 0/10 | 2/10 |
| `place/cell_0` | 0/10 | 1/10 | 2/10 |
| `place/cell_1` | 1/10 | 3/10 | 1/10 |
| `place/cell_2` | 0/10 | 0/10 | 1/10 |
| `place/cell_3` | 1/10 | 0/10 | 2/10 |
| **Total** | **22/130** | **12/130** | **26/130** |

No se han publicado resultados de benchmarks estándar de robótica (por ejemplo, LIBERO o Meta-World) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repo completo ocupa 2,7 GB para 13 políticas; cada checkpoint individual con backbone ResNet-18 y transformer ACT es del orden de cientos de MB, por lo que una sola política cabe con holgura en GPUs de consumo.
- GPU recomendadas: entrenamiento realizado en GPU con BF16 y batch 16; para inferencia en tiempo real a 30 Hz es suficiente una GPU de consumo media, aunque el dato exacto no se publica.
- Cabe en GPU de consumo: sí, con alta probabilidad, dado el tamaño del backbone y del transformer; no se especifica el modelo mínimo probado.
- Opciones de despliegue: LeRobot (`lerobot-train`), script propio `act_pipeline.evaluate` con MuJoCo (`MUJOCO_GL=osmesa` para renderizado sin pantalla) y descarga vía `hf download`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un controlador robótico).
- Latencia y throughput: frecuencia de control de 30 Hz; no se publican mediciones de latencia de inferencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 Puzzle ACT (este) | no disponible (13 políticas) | `chunk_size=32`, `n_action_steps=8` | 26/130 en sim | no disponible | Hugging Face, LeRobot |
| ACT original (Zhao et al., 2023) | no disponible | chunking de acciones | no comparable directamente | código abierto (repositorio original) | Repositorio de investigación |
| Diffusion Policy | no disponible | horizonte de acciones por difusión | no comparable directamente | código abierto | Repositorio de investigación |
| Otras políticas LeRobot para SO-101 | no disponible | variable | no disponible | variable | Hugging Face |

No se dispone de comparaciones numéricas directas con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Tasas de éxito bajas: 26/130 en el mejor régimen (20 %), con habilidades que fallan sistemáticamente (`flip/3_to_1` y `flip/4_to_1` obtienen 0/10 en los tres regímenes). No es apto para producción sin entrenamiento adicional.
- El fine-tuning con 60 episodios empeora el resultado global (12/130 frente a 22/130), lo que sugiere sobreajuste o desajuste en la normalización; conviene validar antes de adoptar ese régimen.
- Generalización acotada: la evaluación solo cubre perturbaciones de hasta 8 mm y 8°; no hay datos sobre cambios de iluminación, fondo, cámara o geometría del cubo.
- Cada política está especializada en una única habilidad y celda; no existe un controlador único que seleccione tareas.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Ausencia de datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de la evaluación descrita; el término "alucinación" no aplica en el sentido de LLM, pero sí el riesgo de acciones erráticas fuera del dominio de entrenamiento.
- Dependencia del entorno de simulación MuJoCo y de la versión LeRobot 0.4.4 para reproducir los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodfellovv/so101-puzzle-act
- Dataset: https://huggingface.co/datasets/goodfellovv/so101-puzzle-data/tree/702331eed9502ffe8dfe7225d8e0e77eb5e21ad4
- Repositorio de código (commit): https://github.com/goodfellovv/so101-puzzle/tree/27f47f10644576e56531e81ecea9db425670e76e
- Configuración de entrenamiento: https://github.com/goodfellovv/so101-puzzle/blob/27f47f10644576e56531e81ecea9db425670e76e/configs/act.json
- Evaluación 22/130: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/d03e07089c9b723c6c8c6c2d8b8c0ba4a85e2045/eval.json
- Evaluación 12/130: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/10e5d704b27c144cb4a2540bb75b4a21312914b0/eval.json
- Resultados por episodio y poses de cubos: https://huggingface.co/goodfellovv/so101-puzzle-act/blob/main/eval.json
