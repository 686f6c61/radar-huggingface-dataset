# chomeed/task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_5k

## Resumen

Este repositorio contiene un checkpoint de política robótica denominado `task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_5k`, publicado por el usuario chomeed. Se trata de un ajuste fino (fine-tuning) del modelo base `lerobot/pi05_base` (la política pi0.5 de Physical Intelligence empaquetada en LeRobot) enriquecido con la variante FoveaVLA, que añade predicción de subtareas de alto nivel y atención selectiva sobre regiones de la imagen (crops tipo fóvea). El modelo resuelve una tarea concreta de manipulación bimanual: la inserción de un cable en un puerto (Task 2, subtask 2) sobre el robot Hyundai Duet.

El checkpoint corresponde a 5.000 de las 20.000 actualizaciones de optimizador de un ajuste fino sobre un modelo previo (el "1204 10k"), entrenado con 368 episodios y unas 839.000 imágenes procedentes de demostraciones humanas, episodios DAgger (rondas 1-6) y datos de alineación e inserción. La arquitectura combina un backbone tipo vision-language-action con flujo de acciones (flow matching), salida de chunks de 30 acciones y una cabeza auxiliar que predice la subtarea actual antes de generar la acción.

Es relevante porque documenta con detalle inusual el proceso de entrenamiento de una política VLA para una tarea industrial de precisión (inserción de cable con realimentación de fuerza/par), incluyendo esquemas de muestreo por clase, ventanas de recorte predichas por el propio modelo y normalización por cuantiles. Su licencia no está declarada y el código asociado requiere LeRobot 0.6.2, lo que limita su reutilización directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (pi0.5) con extensión FoveaVLA: flow matching de acciones, predicción de subtarea y crops de atención tipo fóvea |
| Parametros totales | 4.145.521.424 (según safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrada: 3 imágenes completas + hasta 2 crops, estado de 26 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (modelo de robótica, sin interfaz de lenguaje natural documentada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, una política VLA basada en flow matching que genera acciones condicionadas por observaciones visuales y de estado. Sobre ella se aplica la variante FoveaVLA, que introduce dos elementos: (1) una cabeza de predicción de subtarea de alto nivel que el modelo escribe antes de emitir la acción, y (2) un mecanismo de recortes (crops) que selecciona regiones relevantes de las imágenes según la subtarea en curso. Las imágenes de entrada son tres vistas completas (`d405_left`, `d405_right`, `zed_mini`) más hasta dos crops dependientes de la subtarea anterior; el modelo predice por sí mismo las ventanas de `zed_mini` y `d405_left` (centro x, centro y, lado; 8 frames por delante), mientras que la ventana de `d435` es fija y nunca se predice. El estado de entrada tiene 26 valores: 18 articulaciones, corriente de los pulgares izquierdo y derecho, y fuerza/par de la muñeca izquierda compensados por gravedad.

El entrenamiento usó 368 episodios (~839.000 frames): 37 demostraciones, 251 episodios DAgger de rondas 1-6 y 80 episodios de alineación e inserción. El muestreo por clase es fijo e independiente del tamaño de cada clase: 55% frames de intervención humana, 35% demostraciones, 10% rollouts autónomos y 0% los 3 segundos previos a cada intervención. La función de pérdida combina flow matching con 0,1 × entropía cruzada de subtarea y 0,1 × entropía cruzada de caja (crop). Se entrenó con AdamW (lr pico 1e-5, decaimiento coseno hasta 2,5e-6), precisión bf16 con pesos maestros fp32, gradient checkpointing y batch efectivo de 128 sobre 2 GPU B200. La pérdida de entrenamiento en este paso es 0,009. Las acciones son relativas al estado actual (salvo cuatro articulaciones de índice que se mantienen absolutas) y se emiten en chunks de 30.

## Capacidades

- Generación de acciones robóticas de 18 dimensiones en chunks de 30 pasos para control bimanual del robot Hyundai Duet.
- Predicción explícita de la subtarea actual antes de la acción (grasp, turn head, hand-over, approach, align/insert).
- Atención selectiva tipo fóvea: selección automática de ventanas de imagen relevantes según la subtarea.
- Fusión multimodal de tres cámaras (dos d405 y una zed_mini) más estado propioceptivo y sensores de fuerza/par.
- Uso de realimentación de fuerza y par de la muñeca izquierda para tareas de inserción de precisión.
- Ejecución de una tarea concreta de inserción de cable; no se documentan capacidades de lenguaje natural, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni modos de "thinking" más allá de la etiqueta de subtarea.

## Casos de uso

- Automatización de inserción de conectores en líneas de ensamblaje: el modelo ejecuta la secuencia completa de agarre, giro de cabeza, traspaso a la mano izquierda e inserción, usando la realimentación de fuerza/par para detectar el contacto y corregir la alineación.
- Investigación en aprendizaje por imitación con DAgger: sirve como punto de partida para estudiar cómo el muestreo por clase (55% intervenciones) afecta a la robustez en tareas de contacto.
- Estudio de atención selectiva en VLA: el mecanismo de crops predichos permite analizar qué regiones de la imagen son informativas en cada fase de la tarea.
- Desarrollo de políticas con realimentación táctil: el uso de corriente de pulgares y fuerza/par de muñeca es un ejemplo replicable para tareas que requieren sensibilidad al contacto.
- Benchmark interno de manipulación bimanual: con 368 episodios y una métrica de pérdida documentada, puede usarse como referencia para comparar variantes de pi0.5.
- Prototipado de control por chunks en robótica industrial: la salida de 30 acciones por consulta y la normalización por cuantiles facilitan la integración en bucles de control a baja frecuencia.
- Docencia y reproducción de pipelines LeRobot: el repositorio incluye estadísticas de normalización y flags de muestreo que permiten reproducir el preprocesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es la pérdida de entrenamiento en el paso 5.000 (0,009), que no constituye una evaluación de éxito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.145 millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar activaciones de las tres cámaras y los crops.
- GPU recomendadas: el entrenamiento se realizó sobre 2 × NVIDIA B200; para inferencia se requieren GPU con al menos 16-24 GB de VRAM, aunque no se documenta una recomendación oficial.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras GPU de consumo; el tamaño del repo (16,6 GB) y la pila LeRobot 0.6.2 sugieren que es viable en GPUs de gama alta, pero no está verificado.
- Opciones de despliegue: LeRobot 0.6.2 con la política `pi05_foveavla_subtask` (rama `subtask2-only-new` del repositorio `HDR-SRL/lerobot_foveavla`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi0.5 + FoveaVLA) | 4.145 M | no disponible | Inserción de cable bimanual (Hyundai Duet) | no disponible | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | Política VLA generalista | no disponible | Hugging Face (modelo base) |
| Otras variantes pi0.5 en LeRobot | no disponible | no disponible | Manipulación general | variable | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo entrena las subtareas 2 de la Task 2 (inserción de cable); las subtareas 1 y 3 no están entrenadas y no deben esperarse comportamientos correctos en ellas.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Dependencia de versión: el código requiere LeRobot 0.6.2 y aún no se ha portado a la rama 0.6.1 del robot, lo que puede impedir el despliegue directo.
- Checkpoint intermedio: corresponde a 5.000 de 20.000 actualizaciones, por lo que no es el modelo final de la ejecución.
- Riesgo de alucinación de subtarea: la predicción de subtarea condiciona los crops y la acción; un error de clasificación puede propagarse a la selección de ventanas y al movimiento.
- Dependencia de calibración de sensores: la normalización de fuerza/par se ancla al instante previo a la inserción y el sensor fue reemplazado durante la recogida de datos (12-06), lo que introduce posible variabilidad entre rondas.
- Sesgo de datos: el 55% del muestreo son intervenciones humanas y solo el 10% rollouts autónomos, lo que puede limitar la robustez ante distribuciones no vistas.
- Sin información sobre sesgos sociales, multilingüismo ni alucinación textual, al no ser un modelo de lenguaje de propósito general.
- No hay métricas de éxito en tarea publicadas; la pérdida de entrenamiento no garantiza un rendimiento aceptable en el robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_r6aid_d435post1s_ftalign_rel_chunk30_sirius_intv0.55_ft10k_bs128_1209_5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Dataset de demostraciones: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido r5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset de alineación e inserción: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_align_insert_demo_r1
- Dataset DAgger r6: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Registro de entrenamiento (Weights & Biases): https://wandb.ai/meeroro56/hyundai_duet/runs/zjwj5ydl
