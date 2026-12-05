# chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_15k

## Resumen

`task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_15k` es un checkpoint de política robótica (vision-language-action, VLA) desarrollado por el usuario `chomeed` y publicado en Hugging Face. Se trata de un fine-tuning del modelo base `lerobot/pi05_base` (la implementación de LeRobot de pi0.5) sobre un dataset propio de manipulación con cable, denominado `HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled`, dentro del marco del proyecto Hyundai Duet. El checkpoint corresponde a la actualización de optimizador 15.000 de un total de 20.000, es decir, el 75 % del entrenamiento previsto.

El modelo resuelve una tarea concreta de inserción de cable (tarea 2, subtarea 2: agarrar el cable, girar la cabeza, pasarlo a la mano izquierda e insertarlo) mediante una extensión propia llamada FoveaVLA, que añade predicción de subtarea de alto nivel y recortes (crops) de atención foveal sobre las imágenes de cámara. La arquitectura subyacente es pi0.5, un transformer VLA de aproximadamente 4.145 millones de parámetros, y el entrenamiento se ha realizado con LeRobot 0.6.2 y una rama específica del repositorio `lerobot_foveavla`.

Su relevancia es acotada pero real: documenta con detalle inusual (ratios de muestreo por clase, normalización por cuantiles, ventanas de crop, composición del dataset) una receta de fine-tuning VLA para una tarea industrial de precisión, lo que lo convierte en una referencia útil para quien trabaje en manipulación con fuerza/torque y DAgger. No es un modelo de propósito general: es un checkpoint de investigación de una sola tarea, con cero descargas y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (transformer VLA) con extensión FoveaVLA (predicción de subtarea + crops foveales) |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de acción; ventana de chunk de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, entrenamiento en bf16 con pesos maestros fp32) |
| Idiomas soportados | no disponible (instrucción de tarea en inglés en el ejemplo de uso) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`), más safetensors de pre/post-procesado (`policy_preprocessor_*` / `policy_postprocessor_*`) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, la implementación en LeRobot de pi0.5, y le superpone FoveaVLA: un mecanismo por el que la política predice primero la subtarea actual (mediante una cabeza de clasificación con pérdida CE) y, a partir de ella, selecciona qué recortes de imagen pasar al modelo. Las tres imágenes completas (`d405_left`, `d405_right`, `zed_mini`) son siempre entradas; los crops dependen de la subtarea previa: ninguno para agarre y giro, una ventana fija del pecho `d435` (x 400-1120 sobre 1280x720) para el traspaso de mano, y ventanas en `zed_mini` (160x160 alrededor del puerto) y `d405_left` (x 256-416, y 0-160 sobre 424x240) para la inserción. El modelo predice él mismo los centros y tamaños de las ventanas de `zed_mini` y `d405_left` (3 valores cada una, 8 frames por delante); la ventana de `d435` nunca se predice.

El estado de entrada es de 26 dimensiones: 18 articulaciones, corriente de los pulgares izquierdo y derecho (mA), y fuerza (N) y par (N·m) de la muñeca izquierda, compensados por gravedad, promediados por frame y puestos a cero con la media del segundo previo al inicio de la inserción. La salida es una acción de 18 dimensiones en espacio relativo al estado actual (salvo `right_index_joint2`, `right_index_joint3`, `left_index_joint2` y `left_index_joint3`, que se mantienen absolutas), en chunks de 30 pasos. La pérdida combina flow matching más 0,1 × CE de subtarea más 0,1 × CE de caja.

El entrenamiento usó 188 episodios y 492.765 frames (37 demostraciones humanas y 151 episodios DAgger de las rondas 1-4), con batch efectivo de 128 (64 por GPU en 2× B200 con DDP), AdamW con lr pico 2,5e-05, warmup de 1.000 pasos y decaimiento coseno hasta 2,5e-06 en 20.000 pasos, precisión bf16 con pesos maestros fp32 y gradient checkpointing. El muestreo SIRIUS rebalancea las clases con ratios fijos independientes de su tamaño: 50 % demostraciones, 40 % frames de intervención, 0 % los 3 s previos a cada intervención y 10 % rollouts autónomos. La normalización usa los cuantiles exactos del 1 % y 99 % sobre todos los frames del dataset. La pérdida de entrenamiento en este paso es 0,006.

## Capacidades

- Predicción de acciones robóticas de manipulación en espacio articular (18-D) a partir de observaciones multimodales.
- Predicción explícita de subtarea de alto nivel antes de generar acciones (subtareas 1 y 3 de la tarea 2 no entrenadas).
- Atención foveal adaptativa: selección y predicción de ventanas de recorte sobre `zed_mini` y `d405_left` según la subtarea.
- Fusión de visión (tres cámaras: dos D405 y una ZED Mini, más una cámara de pecho D435) con estado propioceptivo y señales de fuerza/par.
- Generación de chunks de acción de 30 pasos con ejecución open-loop entre consultas.
- Manejo de acciones relativas al estado actual con excepción de cuatro articulaciones absolutas.
- No dispone de tool calling, function calling, capacidades de agente textual, razonamiento simbólico ni generación de lenguaje libre; la "instrucción" es una cadena de tarea fija.

## Casos de uso

- Inserción de cable en entorno industrial: el modelo ejecuta la secuencia completa de agarre, giro, traspaso e inserción con realimentación de fuerza y par, adecuado porque integra señales F/T en el prompt y en el estado de 26 dimensiones.
- Investigación en políticas VLA con atención foveal: sirve como referencia reproducible de la receta FoveaVLA (predicción de subtarea, crops condicionados, predicción de ventanas), útil para comparar variantes de selección de región de interés.
- Fine-tuning con DAgger: el dataset mezcla 37 demostraciones y 151 episodios de intervención humana, y el muestreo SIRIUS documentado permite replicar la estrategia de rebalanceo en tareas con pocas demostraciones limpias.
- Manipulación bimanual con traspaso de objeto: el modelo cubre explícitamente el hand-over entre mano derecha e izquierda con una vista de pecho dedicada, escenario poco frecuente en checkpoints públicos.
- Control de robot con chunking de acciones: el chunk de 30 pasos y la consulta cada 30 pasos de control encajan en pipelines de inferencia de baja frecuencia con ejecución open-loop, reduciendo el coste de inferencia por paso.
- Base para ablaciones de normalización y muestreo: al publicar los cuantiles exactos y los safetensors de pre/post-procesado, permite reproducir la normalización y estudiar su impacto en el despliegue.
- Prototipado de tareas de precisión con realimentación de par: la puesta a cero del F/T al inicio de la inserción es un patrón reutilizable en tareas de ensamblaje con tolerancias ajustadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento en el paso 15.000 (0,006), que no es una métrica de éxito de tarea ni permite comparación con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4.145 millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar activaciones de tres imágenes de alta resolución (720x1280 y 240x424) y los crops, por lo que el pico real es mayor y no está documentado.
- GPU recomendadas: el entrenamiento se realizó en 2× B200. Para inferencia, una GPU con al menos 24 GB (RTX 4090, L40S, A100 40 GB, H100) es un punto de partida razonable, aunque no confirmado por el autor.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en bf16, sujeto a verificación empírica; en GPUs de 16 GB o menos no hay garantía.
- Opciones de despliegue: la única ruta documentada es LeRobot 0.6.2 con el paquete `lerobot_policy_pi05_foveavla` y la rama `subtask2-only-new` de `lerobot_foveavla`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política de acción.
- Latencia y throughput: no disponibles.
- Nota: el código no está portado a la rama LeRobot 0.6.1 del robot, por lo que el despliegue en hardware real requiere 0.6.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05 + FoveaVLA) | 4.145 M | no disponible | Inserción de cable, tarea única | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible en la información | no disponible | VLA base de propósito general | no disponible | Hugging Face (modelo base) |
| Otros checkpoints de la familia pi0/pi0.5 en LeRobot | no disponible | no disponible | Manipulación general | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo se entrenaron las subtareas de la tarea 2 (inserción de cable); las subtareas 1 y 3 no están cubiertas.
- Checkpoint intermedio: corresponde al paso 15.000 de 20.000, no al modelo final.
- Licencia no declarada: no hay autorización explícita de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Sin métricas de éxito: la pérdida de entrenamiento no garantiza robustez en el robot real; no hay evaluación publicada.
- Dependencia estricta de LeRobot 0.6.2 y de una rama no fusionada del repositorio `lerobot_foveavla`, lo que dificulta la reproducibilidad y el mantenimiento.
- Requiere hardware específico: dos cámaras D405, una ZED Mini, una D435 y sensor de fuerza/par en la muñeca izquierda; no es portable a otras configuraciones sin reentrenamiento.
- Riesgo de alucinación en el sentido de predicciones de acción incorrectas: el modelo puede generar trayectorias plausibles pero erróneas, especialmente fuera de la distribución de los 188 episodios.
- Sesgo de datos: 151 de 188 episodios son DAgger, con intervenciones humanas concentradas en los fallos; el modelo puede estar sobreajustado a los modos de fallo observados en las rondas 1-4.
- Idiomas: la instrucción de tarea se proporciona en inglés; no hay soporte multilingüe documentado.
- Los crops de `zed_mini` y `d405_left` se predicen con 8 frames de antelación; errores en esa predicción pueden degradar la inserción.
- Sin descargas ni likes: no hay evidencia de validación por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_15k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Repositorio `lerobot_foveavla` (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Run de Weights & Biases del entrenamiento: https://wandb.ai/meeroro56/hyundai_duet/runs/ewmcgko3
