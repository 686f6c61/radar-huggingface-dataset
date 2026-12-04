# chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_5k

## Resumen

`task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_5k` es un checkpoint de política robótica visuomotora desarrollado por el usuario `chomeed`, resultado de un fine-tuning del modelo base `lerobot/pi05_base` (pi0.5 de Physical Intelligence) con la extensión FoveaVLA. El modelo resuelve una tarea de manipulación muy concreta: la inserción de un cable en un módulo de control (Task 2, subtarea 2) sobre el robot Hyundai Duet, incluyendo agarre con la mano derecha, giro de cabeza, traspaso a la mano izquierda e inserción final.

La arquitectura es una política tipo vision-language-action (VLA) que combina el transformer de pi0.5 con un mecanismo de atención foveal (FoveaVLA): el modelo predice ventanas de recorte sobre las cámaras de muñeca para concentrar la resolución en la zona de inserción, y emite además una predicción de subtarea de alto nivel que condiciona tanto los crops como el prompt. El checkpoint tiene 4.145.521.424 parámetros (unos 4,1 mil millones) y un tamaño de repositorio de 16,6 GB en safetensors.

Es relevante porque documenta un flujo completo de entrenamiento con DAgger (188 episodios, 492.765 frames), muestreo balanceado por clase (SIRIUS) y acciones relativas al estado actual, lo que lo convierte en una referencia práctica para quien entrene políticas VLA en manipulación fina con múltiples cámaras y señal de fuerza/par.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en pi0.5 con extensión FoveaVLA (atención/crops foveales) y predicción de subtarea |
| Parametros totales | 4.145.521.424 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp32) |
| Idiomas soportados | no disponible (el prompt de tarea está en inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot 0.6.2) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base` y añade el módulo FoveaVLA con predicción de subtarea. La política recibe tres frames completos (d405_left, d405_right y zed_mini) más hasta dos crops dependientes de la subtarea previa: un crop fijo de la cámara de pecho d435 (ventana x 400-1120 sobre 1280x720) durante el traspaso, y crops de zed_mini (160x160 px alrededor del puerto) y d405_left (x 256-416, y 0-160 sobre 424x240) durante la inserción. El modelo predice él mismo las ventanas de zed_mini y d405_left (3 valores cada una: centro x, centro y, lado) con 8 frames de antelación; la ventana de d435 nunca se predice.

El estado de entrada es de 26 dimensiones: 18 articulaciones, corriente de los pulgares izquierdo y derecho (mA), y fuerza (N) y par (N·m) de la muñeca izquierda compensados por gravedad y puestos a cero con la media del segundo previo al inicio de la inserción. La salida es un chunk de 30 acciones de 18 dimensiones, relativas al estado actual salvo cuatro articulaciones (right_index_joint2/3 y left_index_joint2/3) que se mantienen absolutas.

El entrenamiento usó 188 episodios y 492.765 frames (37 demostraciones humanas y 151 episodios DAgger de las rondas 1-4), con pérdida flow + 0,1 × CE de subtarea + 0,1 × CE de caja. Se aplicó muestreo SIRIUS por clase con ratios fijos: 50% demostraciones, 40% frames de intervención, 10% rollouts autónomos y 0% a los 3 s previos a cada intervención. Optimizador AdamW con lr pico 2,5e-5, warmup 1000 y decaimiento coseno hasta 2,5e-6 en 20.000 pasos, batch efectivo de 128 (64 por GPU × 2 B200 con DDP), precisión bf16 con pesos maestros en fp32 y gradient checkpointing. Este checkpoint corresponde al paso 5.000 de 20.000, con pérdida de entrenamiento de 0,017. La normalización usa los cuantiles exactos 1% y 99% sobre todos los frames, guardados en los safetensors `policy_preprocessor_*` y `policy_postprocessor_*` del repo.

## Capacidades

- Predicción de acciones visuomotoras en espacio de 18 articulaciones con chunk de 30 pasos y ejecución de todo el chunk entre consultas.
- Predicción explícita de subtarea de alto nivel (texto) que condiciona crops, prompt y acciones posteriores.
- Atención foveal: selección autónoma de ventanas de recorte sobre las cámaras de muñeca, con predicción a 8 frames vista.
- Fusión multimodal de tres cámaras RGB (dos de muñeca a 424x240 y una cenital a 1280x720) más una cámara de pecho usada solo para crops.
- Integración de señal propioceptiva y de fuerza/par: estado de 26 dimensiones con corrientes de pinza y F/T de muñeca.
- Acciones relativas al estado actual con cuatro articulaciones absolutas, pensado para control fino de inserción.
- No soporta tool calling, function calling ni razonamiento multi-step genérico: es una política cerrada de una sola tarea.
- Capacidades multilingües: no disponible; el prompt de tarea está en inglés.

## Casos de uso

- Inserción de cables en módulos de control en línea de ensamblaje: el modelo ejecuta la secuencia completa (agarre, giro, traspaso, aproximación e inserción) con un chunk de 30 acciones por consulta, adecuado para ciclos de manipulación repetitivos donde la precisión sub-milimétrica es crítica.
- Traspaso bimanual de objetos delicados: el crop de la cámara de pecho durante la fase de hand-over permite al modelo mantener visible la zona de transferencia entre manos, útil en tareas de ensamblaje que requieren coordinación de dos brazos.
- Manipulación guiada por fuerza: la inclusión de F/T de muñeca compensado por gravedad y puesto a cero antes de la inserción permite detectar contactos y ajustar la aproximación, aplicable a tareas de enchufado con tolerancias estrechas.
- Investigación en políticas VLA con atención foveal: sirve como referencia reproducible para estudiar cómo la selección dinámica de crops mejora la resolución efectiva en zonas de interés sin aumentar la resolución global de entrada.
- Entrenamiento con DAgger en robótica: el checkpoint documenta el uso de 151 episodios DAgger frente a 37 demostraciones, útil como caso de estudio de corrección de errores en políticas de imitación.
- Base para fine-tuning en tareas análogas: al derivar de `lerobot/pi05_base` y usar la librería `lerobot_foveavla` (rama `subtask2-only-new`), puede reutilizarse como inicialización para otras subtareas de inserción o ensamblaje con múltiples cámaras.
- Evaluación de esquemas de muestreo balanceado: el uso de ratios SIRIUS fijos por clase permite estudiar el impacto del desbalanceo demo/intervención/rollout en el rendimiento final de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la pérdida de entrenamiento en el paso 5.000 (0,017) y el enlace a la ejecución de Weights & Biases, sin métricas de éxito en robot ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 4,1 mil millones de parámetros, en bf16 los pesos ocupan aproximadamente 8,3 GB; en fp32, unos 16,6 GB. A ello hay que sumar activaciones de tres cámaras de alta resolución (zed_mini y d435 a 1280x720) y el estado de 26 dimensiones.
- GPU recomendadas: el entrenamiento se hizo con 2 × B200 en DDP (batch 64 por GPU). Para inferencia, una GPU con al menos 24 GB (RTX 4090, L40S, A100 40 GB) es un punto de partida razonable; H100 o B200 si se busca margen y baja latencia.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) en bf16, aunque no hay confirmación oficial; en GPUs de 16 GB o menos requeriría cuantización, no documentada.
- Opciones de despliegue: la única vía documentada es LeRobot 0.6.2 con la política `pi05_foveavla_subtask` del paquete `lerobot_policy_pi05_foveavla` y la rama `subtask2-only-new` de `lerobot_foveavla`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a una política robótica de este tipo.
- Latencia y throughput: no disponibles. La model card solo indica que se debe consultar cada 30 pasos de control y ejecutar el chunk completo de 30 acciones.
- Nota de compatibilidad: el código no está portado a la rama LeRobot 0.6.1 del robot; requiere LeRobot 0.6.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi0.5 + FoveaVLA) | 4,15 mil M | no disponible | Inserción de cable, subtarea 2 | no disponible | Hugging Face, 0 descargas |
| `lerobot/pi05_base` | no disponible en la informacion | no disponible | VLA generalista base | no disponible | Hugging Face (modelo base) |
| Otras políticas VLA open source (p. ej. OpenVLA, RT-2) | no disponible en la informacion | no disponible | Manipulación generalista | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Entrenado exclusivamente para la subtarea 2 de la Task 2 (inserción de cable); las subtareas 1 y 3 no están entrenadas y el modelo no las ejecutará correctamente.
- Requiere LeRobot 0.6.2; no funciona con la rama 0.6.1 del robot sin portar el código.
- Depende de un pipeline de preprocesado específico (proveedores de subtarea y caja, tokenizador de prompt con `subtask_provider`); si se omite, la señal de fuerza/par no llega al prompt y el comportamiento se degrada.
- Solo se ha validado sobre el robot Hyundai Duet con su configuración de cámaras (d405_left, d405_right, zed_mini, d435) y estado de 26 dimensiones; no es transferible directamente a otro hardware.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Riesgo de alucinación y de deriva en la predicción de subtarea: al condicionar crops y prompt, un error de subtarea puede propagarse a toda la secuencia de acciones.
- Checkpoint intermedio (5.000 de 20.000 pasos): no representa el modelo final de la ejecución de entrenamiento.
- Sesgos conocidos: no documentados; el dataset está limitado a un único entorno y tarea, por lo que la generalización a otras piezas, iluminación o configuraciones de cámara es incierta.
- Sin métricas de éxito en robot publicadas: no hay evidencia cuantitativa de tasa de inserción correcta en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/chomeed/task2_foveavla_s2relab_ftalign_d435pass_rel_chunk30_sirius_bs128_1204_5k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/HDR-AI-tmp/hyundai_duet_task2_subtask2_merged_relabelled
- Repositorio de código (rama `subtask2-only-new`): https://github.com/HDR-SRL/lerobot_foveavla/tree/subtask2-only-new
- Ejecución de entrenamiento en Weights & Biases: https://wandb.ai/meeroro56/hyundai_duet/runs/ewmcgko3
