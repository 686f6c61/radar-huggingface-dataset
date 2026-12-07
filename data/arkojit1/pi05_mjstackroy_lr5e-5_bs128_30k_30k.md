# arkojit1/pi05_mjstackroy_lr5e-5_bs128_30k_30k

## Resumen

π₀.₅ fine-tuned es un modelo de política robótica (vision-language-action, VLA) obtenido por ajuste fino supervisado de `lerobot/pi05_base` sobre el dataset `arkojit1/mj_stack_red_on_yellow`. Lo desarrolla el usuario arkojit1 y resuelve una tarea concreta de manipulación: apilar un bloque rojo sobre un bloque amarillo con un brazo Franka Panda simulado en MuJoCo. No es un modelo de lenguaje general, sino un controlador que mapea observaciones visuales y de estado a comandos de acción de efector final.

El modelo parte de la arquitectura π₀.₅ de Physical Intelligence, que combina un codificador visual SigLIP con un modelo de lenguaje Gemma-2B y un "action expert" entrenado por flow matching. En este ajuste solo se entrena el action expert, manteniendo congelados el backbone visual y el lingüístico. El resultado es un checkpoint de 4.143 millones de parámetros que genera chunks de 50 acciones (1 segundo a 50 Hz) a partir de tres cámaras y un estado de 4 dimensiones.

Es relevante como ejemplo reproducible de ajuste fino de un VLA sobre datos simulados con LeRobot 0.7.0, y por documentar con detalle el esquema de acciones (`cartesian_pos`), el mapeo de cámaras y las condiciones de entrenamiento. Su utilidad práctica está acotada a la tarea y al simulador, no a un despliegue general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA π₀.₅: SigLIP (vision) + Gemma-2B (lenguaje) + action expert con flow matching |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, repo de 9.4 GB) |
| Idiomas soportados | no disponible (el prompt de tarea es en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

La arquitectura es la de π₀.₅: un codificador visual SigLIP procesa tres imágenes (front, wrist, side), un modelo Gemma-2B procesa el prompt de tarea y un action expert genera acciones mediante flow matching. En este ajuste `train_expert_only=true`, de modo que SigLIP y Gemma-2B permanecen congelados y solo se entrena el action expert. La entrada de estado tiene 4 dimensiones (x, y, z del efector final y apertura de pinza) y la salida es un chunk de 50 acciones de 4 dimensiones `[dx, dy, dz, gripper]` en el esquema `cartesian_pos`; no se usan las columnas de orientación ni de delta de articulaciones, por lo que la política nunca comanda rotación.

El entrenamiento se realizó con LeRobot 0.7.0 sobre 200 episodios de Franka Panda en MuJoCo a 50 Hz, con 4 formulaciones lingüísticas de la tarea "red on yellow". Se usaron 8 GPUs MI300X con batch global 128, AdamW con LR pico 5e-5, betas (0.9, 0.95), weight decay 0.01, grad clip 1.0, schedule coseno con warmup de 1000 pasos fijado a 30.000 pasos y floor 2.5e-6, en bf16. La normalización es por cuantiles (q01–q99) para estado y acción, sin aumento de datos. El split de evaluación retiene los últimos 5 episodios de cada una de las 4 tareas (20 de 200), entrenando con los 180 restantes. El checkpoint publicado es el paso 30.000 (44,9 épocas), con eval loss de 0.0119 y train loss de 0.004; el mínimo de eval loss fue 0.0110 en el paso 17.000, y entre ~14.000 pasos y el final la eval se mantuvo plana en ~0.0116–0.0119.

## Capacidades

- Control robótico de manipulación: genera comandos de efector final `[dx, dy, dz, gripper]` para apilar un bloque rojo sobre uno amarillo.
- Percepción multimodal: consume tres vistas de cámara (front, wrist, side) más un estado de 4 dimensiones.
- Condicionamiento por lenguaje: acepta 4 formulaciones distintas de la instrucción "red on yellow".
- Generación de chunks de acción: produce 50 pasos de acción (1,0 s a 50 Hz) por inferencia.
- Sin capacidad de rotación: la política no comanda orientación del efector final.
- No soporta tool calling, function calling ni razonamiento multi-paso general.
- Capacidades multilingües: no disponibles; el prompt de tarea está en inglés.
- Sin modo thinking, visión general, audio ni otras capacidades fuera de la política robótica.

## Casos de uso

- Evaluación de pipelines VLA en simulación: sirve para validar el flujo completo de LeRobot 0.7.0 (carga del modelo, mapeo de cámaras, aplicación de deltas) antes de trasladar el pipeline a otros datasets.
- Reproducción de experimentos de ajuste fino: permite replicar el esquema de entrenamiento (LR 5e-5, batch 128, 30k pasos, solo action expert) sobre el mismo dataset para comparar configuraciones.
- Benchmark de referencia para tareas de apilamiento: al estar entrenado sobre 200 episodios de MuJoCo, puede usarse como baseline de éxito en la tarea "red on yellow" frente a otros checkpoints del mismo dataset.
- Estudio de esquemas de acción: documenta explícitamente el uso de `cartesian_pos` sin orientación, útil para analizar el impacto de eliminar la rotación en tareas de apilamiento.
- Pruebas de robustez ante formulaciones lingüísticas: las 4 variantes de instrucción permiten medir la sensibilidad del modelo a cambios en el prompt.
- Docencia y demostraciones: ejemplo didáctico de ajuste fino de un VLA con SigLIP + Gemma-2B congelados y action expert entrenado por flow matching.
- Validación de despliegue en MuJoCo: permite comprobar la aplicación correcta de los deltas de traslación en el mismo orden de dimensiones que en el dataset antes de portar a hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: eval loss de 0.0119 en el paso 30.000 (mínimo 0.0110 en el paso 17.000) y train loss de 0.004. El autor advierte que la eval loss es un número del objetivo de entrenamiento sobre 20 episodios retenidos y no una tasa de éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 9.4 GB en safetensors, por lo que en bf16 se requiere al menos ~9 GB solo para pesos, más activaciones y buffers del action expert.
- GPU recomendadas: el entrenamiento usó 8 × MI300X; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: no confirmado; por tamaño de pesos (4.143 M de parámetros) podría caber en GPUs de 16–24 GB en bf16, pero no hay datos publicados de latencia ni de consumo real.
- Opciones de despliegue: LeRobot 0.7.0 con `PI05Policy.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arkojit1/pi05_mjstackroy_lr5e-5_bs128_30k_30k | 4.143 M | no disponible | Apilamiento Franka en MuJoCo | no disponible | Hugging Face |
| lerobot/pi05_base | no disponible | no disponible | VLA base generalista | no disponible | Hugging Face |
| Otros fine-tunes de π₀.₅ sobre MuJoCo | no disponible | no disponible | Manipulación simulada | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea "red on yellow" en MuJoCo; no generaliza a otras tareas ni a hardware real sin validación adicional.
- No comanda rotación: las columnas de orientación y delta de articulaciones del dataset no se usaron, lo que limita la política a traslación y pinza.
- La eval loss (0.0119) no es una tasa de éxito; no hay métricas de éxito de tarea publicadas.
- Requiere LeRobot 0.7.0: el prompt de estado usa solo las 4 dimensiones reales (no padeadas a 32 como en LeRobot 0.4.4), por lo que cargarlo con versiones anteriores puede fallar.
- El orden y los nombres de las cámaras deben respetarse exactamente (`observation.image.front`, `observation.image.wrist`, `observation.image.side`) y mapearse a `base_0_rgb`, `left_wrist_0_rgb` y `right_wrist_0_rgb` con `empty_cameras=0`.
- Los deltas de traslación deben aplicarse en el mismo orden de dimensiones que en el dataset; un orden distinto produce comandos incorrectos.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: el condicionamiento lingüístico está en inglés y limitado a 4 formulaciones.
- Riesgo de sobreajuste al simulador y a la distribución de 200 episodios; sin aumento de datos durante el entrenamiento.
- Solo 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkojit1/pi05_mjstackroy_lr5e-5_bs128_30k_30k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/arkojit1/mj_stack_red_on_yellow
- LeRobot (librería): https://github.com/huggingface/lerobot
