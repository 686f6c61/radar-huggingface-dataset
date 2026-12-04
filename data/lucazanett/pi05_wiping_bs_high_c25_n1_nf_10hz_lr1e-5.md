# lucazanett/pi05_wiping_bs_high_c25_n1_nf_10hz_lr1e-5

## Resumen

π₀.₅ (Pi05) es un modelo de visión-lenguaje-acción (Vision-Language-Action, VLA) desarrollado por Physical Intelligence y orientado a la generalización en entornos abiertos para control robótico. Esta ficha concreta, `lucazanett/pi05_wiping_bs_high_c25_n1_nf_10hz_lr1e-5`, es un fine-tune del modelo base `lerobot/pi05_base` publicado por el usuario lucazanett mediante la librería LeRobot de Hugging Face. El modelo está especializado en una única tarea de manipulación: limpiar una pizarra blanca ("Wipe the white board clean").

El checkpoint contiene 4.143.404.816 parámetros (aproximadamente 4,14 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 18,7 GB. Consume tres imágenes RGB de 224×224 píxeles (cámara base, muñeca izquierda y muñeca derecha) junto con un vector de estado de 32 dimensiones, y produce un vector de acción de 10 dimensiones. Está entrenado sobre un dataset propio de 44 episodios y 8.337 fotogramas a 10 FPS.

Su relevancia es acotada: no es un modelo de propósito general, sino una política de imitación (imitation learning) ajustada para un robot manipulador personalizado y una tarea concreta. Resulta útil como referencia para quien quiera reproducir el flujo de entrenamiento de π₀.₅ con LeRobot o adaptar el modelo base a su propio hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (transformers de visión y lenguaje con cabeza de acciones) |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.7.0 |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | custom_manipulator |
| Camaras | behind_rgb, wrist_rgb (base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb) |
| Entrada visual | 3 × (3, 224, 224) |
| Entrada de estado | (32,) |
| Salida de accion | (10,) |
| Tamano del repositorio | 18,7 GB |
| Descargas | 25 |
| Fecha de creacion | 2026-12-02 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de π₀.₅ de Physical Intelligence, un VLA que combina un codificador visual, un modelo de lenguaje preentrenado y una cabeza de predicción de acciones. La implementación disponible en LeRobot está adaptada del repositorio OpenPI de Physical Intelligence. El modelo base `lerobot/pi05_base` se ha ajustado mediante aprendizaje por imitación supervisada sobre el dataset `lucazanett/new_setup_baseline_high_no_force_10hz`.

El entrenamiento se realizó durante 10.000 pasos con un tamaño de lote de 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000, sobre 44 episodios y 8.337 fotogramas capturados a 10 FPS. La tarea única es "Wipe the white board clean". No se documenta en la model card el uso de RLHF, DPO ni otras técnicas de alineación posteriores al ajuste supervisado. Tampoco se especifican innovaciones técnicas adicionales más allá de las propias del modelo base π₀.₅.

## Capacidades

- Control robótico de manipulación mediante imitación: genera comandos de acción de 10 dimensiones a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente tres vistas RGB de 224×224 (cámara base y dos muñecas).
- Ejecución de una tarea concreta de limpieza de pizarra blanca en un robot manipulador personalizado.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento simbólico, matemáticas, generación de texto libre ni procesamiento de audio.
- Capacidades multilingües: no disponibles (el modelo no está orientado a texto libre).

## Casos de uso

- Automatización de limpieza de superficies en entornos controlados: el modelo ejecuta la tarea de borrar una pizarra blanca en un robot manipulador concreto, adecuado para demostraciones de laboratorio o prototipos de robótica de servicio.
- Reproducción de experimentos de imitation learning: sirve como referencia para validar el pipeline de LeRobot (grabación de datos, entrenamiento y despliegue) con π₀.₅.
- Punto de partida para fine-tuning en tareas de borrado o limpieza: al derivar de `lerobot/pi05_base`, puede reajustarse con nuevos datasets para tareas análogas.
- Investigación en políticas visomotoras: útil para estudiar la transferencia de modelos VLA a hardware personalizado y con configuraciones de cámara específicas.
- Evaluación de robustez ante variaciones de iluminación o posición: aunque no hay resultados publicados, el modelo permite experimentar con condiciones cambiantes en la misma tarea.
- Docencia y formación en robótica: ejemplo práctico de entrenamiento y despliegue de una política de imitación con datos propios y comandos CLI reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parámetros en safetensors FP32, el peso ronda los 16,5 GB, por lo que se requiere al menos una GPU con 24 GB para cargar el modelo sin cuantizar.
- GPU recomendadas: no especificadas por el autor; por tamaño, encajan A100, H100, L40S o RTX 4090 (24 GB).
- Cabe en GPU de consumo: previsiblemente en RTX 4090 (24 GB) en FP32; en GPUs con menos VRAM requeriría cuantización, no documentada.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de inferencia en CUDA según la guía oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lucazanett/pi05_wiping_bs_high_c25_n1_nf_10hz_lr1e-5 | 4,14 B | no disponible | Limpieza de pizarra (tarea única) | gemma | Hugging Face (25 descargas) |
| lerobot/pi05_base | no disponible | no disponible | VLA generalista (modelo base) | no disponible | Hugging Face |
| π₀.₅ original (Physical Intelligence) | no disponible | no disponible | VLA generalista | no disponible | Blog y OpenPI |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("Wipe the white board clean") y un robot personalizado; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido: 44 episodios y 8.337 fotogramas, lo que limita la robustez ante variaciones de entorno, iluminación u objetos.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de tasa de éxito en la model card.
- Dependencia de hardware y calibración: requiere un robot `custom_manipulator` con las cámaras y nombres de observación exactos (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`).
- Licencia `gemma`: conviene revisar los términos de la licencia Gemma antes de cualquier uso comercial, ya que impone condiciones específicas de uso y redistribución.
- Riesgo de sobreajuste al setup de captura: cambios en la posición de las cámaras o en la frecuencia (10 FPS) pueden degradar el comportamiento.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo esperable en políticas de imitación.
- Idiomas y capacidades de texto libre no aplicables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lucazanett/pi05_wiping_bs_high_c25_n1_nf_10hz_lr1e-5
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/lucazanett/new_setup_baseline_high_no_force_10hz
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=lucazanett/new_setup_baseline_high_no_force_10hz
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de π₀.₅ en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
