# chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_15k

## Resumen

Este repositorio contiene un checkpoint de investigación de robótica basado en pi0.5 (pi05), el modelo visión-lenguaje-acción (VLA) de Physical Intelligence, adaptado mediante la extensión FoveaVLA del autor. El modelo ha sido afinado por el usuario chomeed sobre `lerobot/pi05_base` para una única tarea de manipulación robótica: la inserción de un cable en un puerto con un robot Hyundai Duet de doble brazo. El checkpoint corresponde a 15.000 de las 30.000 actualizaciones de optimizador previstas, con un batch efectivo de 128 sobre dos GPU B200.

La particularidad técnica del modelo es que solo está entrenado para la fase de inserción (subtarea 2 de la tarea 2), no para la tarea completa de agarre, giro de cabeza, traspaso de mano e inserción. Utiliza un esquema de atención con crops ("foveal") que selecciona ventanas de las imágenes de las cámaras `zed_mini` y `d405_left` alrededor del puerto, prediciendo además la posición de dichas ventanas ocho fotogramas por delante. La entrada combina tres imágenes completas, hasta dos recortes, un estado de 26 dimensiones (articulaciones, corriente en pulgares y fuerza/par en la muñeca izquierda) y produce una secuencia de 18 acciones con horizonte de 30 pasos.

Es relevante ahora porque documenta una receta concreta de fine-tuning de VLA con datos de DAgger (intervenciones humanas correctivas), ratios de muestreo por clase (SIRIUS) y anotación de subtareas, un patrón cada vez más habitual en el entrenamiento de políticas robóticas de manipulación fina con contacto. No obstante, se trata de un artefacto de investigación sin licencia declarada, sin benchmarks publicados y sin idiomas especificados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA basada en pi0.5 (transformer visión-lenguaje-acción) con extensión FoveaVLA de atención a recortes; predicción de acciones por flow matching |
| Parametros totales | 4.145.521.424 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles (el prompt incluye texto de subtarea y fuerza/par, sin lista de idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA de tipo pi0.5 que combina un codificador visión-lenguaje con un decodificador de acciones entrenado por flow matching. Sobre esa base, la variante FoveaVLA añade una cabeza de predicción de subtarea (clasificación de la subtarea actual, con pérdida CE) y una cabeza de predicción de ventanas de recorte (box CE), de modo que el modelo decide qué región de las cámaras mirar antes de generar la acción. La entrada consta de tres imágenes completas (`d405_left`, `d405_right`, `zed_mini`), hasta dos recortes dependientes de la subtarea previa y un vector de estado de 26 dimensiones. La salida es un chunk de 30 acciones de 18 dimensiones, expresadas en su mayoría de forma relativa al estado actual (se mantienen absolutas cuatro articulaciones de los dedos índices).

El entrenamiento se realizó con LeRobot 0.6.2 (rama `subtask2-only-new` del repositorio `lerobot_foveavla`), AdamW con lr pico 2.5e-05, warmup de 1000 pasos y decaimiento coseno hasta 2.5e-06 en 30.000 pasos, precisión bf16 con pesos maestros en fp32 y gradient checkpointing. El dataset de inserción comprende unas 282.000 imágenes (2,61 h) de 287 episodios: 37 demostraciones y 250 episodios de DAgger de las rondas 1 a 6. El muestreo por clase (SIRIUS) fija ratios independientes del tamaño de cada clase: 70% intervenciones humanas, 25% demostraciones, 0% para los 3 s previos a cada intervención y como máximo 5% para rollouts autónomos del robot. La pérdida combina flow matching más 0,1 × CE de subtarea más 0,1 × CE de caja; en el paso 15.000 la pérdida de entrenamiento era 0,009. Los recortes se desplazan hasta un 5% durante el entrenamiento, sin dropout de recorte.

## Capacidades

- Predicción de acciones robóticas de manipulación fina: genera chunks de 30 acciones de 18 dimensiones para inserción de cable con robot bimanual Hyundai Duet.
- Predicción de subtarea de alto nivel: escribe siempre la subtarea "align and insert the cable into the port" (el resto de subtareas no están entrenadas).
- Atención foveal autopredicha: calcula las ventanas de recorte de `zed_mini` (160×160 px alrededor del puerto) y `d405_left` (x 256-416, y 0-160) ocho fotogramas por delante.
- Fusión multimodal de estado: integra 18 articulaciones, corriente de ambos pulgares (mA) y fuerza/par de la muñeca izquierda (N y N·m) en el prompt.
- Control con realimentación de fuerza: la señal de fuerza/par, compensada por gravedad y puesta a cero antes de la inserción, se usa como entrada.
- No soporta tool calling, agentes multi-paso ni capacidades de texto general: es un modelo de política robótica, no un asistente conversacional.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Inserción de conectores en líneas de montaje: el modelo está entrenado específicamente para alinear e insertar un cable en un puerto, por lo que puede emplearse como política de la fase final de ensamblaje una vez que el cable está en la mano izquierda frente al puerto.
- Componente de una política jerárquica: un modelo de tarea completa (que escriba la subtarea de alineación) puede invocar este checkpoint para la fase de inserción, aprovechando que comparte arquitectura e inputs con los checkpoints de tarea completa.
- Investigación en aprendizaje por refuerzo con intervención humana: su mezcla de datos DAgger (70% de intervenciones) lo hace útil como referencia para estudiar cómo el muestreo por clase afecta a la recuperación de errores en manipulación de precisión.
- Estudio de atención foveal en VLA: al predecir ventanas de recorte, permite analizar qué regiones de la imagen guían la inserción y comparar con variantes sin crops.
- Manipulación con realimentación de fuerza: sirve de base para experimentos de inserción tolerante a desalineaciones usando la señal de fuerza/par de la muñeca, por ejemplo en tareas de enchufado con holgura reducida.
- Prototipado en laboratorio con robot bimanual: al estar empaquetado para LeRobot 0.6.2, puede desplegarse en un montaje Hyundai Duet para reproducir el pipeline de entrenamiento y evaluación antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es la pérdida de entrenamiento en el paso 15.000 (0,009), que no es comparable con métricas de éxito en tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.145 millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB, a los que hay que sumar activaciones y buffers de imagen (tres cámaras más recortes). En fp32 serían unos 16,6 GB solo de pesos.
- GPU recomendadas: el entrenamiento se realizó en 2× B200; para inferencia se recomienda al menos una GPU con 24 GB o más (A100, H100, L40S, RTX 4090) para acomodar pesos y activaciones con holgura.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) en bf16, aunque no está verificado en la información disponible; en GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: LeRobot 0.6.2 con `--policy.type=pi05_foveavla_subtask`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son entornos de texto y este es un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA, subtarea 2) | 4.145 M | no disponible | Inserción de cable (subtarea única) | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible en la informacion | no disponible | VLA generalista base para fine-tuning | no disponible | Hugging Face (modelo base) |
| Políticas de imitación tipo ACT/diffusion policy en LeRobot | no disponible | no disponible | Manipulación por imitación, sin VLA | habitualmente Apache-2.0 (no confirmado aquí) | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no está disponible: no hay benchmarks publicados ni datos de éxito en tarea para este checkpoint.

## Limitaciones y advertencias

- Modelo de un solo propósito: solo está entrenado para la fase de inserción; el agarre, el giro de cabeza, el traspaso y el acercamiento no están entrenados y sus rangos articulares quedan fuera de la normalización del modelo.
- Requiere arrancar en el estado correcto: debe iniciarse con el cable en la mano izquierda frente al puerto; usarlo en otras fases produce acciones fuera de distribución.
- Dependencia de la versión de LeRobot: el código solo funciona con LeRobot 0.6.2; no está portado a la rama 0.6.1 del robot.
- Licencia no declarada: no se especifica licencia, lo que impide evaluar el uso comercial; debe tratarse como artefacto de investigación.
- Sesgos y alucinación: no hay información sobre sesgos; en robótica, el equivalente es el riesgo de generalización deficiente fuera de las condiciones de entrenamiento (posición del puerto, iluminación, holgura), no documentado.
- Datos de entrenamiento limitados: 287 episodios de un único montaje (Hyundai Duet), con 37 demostraciones y 250 episodios DAgger; la generalización a otras tareas o robots no está validada.
- Checkpoint intermedio: corresponde al 50% del entrenamiento previsto (15.000 de 30.000 pasos), por lo que no es el resultado final de la receta.
- Sin benchmarks ni métricas de éxito en tarea publicadas; la pérdida de entrenamiento no es un indicador fiable de rendimiento en producción.
- Idiomas no especificados: el prompt textual de subtarea y fuerza/par no documenta cobertura lingüística.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_alignonly_r6_alignstats_rel_chunk30_sirius_intv0.7_bs128_1213_15k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset principal: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Dataset extendido ronda 5: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_merged_relabelled_extended_d435_r5
- Dataset DAgger ronda 6: https://huggingface.co/datasets/HDR-AI-tmp-2/hyundai_duet_task2_subtask2_dagger_r6
- Repositorio de código (rama subtask2-only-new): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Registro de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/goczf9s4
