# arkojit1/pi05_stack_yellow_on_red_bs64_6k_20k

## Resumen

El modelo `arkojit1/pi05_stack_yellow_on_red_bs64_6k_20k` es un ajuste fino del modelo base de robótica `lerobot/pi05_base` (π₀.₅) desarrollado por el usuario arkojit1, orientado a una tarea concreta de manipulación robótica: apilar un bloque amarillo sobre un bloque rojo. Se ha entrenado con LeRobot 0.4.4 sobre el conjunto de datos `Ameyapores/haply_stack_yellow_red`, compuesto por 64 episodios de un brazo Franka teleoperado con un dispositivo Haply. La tarea es única y el espacio de acciones es de 4 dimensiones (delta del efector final), con un estado también de 4 dimensiones.

El modelo parte de la arquitectura π₀.₅, que combina un codificador visual SigLIP con un backbone de lenguaje Gemma-2B y un experto de acciones entrenable, sumando aproximadamente 3.617 millones de parámetros (3,6 B) en formato safetensors. En este ajuste fino solo se entrena el experto de acciones (`train_expert_only=true`), mientras que SigLIP y Gemma-2B permanecen congelados, lo que reduce el coste computacional del entrenamiento.

Es relevante como ejemplo de política visuomotora de extremo a extremo ajustada con pocos datos (64 episodios) y un presupuesto de entrenamiento modesto (20.000 pasos planificados, checkpoint publicado en el paso 6.000, equivalente a 12,6 épocas). El checkpoint publicado corresponde al paso 6.000, elegido por petición, aunque la evaluación con menor pérdida se alcanzó en el paso 3.000 (0,1532).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π₀.₅ (política visuomotora: codificador visual SigLIP + backbone Gemma-2B + experto de acciones) |
| Parámetros totales | 3.616.757.520 (≈3,6 B) |
| Parámetros activos | no disponible (no es MoE; solo el experto de acciones es entrenable) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje general) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo se basa en π₀.₅, una política visuomotora que procesa tres entradas de imagen y las asigna a las tres ranuras visuales con las que se preentrenó `pi05_base`: `observation.images.wrist` ocupa el slot `base_0_rgb`, `observation.images.scene0` el slot `left_wrist_0_rgb` y `observation.images.scene1` el slot `right_wrist_0_rgb`. El estado y la acción son de 4 dimensiones (estado del robot y delta del efector final respectivamente), y el modelo genera secuencias de acción con `chunk_size=50` y `n_action_steps=50`.

El ajuste fino se realizó con 8 GPUs MI300X (8 por GPU, lote global 64), optimizador AdamW con LR pico de 2,5e-5, betas (0,9; 0,95), weight decay 0,01, recorte de gradiente 1,0 y schedule coseno con warmup de 666 pasos, fijado a 20.000 pasos y suelo de 2,5e-6, en precisión bf16. La normalización es por cuantiles (q01–q99) para estado y acción, sin aumento de datos. El conjunto de entrenamiento son 57 episodios (se reservan los 7 últimos, 57–63, para evaluación), con una única tarea: "Stack the yellow block on the red block.". La pérdida de evaluación en el paso 6.000 es 0,1543 (pérdida de flow-matching sobre episodios reservados) y la pérdida de entrenamiento es 0,091.

## Capacidades

- Generación de acciones de manipulación robótica de extremo a extremo a partir de observaciones visuales (tres cámaras) y estado del robot.
- Ejecución de una tarea concreta de apilamiento: colocar el bloque amarillo sobre el bloque rojo.
- Control de un brazo Franka con acciones delta de 4 dimensiones del efector final.
- Procesamiento multimodal visual con tres vistas simultáneas (muñeca, escena 0 y escena 1).
- Generación de secuencias de acción en bloque (chunk de 50 pasos).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo; es un modelo específico de robótica.

## Casos de uso

- Automatización de una celda de apilamiento de bloques: el modelo ejecuta la política entrenada para apilar el bloque amarillo sobre el rojo en un entorno Franka con las tres cámaras configuradas, adecuado por su ajuste específico a esa tarea y geometría.
- Investigación en aprendizaje por imitación con pocos datos: sirve como referencia de ajuste fino de π₀.₅ con 64 episodios y un solo experto entrenable, útil para estudiar la relación entre pasos de entrenamiento y pérdida de evaluación.
- Pruebas de teleoperación con Haply: el dataset procede de un dispositivo Haply, por lo que el modelo es adecuado para evaluar la transferencia de políticas entrenadas con teleoperación a ejecución autónoma.
- Benchmark de políticas visuomotoras en entornos Franka: puede usarse como línea base para comparar variantes de ajuste fino sobre la misma tarea y dataset.
- Docencia y demostraciones de robótica con LeRobot: su integración con `PI05Policy.from_pretrained` facilita ejemplos reproducibles de carga y despliegue de una política π₀.₅ ajustada.
- Validación de pipelines de entrenamiento distribuido: el registro de hiperparámetros (8×MI300X, lote 64, schedule coseno) permite reproducir o auditar configuraciones de entrenamiento a escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor reporta únicamente métricas del objetivo de entrenamiento:

| Métrica | Valor |
|---|---|
| Pérdida de evaluación (paso 6.000) | 0,1543 |
| Pérdida de entrenamiento | 0,091 |
| Mejor pérdida de evaluación del run | 0,1532 (paso 3.000) |
| Épocas al paso 6.000 | 12,6 |

El autor advierte que la pérdida de evaluación es una métrica del objetivo de entrenamiento sobre 7 episodios reservados y no una tasa de éxito de la tarea; diferencias de unas milésimas están dentro del ruido y no es comparable con modelos entrenados sobre la revisión de 40 episodios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,6 B de parámetros, en bf16 serían necesarios aproximadamente 7,2 GB solo para pesos, más memoria para activaciones y las tres entradas de imagen.
- GPU recomendadas: el entrenamiento se realizó en 8×AMD MI300X; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: probablemente sí en GPUs con 16 GB o más en bf16, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot 0.4.4 con el fork de `transformers` de Hugging Face para π₀ (rama `fix/lerobot_openpi`), mediante `PI05Policy.from_pretrained`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arkojit1/pi05_stack_yellow_on_red_bs64_6k_20k | ≈3,6 B | no disponible | Apilamiento de bloques (Franka) | no disponible | Hugging Face (30 descargas) |
| lerobot/pi05_base | no disponible en la información | no disponible | Política visuomotora general (base) | no disponible | Hugging Face |
| Otros ajustes de π₀.₅ sobre datasets concretos | no disponible | no disponible | Tareas específicas | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("Stack the yellow block on the red block.") y un único entorno; no generaliza a otras tareas sin reentrenamiento.
- La pérdida de evaluación (0,1543) no es una tasa de éxito; no hay evidencia publicada del rendimiento real en ejecución.
- El checkpoint publicado (paso 6.000) no es el de menor pérdida de evaluación del run (paso 3.000, 0,1532); se eligió por petición.
- Requiere pasar las tres cámaras con los nombres exactos del dataset (`observation.images.wrist`, `observation.images.scene0`, `observation.images.scene1`); un mapeo incorrecto degradará el rendimiento.
- Depende de LeRobot 0.4.4 y del fork de `transformers` para π₀, lo que puede complicar la reproducibilidad en otros entornos.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Entrenado con solo 64 episodios de un único operador y dispositivo de teleoperación (Haply); posible sesgo hacia esa configuración y ausencia de aumento de datos.
- Riesgo de sobreajuste y de fallo ante variaciones de iluminación, posición de cámara u objetos distintos a los del dataset.
- No se documentan sesgos sociales ni capacidades lingüísticas, al no ser un modelo de lenguaje de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/pi05_stack_yellow_on_red_bs64_6k_20k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/Ameyapores/haply_stack_yellow_red
- LeRobot: https://github.com/huggingface/lerobot
