# chomeed/task2_foveavla_s2relab_d435post1s_ftalign_d435pass_rel_chunk30_sirius_ft10k_bs128_1205_2k

## Resumen

El modelo `task2_foveavla_s2relab_d435post1s_ftalign_d435pass_rel_chunk30_sirius_ft10k_bs128_1205_2k` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario chomeed, derivado de `lerobot/pi05_base` mediante fine-tuning con la extensión FoveaVLA y predicción de subtareas de alto nivel. Está pensado para una tarea concreta de manipulación bimanual: la inserción de un cable (Task 2, subtarea 2) sobre una plataforma Hyundai DUET, con entrada de tres cámaras (dos D405 y una ZED Mini) más un estado propioceptivo de 26 dimensiones.

El modelo combina el backbone pi0.5 de LeRobot con un mecanismo de atención foveal que selecciona recortes (crops) de las imágenes según la subtarea en curso, y predice primero la subtarea textual para condicionar después la generación de acciones. Es un checkpoint intermedio (2.000 de 4.000 actualizaciones de optimizador) de un proceso de fine-tuning sobre 188 episodios y 492.765 fotogramas, con un 37% de demostraciones humanas y el resto episodios DAgger.

Su relevancia es acotada: no es un modelo de propósito general, sino una política especializada en una tarea de ensamblaje concreta, publicada como artefacto de investigación reproducible. La ficha describe sus especificaciones, el pipeline de entrenamiento y sus limitaciones, sin extrapolar capacidades que la model card no documenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5 con extensión FoveaVLA y predicción de subtareas |
| Parámetros totales | 4.145.521.424 (4,15 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos, consulta cada 30 pasos de control) |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (las subtareas se expresan en inglés en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura parte de `lerobot/pi05_base` y añade el módulo FoveaVLA, que introduce un mecanismo de atención foveal: en cada consulta el modelo recibe tres fotogramas completos (d405_left, d405_right y zed_mini) y, según la subtarea predicha, recorta ventanas concretas de las imágenes (por ejemplo, una ventana fija de 160x160 px alrededor del puerto en zed_mini durante la inserción). El modelo predice además las coordenadas de los recortes de zed_mini y d405_left (centro x, centro y, lado) con 8 fotogramas de antelación, mientras que la ventana del d435 es fija. La salida es un chunk de 30 acciones de 18 dimensiones, expresadas de forma relativa al estado actual salvo cuatro articulaciones que se mantienen absolutas.

El entrenamiento se realizó con LeRobot 0.6.2 (rama `subtask2-only-new` de lerobot_foveavla) sobre el dataset `HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled`, con batch efectivo de 128 (64 por GPU en 2 B200 con DDP), AdamW con lr pico 1e-5 y decaimiento coseno hasta 2.5e-6 en 4.000 pasos, precisión bf16 con pesos maestros fp32 y gradient checkpointing. La función de pérdida combina flow matching con 0,1 × entropía cruzada de subtarea y 0,1 × entropía cruzada de caja. El muestreo SIRIUS aplica ratios fijos por clase (50% demostraciones, 40% intervenciones, 0% pre-intervención, 10% rollouts autónomos) independientemente del tamaño de cada clase. Este checkpoint corresponde a 2.000 actualizaciones y un loss de entrenamiento de 0,007.

## Capacidades

- Predicción de subtareas de alto nivel: el modelo escribe primero la subtarea actual (grasp, turn, hand-over, bring, align/insert) y condiciona con ella la generación de acciones.
- Generación de acciones robóticas bimanuales de 18 dimensiones en chunks de 30 pasos.
- Atención foveal adaptativa: selecciona recortes de imagen relevantes según la subtarea y predice las ventanas de zed_mini y d405_left con 8 fotogramas de antelación.
- Fusión multimodal de tres cámaras (d405_left, d405_right, zed_mini) más una cámara de pecho (d435) usada en la subtarea de hand-over.
- Integración de señales de fuerza y par (F/T) en el prompt durante la subtarea de inserción, con compensación de gravedad y puesta a cero respecto a la media del segundo previo al inicio de la inserción.
- Entrada de estado propioceptivo de 26 valores (18 articulaciones, corrientes de pulgares en mA, fuerza y par de muñeca).
- Control relativo al estado actual para la mayoría de articulaciones, con cuatro articulaciones en modo absoluto.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni razonamiento simbólico.

## Casos de uso

- Inserción de cables en ensamblaje industrial: el modelo está entrenado específicamente para la secuencia grasp-turn-hand-over-bring-insert sobre la plataforma Hyundai DUET, por lo que puede desplegarse en esa celda de trabajo con las tres cámaras y el sensor F/T previstos.
- Investigación en políticas VLA con atención foveal: sirve como referencia reproducible para estudiar cómo la selección adaptativa de recortes afecta al rendimiento en tareas de precisión, gracias a la documentación detallada de ratios de muestreo y ventanas.
- Evaluación de técnicas DAgger en robótica: al incluir 151 episodios DAgger frente a 37 demostraciones, permite analizar el impacto de la intervención humana en el aprendizaje de políticas.
- Benchmark de manipulación bimanual con realimentación de fuerza: el uso de F/T en el prompt durante la inserción lo hace útil para comparar estrategias de fusión de señales táctiles en modelos VLA.
- Estudio de estabilidad de checkpoints intermedios: al ser un checkpoint a mitad de entrenamiento (2.000/4.000 pasos), permite analizar la evolución del loss y del comportamiento en robot a lo largo del fine-tuning.
- Base para fine-tuning en tareas de inserción similares: la receta (pi05_base + FoveaVLA + SIRIUS) puede transferirse a otras celdas de ensamblaje con conectores, ajustando el dataset y las ventanas de recorte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta el loss de entrenamiento en este paso (0,007) y una observación cualitativa: los checkpoints de la iteración 1204 nunca completaban el hand-over en el robot porque el recorte del d435 solo era visible en fotogramas de hand-over, problema que se corrigió en este fine-tune extendiendo la visibilidad del d435 al primer segundo de la subtarea `bring`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 4,15 mil millones de parámetros, en bf16 serían aproximadamente 8,3 GB de pesos, más overhead de activaciones y procesadores de imagen.
- GPU de entrenamiento documentadas: 2 × B200 con DDP y batch de 64 por GPU.
- GPU recomendadas para inferencia: no disponible; por tamaño, cabría en GPUs de consumo con 16 GB o más (RTX 4080/4090, RTX 5080) en bf16, aunque no se documenta latencia real.
- Despliegue: la model card solo documenta el uso mediante `lerobot_policy_pi05_foveavla` con `PI05FoveaVLASubtaskPolicy.from_pretrained` y `make_pre_post_processors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles. La consulta debe realizarse cada 30 pasos de control.
- Requiere LeRobot 0.6.2; el código no está portado a la rama 0.6.1 del robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA subtask) | 4,15 mil millones | no disponible | Inserción de cable, subtarea 2 | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | Política VLA general base | no disponible | Hugging Face |
| Otros checkpoints de la misma familia chomeed | no disponible | no disponible | Variantes de la misma tarea | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: solo está entrenado para la subtarea 2 de la Task 2 (inserción de cable); las subtareas 1 y 3 no están entrenadas y el modelo no debe usarse para ellas.
- Checkpoint intermedio: corresponde a 2.000 de 4.000 actualizaciones; no es el modelo final del run.
- Dependencia de hardware y software concretos: requiere LeRobot 0.6.2 y la rama `subtask2-only-new`; no funciona con la rama 0.6.1 del robot.
- Dependencia de calibración de sensores: la normalización usa cuantiles exactos del 1% y 99% del dataset, almacenados en los safetensors de pre/postprocesado; usar otros procesadores rompe la reproducibilidad.
- Dependencia de la cámara d435: el modelo necesita el fotograma crudo del d435 en cada consulta, aunque la ventana de recorte solo se use en hand-over y en el primer segundo de `bring`.
- Riesgo de fallo en el hand-over: la model card documenta que versiones previas se quedaban atascadas en esa subtarea por un problema de visibilidad del recorte; el comportamiento en robot de este checkpoint no se reporta cuantitativamente.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas y sesgos: no documentados.
- Riesgo de alucinación: no aplica en el sentido de texto libre, pero sí existe riesgo de predicción de subtarea incorrecta que desencadene una secuencia de acciones errónea.
- Sin datos de benchmarks ni de latencia en robot: la validación es cualitativa y limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_d435post1s_ftalign_d435pass_rel_chunk30_sirius_ft10k_bs128_1205_2k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Repositorio lerobot_foveavla (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/71x5yha1
