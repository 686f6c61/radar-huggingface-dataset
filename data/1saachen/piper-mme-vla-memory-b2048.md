# 1saachen/piper-mme-vla-memory-b2048

## Resumen

MME-VLA (π0.5 + memoria de frames perceptual con variante FrameSamp + Modul) es un checkpoint de vision-lenguaje-accion (VLA) desarrollado por el usuario 1saachen, derivado del modelo base π0.5 de Physical Intelligence. Está ajustado para tareas robóticas de memoria a largo plazo sobre el brazo robótico PiPER real, siguiendo la receta de robot real del paper RoboMME (arXiv 2603.04639) con un presupuesto de memoria de 2048 tokens.

El modelo parte de `pi05_base` (3442 M de parámetros, de los cuales se entrenan 3027 M, todo excepto el codificador de imagen SigLIP, sin LoRA) y se ha afinado sobre 232 episodios reales de 4 tareas de memoria (HighlightPick, MemTask2, MemTask3 y MemTask4), con la cámara de muñeca grabando únicamente a 15 Hz. La memoria perceptual emplea muestreo uniforme de frames y una ventana de 2048 tokens equivalente a 128 frames × 16 tokens.

Es relevante ahora porque aplica la configuración de robot real del paper RoboMME (50 000 pasos, B=2048, muestreo uniforme) sobre hardware real, y publica el paquete completo de entrenamiento (datos, código y pesos iniciales). No obstante, el propio autor advierte que el checkpoint todavía no ha sido evaluado en el robot.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | π0.5 (VLA basada en transformer) con memoria de frames perceptual (FrameSamp + Modul) |
| Parámetros totales | 3442 M (base π0.5); 3027 M entrenados (todo excepto SigLIP) |
| Parámetros activos | no disponible |
| Longitud de contexto | Memoria perceptual de 2048 tokens (128 frames × 16 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma-and-apache-2.0 (other) |
| Formato de pesos | Checkpoint en tar (`memory-realrobot-shm_49999.tar`), layouts de `mme_vla_suite` |

## Arquitectura y entrenamiento

El modelo se construye sobre π0.5, una arquitectura de visión-lenguaje-acción que combina un codificador de imagen SigLIP con un backbone de lenguaje y una cabeza de acciones, aquí ampliada con un módulo de memoria perceptual (variante FrameSamp + Modul) descrito en el paper RoboMME. La memoria se configura con un presupuesto de 2048 tokens que corresponde a 128 frames con 16 tokens cada uno, mediante muestreo uniforme de frames (no se usa el cambio `demo_frames: 16` del paquete).

El entrenamiento sigue la receta de robot real del Apéndice D del paper RoboMME: 50 000 pasos, batch 64, optimizador AdamW (β1 0.9, β2 0.95, weight decay 1e-10), grad clip 1.0, EMA 0.999, learning rate 5e-5 con calentamiento de 10k pasos y luego constante, horizonte de acción 20. Se ejecutó en 1 × H200 durante 21 h 41 min (~1,4 s/paso, ACCUM=2). Los datos son `data/pre/train` del paquete: 232 episodios y 160 157 muestras de segmento de ejecución. Se incluye un parche de data-loader (`shm_collate.py`, vía `train_accum_shm.py`) que transporta batches como tensores a través de memoria compartida; se comprobó que los batches son bit-idénticos al collate estándar. La pérdida evoluciona de 0.0663 (paso 0) a 0.0018 (paso 49.9k) sin NaNs.

## Capacidades

- Generación de acciones robóticas a partir de observaciones visuales y lenguaje (pipeline robotics).
- Memoria de frames perceptual para tareas que requieren recordar información de instantes anteriores con presupuesto de 2048 tokens.
- Razonamiento multimodal visión-lenguaje-acción propio de la familia π0.5.
- Control de horizonte de acción de 20 pasos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Capacidades especiales: memoria perceptual FrameSamp + Modul; visión mediada por cámara de muñeca a 15 Hz.

## Casos de uso

- Experimentación con memoria en robótica real: usar el checkpoint como base de reproducción de la receta de robot real del paper RoboMME sobre el brazo PiPER.
- Investigación en memoria de largo plazo en VLA: comparar la configuración B=2048 con muestreo uniforme frente a alternativas B=512 con `demo_frames: 16`.
- Tareas de "highlight pick": localizar y recoger objetos indicados que requieren retener información visual de frames previos (HighlightPick).
- Tareas de memoria secuencial (MemTask2, MemTask3, MemTask4): evaluar la retención de objetos o instrucciones a lo largo de episodios de manipulación.
- Reproducción de experimentos: el paquete `Oldschool3977/robomme-handoff` incluye datos, código y pesos iniciales para reiterar el entrenamiento.
- Benchmark de pérdida de entrenamiento: usar la curva de pérdida publicada como referencia de convergencia al ajustar hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el checkpoint no ha sido evaluado en el robot y que la pérdida de entrenamiento no mide el éxito en la tarea. Únicamente se reporta la evolución de la pérdida de entrenamiento:

| Paso | 0 | 5k | 10k | 20k | 30k | 40k | 49.9k |
|---|---|---|---|---|---|---|---|
| Pérdida | 0.0663 | 0.0071 | 0.0064 | 0.0034 | 0.0024 | 0.0022 | 0.0018 |

## Requisitos de hardware

- Entrenamiento documentado: 1 × H200, ACCUM=2, batch 64, 21 h 41 min (~1,4 s/paso).
- VRAM para inferencia: no disponible.
- GPU recomendadas: no disponible.
- ¿Cabe en consumer GPU?: no disponible.
- Opciones de despliegue: carga mediante el código del paquete `robomme_policy_learning`, configuración `mme_vla_suite`, con `--model.use_history --model.history_config=perceptual-framesamp-modul-b2048.yaml`.
- Latencia y throughput de inferencia: no disponibles (solo se documenta ~1,4 s/paso en entrenamiento).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/memoria | Licencia | Disponibilidad |
|---|---|---|---|---|
| MME-VLA (este) | 3442 M (3027 M entrenados) | 2048 tokens (128 frames × 16) | gemma-and-apache-2.0 | Checkpoint y paquete públicos |
| π0.5 base (`pi05_base`) | 3442 M | no disponible | Gemma terms | Pesos iniciales en el paquete |
| Otros modelos VLA de memoria (paper RoboMME) | no disponible | B=512 / B=2048 según configuración | no disponible | Referenciados en arXiv 2603.04639 |

## Limitaciones y advertencias

- El checkpoint no ha sido evaluado en el robot; no hay medidas de éxito en tarea.
- La pérdida de entrenamiento no demuestra que 50k pasos con B=2048 supere la configuración 80k / 512 / demo16 del paquete.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible explícitamente; el autor aclara que la pérdida no mide rendimiento de tarea.
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: licencia `other` con términos Gemma y Apache-2.0 aplicables a los pesos π0.5/PaliGemma; revisar `licenses/` antes de uso comercial.
- El parche de data-loader asume `/dev/shm` de 32 GB con prefetch limitado a 1 y 20 workers; puede requerir ajustes en otro entorno.
- Los datos de idioma y cuantización no están disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/1saachen/piper-mme-vla-memory-b2048
- Paper RoboMME: https://arxiv.org/abs/2603.04639
- Paquete de entrenamiento: https://huggingface.co/datasets/Oldschool3977/robomme-handoff
